import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "examples/synthetic-report.json"

class ReportTests(unittest.TestCase):
    def run_validator(self, path):
        return subprocess.run([sys.executable, str(ROOT / "scripts/validate_report.py"), str(path)], capture_output=True, text=True)

    def test_digest_reproducible(self):
        first = self.run_validator(FIXTURE)
        second = self.run_validator(FIXTURE)
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(first.stdout, second.stdout)
        self.assertIn("sha256=" + hashlib.sha256(FIXTURE.read_bytes()).hexdigest(), first.stdout)

    def test_invalid_records(self):
        for field, value in [("verification", "safe"), ("exposure", "safe"), ("observed_at", "invalid"), ("urgency", "automatic"), ("unexpected", True)]:
            with self.subTest(field=field), tempfile.TemporaryDirectory() as directory:
                report = json.loads(FIXTURE.read_text())
                report[field] = value
                path = Path(directory) / "report.json"
                path.write_text(json.dumps(report))
                result = self.run_validator(path)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("schema_valid=true", result.stdout)

    def test_missing_gaps(self):
        with tempfile.TemporaryDirectory() as directory:
            report = json.loads(FIXTURE.read_text())
            del report["gaps"]
            path = Path(directory) / "report.json"
            path.write_text(json.dumps(report))
            self.assertNotEqual(self.run_validator(path).returncode, 0)

if __name__ == "__main__":
    unittest.main()
