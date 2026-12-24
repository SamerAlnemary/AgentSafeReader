# ADR-005: Adaptive Traffic Shaping, Micro-Queuing & Singleflight Coalescing
- **Status:** Implemented & Verified in R&D
- **Date:** 2026-12-24
- **Context:** Rigid rate-limiting rejects legitimate multi-step agent research bursts (e.g., CrewAI/LangChain parallel fetches), while unshaped bursts risk upstream IP blocks.
- **Decision:** Implemented a 3-layer Adaptive Traffic Shaper:
  1. Singleflight Request Coalescing: Deduplicates simultaneous identical URL fetches into a shared in-flight queue.
  2. Controlled Burst + Micro-Pacing Queue: Allows instant bursts up to 8 concurrent requests per agent, smoothly pacing requests 9-15 via bounded jitter delays (350ms-1400ms) instead of hard rejection.
  3. Standard Backpressure: Emits HTTP 429 with deterministic Retry-After headers only when queue depth exceeds 15 concurrent requests.
