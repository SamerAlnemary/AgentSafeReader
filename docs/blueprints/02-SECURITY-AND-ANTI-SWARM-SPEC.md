# 02 - SECURITY & ANTI-SWARM SPECIFICATION (GTIG & Mandiant 2026 Aligned)
Version: 1.0.0-Baseline | Reference: Google GTIG & Mandiant Threat Reports (Nov 2026)

## 1. Mitigated Threat Vectors
- Multi-Agent Reconnaissance Swarms: Neutralized via strict 5-page lifetime trial cap for anonymous callers and mandatory ERC-8004 identity binding thereafter.
- Denial-of-Wallet & Rogue Agent Loops: Mitigated via edge KV hourly quota circuit breakers (100 pages/hr max, backed by on-chain pass verification) emitting immediate HTTP 402 termination.
- Indirect Prompt Injection: Mitigated via multi-pass DOM sanitization stripping display:none, visibility:hidden, opacity:0, font-size:0, off-screen positioning, and HTML comments.
- Unidentified Agent Sprawl: Enforced KYA reputation checks and consensus suspension (reportMisbehavior across 3 independent providers).
