# Cycle 3 — semantic Lean proof coverage, historical high-centrality statements

Immutable base ed4fa845d001aa4544bfd17ae31258e7d6db4a27. Reproduce with
`python build_mapping.py` using checked-out Git object (script reads git show,
not mutable files). constituent_mapping.json records 12 registered claims,
28 exact declaration links, fully qualified names, verbatim declaration
statements, line numbers, SHA256 of primary source and Lean source, and
canonical sorted JSON claim-contract hash. Every direct declaration source
belongs to its claim's recorded formalization list. This is a source-level
semantic comparison, not an additional compile receipt. PR603 is outside
this immutable snapshot and no edits were made.

## Key findings

| Claim | Strongest exact Lean content | Material gap relative to claim |
|---|---|---|
| TRACE001 | general arbitrary-order permutation-cycle factorial trace identity, finite weighted signed contraction | exact equivalence to partition-form TraceStatement.DU; infinite Fourier reconstruction |
| TRACE005 | historic all-odd full-hierarchy and smooth b_* target Prop definitions | no theorem; current squared-tent target separately formulated as OPEN in PR603 |
| TRACE006 | proper finite Poisson cluster lower bound given group closeness; exact factorization and vanishing outside multiples of K | geometric grouping and uniform Heisenberg-window counterexample asymptotics |
| TRACE007 | universal finite Abel lower bound on arbitrary labelled phases, attained by clock (transitive AbelPoisson.abelL_clock) | no native matrix-eigenvalue interface; otherwise complete finite-phase claim |
| TRACE008 | exact even-dimensional Gram match, exact two-gon Abel value and non-CUE comparison | main odd-dimensional construction, nonzero trace for all m, local occupancy, convergence of gap law |
| TRACE070 | harmonic sum bound and below-singularity log domination | full CUE/CSE L² convergence, variance, all-time/above-singularity estimates |
| TRACE074 | exact prescribed unitary row/column construction, P²=1/b kernel, full deterministic positive companion (singular matrix norm) | probabilistic Haar residual completion and simultaneous asymptotic norm/max entry bounds |
| TRACE091 | full finite radial Hardy decomposition + equality iff clock | logarithmic derivative Abel H² remainder, not merely scalar positivity |
| TRACE092 | exact finite Abel excess decomposition in trig kernels + equality iff clock | periodized real-space kernel correspondence, stationary coupling bound and sharpness |
| TRACE1600 | tooth_square_bound exact scalar expression | full actual N=41³³ transport and Palm estimates |
| TRACE1606 | norm-square telescope and exact equality for monotone norm chain | genuine unitary/projection monitor, full invariant kernel and algebraic phase |
| TRACE1612 | elementary norm-square telescope | genuine first-detection HS formula, cyclicity and required survival moment |

No mathematical contradiction established in these declarations. Several linked
modules already explicitly disclaim full coverage; the misleading impression
arises from coarse registry links and not necessarily from their author.
TRACE007 is important positive evidence: substantive spectral theorem, not a
tiny finite arithmetic guard. TRACE074 and TRACE091 similarly contain substantial
complete constituents.

## Recommended next compiler cycles (precise interfaces, no proposed hidden axioms)

1. Highest priority TRACE001/005. Generalize partition formula to arbitrary
   phase list; prove exact formula
   `theorem du_eq_distinctSum {N k : ℕ} (x : Fin N → ℝ) (m : Fin k → ℤ)
   (htrace : ∀ s : ℤ, Bgs.TraceStatement.ptr N s = Bgs.Mathlib.traceZ x s) :
   Bgs.TraceStatement.DU N k m = Bgs.Mathlib.distinctSum x m`.
   This makes the existing cycle theorem applicable to the actual *partition*
   definition only under explicit trace representation hypothesis. The new
   finite permutation proof step is grouping permutations by cycle partition;
   each block contributes (|B|-1)! cycles and sign (-1)^(|B|-1). Start k=2
   and k=3 with exact partition enumeration, then all k. Separate later
   theorem for trace representation via native UN unitarity and spectral
   diagonalization; no claim of open target.
2. TRACE092: identify trigonometric and periodized real-space kernels exactly:
   for N≥1,s>0, u∈ℝ,
   Hfun N s (2πu/N) = N * ∑' ℓ:ℤ, q_s(u+ℓN),
   where q_s defined with continuous sinc at 0 by source Section 1.
   Check normalization against δ formula first; prove absolute summability of
   q_s and exact Fourier coefficients. Also prove gc(N,s,m)=Hhat_s(m/N)
   for integer m. This connects already formalized finite decomposition to
   source formula without claiming stationary coupling. Subsequent stationary
   rigidity requires substantial probability and counting-process infrastructure.
3. TRACE091: define analytic remainder using secular log derivative,
   F_r(z) = (z/N) q_r'(z)/q_r(z), q_r(z)=p(rz), y=r^N, inner B_r. First prove
   finite H² circle-average orthogonality with p_r nonvanishing for 0<r<1
   and |λ_j|=1, then trace Parseval identification. Goal source equality (9)
   with `abelL x s` = clock + circleAverage norm-square remainder.
   This is not the already-proved radial ratio formula.
4. TRACE070: fill above-singularity harmonic bound (N<n<2N; d=n-N)
   before stationary or integrated convergence. Form-factor curve L² theorem
   needs explicit finite annealed quantities and mean-square probabilistic
   assumptions, not just log integrability.

Recommendation: add one declaration-scope manifest row per exact proposition,
not one blanket verified bit per claim ID, and separately store compiled head,
environment axiom disclosure and source-closure digest. A source-level mapping
does not certify fresh compilation. For TRACE1606/1612 scalar telescoping remains
an illustration of operator proof arithmetic, not a native operator proof.
