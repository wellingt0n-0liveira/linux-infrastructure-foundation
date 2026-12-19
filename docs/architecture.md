# Arquitetura

## Decisões aprovadas

- VM KVM dedicada e descartável, Ubuntu Server 24.04 LTS.
- Perfil candidato: 2 vCPU, 2 GiB RAM, 16 GiB em storage thin provisioned.
- Uma VM de cada vez, sem inicialização automática.
- Desenvolvimento separado da execução no hypervisor.
- Rede privada dedicada sem porta física como desenho inicial; nenhuma rede criada.
- Console de recuperação preservado, SSH por caminho administrativo autorizado.
- Mídia oficial verificada antes de criação; avaliar Autoinstall.
- CI independente e offline em relação ao laboratório privado.

Identificadores, storage real, endereços, topologia efetiva, mídia e credenciais
serão definidos em etapas autorizadas. A margem inicial de memória do host é
de 2 GiB além da RAM solicitada pela VM; reavaliar sobrecarga e carga real.

## Fluxo

Operador → plano/preflight → criação autorizada → configuração autorizada →
validação → inventário sanitizado e evidências.

Este fluxo ainda não está implementado no scaffold. A automação LIH anterior
fornece padrões de engenharia, não código de provisionamento KVM validado.
