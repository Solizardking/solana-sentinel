"""Descriptive cohort statistics; missing observations are not failures."""
def summarize(observations, threshold_usd):
    if threshold_usd <= 0:
        raise ValueError("positive liquidity threshold required")
    values = list(observations)
    known = [v for v in values if v is not None]
    if any(v < 0 for v in known):
        raise ValueError("negative liquidity")
    surviving = sum(v >= threshold_usd for v in known)
    return {"eligible": len(values), "observed": len(known), "missing": len(values)-len(known), "surviving": surviving, "observed_survival_rate": surviving/len(known) if known else None}
