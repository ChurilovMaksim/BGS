# Scientific, editorial and reproducibility review — 28 December 2026

This is a review of the frozen historical reconciliation cut (1,817 registered
claims; source tree `610b03216deae8167e93b95b10e27da67d2d608f`) and its
reader-facing and verification surfaces. It supplements the
[historical proof audit](../legacy_historical_audit_20261228.md). No registry
claim is promoted, and no new native fixed-map asymptotic is asserted.

## Corrected defects

- The English and Russian reader guides now use the periodized circular pair
  functional with an explicit Fourier convention. The Haar power-trace
  second moment at zero is $N^2$, not zero. The public README formula is
  stated for positive integral powers.
- The living manuscript distinguishes weak Sine₂ convergence, the canonical
  quadratic test, and the all-order sufficient trace route. The weak law
  implies a one-sided lower bound; equality requires uniform integrability of
  the filtered energy. A persistent positive excess is not by itself a
  refutation of weak convergence. The two selected negative contributions
  from different decompositions are not additive. The exact Weyl symbol,
  characteristic and sign conventions are made explicit.
- The manuscript's TRACE173 section now includes the fresh 93-interval,
  372-subcase reproduction and its conservative directed constants, retaining
  the original computer-assisted arithmetic assumptions.
- Twelve omitted direct proof-source receipts (seven claim IDs, nine distinct
  files) have been independently reviewed and hash-bound. The
  [review and digest map](../legacy_direct_source_review_20261228/review.md)
  record the imports and their actual scope. The historical-coverage check
  now detects missing required direct sources as well as edited bytes;
  existing reviewed claims must pass the freshness gate, while newly
  added unreviewed IDs are reported separately.
- Lean source-link validation now checks canonical files in the active import
  closure. The results view distinguishes a linked source from a named
  constituent or a complete proof. The
  [scope reconciliation](formalization_readme_reconciliation.json) ties the
  updated README to the passed exact-source Lean CI job; it is not a new
  full-mechanization certificate.
- Five external theorem applications (Bourgain–Gamburd, Gross–Audenaert–Eisert, Bilu–Hanrot–Voutier, Carmichael and Dirichlet) were independently rechecked in their precise scopes. The [external review](external_dependency_review/review.md) gives primary source locators, assumptions, project mappings, and one explicit source-format limitation. The [replay discovery review](external_dependency_review/replay_review.md) classifies 36 non-discovered scripts without treating unexecuted or archival redecisions as fresh computation.
- In the second editorial pass, 146 integration-only notices were moved to source comments and 29 expression groups were typeset from the actual mathematical sources. The [formula change log](formula_changes.tsv) and [provenance notice log](workflow_changes.tsv) preserve exact before/after text; no theorem statement was intentionally weakened.
- The [link reconciliation](link_reconciliation.json) records six corrected
  proof-source hyperlinks and both old and new SHA-256 digests. The proof
  text and claims are unchanged. Historical byte-pinned sources were not
  rewritten. Eight obsolete reproduction paths were fixed separately.

## Validation of this editorial cut

The three-pass LaTeX build [manifest](manuscript_build.json) records 3,211
pages, unchanged inputs, no forbidden warnings, and the exact PDF digest
`840ce59a273f0b2c42c519122719540aba48efcf26d3140ee88d790ba30f3caa`.
The two byte parts reconstruct the PDF exactly. Visual samples of the changed
front matter, diagrams, TRACE173, conclusion and three proof areas were
rendered and inspected; this is not an all-page visual clearance.
Repository structure, scoped audit freshness, registry, generated views,
bibliographic mutation controls, historical Wave2/Wave3 and frozen packet
checks passed locally. The new Lean module is a draft pending compilation;
its [review](canonical_band_lean_review.md) explicitly separates the
open target and auxiliary scalar calculus.

## Remaining editorial and verification work

The living manuscript is an extensive cumulative research corpus, not yet
a journal-ready self-contained presentation. Its numbered sources are
preserved; structural navigation, malformed rendered formulas, workflow-only
prose and candidate-paper dependencies require further careful review.
The standalone reader edition is a separate dated artifact, not the current
living manuscript. The two partial historical reviews (TRACE307's missing
authenticated historical witness and TRACE1866's unproved native premise)
remain partial. Source-identity checks alone do not establish applicability of
external mathematical theorems.

No cascading mathematical defect was established in this editorial pass.
That finding is scoped to the checks performed, and is not an external
referee's endorsement or a solution of BGS.
