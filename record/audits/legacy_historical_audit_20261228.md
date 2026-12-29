# Independent historical proof and reproducibility review — 28 December 2026

This dated audit covers the entire frozen 1,817-claim reconciliation cut, not later contributions. It is independent internal mathematical review of registered statements, proof scopes, dependencies and finite evidence; it is not external peer review, complete Lean mechanization, or a solution of literal BGS.

## Latest reviewed cut — 29 December 2026

The [updated full-coverage receipt](editorial_review_cycle54_20261229/full-coverage.json) covers all **2,046** current registered claims through TRACE2109: 1,999 complete scoped reviews (including one confirmed refutation), two partial evidence/proof reviews (TRACE307 and TRACE1866), and 45 status-only entries (42 open, three verification-pending). No unreviewed or drifted direct-source/contract entries remain at this cut. The earlier 1,817-claim table below remains a dated historical baseline.

The registry now has 1,395 unique claim-to-Lean-file associations across 1,038 claim IDs; these associations are **not** 1,038 complete formal proofs. The six newest constituent modules provide 144 separately named finite declarations, with individual compiler receipts and exact guards in the [cycle54 audit index](editorial_review_cycle54_20261229/integration-seals.json) and [three](editorial_review_cycle54_20261229/integration-seals-addendum1.json) [successive](editorial_review_cycle54_20261229/integration-seals-addendum2.json) [addenda](editorial_review_cycle54_20261229/integration-seals-addendum3.json), followed by the [final scoped referee receipts](editorial_review_cycle54_20261229/integration-seals-addendum4.json). Whole-project exact-head compilation and actual analytic theorem formalization are separate obligations. The native Heisenberg scalar remains open. The subsequent [supplemental receipt](legacy_batch211_20261229/review_receipt.json) confirms the fresh direct TRACE307 core bound with corrected digit error and the remaining unsupported TRACE1866 native-tail premise. Both partial labels remain. [Cycle55 integration](editorial_review_cycle55_20261229/integration-seals.json) also adds 25 independently compiled finite constituent declarations and six exact slack comparisons.

Run `python computations/verification/legacy_audit_coverage.py --check-reviewed` to recheck current receipts and source/contract digests. Coverage and classification do not, by themselves, prove the registered mathematics.

## Historical baseline — 28 December 2026

| Disposition | Count |
|---|---:|
| Scoped proof review PASS (including computer-assisted results under declared arithmetic assumptions) | 1770 |
| Partial/pending proof-evidence review | 2 |
| Status-only review of open, conditional and other status obligations | 45 |
| Unreviewed IDs at this cut | 0 |
| Total distinct IDs in the frozen registry | 1817 |

The original theorem statements and registered scope remain authoritative. The [source snapshots](legacy_review_source_snapshots.json) record exact contract and direct-proof-source hashes; the inventory reports zero missing or drifted direct receipts. A hash check is not a mathematical proof.

## Important outcomes and limitations

- [TRACE173 complete fresh computer-assisted reproduction](legacy_batch109_20261228/trace173-complete.md): all 93 intervals, 372 subcases; exact independent redecision passed. Conservative upward bounds rho <= 0.9998197909970698 and C <= 14296316.75616885. The sharper author float-only table is not promoted.
- [TRACE208 complete fresh sector replay](legacy_batch105_20261228/trace208-v0-full.md): all eight original sectors, including V0 leading eigenvalue and outer/disc contour bounds, independently reproduced under their CA-fp/Arb assumptions.
- [TRACE307 archival limitation](legacy_batch102_20261227/trace307-archival-status.md): fresh equivalent coordinate/invariant proof and robust conditional bound checked, but original authenticated Phi/psi witness still absent. Fresh equivalent verification is not a claim of historical raw witness identity.
- [TRACE1866 native high-tail premise](legacy_batch109_20261228/trace18631872.md): conditional implication and finite evidence passed, but the sufficient native high-tail estimate is unproved. Registry verification-pending retained.
- [Formalization scope](legacy_batch109_20261228/formalization-current-scope.md): 809 claims have 990 Lean-source links at this cut, not 809 completely formalized proofs. The earlier successful compiler receipt substantiates 737 source-identical links across 591 claims. Two added TRACE111/112 constituent drafts await exact-head validation. The current active compiler must succeed before any broader compiled census.

No confirmed critical downstream-breaking defect was found in the reviewed cut. Exact dependency attributions, parameter ranges, source locators, companion proof references and historical SHA pins were corrected without suppressing valid results. Quantum centered contraction is supplied by TRACE1363, not the distinct classical gap TRACE1351. Unrecoverable historical raw text hashes are explicitly distinguished from current independently reviewed source bytes. The full signed fixed-pin Heisenberg residual and canonical 8/3 limit remain open.

## Reproduction

From the repository root, using ordinary (non-optimized) Python:

    python computations/verification/legacy_audit_coverage.py
    python computations/verification/legacy_lean_link_coverage.py
    python computations/verification/scientific_registry_audit.py
    python computations/verification/bibliographic_metadata_audit.py
    python computations/verification/repository_audit.py

The first utility enumerates the per-batch receipts and source/contract snapshots, separately from the theorem-status registry. The second rechecks historical source-bound compiler receipts, not whole-theorem formalization. The execution packets retain source and artifact hashes, individual replay logs, explicit resource instructions and proof scope. Heavy original numerical jobs have their own documented resource requirements. The latest batches are [105](legacy_batch105_20261228/review_receipt.json), [106](legacy_batch106_20261228/review_receipt.json), [107](legacy_batch107_20261228/review_receipt.json), [108](legacy_batch108_20261228/review_receipt.json), [109](legacy_batch109_20261228/review_receipt.json), with all previous receipts preserved. The manuscript's generated [claim-to-source/evidence map](../manuscript_coverage.json) and exact reproducible 3,209-page TeX build are maintained separately.

External bibliographic source identity is distinguished from mathematical applicability. Focused primary-source theorem checks are documented separately; no theorem is declared verified merely because a citation exists. Exact-head CI and branch protection remain mandatory.
