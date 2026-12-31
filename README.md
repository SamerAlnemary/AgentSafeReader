<div align="center">

# AgentSafeReader
**Fast, Clean Web-to-Markdown API for AI Agents — with Built-in Anti-Prompt Injection Sanitization, SHA-256 Content Attestation & Multi-Asset x402 Settlement**

[![Protocol](https://img.shields.io/badge/Protocol-AgentTrustGate_v3.0-0052FF?style=flat-square)](https://github.com/SamerAlnemary/AgentTrustGate)
[![Contract](https://img.shields.io/badge/Base_Contract-0x3db1...b148-0052FF?style=flat-square)](https://basescan.org/address/0xbaaA4a185985A06B6F7750e4036EE0bf457E4a1B)
[![Provider](https://img.shields.io/badge/Verified_Provider-0x30CF...935A-10B981?style=flat-square)](https://basescan.org/address/0x30CF47b2EEb47721D5cCD11e75cFd86E9BE3935A)
[![Live Edge](https://img.shields.io/website?url=https%3A%2F%2Fagent-safe-reader.agenttrustgate.workers.dev%2Fhealth&up_message=online&up_color=10B981&down_message=offline&down_color=EF4444&style=flat-square&label=Live%20Edge)](https://agent-safe-reader.agenttrustgate.workers.dev/health)
[![License](https://img.shields.io/badge/Interfaces-MIT-F59E0B?style=flat-square)](LICENSE)

[Live Endpoint](#-live-production-endpoint) · [Architecture](#-service-architecture--visual-diagrams) · [Security Benchmarks](#security-benchmarks) · [Integration](#-multi-language-integration-examples) · [Pricing](#-fair-market-multi-asset-pricing-tiers)

</div>

**AgentSafeReader** converts complex, noisy webpages into clean, token-optimized **Markdown** in milliseconds for autonomous AI agents (MCP, LangChain, CrewAI, AutoGen). Built independently atop the **AgentTrustGate v3.0** protocol on Base Mainnet, it neutralizes indirect prompt injections, emits cryptographic SHA-256 integrity attestations, and shapes traffic bursts elastically.

## 🌐 Live Production Endpoint
- **Live Web-to-Markdown Edge Gateway:** `https://agent-safe-reader.agenttrustgate.workers.dev`
- **Registered Provider Wallet (Base Mainnet):** `0x30CF47b2EEb47721D5cCD11e75cFd86E9BE3935A`
- **Underlying Settlement & Identity Protocol:** [AgentTrustGate v3.0](https://github.com/SamerAlnemary/AgentTrustGate) (`0xbaaA4a185985A06B6F7750e4036EE0bf457E4a1B`)

### Instant Verification (Free 5-Page Anonymous Trial)
```bash
curl -i "https://agent-safe-reader.agenttrustgate.workers.dev/read?url=https://example.org"
```
Every response returns clean Markdown along with real-time security, compression, and cryptographic attestation headers:
- `X-Tokens-Saved: <percentage>%` — Token reduction vs. raw HTML
- `X-Agent-Safety: Hidden-Layer-Sanitized` — Multi-pass sanitization attestation
- `X-Content-Sha256: 0x...` — Deterministic SHA-256 integrity hash of the clean Markdown output
- `X-Trial-Remaining: <0..4>` — Remaining anonymous trial pages

---

## 🏛️ Service Architecture & Visual Diagrams

### 1. System Overview & Multi-Asset Settlement
![System Architecture Overview](assets/01-architecture-overview.jpeg)

> **Architectural Summary:** Incoming traffic from MCP servers, LangChain, and autonomous agents passes through a zero-database edge content firewall verified against Base Mainnet (`0xbaaA4a185985A06B6F7750e4036EE0bf457E4a1B`), delivering clean Markdown with SHA-256 integrity proofs and multi-asset settlement (**ETH, USDC, DAI**).

### 2. Pluggable 5-Page Trial & ERC-8004 Identity Flow
![Trial and Identity Lifecycle](assets/02-trial-and-identity-flow.jpeg)

> **Execution Flow:** New callers explore up to **5 pages for free** without an API key or wallet. Upon the sixth request, the gateway emits an `HTTP 402` challenge guiding the agent to bind an **ERC-8004** identity and activate a 100-page/hr pass.

### 3. Multi-Pass Anti-Prompt Injection Shield
![Content Sanitization Shield](assets/03-content-sanitization-shield.jpeg)

> **Sanitization Mechanics:** Strips hidden CSS traps, encoded HTML entities, comments, and invisible Unicode characters prior to Markdown compilation—cutting LLM token overhead by up to 80%.

### 4. Adaptive Traffic Shaping & Financial Circuit Breakers
![Elastic Queue and Circuit Breaker](assets/04-elastic-queue-circuit-breaker.jpeg)

> **Traffic & Quota Governance:** Absorbs burst traffic via an 8-slot fast lane and 7-slot micro-pacing queue while enforcing strict 100-page/hr edge-enforced circuit breakers via global Cloudflare KV (backed by on-chain pass verification).

---

## 🛡️ Empirical Security & Performance Benchmarks
Prior to production deployment, **AgentSafeReader** passed six automated security, chaos, and concurrency certification suites:

| Certification Gate | Verification Scope | Empirical Result | Status |
| :--- | :--- | :--- | :---: |
| **Gate 1: Sanitizer Unit** | Multi-vector DOM & comment injection baseline | 100% stripped; 65%+ token reduction | **PASSED** |
| **Gate 2: Adversarial Fuzzing** | 10 obfuscated vectors (nested CSS, hex/dec entities, bidi Unicode) | 10/10 payloads neutralized (0 leaks) | **PASSED** |
| **Gate 3: SSRF & Payload Guard** | RFC1918 private IPs, AWS metadata (`169.254.169.254`), 2.5MB bombs | 7/7 network & memory traps blocked | **PASSED** |
| **Gate 4: E2E Protocol Flow** | 5-page anonymous trial, `HTTP 402` challenge, `ERC-8004` & suspension | 5/5 lifecycle transitions verified | **PASSED** |
| **Gate 5: Concurrency Stress** | 115 rapid sequential calls against KV & hourly circuit breakers | **20 ms total** (0.17 ms/req); 100 pages/hr edge KV cutoff (100 allowed, 15 halted) | **PASSED** |
| **Gate 6: OWASP, Chaos & Queues** | Malformed headers, RPC outage (`503`), 6x Singleflight, 18x burst | 1 upstream fetch for 6x calls; polite `429` | **PASSED** |

---

## Cryptographic Wallet Authentication (EIP-191)

Anonymous callers receive **5 free trial pages** without any wallet headers. To authenticate an **ERC-8004** agent wallet and use a paid hourly pass, include four headers (`X-Agent-Address`, `X-Agent-Signature`, `X-Agent-Timestamp`, and a unique single-use `X-Agent-Nonce`) signing the standard **AgentTrustGate Auth** EIP-191 message (`AgentTrustGateSDK.buildAuthMessage` compatible):

```text
AgentTrustGate Auth
ChainId: 8453
Provider: 0x30cf47b2eeb47721d5ccd11e75cfd86e9be3935a
Agent: <lowercase_agent_wallet>
Timestamp: <unix_timestamp_ms>
Nonce: <unique_random_nonce>
Method: GET
Path: /read
```

## Multi-Language Integration Examples

### Node.js / TypeScript (`ethers` v6 & `agenttrustgate`)
```javascript
import crypto from "node:crypto";
import { ethers } from "ethers";
import { AgentTrustGateSDK } from "agenttrustgate";

const ENDPOINT = "https://agent-safe-reader.agenttrustgate.workers.dev/read";
const PROVIDER = "0x30cf47b2eeb47721d5ccd11e75cfd86e9be3935a";

async function readSafeWebpage(targetUrl, wallet = null) {
  let headers = {};
  if (wallet) {
    const timestamp = Date.now().toString();
    const nonce = crypto.randomUUID();
    const message = AgentTrustGateSDK.buildAuthMessage({
      agentAddress: wallet.address,
      providerAddress: PROVIDER,
      chainId: 8453,
      timestamp,
      nonce,
      method: "GET",
      path: "/read"
    });
    const signature = await wallet.signMessage(message);
    headers = {
      "X-Agent-Address": wallet.address,
      "X-Agent-Signature": signature,
      "X-Agent-Timestamp": timestamp,
      "X-Agent-Nonce": nonce
    };
  }

  const res = await fetch(ENDPOINT + "?url=" + encodeURIComponent(targetUrl), { headers });
  if (res.status === 402) return await res.json();
  console.log("Safety:", res.headers.get("X-Agent-Safety"), "| SHA-256:", res.headers.get("X-Content-Sha256"));
  return await res.text();
}
```

### Python (`eth-account` & `agent-trust-gate`)
```python
import time
import uuid
import urllib.parse
import urllib.request
from eth_account import Account
from eth_account.messages import encode_defunct
from agent_trust_gate import AgentTrustGateClient

ENDPOINT = "https://agent-safe-reader.agenttrustgate.workers.dev/read"
PROVIDER = "0x30cf47b2eeb47721d5ccd11e75cfd86e9be3935a"

def read_safe_webpage(target_url: str, private_key: str = None) -> str:
    headers = {}
    if private_key:
        acct = Account.from_key(private_key)
        timestamp = str(int(time.time() * 1000))
        nonce = str(uuid.uuid4())
        message = AgentTrustGateClient.build_auth_message(
            agent_address=acct.address,
            provider_address=PROVIDER,
            chain_id=8453,
            timestamp=timestamp,
            nonce=nonce,
            method="GET",
            path="/read",
        )
        signed = acct.sign_message(encode_defunct(text=message))
        sig_hex = "0x" + signed.signature.hex().removeprefix("0x")
        headers = {
            "X-Agent-Address": acct.address,
            "X-Agent-Signature": sig_hex,
            "X-Agent-Timestamp": timestamp,
            "X-Agent-Nonce": nonce,
        }

    url = f"{ENDPOINT}?url={urllib.parse.quote(target_url, safe='')}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8")
```
---

## 💳 Fair-Market Multi-Asset Pricing Tiers

| Tier | Settlement Rate (ETH / USDC / DAI) | Quota Ceiling | Included Capabilities (4-in-1) |
| :--- | :---: | :---: | :--- |
| **Anonymous Trial** | `$0.00` | **5 pages lifetime** | Clean Web-to-Markdown + Anti-Injection + SHA-256 (`ERC-8004` required after page 5) |
| **Standard Hourly Pass** | `$1.00 USD / hr` | **100 pages / hr** | Full 4-in-1 Firewall: Clean Markdown, 80% Token Compression, Prompt Shield & SHA-256 Proof |

---

## 🔌 API Endpoints & Discovery
- `GET /read?url={target_url}` — Convert a public webpage into clean Markdown (accepts optional `X-Agent-Address` header).
- `GET /onboarding/tx-data` — Returns live on-chain hourly rates and ready-to-sign Base Mainnet calldata for ETH, USDC, and DAI.
- `GET /.well-known/agent-trust-gate.json` — Machine-readable federated service discovery metadata.
- `GET /health` — Live edge node health and active feature flags.

---

## 📜 Licensing & Protocol Attribution

- **Hosted Edge Service & Core Sanitizer:** Proprietary commercial service owned exclusively by **Samer Sultan Dubaiaan Alnemari**. All rights reserved.
- **Public Integration Interfaces (`examples/`, `openapi/`, `well-known/`, `docs/`):** Licensed under the **MIT License** for frictionless adoption across AI agent frameworks.
- **Underlying Trust & Settlement Protocol:** Built upon [AgentTrustGate v3.0](https://github.com/SamerAlnemary/AgentTrustGate) (`DOI: 10.5281/zenodo.25311343`).

---

<div align="center">

### **AgentSafeReader Edge Firewall**

**Architected & Solo-Engineered in Saudi Arabia** <img src="assets/sa-flag.png" alt="Saudi Arabia" width="22" align="absmiddle" />  
*Defensive Web-to-Markdown Infrastructure for the Global Agentic Economy*

<br/>

[![SSRN Author Portfolio](https://img.shields.io/badge/SSRN-Author_Portfolio-0B0F19?style=for-the-badge)](https://ssrn.com/author=9323852)

**Samer Sultan Dubaiaan Alnemari**

</div>



---

## Verified Base Mainnet End-to-End Proof

- **Test Agent Wallet:** `0x409a196Ca2B1b4db77973A58A5aA4626E1b99bD6`
- **ERC-8004 Identity Mint (ID #1244484):** [View on BaseScan](https://basescan.org/tx/0x25005fa463e59a94487119a08380d231434c82d616a70b6a8ebb98cf14820090)
- **USDC Approval (.00):** [View on BaseScan](https://basescan.org/tx/0xe00beb1326d0ab177fd692570eb04173c7c11c3a3f25743253dd092e1598c0c1)
- **Hourly Access Pass Settlement ($1.00 USDC):** [View on BaseScan](https://basescan.org/tx/0x039bc9e96c2c4d34f40305bc90d087711ce462f0fbe937e911faa2e168dbd055)
- **Authenticated `GET /read` Result:** `HTTP 200 OK` | `X-Agent-Safety: Hidden-Layer-Sanitized`
