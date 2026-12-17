# Epistemic evaluation and release protocol (December 2026)

**Scope:** Public research showcase only. Do not copy private trusted-core algorithms, thresholds, generators, security-sensitive policy logic, or unreleased benchmark data into this repo.

## Experimental specification
- Record hypothesis, evidence-source identity, source timestamp, claim validity interval, expected outcomes and abstention criteria before running a new strategy.
- Freeze a holdout set with contradictory evidence, stale claims, missing sources, injected instructions, forged citations, changed entity identity, and ambiguous facts.
- Report retrieval **Recall@K**, **nDCG@K**, citation-to-passage accuracy, unsupported assertion rate, abstention precision, false-accept rate and latency. Define relevance judgments before testing; never optimize only on a public test set.
- For memory/graph experiments, preserve provenance links from claim to document version and paragraph. Compare to simple keyword and parent-child retrieval baselines before adding graph or agentic complexity.
- Record every experiment's config, seed, snapshot hash, cost, outcome and regression; keep failed experiments instead of rewriting history.
- Any proposed real-world effect must pass a separately enforced authority decision. Reasoning confidence alone cannot authorize execution.

## Change gate
Spec -> isolated implementation -> deterministic regression -> independent skeptical review -> explicit human approval. Public results must distinguish simulation, reproducible local testing and third-party verification.

**Do not claim:** that this public repository publishes the complete trusted core or that external benchmarking confirms private results.
