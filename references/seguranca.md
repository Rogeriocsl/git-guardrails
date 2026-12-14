# Segurança

- Senhas, chaves e tokens ficam em variáveis de ambiente; `.env` entra no `.gitignore` e o projeto mantém um `.env.example` sem valores reais.
- Valide toda entrada externa. Use consultas parametrizadas, nunca SQL montado com texto.
- Verifique permissão no servidor, não só na tela.
- Não registre em log senhas, tokens nem dados pessoais.
- Não use dados reais de clientes em testes ou exemplos.
- Confira a procedência de dependências novas.

## Se um segredo já foi commitado

Apagar o arquivo não basta, porque ele continua no histórico. Avise a pessoa de imediato: a chave deve ser **trocada ou revogada** primeiro; a limpeza do histórico vem depois e é combinada com a equipe. Não repita o valor do segredo na conversa.
