# Public hackathon release gates

Keep source, synthetic fixtures and reviewed mathematical evidence public. Never publish credentials, private findings, raw provider dumps, production logs or signing material. Use server-side secrets and separate least-privilege credentials. Public CI must not require production secrets. Enable GitHub secret scanning, push protection, Dependabot and protected main with required checks; review full history before release. Rotate any exposed credential; deleting a file is insufficient.

CoinGecko: credit the provider on public displays, verify hackathon entitlement and data redistribution rights before publishing datasets or machine-readable provider data. Do not expose a generic API proxy. See https://www.coingecko.com/en/api_terms and https://www.coingecko.com/en/api/enterprise/data-license .

Public demo is read-only; model output cannot authorize transactions, security operations or proof submissions. Use synthetic fixtures for offline reproduction. Review dependency licenses and choose a repository license before claiming open-source licensing. No live provider calls or certification implied by this checklist.
