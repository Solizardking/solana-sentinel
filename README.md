# SOLANA SENTINEL

**Detect. Defend. Prove. Reinforce.**

Public documentation for the CLAWD defensive security stack. [Security research portal](https://security.lean.trading).

## Architecture

| Layer | Responsibility | Assurance status |
|---|---|---|
| SENTINEL | Passive advisory and incident intelligence | Scheduled monitoring reported active |
| HYDRA | Accounting and solvency models | Research; independent certification pending |
| AXIOM | Lean 4 specifications and evidence review | Scoped verification; executable correspondence not established |
| HADES | Independent evidence reproduction | Certification gated |
| ZEUS | Policy enforcement architecture | Production enforcement gated |

```mermaid
flowchart TD
 A[Public advisories and authorized CI evidence] --> B[SENTINEL]
 B --> C[Human review]
 C --> D[HYDRA models]
 D --> E[AXIOM proof review]
 E --> F[HADES independent reproduction]
 F --> G[Human release decision]
 G -. future gated integration .-> H[ZEUS]
```

This diagram describes the intended assurance flow, not an assertion that all integrations are deployed.

## Public documentation

- [Evidence and status methodology](docs/evidence.md)
- [Hylo defensive lessons](docs/hylo.md)
- [Security and disclosure boundaries](SECURITY.md)

## Scope

Public advisories, official incident notices, public defensive postmortems and authorized read-only CI evidence. No exploit reproduction, third-party probing, automated patching, wallet access or transaction submission.

This repository initially publishes documentation, not the private monitoring runtime. No claim of comprehensive security or certified production enforcement is made.

## Related projects

- [AXIOM / HYDRA](https://github.com/Solizardking/lean-primitives)
- [LEAN Trading](https://github.com/Solizardking/pShip)
- [CLAWD Wallet](https://github.com/Solizardking/clawd-wallet)

License selection pending maintainer review.

## Machine-readable reports

- [Report format v1](docs/report-format.md)
- [JSON Schema](schemas/report-v1.schema.json)
- [Synthetic example](examples/synthetic-report.json)
