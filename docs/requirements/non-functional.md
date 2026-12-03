# Non-functional requirements (draft)

- Reliability: eventual convergence after connectivity returns, with no silent loss of concurrent changes.
- Durability: verify committed content and maintain independent backup copies.
- Security: authenticated devices, encrypted transport, least privilege and safe path handling.
- Performance: bounded memory and concurrency; benchmark large files and small-file workloads.
- Compatibility: validate macOS and Linux, including legacy runtime constraints.
- Operability: actionable health, metrics and redacted logs.

Quantitative latency, throughput, RPO, RTO and resource budgets remain TBD under #3. Do not claim production readiness until measured.
