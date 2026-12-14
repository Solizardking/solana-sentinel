"""Local research observations, never an automatic collection job."""
import sqlite3
from datetime import datetime, timezone
from decimal import Decimal

def initialize(db):
    db.execute("""CREATE TABLE IF NOT EXISTS liquidity (
        pool TEXT NOT NULL, observed_at TEXT NOT NULL,
        usd TEXT NOT NULL, PRIMARY KEY(pool, observed_at))""")

def record(db, pool, observed_at, usd):
    stamp = datetime.fromisoformat(observed_at)
    if stamp.tzinfo is None:
        raise ValueError("timezone required")
    value = Decimal(str(usd))
    if not pool or not value.is_finite() or value < 0:
        raise ValueError("invalid observation")
    stamp = stamp.astimezone(timezone.utc).isoformat()
    with db:
        db.execute("INSERT INTO liquidity VALUES (?, ?, ?)", (pool, stamp, str(value)))

def observations(db, pool):
    return [(t, Decimal(v)) for t,v in db.execute(
        "SELECT observed_at, usd FROM liquidity WHERE pool=? ORDER BY observed_at", (pool,))]
