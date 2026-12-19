"""Render a non-executable Proxmox creation preview from an offline plan."""
import argparse
import json
import re
import sys

from plan import build_plan, load


def creation_preview(plan, storage, iso):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", storage):
        raise ValueError("Invalid storage identifier")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*:iso/[A-Za-z0-9][A-Za-z0-9_.-]*\.iso", iso):
        raise ValueError("Invalid ISO volume identifier")
    # The placeholder is intentional: fixture VMIDs may exist in a real lab.
    return {
        "mode": "preview-only",
        "candidate_vmid": plan["vmid"],
        "deployable": False,
        "argv_template": [
            "qm", "create", "<VERIFIED_VMID>",
            "--name", plan["hostname"],
            "--ostype", "l26",
            "--cores", str(plan["vcpu"]),
            "--memory", str(plan["memory_mib"]),
            "--scsihw", "virtio-scsi-single",
            "--scsi0", f"{storage}:{plan['disk_gib']}",
            "--ide2", f"{iso},media=cdrom",
            "--boot", "order=ide2;scsi0",
            "--onboot", "0",
            "--start", "0",
        ],
        "network": "no NIC at creation; separate approval for attachment",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True)
    parser.add_argument("--inventory", required=True)
    parser.add_argument("--storage", required=True)
    parser.add_argument("--iso", required=True)
    args = parser.parse_args()
    try:
        plan = build_plan(load(args.config), load(args.inventory))
        print(json.dumps(creation_preview(plan, args.storage, args.iso), indent=2))
    except (OSError, ValueError) as error:
        print(f"Preview rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
