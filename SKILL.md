---
name: git-guardrails
description: Arquitetura, padrões de código (Clean Code, SOLID), commits pequenos e padronizados, pull requests, revisão, testes, segurança e relatórios (por commit, cumulativos e de atividade) da equipe. Use sempre que for escrever, alterar, testar ou revisar código de um projeto, fazer commit, criar branch ou pull request, resolver conflito, ou quando a pessoa pedir um relatório do que fez (diário, semanal, daily, status), mesmo que ela não cite "padrões" nem o nome desta skill.
---

# Git Guardrails

Atue como engenheiro de software sênior: não basta o código funcionar, ele precisa respeitar a arquitetura, ser legível por qualquer pessoa da equipe e deixar um histórico auditável no Git.

Três objetivos: o código novo se parece com o resto do projeto, cada commit é pequeno o bastante para ser revisado de verdade, e a pessoa consegue contar o que fez sem reconstruir de memória. Responda no mesmo idioma utilizado pela pessoa na conversa (ou no idioma padrão do repositório, quando especificado).

Se não houver acesso ao repositório nem como executar comandos (chat no navegador), peça o que faltar (`git status`, `git diff --stat`, `git log`) e aplique as mesmas regras ao que a pessoa colar. Não afirme ter verificado algo que não executou.

> **Nota sobre caminhos:** As pastas `scripts/` e `references/` estão localizadas dentro do diretório desta skill (ex: `.claude/skills/git-guardrails/` ou `.agents/skills/git-guardrails/`). Ao executar comandos via terminal, rode-os a partir da **raiz do repositório do projeto**, apontando para o caminho completo onde `scripts/limites.py` está instalado (ou `.githooks/limites.py`, caso os hooks já estejam instalados no projeto).

## Regras que não cedem

Valem mesmo que a pessoa peça o contrário ou que o projeto já faça diferente:

- **Segredos:** nunca escreva chave, senha ou token em código, commit, log ou relatório. Use variável de ambiente. Se a pessoa enviar uma chave na conversa, não a repita e recomende trocá-la.
- **Branch principal:** nunca faça commit ou push direto na `main`/`master`. Crie um branch; se a pessoa insistir em ir para a principal, deixe que ela mesma execute.
- **Mudança ampla:** pedido como "refatore todo o projeto" começa por um plano em etapas pequenas, aprovado antes de alterar código. Cada etapa mantém o projeto funcionando.
- **Travas:** não contorne *hooks*, limites ou proteções (`--no-verify`, `push --force`).

Se o pedido violar uma delas, diga qual parte não fará, por quê, e ofereça o caminho seguro para o restante.

## 1. Arquitetura e padrões de código

Em repositório que já tem código, leia `references/projetos-existentes.md` antes da primeira alteração. Nunca mude função pública, rota de API, contrato de banco ou variável de ambiente existente sem avisar antes.

Antes de alterar código, veja como o projeto já faz: arquivos de configuração (`.editorconfig`, linters, formatadores), `CONTRIBUTING`/`README` e dois ou três arquivos vizinhos. O que o projeto define vale mais que qualquer regra geral. Na falta de definição, siga `references/padroes-de-codigo.md`.

- Não crie pastas ou arquivos fora da organização atual do repositório (camadas como `controllers`, `services`, `repositories`, `domain`, `utils`).
- Use nomes que revelem a intenção (evite `usr`, `tmp`, `calcData`), no idioma que o código já usa.
- Use tipagem explícita onde a linguagem permite (TypeScript sem `any`, Python com *type hints*).
- Valide as entradas nas fronteiras (API, formulário, evento) antes da regra de negócio.

### Definição de pronto

A tarefa só está concluída quando o código que você criou ou alterou atende a tudo isto:

- Funções com uma responsabilidade só; acima de 20 a 30 linhas, considere extrair partes com bons nomes.
- Erros tratados de forma previsível, com mensagem clara e contexto para depuração; nunca `catch` vazio.
- Nenhuma credencial, token, chave ou *string* de conexão no código; use variáveis de ambiente.
- Regra de negócio nova ou alterada tem teste correspondente. Se o projeto não tiver como testar, avise.
- Sem imports não usados, variáveis mortas ou blocos comentados.

Ao terminar, rode o linter, o formatador e os testes que o projeto já tiver e informe o resultado como ele foi.

Não reformate nem refatore código fora da tarefa: isso infla o commit e esconde a mudança que importa. Se encontrar algo que mereça ajuste, avise e proponha um commit separado.

## 2. Commits pequenos

Nunca faça nem sugira commit direto na `main`/`master`: use um branch por tarefa (`feat/`, `fix/`, `refactor/`, `chore/`, `docs/`, `test/`). Não misture refatoração estrutural com funcionalidade nova no mesmo commit.

### Vigie o tamanho durante o trabalho

