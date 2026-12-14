# Decisões arquiteturais (Mini-ADR)

## Quando exigir

- Nova dependência externa
- Mudança de schema ou migration de banco
- Mudança de contrato de API pública
- Nova integração externa
- Escolha entre duas abordagens relevantes

Apresente o Mini-ADR **antes de codar** e espere a pessoa concordar.

## Segurança da mudança

- Banco e API: expanda antes de contrair (adicione o novo, migre, só depois remova o antigo).
- Todo ADR tem plano de rollback. Se não houver como voltar, diga isso.
- Chamada externa: timeout explícito e tratamento de indisponibilidade.

## Template

```markdown
# NNNN. <título curto>

## Contexto
<problema e restrições>

## Decisão
<o que será feito>

## Alternativas descartadas
<opção e motivo>

## Consequências e riscos
<o que melhora, o que piora, o que pode quebrar>

## Plano de rollback
<passos para desfazer>
```

Salve em `docs/adr/NNNN-titulo-curto.md`. Se o projeto não usa pasta de ADRs, coloque na descrição do PR.
