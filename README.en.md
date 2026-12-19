# Linux Infrastructure Foundation

Project P01 of the Linux Infrastructure Engineering Lab (LIEL).

[Versão em português](README.md)

The goal is a dedicated Ubuntu Server 24.04 LTS VM with a reproducible
baseline, change control, tests and evidence. This revision (0.1.0-dev)
contains the scaffold, inventory contract and offline planner. No provisioning
functionality exists yet.

## Local checks

Requirements: Bash, Python 3 and ShellCheck. No hypervisor access is required.

```bash
bash scripts/check.sh --require-shellcheck
```

Markdownlint is an additional quality gate:

```bash
bash scripts/check.sh --require-shellcheck --require-markdownlint
```

## Simulate a plan

```bash
python3 provisioning/proxmox/plan.py \
  --config config/plan.example.json \
  --inventory tests/fixtures/proxmox-inventory.json
```

Synthetic data; no VM is created.

The [Proxmox preview](provisioning/proxmox/README.md) renders creation
arguments without executing them. The [Ansible baseline](ansible/README.md)
is a draft not yet tested on a guest.

See the [project plan](docs/project-plan.md), [architecture](docs/architecture.md),
[security](docs/security.md), [acceptance](docs/acceptance.md),
[recovery](docs/recovery.md) and [evidence](evidence/README.md) documents
(currently in Portuguese).

The owner must choose a license and authorize publication separately.

AI-assisted. Human-validated. Evidence-driven.

## Practical validation

The Ansible baseline was successfully applied to a real VM.

The second application produced zero changes, demonstrating
idempotence. See the [validation results](docs/validation.md).
