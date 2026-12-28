# Fifth scientific and editorial review — 28 December 2026

This supplement records scoped mathematical, editorial, formalization and
reproducibility work. It does not assert closure of the native BGS target.

## Mathematical statement and manuscript reconciliation

* [TRACE1792](trace1792_scope_reconciliation.json): the zero clock is excluded
  explicitly from the native noninvariance consequence and its provenance
  statement (at zero, the adjoint is the identity). The algebraic parameter is
  real and nonzero. The registered theorem already had these premises; its
  proof is unchanged. The fixed-dimension dephased intensity result remains
  distinct from coherent time powers and a uniform spectral mixing bound.
* [TRACE1793](trace1793_scope_reconciliation.json): the family cardinality
  includes the distinguished original. The mixed relative-phase claim selects
  distinct other members and never includes a second copy of the original.
  A nonconstant charge product has degree at least N over the phase-torus
  coefficient field; only its physical specialization is not an algebraic
  number. The late-clock law keeps N fixed before integer Cesàro averaging.
* [TRACE1794](trace1794_scope_reconciliation.json): the induction from a tile
  of size Q counts 41Q distinct eigenvalues, not the terminal N at an
  intermediate level. The unitary projective phase-law parameter is real and
  algebraic. Neither correction changes the field-distinction proof.

The first two manuscript sections (262–263) have undergone targeted scope
editing and complete conversion of the second section's raw formula blocks:
22 existing displays in §262 are unchanged; 225 inline expressions and 11
formerly verbatim formula blocks in §263 are set in proper TeX with exact
printed equation tags. The narrow third-section edits address the two
mathematical qualifiers noted above. Source path/hash history is preserved.
The original proofs and theorem scope are not replaced with summaries.

## Exact historical Lean evidence

The [declaration-level review](lean_declarations/review.md) and its
[machine-readable receipt](lean_declarations/declaration_receipt.json) are
bound to the actual archived successful #602 Lean job and old exact tree,
not the new branch. Across 22 claim mappings they identify 60 named link
occurrences: 47 exact individual axiom prints, four named theorems from the
built source without individual axiom prints, and nine statement definitions.
The two routines reconstruct the receipt in normal and optimized Python and
reject forged declaration names, source hashes and axiom disclosures. The
FM-021 results remain explicitly statement-only. No whole-claim proof status
is upgraded from a file link or a compiler log.

## Registry and reproducibility

Registered path validation now rejects absolute paths, traversal, backslash
and noncanonical aliases, including symlinks, while preserving the explicit
build-artifact exemption and existing canonical directory paths. The focused
negative-control test is under `computations/maintenance/tests/test_registry_paths.py`.
The historical source/hash and coverage verifier still accounts for 1,817
claims (1,770 scoped reviews, two partial, 45 status-only, no unreviewed claims
at this snapshot). This is not a census of fully formalized proofs.

No cascading mathematical failure was identified in the checked material.

The [independent light replay audit](replay_lane/review.md) exercised 25
historically registered scripts from nine claims, including 13 previously
outside automatic discovery (seven finite and six archived scalar). The
[optional pinned recipe](replay_lane/optional-reproduce.md) restores the missing
Flint dependency and selects Python arithmetic for SymPy to avoid a reproduced
backend ordering failure; explicit Arb computations still use Flint. Both
initial failures, exact script hashes, final all-pass output, dependency hashes
and unchanged-source verification are retained. The final repaired selector
rejects a mixed valid/unknown or status-only request instead of silently ignoring
it. All 25 replays passed in 76.934 seconds with the repaired launcher; the
original launcher passed the same selection in 65.488 seconds with the corrected
environment. No mandatory CI check, sealed science script, or proof status was
relaxed; dense raw production was not rerun.

The [three-pass manuscript build](manuscript_build.json) has 3,211 pages,
no forbidden reference or overflow warnings, and exact PDF SHA-256
`edc272501759cb380159664a9e3fe79f6f2a086d81eea0ddba6459b25d9809d2`.
Sampled pages 2293, 2296, 2300, 2302, 2304 and 2307 were visually checked.
Section 264 still contains raw notation blocks that require full typography
review in the next cycle, independently of the already corrected two scope
phrases. The PDF parts reconstruct byte-for-byte to the recorded digest.
