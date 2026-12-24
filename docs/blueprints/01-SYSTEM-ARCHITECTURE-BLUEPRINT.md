# 01 - SYSTEM ARCHITECTURE BLUEPRINT: AgentSafeReader
Version: 1.0.0-Baseline | Status: Approved Reference Foundation
Pattern: Zero-Database Edge Content Firewall & Sanitizer on Base Mainnet

## 1. Architectural Separation (Strict Decoupling)
- Protocol Layer (AgentTrustGate v3.0): Deployed on Base Mainnet (0x3db1C9EAC03636C3738864e9Ee5275FB8035b148). Governs ERC-8004 identity binding, KYA reputation scoring (0-100), and non-custodial HTTP 402 settlement (70% Provider / 30% Treasury).
- Service Layer (AgentSafeReader): Runs independently on Cloudflare Workers Edge. Performs zero-gas eth_call verification, enforces rate/quota circuit breakers, neutralizes indirect prompt injections, and outputs token-optimized Markdown.

## 2. Five-Stage Request Execution Pipeline
1. Identity & Trial Gate: Allows up to 3 lifetime trial pages per anonymous fingerprint before enforcing mandatory ERC-8004 identity registration.
2. Quota & Circuit-Breaker Guard: Enforces strict hourly request caps (60-80 req/hr) to prevent runaway agent loops (Denial-of-Wallet protection).
3. Zero-Cost Edge Cache: Serves repeated URL requests within 30 minutes directly from Edge Cache in under 2ms.
4. Security Sanitizer: Strips hidden CSS traps, zero-font directives, HTML comments, and embedded scripts (Indirect Prompt Injection mitigation).
5. Markdown Extractor & Telemetry: Converts clean DOM to Markdown and emits token-savings and safety headers.

## 3. Adaptive Traffic Shaping & Resilience Layer (Added per ADR-005)
- **Singleflight Coalescing:** Concurrent requests for identical URLs share a single upstream fetch promise.
- **Soft Micro-Pacing Queue:** Absorbs agent burst spikes (9-15 concurrent calls) via bounded millisecond pacing rather than rigid drops, while strictly respecting the on-chain hourly circuit breaker (60-120 pages/hr).
- **Graceful Degradation:** Upstream RPC or target anomalies return deterministic HTTP 429 / 503 responses with Retry-After guidance.
