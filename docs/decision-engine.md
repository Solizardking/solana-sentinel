# SENTINEL Decision Engine

Read-only market research architecture: CoinGecko observations -> normalized evidence -> deterministic policy -> optional Neon model explanation -> human-reviewed AXIOM proof request -> HADES replay -> public dashboard.

This PR implements only the local decision policy and provider configuration readiness. The illustrative USD 1000 liquidity threshold and 300-second freshness window are research defaults, not calibrated risk scores or recommendations. Source labels are not authenticated by this policy. No model inference, database provisioning, provider requests, automated scanning, trading, signing, or enforcement is enabled.

Neon: select the existing project and branch, verify the AI Gateway contract and model identifier, and configure server-side NEON_AI_GATEWAY_URL, NEON_AI_MODEL and NEON_AI_GATEWAY_KEY. Persist observation provenance and model/version metadata in a dedicated schema after review.

CoinGecko: use the existing REST adapter; validate Analyst entitlement and normalize provider timestamps, asset identity and liquidity before policy evaluation. Missing observations cause abstention.

Prover: target https://prover.lean.trading as requested. Verify endpoint, authentication and request/response contract before any submission. Only reviewed mathematical statements from an approved theorem inventory may be submitted; no secrets, arbitrary commands or external tool instructions. Model output cannot authorize proof submission or execution. Kernel replay and independent certification are separate gates.

Next: authenticated read-only provider smoke tests, typed observation normalization, model explanation adapter, persistent evidence, dashboard and separately approved proof requests. No live integration is claimed.
