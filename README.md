# Linux Infrastructure Foundation

Projeto P01 do Linux Infrastructure Engineering Lab (LIEL).

[English version](README.en.md)

Automação de uma VM Ubuntu Server 24.04 LTS dedicada, com baseline reproduzível,
controle de mudanças, testes e evidências. Nesta revisão (0.1.0-dev), apenas o
scaffold, o contrato de inventário e o planejador offline estão implementados.
Não há provisionamento.

## Uso local

Requisitos para os testes iniciais: Bash, Python 3 e ShellCheck. Não é necessário
acessar um hypervisor.

```bash
bash scripts/check.sh --require-shellcheck
```

Para executar também Markdownlint, quando instalado:

```bash
bash scripts/check.sh --require-shellcheck --require-markdownlint
```

## Simular um plano

```bash
python3 provisioning/proxmox/plan.py \
  --config config/plan.example.json \
  --inventory tests/fixtures/proxmox-inventory.json
```

Dados sintéticos; nenhuma VM é criada.

O [preview Proxmox](provisioning/proxmox/README.md) mostra os argumentos de
criação sem executá-los. O [baseline Ansible](ansible/README.md) é uma
proposta ainda não testada em um convidado.

## Documentação

- [Plano](docs/project-plan.md)
- [Arquitetura](docs/architecture.md)
- [Segurança](docs/security.md)
- [Aceitação](docs/acceptance.md)
- [Recuperação](docs/recovery.md)
- [Evidências](evidence/README.md)

A licença será escolhida pelo titular antes da publicação. Nenhuma autorização
de publicação é implícita.

AI-assisted. Human-validated. Evidence-driven.

## Validação prática

O baseline Ansible foi executado com sucesso em uma VM real.

A segunda execução apresentou zero alterações, demonstrando
idempotência. Consulte os [resultados da validação](docs/validation.md).
