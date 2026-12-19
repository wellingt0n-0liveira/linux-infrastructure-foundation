"""Offline tests; fixture values deliberately do not describe a real lab."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "proxmox_plan", ROOT / "provisioning/proxmox/plan.py"
)
PLAN = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PLAN)


class PlanTests(unittest.TestCase):
    def setUp(self):
        self.config = PLAN.load(ROOT / "config/plan.example.json")
        self.inventory = PLAN.load(ROOT / "tests/fixtures/proxmox-inventory.json")

    def test_plan(self):
        result = PLAN.build_plan(self.config, self.inventory)
        self.assertEqual(result["vmid"], 106)
        self.assertFalse(result["deployable"])
        self.assertFalse(result["onboot"])

    def test_capacity(self):
        for key, value in (("available_memory_mib", 4351),
                           ("online_cpus", 1),
                           ("available_storage_mib", 24575)):
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    PLAN.build_plan(self.config, dict(self.inventory, **{key: value}))

    def test_name_collision(self):
        inventory = dict(self.inventory, occupied_names=["LIEL-P01-DEMO."])
        with self.assertRaises(ValueError):
            PLAN.build_plan(self.config, inventory)

    def test_invalid_inventory(self):
        for ids in ([100, 100], [True], [99], ["100"]):
            with self.subTest(ids=ids):
                with self.assertRaises(ValueError):
                    PLAN.build_plan(self.config, dict(self.inventory, occupied_vmids=ids))

    def test_no_free_id(self):
        inventory = dict(self.inventory, occupied_vmids=list(range(100, 1000)))
        with self.assertRaises(ValueError):
            PLAN.build_plan(self.config, inventory)


if __name__ == "__main__":
    unittest.main()
