# Como dividir e arrumar commits

## Exemplo de divisão

Pedido: "adiciona login com Google". Mudanças: 700 linhas em 14 arquivos.

1. `build: adiciona biblioteca de autenticação`
2. `refactor(auth): separa criação de sessão do login por senha`
3. `feat(auth): adiciona login com Google` (com os testes)
4. `feat(tela-login): adiciona botão "Entrar com Google"`
5. `docs: explica como configurar as credenciais`

Se uma parte sozinha passar do limite, divida por camada (modelo, serviço, tela) ou por caso de uso, mantendo o projeto funcionando em cada commit.

## Separar mudanças ainda não commitadas

- Por arquivo: `git add caminho1 caminho2`
- Por trecho do mesmo arquivo: `git add -p` (interativo; a pessoa executa)
- Conferir o que vai entrar: `git diff --cached`
- Tirar da preparação sem perder o trabalho: `git restore --staged caminho`

## Commit grande já feito

Primeiro confira se ele já foi enviado: `git status -sb` e `git branch -r --contains <hash>`.

- **Não enviado, e é o último:** `git reset --soft HEAD~1`, depois `git restore --staged .` e refaça em partes. Os arquivos não são perdidos.
- **Já enviado:** não reescreva o histórico sem combinar com a equipe, pois quebra a cópia dos colegas. Explique as opções e deixe a pessoa decidir.

Antes de qualquer operação que reescreva commits, crie uma cópia de segurança: `git branch backup-antes-de-dividir`.
