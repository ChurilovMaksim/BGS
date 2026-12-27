# Author finite and narrow Lean receipt for arbitrary integral affine-factor regularity

Exact revised proof SHA256 `ac64f57fd8b00bcff29ae686fc89b5ad399232ef119f3125e80aa2101c4307fb`. Original SHA256 `eedd0d821e31b4600bc91f0cce234e3ad864641de38610d31c44b36218a98d8d` is retained in the draft history; revised introductory attribution/caption/scope are the only three changed passages, expressly crediting the concurrent signed-sum lower law f519230e. Mathematical §§1–5 unchanged.

Exact verifier `gibbs-integral-affine-factor-conditional-regularity-replay.py` SHA256 `eeb37d64cae2d789f4ca7a050c9d7446ac78da41e2afabb82596981f190879dd`. Normal execution PASS:
- 5,152 nonzero exact Q(√2) quadratic-norm coordinates.
- 3,330 exact rounded two-ended height-M net constructions (center errors ≤5/4 λ^-n and integer height ≤4λ^n in the actual L frame); no floating inequalities in these predicates.
- 108 integral projected-rank vertical tuples with exact AV=0 and B-image equality, including dependent factor rows and inactive source rows.
- 800 finite component and mass-budget checks for nonprimitive A=(2,2), exact component-preserving shifts, B selecting or collapsing components, and a deliberately absent component. This checks only finite arithmetic, not existence of an actual Gibbs conditional with one component absent.

The verifier rejects optimized execution at the early guard under all three invocations `python -O`, `python -OO`, `PYTHONOPTIMIZE=1 python`; separate runs all returned nonzero with the expected RuntimeError.

Lean 4.33.1 Std-only `GibbsIntegralAffineFactorFinite.lean` SHA256 `ddaee7f6394157165ee08e4f15c43366f829b576489226ec8bf75648a2e91364` compiled PASS eight declarations: quadraticNorm, affineKernelTwoComponents, restrictedRowsThree, rankTwoProjection, disconnectedSix, verticalPreservesSix, finiteNormNonzero, actualOscMargin. No sorry or sorryAx; four finite decide declarations no axioms, others only standard propext, Classical.choice, Quot.sound as reported by #print axioms. The kernel intentionally covers narrow exact integral matrix identities, finite component guards, Pell norm and cleared exponent margin, not Gibbs comparison, disintegration, covering theorem, or semiclassical operators.

Independent analytical receipts separately bind the final revised mathematical hash. This author finite/Lean receipt is not a full analytical formalization, ordinary CI remains required on exact integrated versions.
