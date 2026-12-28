# Fourth scientific and editorial review — 28 December 2026

This dated supplement continues the scoped proof audits; no native BGS
limit, unresolved hypothesis, or whole-theorem Lean proof is asserted.

## Mathematical and editorial corrections

- The illustrative choice $r=⌊N^γ⌋$ in
  TRACE1790 and its TRACE1791 Wasserstein companion requires
  $0<γ<1/6$, not merely $γ<1/6$, because the premises include
  $r→∞$. The theorem and registry premises were already correct.
  The two source revisions and earlier SHA-256 values are preserved in
  [the TRACE1790 record](trace1790_scope_reconciliation.json) and
  [the TRACE1791 companion record](trace1791_companion_scope_reconciliation.json).
  The latter also distinguishes mathematical expectation from the exponential
  comparison variable.
- The two neighbouring sections 258 and 261 were re-typeset from the actual
  Markdown mathematical sources: 290 inline expression groups, with all 25
  displayed formulas, labels and scientific conditions preserved. Historical
  source hashes remain in comments, with proof-source links in the reading
  text. The 3,211-page [three-pass build](manuscript_build.json) has no forbidden
  warnings and unchanged inputs; exact PDF SHA-256
  `c66e57490eabdcd31093c826a7fe2b450839a562d356c4db85a93483bc5fe399`.
  Pages 2282–2283 and 2292–2293 were rendered and visually inspected.
- A [partition-trace bridge](partition_bridge_review.md) is proposed in Lean
  at orders two and three: the actual `TraceStatement.DU` equals the general
  `distinctSum` assuming explicit representation of the matrix traces by
  the phase list. The separate Gaussian-integer replay checked all 51,150
  finite cases in normal and optimized Python. The new Lean module is a proof
  draft pending exact compiler confirmation, not evidence of spectral
  representation, arbitrary-order closure or BGS.

## External and dependency review

The [five-primary-source review](external/review.md) and
[remaining original application-gap review](external_remaining/review.md)
document the precise imported statements and their project-side assumptions.
The [19-entry original census](external_remaining/census.json) is now fully
accounted for across four dated supplements. This is not a claim that every
registered source was read in its exact printed edition or that every theorem
was proved internally: the Iwaniec–Kowalski exact registered locator remains
unavailable (the sufficient Davenport alternative was checked), the
Bourgade–Huang model-specific hypothesis remains open, and TRACE361 remains
verification-pending. The earlier metadata cache is preserved; the new cache
carries the scoped application dispositions without altering the accepted
registry identity fields.

All 20 direct dependencies from proved claims to nonproved claims were
reconciled against the prior mathematical status audit. The
[reviewed edge ledger](../../reviewed_nonproved_dependencies.json) separates
definitions, context, discharged premises and proved constituents. A new
scientific-registry guard and negative tests require exact explicit
adjudication of such edges; they do not prove the asserted justification.
The research-snapshot workflow additionally hashes HEAD and refs metadata
alongside its source bundle and index. The computation workflow outer timeout is raised from 90 to 150 minutes to accommodate the full verifier suite on slower runners; per-check budgets, commands and failure conditions are unchanged.

The [external guard](external/guard.py) reproduces the fresh finite-interface
checks; the [source-hash verifier](verify_external_review.py) checks the
frozen project-input identity, not external mathematical applicability.
No cascading defect was established in this scoped review.
