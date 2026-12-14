"""Replay the fixed abstract proof locally; emit an unsigned receipt only on success."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = {"Hydra." + n for n in ("redemption_solvency", "asset_conservation", "liability_conservation", "equity_preservation", "valuation_unique")}
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}

def audit(output):
    found = {}
    for line in output.splitlines():
        m = re.fullmatch(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", line.strip())
        if m:
            name = m[1]
            axioms = {a.strip() for a in (m[2] or "").split(",") if a.strip()}
            if name in found or name not in NAMES or not axioms <= ALLOWED:
                raise ValueError("unexpected axiom report")
            found[name] = sorted(axioms)
    if set(found) != NAMES or re.search(r"\bsorryAx\b|declaration uses.*sorry", output):
        raise ValueError("incomplete or invalid axiom audit")
    return found

def run(*args):
    return subprocess.run(args, cwd=ROOT, check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout

def digest(data):
    return hashlib.sha256(data).hexdigest()

def main():
    paths = ["Axiom/Hydra.lean", "lean-toolchain", "scripts/hades_receipt.py"]
    before = {p: digest((ROOT / p).read_bytes()) for p in paths}
    version = run("lean", "--version").strip()
    if not re.search(r"\b4\.36\.0\b", version):
        raise ValueError("unexpected Lean version")
    output = run("lean", "Axiom/Hydra.lean")
    axioms = audit(output)
    if before != {p: digest((ROOT / p).read_bytes()) for p in paths}:
        raise ValueError("inputs changed during replay")
    receipt = {"schema_version": 1, "scope": "abstract-natural-number-accounting", "inputs_sha256": before, "lean_version": version, "axioms": axioms, "kernel_result": "pass", "independent_certification": "pending", "production_authorized": False}
    print(json.dumps(receipt, sort_keys=True, separators=(",", ":")))

if __name__ == "__main__":
    main()
