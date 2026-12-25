<div align="center">

# AgentSafeReader
**Fast, Clean Web-to-Markdown API for AI Agents — with Built-in Anti-Prompt Injection Sanitization, SHA-256 Content Attestation & Multi-Asset x402 Settlement**

[![Protocol](https://img.shields.io/badge/Protocol-AgentTrustGate%20v3.0-0052FF?style=for-the-badge)](https://github.com/SamerAlnemary/AgentTrustGate)
[![Network](https://img.shields.io/badge/Network-Base%20Mainnet%20(8453)-0052FF?style=for-the-badge)](https://github.com/SamerAlnemary/AgentTrustGate)
[![Identity](https://img.shields.io/badge/Identity-ERC--8004%20Gated-10B981?style=for-the-badge)](https://github.com/SamerAlnemary/AgentTrustGate)
[![Attestation](https://img.shields.io/badge/Integrity-SHA--256%20Attested-38BDF8?style=for-the-badge)](#2-multi-pass-anti-prompt-injection-shield)
[![OpenAPI](https://img.shields.io/badge/OpenAPI-3.1%20Spec-10B981?style=for-the-badge)](openapi/openapi.json)
[![License](https://img.shields.io/badge/Interfaces-MIT%20Licensed-F59E0B?style=for-the-badge)](#intellectual-property-licensing--research-lineage)


[![Edge](https://img.shields.io/badge//Edge-Cloudflare%20Workers-F38020?style=for-the-badge)](#live-production-endpoint) [![SDK](https://img.shields.io/badge//Client-Node.js%20%7C%20Python-3776AB?style=for-the-badge)](#multi-language-integration-examples) [![MCP](https://img.shields.io/badge//AI%20Agents-Claude%20MCP-8B5CF6?style=for-the-badge)](#multi-language-integration-examples)

[Live Endpoint](#live-production-endpoint) · [Architecture](#1-pluggable-3-page-trial--erc-8004-identity-lifecycle) · [Security Benchmarks](#empirical-security--performance-benchmarks) · [Integration](#multi-language-integration-examples) · [Pricing](#fair-market-multi-asset-pricing-tiers)

</div>

**AgentSafeReader** converts complex, noisy webpages into clean, token-optimized **Markdown** in milliseconds for autonomous AI agents (MCP, LangChain, CrewAI, AutoGen). Built independently atop the **AgentTrustGate v3.0** protocol on Base Mainnet, it neutralizes indirect prompt injections, emits cryptographic SHA-256 integrity attestations, and shapes traffic bursts elastically.

![System Architecture Overview](assets/01-architecture-overview.jpeg)

---

## 🌐 Live Production Endpoint
- **Live Web-to-Markdown Edge Gateway:** `https://agent-safe-reader.agenttrustgate.workers.dev`
- **Registered Provider Wallet (Base Mainnet):** `0x30CF47b2EEb47721D5cCD11e75cFd86E9BE3935A`
- **Underlying Settlement & Identity Protocol:** [AgentTrustGate v3.0](https://github.com/SamerAlnemary/AgentTrustGate) (`0x3db1C9EAC03636C3738864e9Ee5275FB8035b148`)

### Instant Verification (Free 3-Page Anonymous Trial)
```bash
curl -i "https://agent-safe-reader.agenttrustgate.workers.dev/read?url=https://example.org"
```
Every response returns clean Markdown along with real-time security, compression, and cryptographic attestation headers:
- `X-Tokens-Saved: <percentage>%` — Token reduction vs. raw HTML
- `X-Agent-Safety: Verified-Clean` — Multi-pass sanitization attestation
- `X-Content-Sha256: 0x...` — Deterministic SHA-256 integrity hash of the clean Markdown output
- `X-Trial-Remaining: <0..2>` — Remaining anonymous trial pages

---

## 1. Pluggable 3-Page Trial & ERC-8004 Identity Lifecycle
Agents can test up to **3 pages for free** without an API key or wallet. On the fourth request, the gateway emits a deterministic `HTTP 402` challenge guiding the agent to bind an **ERC-8004** on-chain identity and activate an hourly access pass settled atomically in **ETH, USDC, or DAI**.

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

| Tier | Settlement Rate (ETH / USDC / DAI) | Quota Ceiling | Included Capabilities |
| :--- | :---: | :---: | :--- |
| **Anonymous Trial** | `.00` | **3 pages lifetime** | Clean Web-to-Markdown + Sanitization (`ERC-8004` required after page 3) |
| **Standard Hourly Pass** | `.15 USD / hr` | **60 pages / hr** | Clean Web-to-Markdown + SHA-256 Attestation + `ERC-8004` Gate |
| **Verified-Safe Pass** | `.25 USD / hr` | **80 pages / hr** | Deep Prompt Sanitization + Priority Edge Caching |
| **24-Hour Research Pass** | `.50 USD / 24h` | **600 pages / day** | Continuous research scraping (max 60 pages/hr pacing) |

---

## 🔌 API Endpoints & Discovery
- `GET /read?url={target_url}` — Convert a public webpage into clean Markdown (accepts optional `X-Agent-Wallet` header).
- `GET /onboarding/tx-data` — Returns live on-chain hourly rates and ready-to-sign Base Mainnet calldata for ETH, USDC, and DAI.
- `GET /.well-known/agent-trust-gate.json` — Machine-readable federated service discovery metadata.
- `GET /health` — Live edge node health and active feature flags.

---

## 📚 Intellectual Property, Licensing & Research Lineage
- **Hosted Web-to-Markdown Edge Service & Core Sanitizer:** Proprietary commercial service owned exclusively by **Samer Sultan Dubaiaan Alnemari**. All rights reserved.
- **Public Integration Interfaces (`examples/`, `openapi/`, `well-known/`, `docs/`):** Licensed under the **MIT License** for frictionless adoption across AI agent frameworks.
- **Foundational Protocol Citation:** Built upon [AgentTrustGate v3.0](https://github.com/SamerAlnemary/AgentTrustGate) — Samer Sultan Dubaiaan Alnemari (2026), *Zenodo*, `DOI: 10.5281/zenodo.25311343`.

## 🔬 Research & Theoretical Foundations

| Domain | Publication Title | Archive & Identifier |
| :--- | :--- | :--- |
| **Protocol Architecture & AI Economy** | *AgentTrustGate v3.0: Non-Custodial AI Agent Identity & HTTP 402 Settlement* | [![Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25311343-1682d4?logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25311343) |
| **Distributed Systems & Web3 Security** | *Autonomous Multi-chain Swarm Orchestration Engine: Cryptographic Bytecode Evasion & Mitigation* | [![SSRN Pre-print](https://img.shields.io/badge/SSRN-Abstract%207693207-0052FF)](https://ssrn.com/abstract=7693207) |

<details><summary>Click to expand Academic BibTeX Citation</summary>

```bibtex
@techreport{alnemari2026agentsafereader,
  author      = {Alnemari, Samer Sultan Dubaiaan},
  title       = {AgentSafeReader: Defensive Web-to-Markdown Content Firewall & Elastic x402 Gateway},
  year        = {2026},
  note        = {Built upon AgentTrustGate v3.0 (DOI: 10.5281/zenodo.25311343)}
}
```

</details>

---

<div align="center">

### **AgentSafeReader Edge Firewall**

**Architected & Solo-Engineered in Saudi Arabia** <img src="assets/sa-flag.png" alt="Saudi Arabia" width="22" align="absmiddle" />  
*Defensive Web-to-Markdown Infrastructure for the Global Agentic Economy*

<br/>

[![SSRN Author Portfolio](https://img.shields.io/badge/SSRN-Author_Portfolio-0B0F19?style=for-the-badge)](https://ssrn.com/author=9323852)

**Samer Sultan Dubaiaan Alnemari**

</div>
