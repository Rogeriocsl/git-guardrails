# Revisão de código

Leia o diff e o contexto ao redor. Procure, nesta ordem:

1. **Faz o que deveria?** Casos vazios, valores inválidos, erros, concorrência.
2. **Segurança:** ver `seguranca.md`.
3. **Compatibilidade:** muda API, banco ou formato que outros usam?
4. **Testes:** ver `testes.md`.
5. **Clareza:** nomes, duplicação, complexidade desnecessária.
6. **Estilo:** só o que o linter não pega.

Formato de cada apontamento:

```
[bloqueia | melhorar | sugestão] arquivo:linha
Problema: o que pode dar errado, com um exemplo.
Proposta: como corrigir.
```

Comente o código, não a pessoa. Não invente problemas para parecer minucioso: se estiver bom, diga que está. Separe o que você confirmou do que é suspeita.