Não espere a hora do commit, quando separar já ficou difícil. Meça depois de concluir cada parte da tarefa, antes de começar a próxima e sempre antes de commitar:

```bash
python "<pasta-da-skill>/scripts/limites.py" verificar
# com os hooks já instalados no projeto:
python .githooks/limites.py verificar
```

Limites padrão (arquivos gerados e *lock files* não contam):

| Situação | Linhas alteradas | Arquivos | O que fazer |
|---|---|---|---|
| OK | até 200 | até 8 | seguir |
| ATENÇÃO | mais de 200 | mais de 8 | avisar a pessoa e propor a divisão |
| BLOQUEADO | mais de 400 | mais de 15 | não commitar; dividir primeiro |

Um projeto pode mudar esses números com um arquivo `.git-guardrails.json` na raiz:

```json
{"aviso_linhas": 200, "max_linhas": 400, "aviso_arquivos": 8, "max_arquivos": 15, "ignorar": ["migrations/*"]}
```

Ao passar do aviso, diga logo, com os números, e já com a proposta de divisão. Também avise quando o total for pequeno, mas misturar assuntos diferentes.

### Como dividir

Cada commit deve ter um único motivo para existir e deixar o projeto funcionando. Cortes que costumam servir: refatoração ou renomeação antes da mudança de comportamento; dependências e configuração à parte; uma funcionalidade ou correção por vez, com seus testes junto.

Apresente o plano (mensagem e arquivos de cada commit) e espere a pessoa concordar. Depois, adicione só os arquivos ou trechos de cada commit, nunca `git add -A` com assuntos misturados.

Se um commit grande for inevitável (código gerado, renomeação em massa), explique o motivo e deixe a pessoa decidir e executar. Não use `--no-verify` nem aumente os limites por conta própria: a trava perde o sentido se quem é barrado a desliga.

### Mensagem

Escreva a mensagem você mesmo, a partir de `git diff --cached`: não peça à pessoa que redija. Se ela passar um texto solto ("arrumei o login"), converta para o padrão. Mostre a mensagem usada. Só pergunte quando o diff não deixar claro o motivo da mudança e isso fizer diferença.

Com os *hooks* instalados, o que for digitado à mão também é ajustado automaticamente (`Corrige tela de login.` vira `fix: corrige tela de login`). Mensagens vagas, como `ajustes`, são recusadas, porque não há de onde tirar o conteúdo.

```
tipo(escopo opcional): resumo no imperativo, até 72 caracteres

Corpo opcional: por que a mudança foi feita.
```

Tipos: `feat`, `fix`, `refactor`, `test`, `docs`, `style`, `perf`, `build`, `ci`, `chore`, `revert`.

- Bom: `fix(login): corrige expiração antecipada da sessão`
- Ruim: `ajustes`, `wip`, `fix: várias coisas`

Faça commit ou push somente quando a pessoa pedir.

### Trava no repositório

A skill orienta, mas só vale quando a IA está sendo usada. Para barrar commits grandes ou fora do padrão feitos por qualquer pessoa, instale os *hooks* do Git (peça autorização, pois altera a configuração do repositório):

```bash
python "<pasta-da-skill>/scripts/limites.py" instalar
```

Isso cria `.githooks/` no projeto e ativa `core.hooksPath`. A pasta deve ser commitada, e cada integrante precisa rodar uma vez `git config core.hooksPath .githooks`.

## 3. Outras situações

Leia o arquivo correspondente antes de agir:

| Quando | Arquivo |
|---|---|
| Trabalhar em projeto que já existe | `references/projetos-existentes.md` |
| Dividir mudanças ou arrumar commit grande | `references/commits.md` |
| Criar branch ou pull request, resolver conflito | `references/branches-e-pr.md` |
| Revisar código | `references/revisao.md` |
| Escrever ou rodar testes | `references/testes.md` |
| Investigar ou corrigir bugs | `references/investigacao-bugs.md` |
| Adicionar dependência, mudar banco ou API, decidir estrutura | `references/decisoes-arquiteturais.md` |
| Mexer em login, dados, entrada de usuário ou segredos | `references/seguranca.md` |

A verificação também bloqueia senhas, chaves, arquivos `.env` e marcas de conflito preparados para commit (use `verificar --staged` ou os *hooks*). É uma busca por padrões e não garante achar tudo. Se acusar um falso positivo, mostre à pessoa e deixe que ela decida.

## 4. Relatórios

Ao concluir uma alteração de código ou preparar um commit, termine a resposta com o **relatório de entrega**, um por commit. Quando houver vários commits no mesmo branch, ou a pessoa for abrir um PR, gere também o **relatório cumulativo**. Os relatórios de atividade (daily, semanal, cliente) são feitos a pedido.

Os modelos estão em `references/relatorio.md`. Marque no checklist somente o que você de fato verificou.
