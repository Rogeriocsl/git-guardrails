# Padrões de código (usar quando o projeto não definir os seus)

A equipe pode editar este arquivo com as próprias regras.

- Siga a convenção da linguagem para nomes e formatação (PEP 8, padrão do `gofmt`, etc.).
- Nomes dizem o que a coisa é ou faz; evite abreviações que só o autor entende.
- Uma função faz uma coisa. Se precisar de comentários para separar etapas, considere dividir.
- Comentários explicam o porquê; o código já mostra o quê.
- Trate erros onde há algo útil a fazer; não os engula em silêncio.
- Nada de senhas, chaves ou tokens no código; use variáveis de ambiente.
- Não deixe código comentado, `print`/`console.log` de depuração nem arquivos temporários.
- Correção de bug vem com um teste que falharia sem ela, quando o projeto tiver testes.
- Antes de adicionar uma dependência, verifique se o projeto já resolve o problema e avise a pessoa.
