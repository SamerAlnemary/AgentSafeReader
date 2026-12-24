# ADR-001: Stateful Nested-DOM & Unicode-Shield Sanitizer Upgrade
- **Status:** Verified & Approved in R&D
- **Date:** 2026-12-24
- **Context:** Single-pass regex sanitizers can fail on deeply nested hidden HTML subtrees, hex/decimal CSS entity obfuscation, and zero-width/bidi Unicode prompt smuggling.
- **Decision:** Replaced regex block matching with a deterministic Stateful Tag-Stack Tokenizer combined with numeric HTML entity pre-decoding and Unicode control-character stripping.
- **Verification:** Passed 10/10 adversarial fuzzing attack vectors in rnd/tests/security/test-adversarial-fuzzing.js with zero payload leakage.
