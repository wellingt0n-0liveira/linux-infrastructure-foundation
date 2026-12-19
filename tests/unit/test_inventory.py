import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from inventory_contract import load_json, validate  # noqa: E402


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.data = load_json(ROOT / "evidence/examples/inventory-v1.json")

    def test_valid(self):
        validate(self.data)

    def test_all_statuses(self):
        for status in ("pending", "accepted", "rejected"):
            with self.subTest(status=status):
                validate(dict(self.data, acceptance_status=status))

    def test_missing_fields(self):
        for key in self.data:
            with self.subTest(key=key):
                data = copy.copy(self.data)
                del data[key]
                with self.assertRaises(ValueError):
                    validate(data)

    def test_extra_private_fields(self):
        for key in ("ip", "password", "token", "private_key", "hostname", "vmid"):
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    validate(dict(self.data, **{key: "synthetic"}))

    def test_non_object(self):
        for data in (None, [], "text", 1):
            with self.subTest(data=data):
                with self.assertRaises(ValueError):
                    validate(data)

    def test_invalid_values(self):
        cases = [
            ("schema_version", 1), ("schema_version", "2"),
            ("logical_id", "../lab"), ("logical_id", "p01-lab-"),
            ("logical_id", "p01-lab-" + "a" * 50),
            ("logical_id", "p01-lab-example\n"),
            ("os_family", "debian"), ("os_version", "26.04"),
            ("baseline_version", "latest"), ("baseline_version", True),
            ("acceptance_status", "unknown"), ("acceptance_status", None),
        ]
        for field, value in cases:
            with self.subTest(field=field, value=value):
                with self.assertRaises(ValueError):
                    validate(dict(self.data, **{field: value}))

    def test_duplicate_json_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text('{"schema_version":"1","schema_version":"2"}')
            with self.assertRaises(ValueError):
                load_json(path)

    def test_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            for value in ("{", "NaN", "Infinity", "-Infinity"):
                path.write_text(value)
                with self.assertRaises(ValueError):
                    load_json(path)

    def test_round_trip(self):
        validate(json.loads(json.dumps(self.data)))


if __name__ == "__main__":
    unittest.main()
