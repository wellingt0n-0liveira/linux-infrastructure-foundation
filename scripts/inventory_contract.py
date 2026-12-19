"""Validate the narrow v1 export contract, using only the standard library."""

import json
import re
import sys
from pathlib import Path

SCHEMA = Path(__file__).resolve().parents[1] / "schemas/inventory-v1.schema.json"


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"Non-standard JSON constant: {value}")


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=unique_pairs,
                      parse_constant=reject_constant)


def validate(data):
    """Check the explicitly supported schema subset, fail on unknown keywords."""
    schema = load_json(SCHEMA)
    if set(schema) != {"$schema", "title", "type", "additionalProperties",
                       "required", "properties"}:
        raise ValueError("Unsupported schema shape")
    if schema["type"] != "object" or schema["additionalProperties"] is not False:
        raise ValueError("Unsupported schema policy")
    if type(data) is not dict or set(data) != set(schema["required"]):
        raise ValueError("Invalid inventory fields")
    if set(schema["properties"]) != set(schema["required"]):
        raise ValueError("Schema field mismatch")
    for key, rules in schema["properties"].items():
        value = data[key]
        if set(rules) - {"type", "const", "enum", "pattern", "maxLength"}:
            raise ValueError("Unsupported property constraint")
        if type(value) is not str or ("type" in rules and rules["type"] != "string"):
            raise ValueError(f"Invalid field type: {key}")
        if "const" in rules and value != rules["const"]:
            raise ValueError(f"Invalid constant: {key}")
        if "enum" in rules and value not in rules["enum"]:
            raise ValueError(f"Invalid enum: {key}")
        if "maxLength" in rules and len(value) > rules["maxLength"]:
            raise ValueError(f"Invalid length: {key}")
        if "pattern" in rules and re.fullmatch(rules["pattern"], value,
                                               flags=re.ASCII) is None:
            raise ValueError(f"Invalid format: {key}")


def main():
    if len(sys.argv) != 2:
        print("Usage: inventory_contract.py FILE", file=sys.stderr)
        return 2
    try:
        validate(load_json(sys.argv[1]))
    except (ValueError, OSError) as error:
        print(f"Invalid inventory: {error}", file=sys.stderr)
        return 1
    print("Inventory v1 shape accepted (not deployment acceptance)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
