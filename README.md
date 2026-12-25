# AgentSafeReader
**Fast, Clean Web-to-Markdown API for AI Agents — with Built-in Anti-Prompt Injection Sanitization & HTTP 402 Settlement**

**AgentSafeReader** converts complex, noisy webpages into clean, token-optimized **Markdown** in milliseconds for autonomous AI agents (MCP, LangChain, CrewAI, AutoGen). Built atop the **AgentTrustGate v3.0** protocol on Base Mainnet, it includes built-in protection against hidden prompt injections, adaptive burst queuing, and a free 3-page trial.

---

## Live Production Endpoint (Free 3-Page Trial)
- **Live Web-to-Markdown API:** `https://agent-safe-reader.agenttrustgate.workers.dev`
- **Registered Provider Wallet (Base Mainnet):** `0x30CF47b2EEb47721D5cCD11e75cFd86E9BE3935A`
- **Settlement & Identity Protocol:** [AgentTrustGate v3.0](https://github.com/SamerAlnemary/AgentTrustGate) (`0x3db1C9EAC03636C3738864e9Ee5275FB8035b148`)

### Quick Test (Convert Any Webpage to Clean Markdown)
```bash
curl -i "https://agent-safe-reader.agenttrustgate.workers.dev/read?url=https://example.org"
```
Every response returns clean Markdown along with real-time compression and safety headers:
- `X-Tokens-Saved: <percentage>%` (Token reduction vs. raw HTML)
- `X-Agent-Safety: Verified-Clean` (or `Sanitized-Threats-Neutralized`)
- `X-Threats-Neutralized: <count>`
- `X-Trial-Remaining: <0..2>`

---

## Key Features
1. **Clean Web-to-Markdown Extraction:** Strips navigation bars, footers, ads, scripts, and boilerplate HTML to deliver pure, LLM-ready Markdown that reduces token costs by up to 80%.
2. **Built-in Anti-Prompt Injection Sanitizer:** Removes hidden CSS traps (`display:none`, `font-size:0`, transparent RGBA), encoded entities, HTML comments, and invisible zero-width Unicode characters prior to Markdown conversion.
3. **Zero-Subscription Access (3-Page Free Trial + x402):** Agents test 3 pages for free without an API key or wallet, then seamlessly unlock hourly passes (`$0.15 USDC/hr` for 60 pages/hr) using an **ERC-8004** identity via **AgentTrustGate v3.0**.
4. **Elastic Micro-Pacing & Singleflight Caching:** Absorbs multi-step agent bursts smoothly and deduplicates simultaneous requests for the same URL.

---

## Fair-Market Pricing Tiers (Multi-Asset ETH / USDC / DAI on Base)

| Tier | Price | Quota Limit | Included Capabilities |
| :--- | :---: | :---: | :--- |
| **Anonymous Trial** | `$0.00` | **3 pages lifetime** | Clean Web-to-Markdown + Sanitization (`ERC-8004` required after page 3) |
| **Standard Hourly Pass** | `$0.15 USD / hr (ETH, USDC, DAI)` | **60 pages / hr** | Clean Web-to-Markdown + Token Telemetry + `ERC-8004` Gate |
| **Verified-Safe Pass** | `$0.25 USD / hr (ETH, USDC, DAI)` | **80 pages / hr** | Deep Prompt Sanitization + Safety Attestation Headers |
| **24-Hour Research Pass** | `$1.50 USD / 24h (ETH, USDC, DAI)` | **600 pages / day** | Continuous research scraping (max 60 pages/hr pacing) |

---

## API Endpoints & Integration
- `GET /read?url={target_url}` — Convert a public webpage into clean Markdown (accepts optional `X-Agent-Wallet` header).
- `GET /onboarding/tx-data` — Returns ready-to-sign Base Mainnet calldata for purchasing an hourly pass via USDC.
- `GET /.well-known/agent-trust-gate.json` — Machine-readable service discovery metadata.
- `GET /health` — Live service health check.

See `examples/quickstart-node.js` and `openapi/openapi.json` for integration examples.

---

## Intellectual Property & Licensing
- **Hosted Web-to-Markdown Edge Service & Core Sanitizer:** Proprietary commercial service owned exclusively by **Samer Sultan Dubaiaan Alnemari**. All rights reserved.
- **Public Integration Interfaces (`examples/`, `openapi/`, `well-known/`, `docs/`):** Licensed under the **MIT License** for frictionless integration across AI agent frameworks and the [AgentTrustGate v3.0](https://github.com/SamerAlnemary/AgentTrustGate) ecosystem (`DOI: 10.5281/zenodo.25311343`).




## Visual Architecture
![Overview](assets/01-architecture-overview.jpeg)
![Trial](assets/02-trial-and-identity-flow.jpeg)
![Shield](assets/03-content-sanitization-shield.jpeg)
![Queue](assets/04-elastic-queue-circuit-breaker.jpeg)


