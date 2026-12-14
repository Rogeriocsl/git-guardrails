#!/usr/bin/env python3
"""Mede o tamanho das mudanças e padroniza mensagens de commit.

Uso:
  limites.py verificar           tudo o que ainda não foi commitado
  limites.py verificar --staged  somente o que vai no próximo commit
  limites.py verificar --base R  commits entre a referência R e o HEAD (CI)
  limites.py mensagem ARQUIVO    padroniza a mensagem (hook commit-msg)
  limites.py instalar            instala os hooks no repositório atual

Saída: 0 = pode seguir (OK ou ATENÇÃO), 1 = bloqueado.
"""
import fnmatch
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

PADRAO = {
    "aviso_linhas": 200,
    "max_linhas": 400,
    "aviso_arquivos": 8,
    "max_arquivos": 15,
    "ignorar": [],
}
IGNORAR_SEMPRE = [
    "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock",
    "Cargo.lock", "composer.lock", "Gemfile.lock", "go.sum",
    "*.min.js", "*.min.css", "*.map", "*.snap", ".githooks/*",
]
TIPOS = "feat|fix|refactor|test|docs|style|perf|build|ci|chore|revert"
HOOK = """#!/bin/sh
for py in python3 python py; do
  "$py" -c "" >/dev/null 2>&1 && exec "$py" "$(dirname "$0")/limites.py" {args}
done
echo "Python não encontrado: não foi possível validar o commit." >&2
exit 1
"""


def git(*args, cwd=None):
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True)
    if r.returncode:
        sys.exit("Erro do git: " + r.stderr.decode("utf-8", "replace").strip())
    return r.stdout.decode("utf-8", "replace")


def erro_na_configuracao(dados):
    """Devolve a descrição do problema, ou None se a configuração for válida."""
    if not isinstance(dados, dict):
        return "esperado um objeto JSON"
    for chave, valor in dados.items():
        if chave not in PADRAO:
            return f"chave desconhecida '{chave}' (use: {', '.join(PADRAO)})"
        if chave == "ignorar":
            if not isinstance(valor, list) or not all(isinstance(p, str) for p in valor):
                return "'ignorar' deve ser uma lista de textos"
        elif type(valor) is not int or valor < 0:
            return f"'{chave}' deve ser um número inteiro positivo"
    return None


