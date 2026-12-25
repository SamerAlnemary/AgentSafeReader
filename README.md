<div align="center">

# AgentSafeReader
**Fast, Clean Web-to-Markdown API for AI Agents — with Built-in Anti-Prompt Injection Sanitization, SHA-256 Content Attestation & Multi-Asset x402 Settlement**

[![Protocol](https://img.shields.io/badge/Protocol-AgentTrustGate%20v3.0-0052FF?style=for-the-badge)](https://github.com/SamerAlnemary/AgentTrustGate)
[![Network](https://img.shields.io/badge/Network-Base%20Mainnet%20(8453)-0052FF?style=for-the-badge)](https://github.com/SamerAlnemary/AgentTrustGate)
[![Identity](https://img.shields.io/badge/Identity-ERC--8004%20Gated-10B981?style=for-the-badge)](https://github.com/SamerAlnemary/AgentTrustGate)
[![Attestation](https://img.shields.io/badge/Integrity-SHA--256%20Attested-38BDF8?style=for-the-badge)](#2-multi-pass-anti-prompt-injection-shield)
[![License](https://img.shields.io/badge/Interfaces-MIT%20Licensed-F59E0B?style=for-the-badge)](#intellectual-property--licensing)

[Live Endpoint](#live-production-endpoint) · [Architecture](#1-pluggable-3-page-trial--erc-8004-identity-lifecycle) · [Security Benchmarks](#empirical-security--performance-benchmarks) · [Integration (Node / Python / MCP)](#multi-language-integration-examples) · [Pricing](#fair-market-multi-asset-pricing-tiers)

</div>

**AgentSafeReader** converts complex, noisy webpages into clean, token-optimized **Markdown** in milliseconds for autonomous AI agents (MCP, LangChain, CrewAI, AutoGen). Built independently atop the **AgentTrustGate v3.0** protocol on Base Mainnet, it neutralizes indirect prompt injections, emits cryptographic SHA-256 integrity attestations, and shapes traffic bursts elastically.

![System Architecture Overview](assets/01-architecture-overview.jpeg)

---

## Live Production Endpoint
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
    if (url.pathname === "/read") {
      let targetUrl = url.searchParams.get("url");
      if (!targetUrl && request.method === "POST") {
        try {
          const body = await request.json();
          targetUrl = body.url;
        } catch {}
      }

      if (!targetUrl) {
        return new Response(JSON.stringify({
          error: "Missing target URL parameter",
          usage: "GET /read?url=https://example.org"
        }), { status: 400, headers: { "Content-Type": "application/json" } });
      }

      const rawWallet = request.headers.get("X-Agent-Wallet");
      if (rawWallet !== null && rawWallet.trim() !== "" && !isValidEvmWallet(rawWallet)) {
        return new Response(JSON.stringify({
          error: "Malformed X-Agent-Wallet header. Must be a valid 20-byte 0x-prefixed EVM address.",
          code: "INVALID_WALLET_HEADER"
        }), { status: 400, headers: { "Content-Type": "application/json" } });
      }

      const agentWallet = rawWallet && rawWallet.trim() !== "" ? rawWallet.trim() : null;
      const clientIp = request.headers.get("CF-Connecting-IP") || request.headers.get("X-Forwarded-For") || "127.0.0.1";
      const actorKey = agentWallet ? "wallet:" + agentWallet.toLowerCase() : "ip:" + clientIp;

      const shaper = env.__TRAFFIC_SHAPER || sharedTrafficShaper;
      const slot = await shaper.acquireSlot(actorKey);
      if (!slot.admitted) {
        return new Response(JSON.stringify({
          error: "Too many concurrent requests in flight. Please respect Retry-After backoff.",
          code: "CONCURRENCY_BACKPRESSURE_429",
          retryAfterSeconds: slot.retryAfterSeconds
        }), {
          status: 429,
          headers: {
            "Content-Type": "application/json",
            "Retry-After": String(slot.retryAfterSeconds),
            "X-Traffic-Shaping": slot.shapingMode
          }
        });
      }

      try {
        const protocolClient = new AgentTrustGateEdgeClient({ rpcUrl, providerAddress });
        const quotaBreaker = env.QUOTA_KV ? new EdgeQuotaCircuitBreaker(env.QUOTA_KV) : sharedQuotaBreaker;
        const mockOnChainState = env.__MOCK_ONCHAIN_STATE || null;

        let accessDecision;
        try {
          accessDecision = await quotaBreaker.evaluateAccess({
            clientIp,
            agentWallet,
            protocolClient,
            mockOnChainState
          });
        } catch (rpcErr) {
          return new Response(JSON.stringify({
            error: "Upstream Base Mainnet RPC temporarily unavailable. Retry shortly.",
            code: "ONCHAIN_VERIFIER_UNAVAILABLE",
            retryAfterSeconds: 5
          }), {
            status: 503,
            headers: { "Content-Type": "application/json", "Retry-After": "5" }
          });
        }

        if (!accessDecision.allowed) {
          if (accessDecision.httpStatus === 403) {
            return new Response(JSON.stringify(accessDecision, null, 2), {
              status: 403,
              headers: { "Content-Type": "application/json" }
            });
          }
          return protocolClient.build402ChallengeResponse(
            accessDecision.reasonCode,
            accessDecision.message,
            { quotaStatus: accessDecision }
          );
        }

        const cacheKey = "page:" + targetUrl;
        const cached = edgeResponseCache.get(cacheKey);
        let extracted;
        let contentHash;
        let cacheStatus = "MISS";

        if (cached && cached.expiresAt >= Date.now()) {
          extracted = cached.data;
          contentHash = cached.hash;
          cacheStatus = "HIT";
        } else {
          const coalescedOutcome = await shaper.coalesceFetch(targetUrl, async () => {
            const fetchResult = await fetchTargetSafely(targetUrl, env.__CUSTOM_FETCH || fetch);
            if (!fetchResult.ok) {
              return { errorResult: fetchResult };
            }
            const cleanData = extractCleanMarkdown(fetchResult.html, targetUrl);
            const hash = await computeSha256Hex(cleanData.markdown);
            edgeResponseCache.set(cacheKey, { data: cleanData, hash, expiresAt: Date.now() + 1800000 });
            return { cleanData, hash };
          });

          if (coalescedOutcome.errorResult) {
            const err = coalescedOutcome.errorResult;
            return new Response(JSON.stringify({ error: err.message, code: err.code }), {
              status: err.status,
              headers: { "Content-Type": "application/json" }
            });
          }

          extracted = coalescedOutcome.cleanData;
          contentHash = coalescedOutcome.hash;
          if (coalescedOutcome.coalesced) cacheStatus = "COALESCED_HIT";
        }

        const headers = {
          "Content-Type": "text/markdown; charset=utf-8",
          "X-Agent-Safety": extracted.telemetry.safetyStatus,
          "X-Threats-Neutralized": String(extracted.telemetry.strippedThreatsCount),
          "X-Tokens-Saved": extracted.telemetry.tokensSavedPercent + "%",
          "X-Content-Sha256": contentHash,
          "X-Attestation-Node": providerAddress,
          "X-Access-Mode": accessDecision.mode,
          "X-Cache-Status": cacheStatus,
          "X-Traffic-Shaping": slot.shapingMode,
          "X-Queue-Paced-Ms": String(slot.pacedDelayMs),
          "Access-Control-Allow-Origin": "*"
        };

        if (typeof accessDecision.trialRemaining === "number") {
          headers["X-Trial-Remaining"] = String(accessDecision.trialRemaining);
        }
        if (typeof accessDecision.quotaRemaining === "number") {
          headers["X-Quota-Remaining"] = String(accessDecision.quotaRemaining);
        }

        return new Response(extracted.markdown, { status: 200, headers });
      } finally {
        slot.release();
      }
    }

    return new Response(JSON.stringify({
      error: "Not Found",
      availableEndpoints: ["/read", "/onboarding/tx-data", "/health", "/.well-known/agent-trust-gate.json"]
    }), { status: 404, headers: { "Content-Type": "application/json" } });
  }
};
