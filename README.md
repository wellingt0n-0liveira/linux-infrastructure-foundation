# Linux Infrastructure Foundation

Projeto P01 do Linux Infrastructure Engineering Lab (LIEL).

[English version](README.en.md)

Automação de uma VM Ubuntu Server 24.04 LTS dedicada, com baseline reproduzível,
controle de mudanças, testes e evidências. Nesta revisão (0.1.0-dev), apenas o
scaffold e o contrato de inventário estão implementados. Não há provisionamento.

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
