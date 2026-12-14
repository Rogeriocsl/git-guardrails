# Investigação de bugs

## Reproduzir antes de corrigir

Antes de editar, reproduza a falha ou escreva um teste que falhe por causa dela. Se não conseguir reproduzir, diga isso, peça o que falta (passos, versão, log) e trate qualquer correção como hipótese.

## Causa raiz, não sintoma

Siga o dado ou o estado até onde ele se corrompe. Não esconda o erro com uma verificação vazia (`if (!x) return`) sem saber por que `x` chegou inválido.

## Varredura

Procure no repositório o mesmo padrão de erro. Liste as ocorrências no relatório; não altere fora do escopo sem combinar antes.

## Observabilidade

Se faltou visibilidade para achar o bug, adicione log estruturado com contexto (ID, etapa, estado), sem segredos nem dados pessoais.

## Verificação

Rode o teste criado, que agora deve passar, e a suíte existente. Relate o resultado real.

## No relatório

```markdown
- **Causa raiz:** <onde e por que o problema nasce>
- **Correção:** <o que mudou>
- **Prova:** <teste que falhava e agora passa>
- **Mesmo padrão em:** <arquivo:linha, ou "nenhum encontrado">
```
