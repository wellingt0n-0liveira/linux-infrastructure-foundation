# Infrastructure Validation

## Environment

- Hypervisor: Proxmox VE
- Target: Ubuntu Server 24.04 LTS
- Automation: Ansible Core
- Authentication: SSH ED25519 with ssh-agent
- Resources: 2 vCPUs, 2 GiB RAM, 16 GiB disk

## Ansible Results

| Execution | OK | Changed | Unreachable | Failed |
| --- | ---: | ---: | ---: | ---: |
| Check Mode | 6 | 2 | 0 | 0 |
| First application | 6 | 2 | 0 | 0 |
| Second application | 6 | 0 | 0 | 0 |

## Conclusion

The baseline was successfully applied to a real Ubuntu VM.

The second application produced no changes, demonstrating
idempotent behavior for the implemented baseline.

Configuration management was performed through SSH using
a non-root user and controlled privilege escalation.

## Lessons Learned

- Console automation depends on the keyboard layout.
- Passphrase-protected SSH keys work with ssh-agent.
- Privilege escalation should be tested independently.
- Check Mode helps preview configuration changes.

## Scope and Limitations

VM creation and OS installation were operator-controlled.
The provisioning planner currently provides offline previews.

Earlier sudo authentication attempts failed. Subsequent
isolated tests and playbook executions succeeded.
The exact cause of the earlier failures was not established.

No default Internet route was configured on the target.

The results describe the tested environment and minimal
baseline, not production readiness.
