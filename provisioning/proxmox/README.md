# Planejamento Proxmox

O planejador simula CPU, memória, disco e seleção de VMID com dados sintéticos.
Não chama a API, não executa comandos do Proxmox e não cria recursos.

Na raiz do projeto:

```bash
python3 provisioning/proxmox/plan.py \
  --config config/plan.example.json \
  --inventory tests/fixtures/proxmox-inventory.json
```

O campo deployable é sempre false. O VMID retornado não é reservado. IDs protegidos vêm do inventário privado,
não de constantes no código. A mídia,
o storage efetivo e a rede ainda exigem validação e autorização específicas.

O exemplo JSON é a entrada do planejador. O YAML lab.example.yml continua
como proposta declarativa para o futuro executor.

O orçamento inicial inclui 2 GiB de reserva de memória, 256 MiB de margem
adicional de sobrecarga e 8 GiB de reserva de armazenamento. São parâmetros
conservadores de laboratório, não estimativas garantidas de consumo real.

## Prévia da criação

```bash
python3 provisioning/proxmox/preview.py \
  --config config/plan.example.json \
  --inventory tests/fixtures/proxmox-inventory.json \
  --storage example-storage --iso example:iso/ubuntu.iso
```

A lista de argumentos é ilustrativa, não executável: o VMID precisa ser
substituído somente após nova descoberta e autorização. A criação proposta
não inicia automaticamente a VM nem conecta uma interface de rede.

Para o MVP, propomos instalação do Ubuntu pelo console a partir de ISO
verificada, com uma conta administrativa não root e chave SSH. O Autoinstall
permanece uma evolução possível, pois depende de preparar e validar a mídia
e seus dados de instalação. Isso evita tornar o primeiro laboratório mais
complexo ou publicar hashes de senhas. Não confundir instalação assistida com
provisionamento integralmente automatizado.

Referências:

- [Manual qm (fonte Proxmox)](https://github.com/proxmox/pve-docs/blob/master/generated/qm.1-synopsis.adoc).
- [Ubuntu Autoinstall](https://canonical-subiquity.readthedocs-hosted.com/en/latest/reference/autoinstall-reference.html).
