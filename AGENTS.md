# Project instructions

- Scope: P01, Linux Infrastructure Foundation.
- Default operations are offline and read-only with respect to infrastructure.
- Never call Proxmox, SSH, or Ansible against real systems from tests or CI.
- Do not create, boot, stop, modify, destroy or reuse an existing VM or CT.
- Mutations of new resources require specific approval and current preflight.
- Never relax isolation or use private inventory, credentials or logs in Git.
- On unexpected results, stop; do not perform automatic rollback.
- Use Bash strict mode, explicit exit statuses and bounded external operations.
- Keep parameters outside implementation and validate input before use.
- Use UTF-8/LF, final newline, LIH Markdown Standard v1.0 and bilingual READMEs.
- Record limitations and distinguish simulated, static and real tests.
- Group related checks; do not rerun historical suites without cause.
- Never publish or push without explicit human approval.
