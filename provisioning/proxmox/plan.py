"""Build a proposed VM plan from JSON fixtures. Never contacts Proxmox."""
import argparse
import json
from pathlib import Path
import re
import sys


def integer(value, label, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"Invalid {label}")
    return value


def load(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"Duplicate field: {key}")
            result[key] = value
        return result

    with Path(path).open(encoding="utf-8") as handle:
        return json.load(handle, object_pairs_hook=unique)


def build_plan(config, inventory):
    """Check a minimal resource budget and select a candidate, not a reservation."""
    if not isinstance(config, dict) or not isinstance(inventory, dict):
        raise ValueError("Expected JSON objects")
    if set(config) != {
        "hostname", "vcpu", "memory_mib", "disk_gib", "host_reserve_mib",
        "vm_overhead_mib"
    } or set(inventory) != {
        "online_cpus", "available_memory_mib", "available_storage_mib",
        "occupied_vmids", "protected_vmids", "occupied_names"
    }:
        raise ValueError("Unexpected or missing fields")

    name = config["hostname"]
    if (not isinstance(name, str) or len(name) > 63
            or not re.fullmatch(r"liel-p01-[a-z0-9]+(?:-[a-z0-9]+)*", name)):
        raise ValueError("Invalid lab hostname")

    cpus = integer(config["vcpu"], "vCPU", 1)
    memory = integer(config["memory_mib"], "memory", 2048)
    disk = integer(config["disk_gib"], "disk", 16)
    reserve = integer(config["host_reserve_mib"], "host reserve", 2048)
    overhead = integer(config["vm_overhead_mib"], "VM overhead", 256)

    if cpus > integer(inventory["online_cpus"], "online CPUs", 1):
        raise ValueError("Insufficient CPU capacity")
    if memory + reserve + overhead > integer(
            inventory["available_memory_mib"], "available memory"):
        raise ValueError("Insufficient memory budget")
    if (disk * 1024 + 8192 >
            integer(inventory["available_storage_mib"], "available storage")):
        raise ValueError("Insufficient storage budget")

    ids = inventory["occupied_vmids"]
    names = inventory["occupied_names"]
    protected = inventory["protected_vmids"]
    for values in (ids, protected):
        if (not isinstance(values, list) or
                any(type(v) is not int or not 100 <= v <= 999999999 for v in values)
                or len(set(values)) != len(values)):
            raise ValueError("Invalid VMID inventory")
    if (not isinstance(names, list) or
            any(not isinstance(v, str) or not v.strip() for v in names)):
        raise ValueError("Invalid hostname inventory")
    if name.casefold() in {v.rstrip(".").casefold() for v in names}:
        raise ValueError("Hostname already occupied")

    occupied = set(ids) | set(protected)
    vmid = next((v for v in range(100, 1000) if v not in occupied), None)
    if vmid is None:
        raise ValueError("No candidate VMID in lab range 100-999")

    return {
        "mode": "offline-plan",
        "deployable": False,
        "vmid": vmid,
        "hostname": name,
        "os": "Ubuntu Server 24.04 LTS",
        "vcpu": cpus,
        "memory_mib": memory,
        "disk_gib": disk,
        "onboot": False,
        "required_host_memory_mib": memory + reserve + overhead,
        "required_storage_mib": disk * 1024 + 8192,
        "media": "verification required",
        "network": "approval and verification required",
        "next_step": "revalidate live inventory and authorize creation separately",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True)
    parser.add_argument("--inventory", required=True)
    args = parser.parse_args()
    try:
        plan = build_plan(load(args.config), load(args.inventory))
    except (OSError, ValueError) as error:
        print(f"Plan rejected: {error}", file=sys.stderr)
        return 1
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
