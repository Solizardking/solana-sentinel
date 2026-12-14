"""Read-only market data client. No requests on import."""
import json
import os
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE = "https://pro-api.coingecko.com/api/v3"
ENDPOINTS = {
    "new_pools": "/onchain/networks/solana/new_pools",
    "categories": "/coins/categories",
    "markets": "/coins/markets",
    "solana_pools": "/onchain/networks/solana/trending_pools",
}

def request_market(kind, params=None, opener=urlopen):
    path = ENDPOINTS[kind]
    key = os.environ.get("COINGECKO_API_KEY")
    if not key:
        raise RuntimeError("CoinGecko Analyst API key required")
    url = BASE + path
    if params:
        url += "?" + urlencode(params)
    req = Request(url, headers={"x-cg-pro-api-key": key, "Accept": "application/json"})
    with opener(req, timeout=20) as response:
        return json.loads(response.read(8_000_001))

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("kind", choices=ENDPOINTS)
    args = parser.parse_args()
    params = {"vs_currency": "usd", "ids": "solana"} if args.kind == "markets" else {}
    print(json.dumps(request_market(args.kind, params)))
