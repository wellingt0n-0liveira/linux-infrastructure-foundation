# Segurança e limites

- Nenhum recurso anterior é alvo; validar identidade e colisões antes de mutação.
- Preservar os mecanismos de isolamento, sem acesso externo implícito.
- Validar origem e integridade da mídia e das dependências.
- Não aceitar senhas, chaves privadas ou inventário residencial no repositório.
- Usar privilégios mínimos, validar acesso administrativo antes de restringi-lo.
- Em falha parcial, interromper ações seguintes e preservar estado e evidência.
- Não confiar em checksums como prova independente de autenticidade.
- Não publicar logs brutos; sanitizar e revisar antes de qualquer push.
- O ambiente é um laboratório; não afirmar prontidão para produção.

A lista de exclusões do Git é uma defesa auxiliar, não substitui revisão
nem verificação de segredos.
