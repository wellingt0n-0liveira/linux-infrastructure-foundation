"""Check the rendered arguments without invoking any infrastructure tools."""
import subprocess
import sys
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[2]


class PreviewTests(unittest.TestCase):
    def run_preview(self, storage="example-storage", iso="example:iso/ubuntu.iso"):
        return subprocess.run(
            [sys.executable, "-B", str(ROOT / "provisioning/proxmox/preview.py"),
             "--config", str(ROOT / "config/plan.example.json"),
             "--inventory", str(ROOT / "tests/fixtures/proxmox-inventory.json"),
             "--storage", storage, "--iso", iso],
            capture_output=True, text=True, timeout=10, check=False,
        )

    def test_no_boot_network_or_real_vmid(self):
        result = self.run_preview()
        self.assertEqual(result.returncode, 0, result.stderr)
        preview = json.loads(result.stdout)
        argv = preview["argv_template"]
        self.assertEqual(argv[:3], ["qm", "create", "<VERIFIED_VMID>"])
        self.assertFalse(preview["deployable"])
        self.assertEqual(argv[argv.index("--start") + 1], "0")
        self.assertEqual(argv[argv.index("--onboot") + 1], "0")
        self.assertEqual(argv[argv.index("--scsi0") + 1], "example-storage:16")
        self.assertFalse(any(arg.startswith("--net") for arg in argv))

    def test_invalid_volume_or_storage(self):
        for storage, iso in [
            ("bad,storage", "example:iso/ubuntu.iso"),
            ("example-storage", "/dev/sda"),
            ("example-storage", "example:iso/../../bad.iso"),
        ]:
            with self.subTest(storage=storage, iso=iso):
                self.assertEqual(self.run_preview(storage, iso).returncode, 1)
