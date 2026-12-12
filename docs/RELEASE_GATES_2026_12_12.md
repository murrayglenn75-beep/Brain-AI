# Brain-AI — evidence and decision release gate (2026-12-12)

Status: proposed acceptance contract only; no code or CI results asserted.

## Boundaries
Keep model beliefs, sourced evidence, confidence and permission-to-act separate. An answer is not authorization. Murray Laws remain unchanged and independently enforced.

## Acceptance checks
1. Every research-supported claim has stable document/page/paragraph provenance, retrieval timestamp and content digest; missing support yields an explicit abstention.
2. Revisions preserve old claims and why evidence changed; contradictory, stale, or revoked sources are visible to reviewers.
3. Benchmarks report Precision@K, Recall@K, MRR across multiple queries, nDCG@K, answer faithfulness, leakage and latency, with relevance labels and dataset versioning.
4. Compare recursive, fixed and parent-child retrieval before adding graph or agentic search; avoid higher complexity absent measured gains.
5. Injected instructions in source text are treated as data, not permissions.
6. Tool side effects require independent policy, scoped capability, explicit approval when material and verified outcome receipts.
7. Trace query grounding, candidate selection, evidence selection, synthesis, policy decision and result without logging credentials or sensitive raw content.
8. Restart/retry handling never duplicates irreversible external effects.

## Done means
Reproducible evaluation fixtures and CI, an independent reviewer, positive and negative policy tests, and an auditable rollback. This document does not itself implement these checks.
