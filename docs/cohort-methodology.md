# Historical cohort methodology

Store timestamped pool liquidity in USD as decimal values, with UTC timestamps and duplicate rejection. The local SQLite module does not collect or publish data automatically.

For future 7/30-day cohorts, define eligibility from independently supported launch timestamps and a fixed observation tolerance; deduplicate token mints and attribute launchpads separately from DEX venues. Missing observations must remain missing. Avoid survivor bias from discovering only currently active pools. Pool OHLCV is not historical liquidity.

Provider validation remains blocked: current Megafilter parameters, pagination limits, OHLCV route and Analyst entitlements must be checked against official documentation and authorized credentials before implementing live collection. CoinGecko MCP connectivity is also pending. No live API calls are made by this change.
