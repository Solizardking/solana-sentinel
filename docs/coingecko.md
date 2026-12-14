# CoinGecko hackathon integration

The read-only REST adapter uses COINGECKO_API_KEY from the environment. Never commit or expose the key in a browser. Run python -m market.coingecko new_pools only after configuring an authorized Analyst key. No polling is enabled. Endpoint availability and live responses require verification against the current provider documentation: https://docs.coingecko.com/ . MCP, Docs MCP and Agent Skill are planned development integrations, not installed by this PR.

## Research roadmap

- Launchpad survival: pool creation cohorts via megafilter, deduplicate by mint, attribute launchpad using independently supported metadata, collect timestamped liquidity observations at 7 and 30 days. OHLCV alone does not establish historical liquidity. Report missing coverage and threshold sensitivity; do not claim every launch is captured.
- Narrative rotation: category market data and historical market caps, explicit overlapping category treatment and Solana membership.
- Chart embeds: price, pool OHLCV, liquidity and holder history, timestamped with attribution.
- Treasury risk: holdings and transaction history, cost basis and external company market cap. Missing cost basis stays unknown.
- Daily recap: top movers, volume and new pools; AI Coin Insights where available, clearly attributed and not treated as causal proof.

The initial adapter implements four candidate read-only routes and a descriptive survival aggregation helper. Historical cohort collection, dashboard, treasury and holder endpoints, AI insights and MCP connectivity remain pending. No live requests have been made. Mock tests do not establish provider compatibility. Market observations do not constitute AXIOM proofs or HADES certification.
