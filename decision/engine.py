"""Read-only market research decision policy. No autonomous actions."""
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation

def assess(observation, now=None, max_age_seconds=300):
    now = now or datetime.now(timezone.utc)
    try:
        stamp = datetime.fromisoformat(observation["observed_at"])
        liquidity = Decimal(str(observation["liquidity_usd"]))
        age = (now - stamp).total_seconds()
        if not liquidity.is_finite() or liquidity < 0 or not 0 <= age <= max_age_seconds:
            raise ValueError("invalid or stale data")
        if observation["source"] != "coingecko" or not observation["asset"]:
            raise ValueError("missing provenance")
    except (KeyError, TypeError, ValueError, InvalidOperation, OverflowError):
        return {"decision":"ABSTAIN","reason":"missing, invalid or stale observation","verification":"unverified","execution_authorized":False}
    return {"decision":"REVIEW" if liquidity < 1000 else "OBSERVE",
            "reason":"illustrative liquidity threshold; not a security verdict",
            "asset":observation["asset"],"observed_at":stamp.isoformat(),
            "verification":"unverified","execution_authorized":False}
