# Exact arithmetic controls for spectral recovery and first-window rigidity

Three claims are reviewed separately: the [sharp finite observation theorem](../../../../mathematics/fixed-map/sharp_finite_form_factor_recovery.md), [arithmetic rank transfer](../../../../mathematics/fixed-map/frozen_transcendence_rank_transfer.md), and [positive-time intensity rigidity](../../../../mathematics/fixed-map/frozen_heisenberg_polynomial_rigidity.md). They make exact algebraic statements, not numerical proximity or stochastic claims.

From repository root, actually executed:

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -O computations/verification/replay_form_factor_freedom.py
python -O computations/verification/kick_kronecker_20261210/frozen_kick_fourth_rank.py
python -O computations/verification/replay_heisenberg_degree_separation.py
python -O computations/verification/phase_recovery_independent_replay.py
~~~

The main replay checks exact rational complex and intensity Jacobians on 255 and 98 small lists, 350 synthetic prefix ranks, 800 determinant reductions, 105 mixed-radix sharpness tables, 612 finite-field Vandermonde tests, 952 bad-characteristic controls, and 20 independent Gröbner/trace-fiber length calculations. The fourth-moment formula has 72 separate literal Weyl-vs-Laurent finite-field reconstructions. The Heisenberg degree-packing replay covers 13 primitive binary extension setups and 2,125 distinct exact weighted degrees. These tests are arithmetic checks, not numerical evidence for transcendence or the limiting statistics.

The [separate red-team packet](independent-scope.md) gives exhaustive cyclic root-of-unity coverage, a genuinely homometric negative control, and good/bad residue characteristic checks. It independently supports the normalized support and valuation mechanisms.

Lean 4.33.1 with pinned Mathlib compiled both FormFactorWindowKernel and HeisenbergDegreeSeparation. See lean.txt for printed axioms. The modules check the shifted Vandermonde lemma, extreme support budget, good-characteristic multiplicity, mixed-radix coverage and strict clock digit separation. They do not prove the projective incidence, Hilbert polynomial degree, transcendence, algebraic norm packing, or a statistical limit.

The underlying Frobenius finite inputs are those of TRACE-378; a separate raw modular reread rechecked all 105 witness roles. No extrapolation of the full Galois groups beyond the 43 existing certified dimensions is made.
