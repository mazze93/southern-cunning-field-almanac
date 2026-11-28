#!/usr/bin/env python3
"""Validate a canon PROJECT_STATE JSON file against source-claim.schema.json.

Usage: python3 -I canon/tools/validate_state.py <state.json> [schema.json]

Checks, in order:
  1. every claim validates against the source-claim schema (JSON Schema 2020-12);
  2. claim ids are unique;
  3. every id named in conflicts_with / supersedes exists in the same file.
Exit code 0 when all hold, 1 otherwise. Prints one line per problem.
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

DEFAULT_SCHEMA = Path(__file__).resolve().parent.parent / "v0.1.0" / "schemas" / "source-claim.schema.json"


def load(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def schema_problems(claims, validator):
    for claim in claims:
        for err in validator.iter_errors(claim):
            yield f"{claim.get('id', '?')}: {err.message}"


def id_problems(claims):
    seen, ids = set(), {c.get("id") for c in claims}
    for claim in claims:
        cid = claim.get("id")
        if cid in seen:
            yield f"{cid}: duplicate id"
        seen.add(cid)
        for field in ("conflicts_with", "supersedes"):
            for ref in claim.get(field, []):
                if ref not in ids:
                    yield f"{cid}: {field} names unknown id '{ref}'"


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    state = load(argv[1])
    schema = load(argv[2] if len(argv) > 2 else DEFAULT_SCHEMA)
    claims = state.get("claims", [])
    validator = Draft202012Validator(schema)
    problems = list(schema_problems(claims, validator)) + list(id_problems(claims))
    for line in problems:
        print("FAIL", line)
    print(f"{len(claims)} claims checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
