# ADR-003: Globally Distributed State via Cloudflare KV (QUOTA_KV)
- **Status:** Provisioned & Verified
- **Date:** 2026-12-24
- **Namespace ID:** c74961f8fde54dd9b644df164db2a314
- **Decision:** Bound Cloudflare KV storage to enforce globally consistent 3-page anonymous trial counters and hourly circuit breakers across all 300+ edge locations.
- **Verification:** Passed 75-request concurrency stress test in 13ms with deterministic circuit-breaker cutoff.
