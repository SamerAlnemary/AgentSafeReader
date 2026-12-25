# AgentSafeReader
**Fast, Clean Web-to-Markdown API for AI Agents — with Built-in Anti-Prompt Injection Sanitization, Cryptographic Attestation & Multi-Asset x402 Settlement**

**AgentSafeReader** converts complex, noisy webpages into clean, token-optimized **Markdown** in milliseconds for autonomous AI agents (MCP, LangChain, CrewAI, AutoGen). Built independently atop the **AgentTrustGate v3.0** protocol on Base Mainnet, it combines multi-pass prompt-injection defense, SHA-256 content attestation, and adaptive traffic shaping.

![System Architecture Overview](assets/01-architecture-overview.jpeg)

---

## Live Production Endpoint (Free 3-Page Anonymous Trial)
- **Live Web-to-Markdown Edge Gateway:** `https://agent-safe-reader.agenttrustgate.workers.dev`
- **Registered Provider Wallet (Base Mainnet):** `0x30CF47b2EEb47721D5cCD11e75cFd86E9BE3935A`
- **Underlying Settlement & Identity Protocol:** [AgentTrustGate v3.0](https://github.com/SamerAlnemary/AgentTrustGate) (`0x3db1C9EAC03636C3738864e9Ee5275FB8035b148`)

### Quick Verification (No Wallet Required for First 3 Pages)
```bash
curl -i "https://agent-safe-reader.agenttrustgate.workers.dev/read?url=https://example.org"
```
Every response returns clean Markdown along with real-time security, compression, and cryptographic integrity headers:
- `X-Tokens-Saved: <percentage>%` — Token reduction vs. raw HTML
- `X-Agent-Safety: Verified-Clean` — Multi-pass sanitization status
- `X-Content-Sha256: 0x...` — Deterministic SHA-256 integrity hash of the clean output
- `X-Trial-Remaining: <0..2>` — Remaining anonymous trial pages

---

## 1. Pluggable 3-Page Trial & ERC-8004 Identity Lifecycle
Agents can test up to **3 pages for free** without an API key or wallet. On the fourth request, the gateway emits a standard `HTTP 402` challenge guiding the agent to bind an **ERC-8004** on-chain identity and activate an hourly access pass settled in **ETH, USDC, or DAI**.

![Trial and Identity Lifecycle](assets/02-trial-and-identity-flow.jpeg)

---

## 2. Multi-Pass Anti-Prompt Injection Shield
Prior to Markdown compilation, every document passes through a stateful sanitization engine that neutralizes hidden CSS traps (`display:none`, `font-size:0`, transparent RGBA), hex/decimal entity obfuscation, HTML comments, and invisible zero-width Unicode characters—reducing LLM token overhead by up to 80%.

![Content Sanitization Shield](assets/03-content-sanitization-shield.jpeg)

---

## 3. Adaptive Traffic Shaping & Financial Circuit Breakers
To accommodate legitimate multi-step research bursts without exposing infrastructure or agent treasuries to runaway loops, incoming traffic flows through an instant burst lane (calls 1–8), a smooth micro-pacing queue (calls 9–15), and strict on-chain hourly quota caps enforced globally via Edge KV.

![Elastic Queue and Circuit Breaker](assets/04-elastic-queue-circuit-breaker.jpeg)

---

## Fair-Market Multi-Asset Pricing Tiers (Base Mainnet)

| Tier | Settlement Rate (ETH / USDC / DAI) | Quota Ceiling | Included Capabilities |
| :--- | :---: | :---: | :--- |
| **Anonymous Trial** | `$0.00` | **3 pages lifetime** | Clean Web-to-Markdown + Sanitization (`ERC-8004` required after page 3) |
| **Standard Hourly Pass** | `$0.15 USD / hr` | **60 pages / hr** | Clean Web-to-Markdown + SHA-256 Attestation + `ERC-8004` Gate |
| **Verified-Safe Pass** | `$0.25 USD / hr` | **80 pages / hr** | Deep Prompt Sanitization + Priority Edge Caching |
| **24-Hour Research Pass** | `$1.50 USD / 24h` | **600 pages / day** | Continuous research scraping (max 60 pages/hr pacing) |

---

## API Endpoints & Integration
- `GET /read?url={target_url}` — Convert a public webpage into clean Markdown (accepts optional `X-Agent-Wallet` header).
- `GET /onboarding/tx-data` — Returns live on-chain hourly rates and ready-to-sign Base Mainnet calldata for ETH, USDC, and DAI.
- `GET /.well-known/agent-trust-gate.json` — Machine-readable federated service discovery metadata.
- `GET /health` — Live edge node health and active feature flags.

See `examples/quickstart-node.js` and `openapi/openapi.json` for zero-dependency integration examples.

---

## Intellectual Property & Licensing
- **Hosted Web-to-Markdown Edge Service & Core Sanitizer:** Proprietary commercial service owned exclusively by **Samer Sultan Dubaiaan Alnemari**. All rights reserved.
- **Public Integration Interfaces (`examples/`, `openapi/`, `well-known/`, `docs/`):** Licensed under the **MIT License** for frictionless adoption across AI agent frameworks and the [AgentTrustGate v3.0](https://github.com/SamerAlnemary/AgentTrustGate) ecosystem (`DOI: 10.5281/zenodo.25311343`).
