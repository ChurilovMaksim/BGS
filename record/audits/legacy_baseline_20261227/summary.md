# Historical baseline proof and verification audit

At the frozen historical snapshot ending in TRACE-1525, all 1589 claim entries have an explicit independent disposition.

- Scoped analytic/refutation PASS: 1,537 (including conditional results in their stated domain and one verified refutation).
- Partial checks: 7 (not promoted to complete verification).
- Status-only open/pending: 45.
- Untouched or missing current direct-source snapshots: 0.
- Compiled source-identical Lean constituent links: 705 across 572 reviewed claims (not full formalization).

The canonical original Heisenberg-scale BGS target remains open. The complete scope inventory must not be described as 1,589 proved theorems. New entries from other research branches are not part of this frozen historical count.

## Partial cases still requiring stronger evidence

- **BGS-TRACE-173**: Fresh directed-rounding Arb checks of both archived extreme intervals and hardened max-rho check; all strict padded bounds survive. Entire 93-interval fresh run remains outstanding; no full CA/Lean promotion. [Receipt](../legacy_batch96_20261227/review_receipt.json).
- **BGS-TRACE-208**: Actual E0 and V0 matrix and radius SHA identical to archived; E0 full strict contour freshly certified. Remaining seven contour certificates not freshly replayed. [Receipt](../legacy_batch96_20261227/review_receipt.json).
- **BGS-TRACE-223**: Rebuilt eight raw matrices; dominant orbit count and radius-1e-7 disc, competing rest block strictly certified. Safe common upper 1.28359524, lower 1.28359503. Other certificates historically supported, not freshly replayed. No loss of growth conclusion. [Receipt](../legacy_batch96_20261227/review_receipt.json).
- **BGS-TRACE-307**: Fresh exact scalar postprocessing on 1560 archived rows and 1350 pairs and 20 raw consistency samples. Regenerated defining arrays differ in SHA, hence no complete fresh archive equivalence. [Receipt](../legacy_batch96_20261227/review_receipt.json).
- **BGS-TRACE-326**: Independent fresh tail and representative windows; exact aggregate upper retained with archived low/box entries. Full low/mid chain and exact equivalence to archived binary input pending. [Receipt](../legacy_batch96_20261227/review_receipt.json).
- **BGS-TRACE-327**: Full corrected D^T numerical tail freshly evaluated under historical CA-fp, regenerated input arrays and standing scalar assumptions; exact outward bound preserved. No new proof of archival binary-array equivalence. [Receipt](../legacy_batch96_20261227/review_receipt.json).
- **BGS-TRACE-335**: Fresh representative two-sided conversion and single windows; second-order projection term retained, archive chain coverage not fully replayed. Historical CA-fp not changed into all-Arb or Lean. [Receipt](../legacy_batch96_20261227/review_receipt.json).

## Independent restoration of three missing analytical modules

TRACE-639, TRACE-641 and TRACE-658 have now been independently reconstructed and second-reviewed within their original narrow scopes. See [proof-restoration packet](../legacy_batch95_20261227/review_receipt.json). Finite guards and Lean constituents are not substitutes for the analytic proofs.

TRACE-290 and TRACE-295 now have full fresh scoped numerical replays. TRACE-340 has a complete reconstructed *conditional* analytical argument; M and H1-bad remain unproved. See [fresh evidence packet](../legacy_batch96_20261227/review_receipt.json).

## Reproduction and evidence

Run python computations/verification/legacy_audit_coverage.py for source-contract and receipt coverage. python computations/verification/legacy_receipt_replay.py --claim BGS-TRACE-... runs the linked finite check; --all --list enumerates the deduplicated suite. legacy_lean_link_coverage.py reports the current exact compiled constituent source links. Each individual receipt identifies source, proof scope and check independently, and its finite replay is not a proof substitute. The machine-readable summary lists all open/status entries and partial cases.
