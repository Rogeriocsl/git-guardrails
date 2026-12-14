# Branches e pull requests

O fluxo que o projeto já usa vale mais que este, exceto pelas "Regras que não cedem" do `SKILL.md`.

## Branches

- Não trabalhe direto na `main`/`master`/`develop`; crie um branch por tarefa.
- Nome: `tipo/descricao-curta`, ex.: `feat/login-google`, `fix/sessao-expirando`. Se houver número de tarefa, inclua: `fix/123-sessao-expirando`.
- Atualize com o branch principal com frequência para evitar conflitos grandes.
- Em conflito, entenda as duas versões antes de escolher; na dúvida, pergunte a quem escreveu a outra.

## Pull request

Um PR resolve um assunto. Se passar de umas 400 linhas, proponha PRs menores em sequência.

Título no mesmo padrão dos commits. Descrição:

```markdown
## O que muda
## Por quê
## Como testar
## Riscos e pontos de atenção
```

Preencha "Como testar" com passos reais e diga o que **não** foi testado. Antes de abrir, releia o diff inteiro. Abra, atualize ou faça merge somente quando a pessoa pedir.
