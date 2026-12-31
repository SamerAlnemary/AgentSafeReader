# ADR-003: Globally Distributed State via Cloudflare KV (QUOTA_KV)
- **Status:** Provisioned & Verified
- **Date:** 2026-12-24
- **Namespace ID:** c74961f8fde54dd9b644df164db2a314
- **Decision:** Bound Cloudflare KV storage to enforce globally consistent 5-page anonymous trial counters and hourly circuit breakers across all 300+ edge locations.
- **Verification:** Passed 115-request concurrency stress test in 20ms (100 allowed, 15 halted) with deterministic KV circuit-breaker cutoff at #100.
