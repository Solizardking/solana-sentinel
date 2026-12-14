# Offline report validation

Install the reviewable dependency jsonschema (version 4.23.0) in an isolated environment, then run:

    python scripts/validate_report.py examples/synthetic-report.json

The validator checks Draft 2020-12 structure and formats and prints the SHA-256 of the exact input bytes. This digest is not a signature or proof of truth. No remote schema references or network requests are needed during validation. Review the dependency supply chain before installation. CI execution remains a separate milestone.
