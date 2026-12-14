# 🛡️ Git Guardrails

**Sua IA programa rápido. O Git Guardrails não deixa isso virar bagunça.**

Uma skill para Claude, ChatGPT, Codex e Cursor, com uma trava no Git, para que o código continue revisável: commits pequenos, mensagens padronizadas e menos chance de uma chave secreta ir parar no histórico.

## Você já viu isso?

- Um commit chamado `ajustes` com 2.000 linhas, que ninguém revisa de verdade.
- A chave de API que "era só para testar" e foi para o repositório.
- A IA que, para corrigir um botão, reformatou meio projeto.
- Sexta-feira, e você tentando lembrar o que fez na semana.

## Veja a trava em ação

Commit grande demais:

```text
BLOQUEADO: 450 linhas em 1 arquivo(s) (limite: 400 linhas, 15 arquivos)
     450  src/relatorios.py
Divida em commits menores, um assunto por vez.
```

Chave secreta no código:

```text
BLOQUEADO: config.py: chave da AWS
```

Mensagem escrita com pressa:

```text
Mensagem padronizada: 'Corrige tela de login.' -> 'fix: corrige tela de login'
```

## Comece em 1 minuto

Você precisa de Git e Python 3.

**1. Baixe a skill**

```bash
# Claude Code
git clone https://github.com/Rogeriocsl/git-guardrails.git ~/.claude/skills/git-guardrails

# Codex e Cursor
git clone https://github.com/Rogeriocsl/git-guardrails.git ~/.agents/skills/git-guardrails
```

No **ChatGPT**, compacte a pasta em `.zip` e envie na área de skills.

**2. Ligue a trava no seu projeto** (na raiz dele)

```bash
python3 ~/.claude/skills/git-guardrails/scripts/limites.py instalar
```

No Codex e no Cursor, troque `.claude` por `.agents`. No Windows, use o Git Bash e, se `python3` não funcionar, `python`. Faça o commit da pasta `.githooks/`; cada colega a ativa uma vez com `git config core.hooksPath .githooks`.

Se o projeto já tiver hooks, a instalação para e avisa, sem sobrescrever nada. Para desligar a trava: `git config --unset core.hooksPath`.

## Depois, é só pedir

- "Adiciona login com Google" → a IA segue o padrão do projeto e propõe commits pequenos.
- "Faz o commit" → ela escreve a mensagem a partir do que mudou.
- "Revisa esse código" → apontamentos separados entre o que bloqueia e o que é sugestão.
- "O que eu fiz essa semana?" → relatório montado a partir do histórico do Git.

## Duas camadas de proteção

| | Skill (orienta a IA) | Trava (hooks do Git) |
|---|:---:|:---:|
| Vale para código feito à mão | ❌ | ✅ |
| Limita o tamanho do commit | ✅ | ✅ |
| Padroniza a mensagem | ✅ | ✅ |
| Procura segredos | ✅ | ✅ |
| Evita commit direto na `main` | ✅ | ❌ |
| Segue a arquitetura do projeto | ✅ | ❌ |
| Gera relatórios | ✅ | ❌ |

A skill é uma instrução para a IA, e a trava é um script que roda a cada commit.

## Do seu jeito

A partir de 200 linhas ou 8 arquivos, você recebe um aviso; acima de 400 linhas ou 15 arquivos, o commit é bloqueado. Para mudar, crie `.git-guardrails.json` na raiz do projeto:

```json
{"aviso_linhas": 300, "max_linhas": 600, "ignorar": ["migrations/*"]}
```

As regras de código ficam em `references/`, em Markdown: edite com o que a sua equipe usa.

## Trava no Pull Request

Copie [`templates/github-actions.yml`](templates/github-actions.yml) para `.github/workflows/git-guardrails.yml`. A cada PR, o GitHub Actions confere o tamanho, procura segredos em cada commit e valida os títulos. Requer a pasta `.githooks/` commitada no projeto.

Para impedir o merge, marque o check `verificar` como obrigatório na proteção do branch. Como um PR pode editar o próprio workflow, exija revisão para mudanças em `.github/`.

## O que há no repositório

```text
git-guardrails/
├── SKILL.md                      instruções principais para a IA
├── AGENTS.md                     aponta agentes de IA para o SKILL.md
├── LICENSE                       MIT
├── references/
│   ├── branches-e-pr.md
│   ├── commits.md
│   ├── decisoes-arquiteturais.md Mini-ADR e rollback
│   ├── investigacao-bugs.md      causa raiz antes da correção
│   ├── padroes-de-codigo.md
│   ├── projetos-existentes.md
│   ├── relatorio.md
│   ├── revisao.md
│   ├── seguranca.md
│   └── testes.md
├── scripts/limites.py            limites, mensagens e segredos
└── templates/github-actions.yml  verificação no Pull Request
```

## O que ela não faz

- Os hooks rodam na máquina de cada pessoa e podem ser contornados. Proteja também o branch principal no servidor.
- A busca por segredos reconhece padrões comuns, não todos (senha sem aspas em YAML passa, por exemplo).
- `verificar` mede tudo, mas só procura segredos no que já passou por `git add`.
- A busca por segredos não distingue chave de mentira: exemplos com formato de chave real são barrados também em arquivos de teste.
- Instruções a uma IA não garantem que ela sempre obedeça.

## Licença

[MIT](LICENSE).

## Contribua

Achou um segredo que passou ou uma regra que faltou? Abra uma issue ou um pull request.
