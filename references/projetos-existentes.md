# Projetos existentes (em produção ou em andamento)

## Adaptação antes de imposição

Antes da primeira entrega num repositório desconhecido, leia a estrutura de pastas, 2 ou 3 arquivos centrais e `git log -n 10 --oneline`. Absorva indentação, idioma das variáveis, padrão de imports, organização dos módulos e os escopos de commit já usados (`feat(auth):`, `fix(api):`, `chore(deps):`). Se o projeto tem um padrão consolidado, siga-o; não force uma reorganização geral.

## Regra do escoteiro, controlada

- Aplique a definição de pronto ao código novo e às linhas que a tarefa modificar.
- Não misture correções de código legado sem relação com a tarefa.
- Problema grave em código vizinho (falha de segurança, bug latente, dívida técnica crítica): não altere em silêncio. Avise e registre no relatório, em "Impacto e riscos" ou em "Sugestões de dívida técnica". Falha de segurança, avise de imediato.

## Retrocompatibilidade

Não altere assinatura de função pública, rota de API, contrato de banco de dados ou variável de ambiente existente sem avisar **antes de codar**. Explique o que quebra, espere a pessoa concordar e detalhe o plano de migração no relatório.
