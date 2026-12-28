# Cycle 5 — actual historical declaration evidence, not a file-link count

Evidence: archived #602 formalization run 52219979657, job 161483616250,
tested PR head e64aee05132ff07b22a37e147d5c731850d3122d, tested merge
2207da1da37e4c7332f1cc59d2aee68c8d0bdd21, tree
610b03216deae8167e93b95b10e27da67d2d608f. The archived exact log says
Build completed successfully (9409 jobs), 703 project modules. It is
not a receipt for newer #603/#604 or a new compilation.

Reproduction: python build_receipt.py --root /path/to/BGS --check,
python -O build_receipt.py --root /path/to/BGS --check, then
python negative_controls.py --root /path/to/BGS. No checkout edits.
Checks reconstruct immutable head source bytes, primary scientific source
and claim contract hashes, exact historical head/merge tree and compressed
job log integrity, module build line and individual declaration disclosure.
Negative controls reject forged name, source hash, and disclosure. An exact
prior receipt is evidence, not permission to pretend unmapped mathematical
results are fully formalized.

## Cycle 3 confirmation
12 claims / 28 declaration link occurrences / 27 distinct names; 12 modules.
All sources, scientific source hashes and claim contracts match the tested
snapshot. 26 theorem-link occurrences (25 distinct theorem names) have an
individual matching axiom disclosure in the exact log; 2 TRACE005 Prop
definitions were built, have no exact individual axiom print, and are not
proofs. The raw print vocabulary is [propext, Classical.choice, Quot.sound]
on 23 theorem-link occurrences and [propext, choice, Quot.sound] on 3.
The shorter printed spelling is preserved rather than normalized silently.
No native-decide or sorryAx disclosure among these exact selected names.
This says nothing about unprinted theorem dependencies elsewhere.

## Additional named mapping
10 more old claims, 32 declaration links, 21 exact printed theorem links,
4 built theorem names without individual print, 7 built Prop definitions.
* TRACE1004 and FM022 are unlinked; no direct named formal theorem identified.
* FM021 is unlinked despite an explicit statement-only, built Fm021Statement
  module: six project-result Props and one OPEN pair-target Prop. All seven
  currently have no exact individual print in #602. This is an underreporting
  of statement coverage, not a proof gap falsely closed. Register a separate
  typed non-proof reference; do NOT add a blanket proved formalization bit.
* TRACE002/003 finite weighted cycle and discrepancy/triangle inequalities
  are exact. Full Schwartz Fourier identity and expected asymptotic limit
  are not formalized.
* TRACE010 (global absolute discrepancy obstruction): exact scalar 1/1024
  constant guard, not the cubic/higher-order asymptotic proof.
* TRACE014: clock alternant sign/zero ratio and denominator, character
  arithmetic, dimensions and lattice count exact; Weyl representation
  theory and conjugacy moment-channel induced norm not proved.
* TRACE081: exact flat tensor, phase-perturbed flatness/reversal, trace and
  resonance bounds; generic simple-spectrum selection and spacing/local
  process conclusions not formalized.
* FM009: exact necessary trace-cube vanishing given transpose/conjugation
  hypotheses, plus cat cube determinant and modulus unit. All four
  declaration names built, **no individual axiom print in this log**.
  Actual nonvanishing cyclotomic proof, N=7 exception and standalone
  fixed-tau algebraic antiunitary conclusion are separate.
* TRACE082: abstract idempotent block recurrence and exact HS plateau
  attainment for unitary finite matrices. This is a substantive genuine
  formal theorem with individual prints, not a scalar fixture. Analytic
  Schur inverse and comparator/local law still separate.

No false/misbound theorem name or source hash among the checked links;
the findings are incomplete proof coverage and one missing non-proof
statement reference. A source-level exact proposition equivalence was
not established for all associated scientific claims. Keep these
classifications rather than reduce them to a single Lean=yes field.
