# Historical baseline proof and verification audit

**Historical checkpoint, not the current audit.** The counts and partial-case notes below are retained as dated historical observations; the companion JSON was captured at a separate intermediate reconciliation cut and is not a synchronized current census. For the completed 1,817-claim historical review, use the [28 December audit](../legacy_historical_audit_20261228.md). In particular, TRACE173 was subsequently fully replayed; the current two partial cases are TRACE307 and TRACE1866.

At the frozen historical snapshot ending in TRACE-1525, all 1589 claim entries have an explicit independent disposition.

- Scoped analytic/refutation PASS: 1,541 (including conditional results in their stated domain and one verified refutation).
- Partial checks: 3 (not promoted to complete verification).
- Status-only open/pending: 45.
- Untouched or missing current direct-source snapshots: 0.
- Compiled source-identical Lean constituent links: 711 across 577 reviewed historical claims (not full formalization).

The canonical original Heisenberg-scale BGS target remains open. The complete scope inventory must not be described as 1,589 proved theorems. New entries from other research branches are not part of this frozen historical count.

## Partial cases still requiring stronger evidence

- **BGS-TRACE-173**: 70/93 complete fresh hardened intervals; no whole-chain promotion. [Progress evidence](../../../evidence/executions/20261228/legacy_reconciliation/trace173-checkpoint70/REPRODUCE.md).
- **BGS-TRACE-307**: complete fresh equivalent Galerkin/core and robust old-witness bound under historical scalar premises, but missing original raw arrays and historical scalar measurements still partial. [Report](../legacy_batch99_20261227/trace307-robust.md).

TRACE208 now has all eight actual fresh sector contours, including the dominant V0 outer and small disc, under the standing CA-fp and operator assumptions. [Report](../legacy_batch105_20261228/trace208-v0-full.md).

TRACE223 now has all 134 actual fresh spectral certificates; all 56 TRACE225 printed threshold inequalities remain intact. [Report](../legacy_batch99_20261227/trace223225-complete.md).

## Independent restoration of three missing analytical modules

TRACE-639, TRACE-641 and TRACE-658 have now been independently reconstructed and second-reviewed within their original narrow scopes. See [proof-restoration packet](../legacy_batch95_20261227/review_receipt.json). Finite guards and Lean constituents are not substitutes for the analytic proofs.

TRACE-290 and TRACE-295 now have full fresh scoped numerical replays. TRACE-340 has a complete reconstructed *conditional* analytical argument; M and H1-bad remain unproved. See [fresh evidence packet](../legacy_batch96_20261227/review_receipt.json).

The invariant true-functional TRACE326/327/335 now have a full fresh 3660-job CA-fp plus Arb certificate with independently validated equivalent coordinates, without claiming byte-identical historical witnesses. TRACE311/323 full adapted-norm checks also replayed. See [complete fresh certificate](../legacy_batch98_20261227/review_receipt.json).

## Reproduction and evidence

Run python computations/verification/legacy_audit_coverage.py for source-contract and receipt coverage. python computations/verification/legacy_receipt_replay.py --claim BGS-TRACE-... runs the linked finite check; --all --list enumerates the deduplicated suite. legacy_lean_link_coverage.py reports the current exact compiled constituent source links. Each individual receipt identifies source, proof scope and check independently, and its finite replay is not a proof substitute. The machine-readable summary lists all open/status entries and partial cases.
