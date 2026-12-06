# Public synthetic evidence benchmark: reproduction and review

The benchmark compares two transparent rules on eight fixed fictional examples.
The case authors also chose the answers, so this is a deterministic smoke check,
not an independent evaluation, a measurement of the private core, or an R-013
reproduction.

## Clean checkout

Use a normal Git checkout and Python 3.12 (the CI runtime). No packages, model
credentials, or service connections are needed. From the repository root:

```text
python scripts/verify_public_evidence.py
python scripts/synthetic_evidence_benchmark.py
```

The first command verifies the tracked public disclosure files. The second emits
JSON containing each decision and summary metrics. Expected reference results:

| Rule | Correct | Incorrect | Abstained | Coverage |
| --- | ---: | ---: | ---: | ---: |
| First report | 3 | 4 | 1 | 7/8 |
| Independent-source agreement | 2 | 0 | 6 | 2/8 |

An abstention is a separate outcome, not a counted correct decision. False
resolutions per case divide incorrect resolutions by all cases, including
abstentions. Assess coverage alongside the error rate.

## Gate for any independent results

1. Have a reviewer who did not design the rules construct a new fictional case
   set, record the case ID, verified source groups, category, target, and a
   rationale suitable for a public disclosure. Hold the labels apart from
   implementers. Record disagreement resolution without silently discarding
   difficult cases.
2. Before running, freeze the inputs, labels, tested commit, and scoring rules by
   SHA-256. Include positive agreement, contradictory reports, shared-source
   duplication, missing provenance, and insufficient evidence. Record any cases
   removed and why.
3. Run both baselines against the same frozen inputs without changing thresholds
   after seeing the labels. Publish counts and coverage by case category, with
   false resolutions and abstentions separate, along with reviewer and fixture
   provenance subject to consent.
4. Label results independently reviewed only if the reviewer and freeze evidence
   exist. Do not mix the eight smoke fixtures into a holdout score. Do not make
   private-core, real-world performance, or action-authorization claims from
   either set.

No independent labels or holdout run have been supplied for this candidate.
