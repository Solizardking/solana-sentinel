# HADES replay candidate

From a reviewed checkout with the pinned Lean toolchain, run:

    python scripts/hades_receipt.py > receipt.json
    sha256sum receipt.json

The script runs Lean on the fixed abstract theorem source and requires exactly five expected axiom reports with an explicit allowlist. It hashes the source, toolchain declaration and replay script. The receipt is unsigned and is not independent certification. A separate reviewer must reproduce it from a pinned revision in a trusted environment and review theorem statements and dependencies. The version string alone does not authenticate the compiler binary. No executable correspondence or production authorization is claimed.

CI runs two replays in the same job and compares bytes; this checks repeatability, not independent reproduction.
