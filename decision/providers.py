"""Explicit, read-only provider configuration; no network on import."""
import os

def configuration():
    return {
        "neon_gateway_configured": bool(os.getenv("NEON_AI_GATEWAY_URL")),
        "neon_model_configured": bool(os.getenv("NEON_AI_MODEL")),
        "neon_credentials_configured": bool(os.getenv("NEON_AI_GATEWAY_KEY")),
        "coingecko_configured": bool(os.getenv("COINGECKO_API_KEY")),
        "prover_url": "https://prover.lean.trading",
        "prover_contract_verified": False,
        "external_proof_submission_enabled": False,
        "execution_authorized": False,
    }
