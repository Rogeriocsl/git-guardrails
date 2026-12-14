# Relatórios

## Entrega (um por commit)

Mostre no chat ao final da resposta, pronto para colar no PR:

```markdown
### 📋 Relatório de Entrega (Commit)
- **Branch sugerida:** `<tipo>/<nome-curto-da-tarefa>`
- **Mensagem de commit:** `<tipo>(<escopo>): <descrição objetiva>`
- **Resumo executivo:** <1 ou 2 frases: o que foi feito e qual problema de negócio ou técnico resolve>
- **Arquivos alterados:**
  - `caminho/do/arquivo` — <o que mudou>
- **Impacto e riscos:** <quebra de compatibilidade, migration, nova variável de ambiente ou efeito colateral; se não houver, "Nenhum impacto identificado">
- **Sugestões de dívida técnica:** <problemas vistos no código vizinho e não alterados; omita se não houver>
- **Checklist de qualidade:**
  - [ ] Arquitetura e nomenclatura respeitadas
  - [ ] Erros e casos extremos tratados
  - [ ] Testes unitários ou de integração executados
```

Marque `[x]` só no que foi verificado. No item desmarcado, diga o motivo (não se aplica, não há testes, falhou).

## Cumulativo (todo o branch)

Junta os commits do branch em relação ao principal. Levante com `git log <principal>..HEAD --stat` e `git diff <principal>...HEAD --stat`.

```markdown
### 📚 Relatório Cumulativo — `<branch>`
- **Objetivo:** <o que o conjunto entrega>
- **Commits:**
  - `<hash>` <mensagem>
- **Total:** <arquivos e linhas alterados>
- **Impacto e riscos acumulados:** <migrations, variáveis, quebras de compatibilidade>
- **Testes:** <o que rodou, o resultado e o que não foi testado>
- **Pendências:** <o que falta; "Nenhuma identificada" se não houver>
```

Entregue no chat; só grave em arquivo no repositório se a pessoa pedir.

## Atividade (a pedido)

### Coleta

Se o período não foi informado, use o dia de hoje e diga isso no relatório. Se a pessoa trabalha em vários repositórios, pergunte quais incluir.

```bash
git config user.email
git log --all --no-merges --author="<e-mail>" --since="<início>" --until="<fim>" --date=short --stat --format="%n%h %ad %s%n%b"
git status --short
```

Se houver acesso a pull requests ou tarefas, ou a pessoa contar reuniões, revisões e suporte, inclua. Nem todo trabalho aparece no Git, então pergunte se falta algo.

### Modelo

```markdown
# Relatório de <nome> — <período>

## Resumo
Duas ou três frases com o que avançou.

## Entregas
- <projeto>: <o que foi feito e para que serve> (<hashes>)

## Em andamento
- <o que ainda não foi commitado ou terminado>

## Impedimentos
- <bloqueios; "Nenhum informado" se não houver>

## Próximos passos
- <somente o que a pessoa disse ou o que está claramente pendente>
```

Agrupe commits do mesmo assunto em um item e escreva em linguagem que um gestor entenda. Relate apenas o que há evidência de ter sido feito: não invente horas, percentuais nem resultados. Quantidade de linhas ou de commits não mede produtividade, então só inclua se pedirem.

### Outros formatos

**Daily** (poucas linhas):

```markdown
**Ontem:** ...
**Hoje:** ...
**Impedimentos:** ...
```

**Semanal:** use o modelo completo, agrupado por projeto.

**Para o cliente ou gestão sem perfil técnico:** sem hashes, nomes de arquivo ou jargão; diga o efeito de cada entrega.
