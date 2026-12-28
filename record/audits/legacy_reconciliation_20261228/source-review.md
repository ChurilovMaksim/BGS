# Independent reconciliation source-drift review – 27 December 2026

This is a source/contract reconciliation, not a new mathematical proof or a claim of successful compilation on the integrated head.

## Evidence and method

Read-only inspection of the integration worktree `/tmp/bgs-audit-integrate`, based on main `234f7e59f3ad25d9eda8c5337acd8b419a27fca3`. The pre-fork baseline is `2d720705` (1,589 claims). I loaded the historical receipt hashes in `record/audits/legacy_review_source_snapshots.json`, retrieved exact historical bytes from Git, SHA-256 hashed both sources, and compared old and current lines with Python difflib.SequenceMatcher(autojunk=False). Claim rows were compared as parsed JSON objects keyed by ID. No files in the repository were changed and no compilation or live computation was run by this review.

## Open status sources

The recorded SHA-256 for `mathematics/open_questions.md` is
`45993c7d547dd1cb81438689fd271c3f618189b983c069e08e492195f2aa8183`, matching exact bytes at the historical batch-3/15 receipt base `91d25a6b39052faefd2650cfec09c28cf475b730`. Current SHA-256 is `85416f6dba9ce66107cd59cd0a73a1266d4f5c5f27e8443837b45a42473577cc`. The diff is exclusively 181 inserted lines: 75 after the initial title line, 106 after the original EOF. Every historical line, including the explicit obligation table now at lines 726–730, is preserved in order with no replacement or deletion. The additions expressly maintain the original fixed-pin target as open and distinguish conditional channels, transfer/readout, monitor singular-value estimates, comparator constructions, and other scoped results from the pinned full statistic.

The four exact registry contracts, unchanged from main, preserve the following boundaries:

- BGS-CAYLEY-005: OPEN. Existing pointwise/support/average estimates do not establish the centered Cayley energy (K−1)^4/p + O(K^(2+o(1))) in the sparse/intermediate pointwise regime.
- BGS-INFO-001: OPEN. The full moment-class minimax transition as physical Gaussian-channel noise vanishes remains unresolved; fixed-noise/binary-pair results are not sufficient.
- BGS-RES-003: OPEN. Generic positivity/Fourier-line classes do not resolve the nonlinear analytic coboundary problem for arbitrary nonconstant real-analytic observables.
- BGS-TRACE-005: OPEN. Signed weighted full-spectrum fixed-order Heisenberg-scale joint-trace cancellation at every compact Fourier bandwidth remains unproved; modulus is outside the complete sum. Sufficient mixed-resolvent implications are not asserted equivalent unconditionally. TraceStatement.lean provides a statement only.

These are status-only re-reviews, not PASS proofs of open assertions. No new state or theorem closure follows.

## BGS-FORMAL-001

The historical direct-source hash `2028331f972c03cc7d61635f701ca1c10d9e375ca7796a5fab1b29d33f0f6bef` matches Git commit `5ee419768bbe3e71a08752d9b49efa062892b139` for `formalization/README.md` (it does not equal the earlier receipt-base README bytes; the stored snapshot is a later already-refreshed source). Current SHA-256 is `90463acbf02ecdc42c92f92336810e7da2772b6ee561eaecfafb41a51630fa36`. The diff consists only of 136 inserted lines: 80 after the title and 56 near the later finite-certificate documentation. All 822 previously snapshotted lines survive unchanged/in order.

The additions explicitly frame the described Lean modules as finite/constituent gates, not whole analytic or full BGS proofs. Historical CI job 160697419577 at `91d25a6b...` remains evidence for that particular head and pinned environment only; the documented 29+39 module/8,776 Lake job/589 declaration axiom census figures are historical and not current. Prior exact-head CI receipts likewise apply only to their cited trees. New local TRACE307 and TRACE223/225 module entries explicitly state exact-head build pending; they are scoped scalar/norm constituents and do not certify raw numerical input, Arb/BLAS, spectral contours, or full sign tables. No current Lean compilation or new axiom census was performed here.

Source-only inventory: main has 641 direct imports and 688 .lean files below formalization/Bgs; integrated inspection has 653 unique direct imports and 700 .lean files below that same directory. Counts can change with further integration and are not proof/declaration counts. The original historic FORMAL-001 contract survives; only documentary drift has been reviewed, and exact integrated-head Lean CI is still required.

## Preservation comparison

The registry has 1,589 baseline, 1,795 main, and 1,817 integrated claims. All 206 IDs added on main since baseline have exactly identical parsed JSON records in the integrated version (206/206). No main claim ID was removed. The only modifications to existing main claim records are 28 explicitly reviewed historical legacy IDs: TRACE-106, 173, 204, 208, 212, 223, 224, 225, 236, 254, 290, 295, 307, 311, 323, 326, 327, 335, 340, 370, 374, 393, 700, 703, 704, 705, 707, 708. The 22 additional IDs are the previously absent TRACE-1526–1547.

Disposition: source drift is explained by additive document changes in both files; the four open contracts and original historical formalization scope are preserved. Store this review as supplemental evidence before updating direct-source review hashes; do not pretend it is a fresh end-to-end Lean build, mathematics proof, or full re-review of every listed module.
