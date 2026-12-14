# SOLANA SENTINEL

**Detect. Defend. Prove. Reinforce.**

Public documentation for the CLAWD defensive security stack. [Security research portal](https://security.lean.trading).

## Architecture

| Layer | Responsibility | Assurance status |
|---|---|---|
| SENTINEL | Passive advisory and incident intelligence | Scheduled monitoring reported active |
| HYDRA | Accounting and solvency models | Research; independent certification pending |
| AXIOM | Lean 4 specifications and evidence review | Scoped verification; executable correspondence not established |
| SON OF ANTON / ARISTOTLE | Gated formal-verification operator | External submissions require explicit approval |
| HADES | Independent evidence reproduction | Certification gated |
| ZEUS | Policy enforcement architecture | Production enforcement gated |

```mermaid
flowchart TD
 A[Public advisories and authorized CI evidence] --> B[SENTINEL]
 B --> C[Human review]
 C --> D[HYDRA models]
 D --> E[AXIOM proof review]
 E --> F[HADES independent reproduction]
 E -. optional approved proof assistance .-> I[Son of Anton / Aristotle]
 I --> E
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

- [Son of Anton / Aristotle operator](https://github.com/Solizardking/aristotle-agent)
- [AXIOM / HYDRA](https://github.com/Solizardking/lean-primitives)
- [LEAN Trading](https://github.com/Solizardking/pShip)
- [CLAWD Wallet](https://github.com/Solizardking/clawd-wallet)

## Licensing

Proposed [CLAWD Sovereign Research License](LICENSE.md): source-available for noncommercial research and hackathon evaluation; commercial rights reserved. Third-party licenses remain applicable. Adoption subject to maintainer approval.

## Machine-readable reports

- [Report format v1](docs/report-format.md)
- [JSON Schema](schemas/report-v1.schema.json)
- [Synthetic example](examples/synthetic-report.json)

## Offline validation

See [validator instructions](docs/validation.md) and [Son of Anton integration](docs/aristotle.md).

## Public intelligence index

- [Static feed](public/feed.json)
- [Publication and consumer guidance](docs/feed.md)
