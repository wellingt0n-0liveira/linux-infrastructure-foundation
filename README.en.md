# Linux Infrastructure Foundation

Project P01 of the Linux Infrastructure Engineering Lab (LIEL).

[Versão em português](README.md)

The goal is a dedicated Ubuntu Server 24.04 LTS VM with a reproducible
baseline, change control, tests and evidence. This revision (0.1.0-dev)
contains only the scaffold and inventory contract. No provisioning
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

See the [project plan](docs/project-plan.md), [architecture](docs/architecture.md),
[security](docs/security.md), [acceptance](docs/acceptance.md),
[recovery](docs/recovery.md) and [evidence](evidence/README.md) documents
(currently in Portuguese).

The owner must choose a license and authorize publication separately.

AI-assisted. Human-validated. Evidence-driven.
