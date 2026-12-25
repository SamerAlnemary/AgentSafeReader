<div align="center">

# AgentSafeReader
**Fast, Clean Web-to-Markdown API for AI Agents — with Built-in Anti-Prompt Injection Sanitization, SHA-256 Content Attestation & Multi-Asset x402 Settlement**

[![Protocol](https://img.shields.io/badge/Protocol-AgentTrustGate_v3.0-0052FF?style=flat-square)](https://https://github.com)
[![Contract](https://img.shields.io/badge/Base_Contract-0x3db1...b148-0052FF?style=flat-square)](https://basescan.org/address/0x3db1C9EAC03636C3738864e9Ee5275FB8035b148)
[![Provider](https://img.shields.io/badge/Verified_Provider-0x30CF...935A-10B981?style=flat-square)](https://basescan.org/address/0x30CF47b2EEb47721D5cCD11e75cFd86E9BE3935A)
[![Live Edge](https://img.shields.io/badge/Live_Edge-Healthy-10B981?style=flat-square)](https://agent-safe-reader.agenttrustgate.workers.dev/health)
[![License](https://img.shields.io/badge/Interfaces-MIT-F59E0B?style=flat-square)](LICENSE)

[Live Endpoint](#-live-production-endpoint) · [Architecture](#1-pluggable-3-page-trial--erc-8004-identity-lifecycle) · [Security Benchmarks](#security-benchmarks) · [Integration](#-multi-language-integration-examples) · [Pricing](#-fair-market-multi-asset-pricing-tiers)

</div>

**AgentSafeReader** converts complex, noisy webpages into clean, token-optimized **Markdown** in milliseconds for autonomous AI agents (MCP, LangChain, CrewAI, AutoGen). Built independently atop the **AgentTrustGate v3.0** protocol on Base Mainnet, it neutralizes indirect prompt injections, emits cryptographic SHA-256 integrity attestations, and shapes traffic bursts elastically.

![System Architecture Overview](assets/01-architecture-overview.jpeg)

---

## 🌐 Live Production Endpoint
- **Live Web-to-Markdown Edge Gateway:** `https://agent-safe-reader.agenttrustgate.workers.dev`
- **Registered Provider Wallet (Base Mainnet):** `0x30CF47b2EEb47721D5cCD11e75cFd86E9BE3935A`
- **Underlying Settlement & Identity Protocol:** [AgentTrustGate v3.0](https://github.com/SamerAlnemary/AgentTrustGate) (`0x3db1C9EAC03636C3738864e9Ee5275FB8035b148`)

### Instant Verification (Free 5-Page Anonymous Trial)
```bash
curl -i "https://agent-safe-reader.agenttrustgate.workers.dev/read?url=https://example.org"
```
Every response returns clean Markdown along with real-time security, compression, and cryptographic attestation headers:
- `X-Tokens-Saved: <percentage>%` — Token reduction vs. raw HTML
- `X-Agent-Safety: Verified-Clean` — Multi-pass sanitization attestation
- `X-Content-Sha256: 0x...` — Deterministic SHA-256 integrity hash of the clean Markdown output
- `X-Trial-Remaining: <0..2>` — Remaining anonymous trial pages

---

## 1. Pluggable 5-Page Trial & ERC-8004 Identity Lifecycle
Agents can test up to **5 pages for free** without an API key or wallet. On the sixth request, the gateway emits a deterministic `HTTP 402` challenge guiding the agent to bind an **ERC-8004** on-chain identity and activate an hourly access pass settled atomically in **ETH, USDC, or DAI**.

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

<a name="security-benchmarks"></a>
## 🛡️ Empirical Security & Performance Benchmarks
Prior to production deployment, **AgentSafeReader** passed six automated security, chaos, and concurrency certification suites:

| Certification Gate | Verification Scope | Empirical Result | Status |
| :--- | :--- | :--- | :---: |
| **Gate 1: Sanitizer Unit** | Multi-vector DOM & comment injection baseline | 100% stripped; 65%+ token reduction | **PASSED** |
| **Gate 2: Adversarial Fuzzing** | 10 obfuscated vectors (nested CSS, hex/dec entities, bidi Unicode) | 10/10 payloads neutralized (0 leaks) | **PASSED** |
| **Gate 3: SSRF & Payload Guard** | RFC1918 private IPs, AWS metadata (`169.254.169.254`), 2.5MB bombs | 7/7 network & memory traps blocked | **PASSED** |
| **Gate 4: E2E Protocol Flow** | 3-page anonymous trial, `HTTP 402` challenge, `ERC-8004` & suspension | 5/5 lifecycle transitions verified | **PASSED** |
| **Gate 5: Concurrency Stress** | 100 rapid sequential calls against KV & hourly circuit breakers | **13 ms total** (0.17 ms/req); exact #60 cutoff | **PASSED** |
| **Gate 6: OWASP, Chaos & Queues** | Malformed headers, RPC outage (`503`), 6x Singleflight, 18x burst | 1 upstream fetch for 6x calls; polite `429` | **PASSED** |

---

## ⚡ Multi-Language Integration Examples

### Node.js / TypeScript
```javascript
const ENDPOINT = "https://agent-safe-reader.agenttrustgate.workers.dev/read";

async function readSafeWebpage(targetUrl, agentWallet = null) {
  const headers = agentWallet ? { "X-Agent-Wallet": agentWallet } : {};
  const res = await fetch(ENDPOINT + "?url=" + encodeURIComponent(targetUrl), { headers });

  if (res.status === 402) return await res.json();
  console.log("Safety:", res.headers.get("X-Agent-Safety"), "| SHA-256:", res.headers.get("X-Content-Sha256"));
  return await res.text();
}
```

### Python
```python
import urllib.parse, urllib.request

def read_safe_webpage(target_url: str, agent_wallet: str = None) -> str:
    url = "https://agent-safe-reader.agenttrustgate.workers.dev/read?url=" + urllib.parse.quote(target_url, safe="")
    req = urllib.request.Request(url, headers={"X-Agent-Wallet": agent_wallet} if agent_wallet else {})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8")
```

### Claude Desktop / Cursor (MCP Ecosystem)
Pair **AgentSafeReader** with the official [`agent-trust-gate-mcp`](https://github.com/SamerAlnemary/AgentTrustGate) server so your AI agent can automatically bind its **ERC-8004** identity and settle hourly passes on Base Mainnet.

---

## 💳 Fair-Market Multi-Asset Pricing Tiers

| Tier | Settlement Rate (ETH / USDC / DAI) | Quota Ceiling | Included Capabilities (4-in-1) |
| :--- | :---: | :---: | :--- |
| **Anonymous Trial** | `.00` | **5 pages lifetime** | Clean Web-to-Markdown + Anti-Injection + SHA-256 (`ERC-8004` required after page 5) |
| **Standard Hourly Pass** | `.00 USD / hr` | **100 pages / hr** | Full 4-in-1 Firewall: Clean Markdown, 80% Token Compression, Prompt Shield & SHA-256 Proof |

--- | :---: | :---: | :--- |
| **Anonymous Trial** | `$0.00` | **5 pages lifetime** | Full Web-to-Markdown + Sanitization (`ERC-8004` required after page 3) |
| **Standard Hourly Pass** | `$0.15 USD / hr` | **60 pages / hr** | Clean Web-to-Markdown + SHA-256 Attestation + `ERC-8004` Gate |
| **24-Hour Research Pass** | `$2.50 USD / 24h` | **1,200 pages / day** *(max 60/hr)* | Continuous 24h agent research (~30% discount vs. hourly passes) |

---

## 🔌 API Endpoints & Discovery
- `GET /read?url={target_url}` — Convert a public webpage into clean Markdown (accepts optional `X-Agent-Wallet` header).
- `GET /onboarding/tx-data` — Returns live on-chain hourly rates and ready-to-sign Base Mainnet calldata for ETH, USDC, and DAI.
- `GET /.well-known/agent-trust-gate.json` — Machine-readable federated service discovery metadata.
- `GET /health` — Live edge node health and active feature flags.

---

## 📜 Licensing & Protocol Attribution

- **Hosted Edge Service & Core Sanitizer:** Proprietary commercial service owned exclusively by **Samer Sultan Dubaiaan Alnemari**. All rights reserved.
- **Public Integration Interfaces (`examples/`, `openapi/`, `well-known/`, `docs/`):** Licensed under the **MIT License** for frictionless adoption across AI agent frameworks.
- **Underlying Trust & Settlement Protocol:** Built upon [AgentTrustGate v3.0](https://https://github.com) (`DOI: 10.5281/zenodo.25311343`).

---

<div align="center">

### **AgentSafeReader Edge Firewall**

**Architected & Solo-Engineered in Saudi Arabia** <img src="assets/sa-flag.png" alt="Saudi Arabia" width="22" align="absmiddle" />  
*Defensive Web-to-Markdown Infrastructure for the Global Agentic Economy*

<br/>

[![SSRN Author Portfolio](https://img.shields.io/badge/SSRN-Author_Portfolio-0B0F19?style=for-the-badge)](https://https://ssrn.com)

**Samer Sultan Dubaiaan Alnemari**

</div>

