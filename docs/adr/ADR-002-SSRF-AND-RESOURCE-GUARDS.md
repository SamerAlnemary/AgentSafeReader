# ADR-002: Upstream Safe-Fetcher, SSRF Guard & Resource Ceilings
- **Status:** Verified & Approved in R&D
- **Date:** 2026-12-24
- **Decision:** Implemented hardened upstream fetch layer enforcing RFC1918/Metadata IP blocking, strict 8-second AbortController timeouts, text/html allowlisting, and a hard 2MB memory ceiling.
- **Verification:** Passed 7/7 SSRF, binary trap, and payload-bomb resilience tests in rnd/tests/security/test-ssrf-and-limits.js.
