"""Validate a local public report and hash its exact bytes."""
import hashlib
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: validate_report.py REPORT.json")
    schema = json.loads((Path(__file__).resolve().parents[1] / "schemas/report-v1.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    raw = Path(sys.argv[1]).read_bytes()
    report = json.loads(raw)
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(report)
    print("schema_valid=true")
    print("sha256=" + hashlib.sha256(raw).hexdigest())

if __name__ == "__main__":
    main()