def configuracao(raiz):
    cfg = dict(PADRAO)
    arquivo = raiz / ".git-guardrails.json"
    if arquivo.exists():
        try:
            dados = json.loads(arquivo.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            sys.exit(f"{arquivo.name} inválido: {e}")
        erro = erro_na_configuracao(dados)
        if erro:
            sys.exit(f"{arquivo.name} inválido: {erro}")
        cfg.update(dados)
    return cfg


def ignorado(caminho, padroes):
    nome = caminho.rsplit("/", 1)[-1]
    return any(fnmatch.fnmatch(caminho, p) or fnmatch.fnmatch(nome, p) for p in padroes)


def mudancas(raiz, staged, base=None):
    """Retorna {caminho: linhas adicionadas + removidas}."""
    tem_head = subprocess.run(
        ["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=raiz, capture_output=True
    ).returncode == 0
    if base:
        saidas = [git("diff", f"{base}...HEAD", "--numstat", "-z", "-M", cwd=raiz)]
    elif staged or not tem_head:
        saidas = [git("diff", "--cached", "--numstat", "-z", "-M", cwd=raiz)]
        if not staged:
            saidas.append(git("diff", "--numstat", "-z", "-M", cwd=raiz))
    else:
        saidas = [git("diff", "HEAD", "--numstat", "-z", "-M", cwd=raiz)]

    total = {}
    for saida in saidas:
        campos = iter(saida.split("\0"))
        for campo in campos:
            if not campo:
                continue
            mais, menos, caminho = campo.split("\t", 2)
            if not caminho:  # renomeação: os dois nomes vêm em seguida
                next(campos)
                caminho = next(campos)
            linhas = 0 if mais == "-" else int(mais) + int(menos)  # "-" = binário
            total[caminho] = total.get(caminho, 0) + linhas

    if not (staged or base):
        novos = git("ls-files", "--others", "--exclude-standard", "-z", cwd=raiz)
        for caminho in filter(None, novos.split("\0")):
            try:
                dados = (raiz / caminho).read_bytes()
            except OSError:
                dados = b""
            total[caminho] = 0 if b"\0" in dados[:8000] else len(dados.splitlines())
    return total


SEGREDOS = {
    "chave privada": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "chave da AWS": r"\bAKIA[0-9A-Z]{16}\b",
    "chave de API (sk-...)": r"\bsk-(?=[A-Za-z0-9_-]*\d)[A-Za-z0-9_-]{20,}",
    "token do GitHub": r"\bgh[pousr]_[A-Za-z0-9]{36,}",
    "senha ou token escrito no código":
        r"(?i)(password|passwd|senha|secret|api_?key|token)\w*[\"']?\s*[:=]\s*[\"'][^\"'\s${<]{8,}[\"']",
    "marca de conflito do Git": r"^(<<<<<<<|>>>>>>>) ",
}


MODELOS_ENV = (".example", ".sample", ".template")


def achados_no_diff(*escopo):
    """Examina os arquivos e as linhas adicionadas; escopo é o comando do git."""
    achados, arquivo = [], ""
    nomes = git(*escopo, "--name-only", "-z", "--diff-filter=ACMR")
    for caminho in filter(None, (n.strip("\n") for n in nomes.split("\0"))):
        nome = caminho.rsplit("/", 1)[-1]
        if re.fullmatch(r"\.env(\.[\w-]+)*", nome) and not nome.endswith(MODELOS_ENV):
            achados.append(f"{caminho}: arquivo de ambiente não deve ser commitado")
    diff = git("-c", "core.quotepath=false", *escopo, "--no-color",
               "--no-ext-diff", "-U0", "--src-prefix=a/", "--dst-prefix=b/")
    for linha in diff.split("\n"):
        if linha.startswith("+++ "):
            arquivo = linha[6:].strip()
        elif linha.startswith("+") and arquivo != ".githooks/limites.py":
            for rotulo, regra in SEGREDOS.items():
                if re.search(regra, linha[1:]):
                    achados.append(f"{arquivo}: {rotulo}")
    return achados


def problemas_no_conteudo(base=None):
    """Sem base, examina o que está preparado. Com base, examina cada commit,
    para achar também o segredo adicionado e removido dentro do mesmo PR."""
    if not base:
        return sorted(set(achados_no_diff("diff", "--cached")))
    achados = achados_no_diff("diff", f"{base}...HEAD")
    for commit in git("rev-list", "--no-merges", f"{base}..HEAD").split():
        achados += achados_no_diff("show", "--format=", commit)
    return sorted(set(achados))


def verificar(raiz, staged, base=None):
    cfg = configuracao(raiz)
    padroes = IGNORAR_SEMPRE + cfg["ignorar"]
    itens = {c: n for c, n in mudancas(raiz, staged, base).items() if not ignorado(c, padroes)}
    linhas, arquivos = sum(itens.values()), len(itens)

    if linhas > cfg["max_linhas"] or arquivos > cfg["max_arquivos"]:
        status = "BLOQUEADO"
    elif linhas > cfg["aviso_linhas"] or arquivos > cfg["aviso_arquivos"]:
        status = "ATENÇÃO"
    else:
        status = "OK"

    print(f"{status}: {linhas} linhas em {arquivos} arquivo(s) "
          f"(limite: {cfg['max_linhas']} linhas, {cfg['max_arquivos']} arquivos)")
    if status != "OK":
        for caminho, n in sorted(itens.items(), key=lambda i: -i[1]):
            print(f"  {n:6d}  {caminho}")
        print("Divida em commits menores, um assunto por vez.")
    achados = problemas_no_conteudo(base)
    for achado in achados:
        print(f"BLOQUEADO: {achado}")
    return 1 if status == "BLOQUEADO" or achados else 0


VERBOS = {
    "fix": "corrige corrigir corrigido corrigi arruma arrumar arrumei conserta consertar fix fixes fixed",
    "feat": "adiciona adicionar adicionado adicionei cria criar criado criei implementa implementar "
            "implementei add adds added create implement",
    "refactor": "refatora refatorar refatorei renomeia renomear reorganiza simplifica refactor rename",
    "docs": "documenta documentar documentei",
    "perf": "otimiza otimizar otimizei optimize",
    "revert": "reverte reverter",
}
VAGAS = {"ajuste", "ajustes", "alterações", "mudanças", "correções", "update", "updates",
         "wip", "teste", "commit", "coisas", "várias", "diversas"}


def tipo_pelos_arquivos():
    """Só deduz o tipo quando todos os arquivos são da mesma categoria."""
    arquivos = [c for c in git("diff", "--cached", "--name-only", "-z").split("\0") if c]
    categorias = {
        "ci": r"(^\.github/workflows/|^\.gitlab-ci|^\.circleci/|(^|/)Jenkinsfile$)",
        "test": r"((^|/)(tests?|__tests__)/|(^|/)test_[^/]+$|[._](test|spec)\.\w+$)",
        "docs": r"(\.(md|rst|adoc)$|^docs/)",
        "build": r"(^|/)(package(-lock)?\.json|requirements[^/]*\.txt|pyproject\.toml|"
                 r"Dockerfile|pom\.xml|go\.(mod|sum)|Cargo\.(toml|lock))$",
    }
    for tipo, regra in categorias.items():
        if arquivos and all(re.search(regra, c) for c in arquivos):
            return tipo
    return None


def padronizar(titulo):
    """Devolve o título no padrão, ou None se não der para fazer sem adivinhar."""
    titulo = " ".join(titulo.split()).rstrip(".;")
    com_tipo = re.match(rf"({TIPOS})(\([^)]*\))?(!?)\s*(?::| -)\s*(.+)$", titulo, re.I)
    if com_tipo:
        tipo, escopo, quebra, resumo = com_tipo.groups()
        tipo, escopo = tipo.lower(), (escopo or "").lower().replace("()", "")
    else:
        tipo, escopo, quebra, resumo = None, "", "", titulo

    palavras = resumo.split()
    if not palavras or all(p.lower() in VAGAS for p in palavras):
        return None
    primeira = palavras[0].lower()
    verbo = next((t for t, lista in VERBOS.items() if primeira in lista.split()), None)
    if verbo and palavras[0].istitle():
        resumo = resumo[0].lower() + resumo[1:]
    if not tipo:
        if len(palavras) < 2:
            return None
        tipo = tipo_pelos_arquivos() or verbo
    if not tipo:
        return None
    final = f"{tipo}{escopo}{quebra}: {resumo}"
    return final if len(final) <= 72 else None


def validar_mensagem(arquivo):
    linhas = Path(arquivo).read_text(encoding="utf-8", errors="replace").split("\n")
    posicao = next((i for i, l in enumerate(linhas)
                    if l.strip() and not l.startswith("#")), None)
    titulo = linhas[posicao].strip() if posicao is not None else ""
    if titulo.startswith(("Merge ", "Revert ", "fixup! ", "squash! ")):
        return 0
    final = padronizar(titulo)
    if final:
        if final != titulo:
            linhas[posicao] = final
            Path(arquivo).write_text("\n".join(linhas), encoding="utf-8", newline="\n")
            print(f"Mensagem padronizada: {titulo!r} -> {final!r}")
        return 0
    print(f"Não foi possível padronizar: {titulo!r}\n"
          f"Diga o que mudou em 'tipo(escopo): resumo', até 72 caracteres.\n"
          f"Tipos: {TIPOS.replace('|', ', ')}")
    return 1


def instalar(raiz):
    atual = subprocess.run(
        ["git", "config", "core.hooksPath"], cwd=raiz, capture_output=True, text=True
    ).stdout.strip()
    if atual and atual != ".githooks":
        sys.exit(f"O repositório já usa core.hooksPath={atual}. Integre os hooks manualmente.")
    pasta_git = raiz / git("rev-parse", "--git-path", "hooks", cwd=raiz).strip()
    destino = raiz / ".githooks"
    if not atual and pasta_git.is_dir():
        existentes = [p.name for p in pasta_git.iterdir() if p.suffix != ".sample"]
        if existentes:
            sys.exit(f"Já existem hooks ({', '.join(existentes)}). Integre manualmente.")
    hooks = {"pre-commit": "verificar --staged", "commit-msg": 'mensagem "$1"'}
    ocupados = [n for n in hooks
                if (destino / n).exists() and "limites.py" not in (destino / n).read_text("utf-8")]
    if ocupados:
        sys.exit(f"Já existem em .githooks: {', '.join(ocupados)}. Integre manualmente.")

    destino.mkdir(exist_ok=True)
    copia = destino / "limites.py"
    if not (copia.exists() and copia.samefile(__file__)):
        shutil.copyfile(__file__, copia)
    for nome, args in hooks.items():
        hook = destino / nome
        hook.write_text(HOOK.replace("{args}", args), encoding="utf-8", newline="\n")
        hook.chmod(0o755)
    # Hooks precisam de LF, mesmo em máquinas Windows com core.autocrlf ligado.
    (destino / ".gitattributes").write_text("* text eol=lf\n", encoding="utf-8", newline="\n")
    git("config", "core.hooksPath", ".githooks", cwd=raiz)
    git("add", "--chmod=+x", ".githooks/pre-commit", ".githooks/commit-msg", cwd=raiz)
    git("add", ".githooks/limites.py", ".githooks/.gitattributes", cwd=raiz)
    print("Hooks instalados em .githooks/. Faça o commit da pasta.")
    return 0


def opcoes_de_verificar(args):
    """Devolve (staged, base), ou None se os argumentos forem inválidos."""
    if not args:
        return False, None
    if args == ["--staged"]:
        return True, None
    if len(args) == 2 and args[0] == "--base":
        return False, args[1]
    return None


def main(args):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if args[:1] == ["mensagem"] and len(args) == 2:
        return validar_mensagem(args[1])
    opcoes = opcoes_de_verificar(args[1:]) if args[:1] == ["verificar"] else None
    if opcoes is None and args != ["instalar"]:
        print(__doc__)
        return 2
    raiz = Path(git("rev-parse", "--show-toplevel").strip())
    if args == ["instalar"]:
        return instalar(raiz)
    return verificar(raiz, *opcoes)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
