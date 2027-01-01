# A Heisenberg-scale escape from every polynomial-dimensional compact Lie normalizer on the actual opposite fibres

**Scope.** This is an *unconditional exclusion for specified physical holonomy tests* at every actual base on the literal tower. It removes irreducibility, semisimplicity, multiplicity, connectedness of the normalizer, and any prior choice of an exceptional physical block from the **model being tested**. It covers the actual coupled pair and arbitrary graph or subdirect Lie models. It is not a rounding theorem from a nearly invariant linear space or diffuse covariance, nor an o(N) paired rank bound, native Half, J₂, or cold universality. It improves a normalized tracial Hilbert–Schmidt obstruction, not the existing operator-norm estimates.

## 1. Statement

Use U(N) representatives for true winding tests H at base x (phases are immaterial), with squared distance `||U−V||²₂,N=Tr((U−V)*(U−V))/N`. For a real matrix Lie subalgebra h of u(N), put `D_h(g)=inf_{u h u*=h} ||g−u||²₂,N`. The Lie subalgebra may act reducibly, include central directions, have arbitrary multiplicity, or be presented as the Lie algebra of a group with disconnected full normalizer. Center phases in the nearest representative are free. We do not restrict h to algebraic subgroups or choose bases for its summands in advance.

For every fixed 0<δ<1 there exist η=η(δ)>0 and a base-independent law ν_N of the specified true single-fibre winding tests, of polynomial label height and bounded/logarithmic word length, such that at **every** true base x and all sufficiently large N=41ⁿ,

    inf_{N^δ≤dim_R h≤N^(2−δ)} E_{g~ν_N(x)} D_h(g) ≥ N^(−1+η).       (1)

The algebra and its physical chart may be chosen adversarially at each x and N. The law is an equal positive mixture of four existing probes: the physical one-copy gap law, the actual all-observable Lie dispersion law, the single anchor H_(e₂), and H_(m e₁) for m uniform over integer clocks in [N^β,2N^β]. Here β is fixed small depending on δ only; no test in the mixture depends on h. This is a fixed-base library of actual holonomies/true words, not the assertion that these probes are the unweighted time evolution.

On the opposite pair take a true paired label word simultaneously at (x,−x), giving (g₊,g₋) with opposite underlying labels. Mix the preceding base-independent word law and its simultaneous letterwise sign reversal with equal weights, preserving the chronological word order, including inverses if a tested word has them. Each physical coordinate marginal thus contains the required single-fibre test with mass at least 1/2, but the two coordinates are **not independently sampled**. For any real joint Lie subalgebra l⊂u(N)⊕u(N), let D_l(g₊,g₋) be the infimum of the sum of the two squared normalized physical distances over **pairs** (u,v) whose componentwise adjoints normalize l. For 0<δ<1, with parameters of (1) chosen at δ/2 and η possibly decreased,

    inf_{N^δ≤dim_R l≤N^(2−δ)} E D_l(g₊,g₋) ≥ N^(−1+η).             (2)

The fixed label mixture can be added with fixed positive mass to the common frame test library in the singular-rank failure implication (a3368034 §§1–3); no alteration of the return clock, inversion of a single marginal, or independence ansatz occurs.

## 2. Pinned native and linear-algebra inputs

* The all-base one-body design at SHA256 `8218c52235811d45a98bdce12dd9e6c33b7fd6f2803f9511824b055b3fd4afd1`, maintained `mathematics/fixed-map/all_base_design.md`, supplies a fixed contraction q<1 on traceless physical HS matrices (using the indicated word law). Consequently, for a projection P with normalized rank p, the genuine law has E||gPg*−P||²₂,N ≥2(1−q)p(1−p) by expanding the square on P−pI.
* Maintained `mathematics/fixed-map/full_lie_dispersion.md`, SHA256 `76a0c93fb123ef7d31dfb16a00748545a330b7726877b325a805dca65e8768b0`, gives one cut-independent true label law, uniformly at every base, with `E||[A,gAg*]||²₂,N ≥ κ_N||A||₂,N⁴` for every traceless Hermitian A, κ_N≥N^−o(1). This is not inferred just from the first design.
* Recovered Dirac `record/checkpoints/dirac-20270101/turn-1947/root_bott/native_all_semisimple_irreducible_polynomial_tangent_normalizer_escape.md`, Git blob `92fd117324d16a34fe34e9a319d4199f2d84231d`, SHA256 `1ba5e9b4839daf81fede69b73d8655ff3d50a6ea40ec26ed7f2a539ab09c2ede`, §§1–4, excludes one fixed chart with a dominant block of dimension **D=N−b**, b≤N^σ, carrying an irreducible nonzero compact connected semisimple Lie image of dimension in [N^δ',N^(2−δ')], arbitrary unitary action on the exceptional b-block, and approximations in the **original N-dimensional normalized metric** to the anchor and a positive fraction of the clocks at squared error N^(−1+σ). More sharply, under an accurate anchor, at most O(N^(2σ+o(1))) clocks succeed. Use its allowed 0<β<min(δ'/20,.01) sufficiently small and 0<σ<β/20. Its actual amplified index is still taken on full dimension N: eq. (3) there explicitly gives |t_m−(v k₁+u k₂)|≤C(b+Nρ_N²). We invoke the stated result, including that b allowance, not a fictional winding problem at dimension D. Its tracial-error, anchor and determinant hypotheses are not replaced by operator-norm-only approximation. The original source is a recovered research theorem; our scope inherits its hypotheses and proof status.
* For clarity, the standard structural facts below can be obtained by completely reducing the unitary representation of the compact matrix Lie algebra, grouping equivalent irreducibles, and applying the matrix density theorem to each isotypic component. See Etingof et al., *Introduction to Representation Theory*, §§3.2 and 3.5, authors' edition https://math.mit.edu/~etingof/representationtheorybook.pdf. Equivalently use finite-dimensional C*-algebra Wedderburn decomposition. No classification of reducible models is used here.

## 3. Central permutation obstruction, with a robust small-exception estimate

Fix δ'=δ/3, a permitted β, and e.g. σ=β/40, η₀=β/200. Suppose E_ν D_h≤N^(−1+η₀). The normalizer is closed and compact, so nearest matrices exist (or choose measurably up to arbitrarily small additive error). Each of the four component expectations is at most 4N^(−1+η₀). Let A=C*(I,h) act on the original physical Hilbert space. Its distinct minimal central projections P_i give a decomposition

    A = ⊕_i (M_{d_i}⊗I_{k_i}),        rank P_i=d_i k_i.

Every model normalizer preserves A and permutes these *central* blocks with equal physical rank. Individual irreducible copies inside a multiplicity space need not be preserved. In particular P and uPu* commute for every sum P of these central projections, even when u permutes different blocks.

If all ranks ≤N/2, greedily add entire central projections up to first attaining N/4; the rank is between N/4 and 3N/4. Put p=tr_N P and A₀=P−pI. Then ||A₀||²₂,N=p(1−p)≥3/16. For true g and any model u,

    ||[A₀,gA₀g*]||₂,N = ||[P,gPg*−uPu*]||₂,N ≤4||g−u||₂,N.

The dispersion component forces its mean square to be ≥κ_N(3/16)², contradicting the assumed polynomially small mean squared distance. This does not assume the permuted central projections are separately almost invariant.

Otherwise one P_* has rank >N/2; it is unique, so every normalizer fixes P_* exactly. Put b=N−rank P_*. The true one-copy component and the same nearest matrices give

    2(1−q)(b/N)(1−b/N)
        ≤ E||gP_*g*−P_*||²₂,N ≤4E D_h(g) ≤16N^(−1+η₀).

Thus **b≤C N^η₀≤N^σ**, without applying a dispersion estimate to a rare, high-operator-norm normalized cut. The use of two distinct physical tests is essential here. Both bounds are uniform over all base-dependent h.

## 4. Irreducible semisimple enlargement, on the full physical problem

On the giant block write P_*H=C^d⊗C^k, D=dk=N−b. The restricted Lie algebra has form a⊗I_k, with a⊂u(d) irreducible; this follows from C*(I,a)=M_d. Every operator in h preserves both P_*H and its complement. Therefore the restriction kernel in h has dimension ≤b². The center of a has real dimension ≤1 by Schur. In a compact matrix Lie algebra the invariant positive trace form identifies the orthogonal complement of [a,a] with its center; in particular a'= [a,a] is compact semisimple, dim a'≥dim h−b²−1, and its representation on C^d is still irreducible (the omitted center acts by scalars). For all sufficiently large N,

    dim a' ≥ N^δ/2,       d² ≥ N^δ/2,        k² ≤ 2 N^(2−δ).

Here 2η₀<δ ensures b² is negligible. Any unitary model normalizer on the giant takes M_d⊗I into itself. Its automorphism of M_d is inner: transport matrix units, conjugate back by a unitary on C^d, and the remaining unitary belongs to I⊗M_k. Thus each model unitary on the giant factors as U_d⊗U_k and preserves a'⊗I and also I⊗su(k). (Alternatively the latter is the derived algebra of the commutant.) Define the **same enlarged algebra for all labels**

    s=(a'⊗I_k) ⊕ (I_d⊗su(k)),

with su(1)=0. It is semisimple, integrates to a compact connected image, and acts irreducibly on C^d⊗C^k. For example its commutant is scalars since a' acts irreducibly on d and su(k) on k. Its dimension lies in

    [N^δ/2, N^(2−δ)+2N^(2−δ)] ⊂ [N^δ',N^(2−δ')].

The full original model normalizer is inside the enlarged chart: it fixes the D-block, normalizes s there, and has unconstrained action on b. Hence all *nearest full-N model matrices* used above qualify unchanged as approximants for the Dirac theorem; we never compress any actual physical g, delete or divide a determinant phase, replace N by dk in a flux, or require N−b to be a power of 41. The anchor error is ≤4N^(−1+η₀)≤N^(−1+σ). Markov for the clock component gives failing fraction ≤4N^(η₀−σ)=o(1) at squared threshold N^(−1+σ). The cited amplified-flux conclusion instead allows only O(N^(2σ+o(1))) successful clocks out of Θ(N^β). This is a contradiction since 2σ<β. It proves (1), with η=η₀ (or any smaller positive constant).

For (2) put h_j=pr_j l. These are compact matrix Lie algebras and dim l≤dim h₁+dim h₂; some h_j has dimension ≥N^δ/2, while neither exceeds N^(2−δ). Apply (1) with δ/2. Every true joint normalizing pair projects to a normalizer of each h_j, so D_l≥D_{h_j} pointwise in its jth coordinate. Opposite-label symmetrization preserves at least half the required genuine marginal. This proves E D_l≥(1/2)N^(−1+η(δ/2)), absorbing 1/2 by lowering η. No Lie-Goursat assumption is needed.

## 5. What this establishes, and what it does not

The reduction uses native dispersion specifically against commuting *permuted central blocks*, then separate true one-copy expansion for the unique rare exceptional block, then an exact semisimple enlargement by the whole multiplicity commutant. The comparison source excluded irreducible semisimple dominant models; here no such physical hypothesis is assumed for h or l. The obstruction is genuinely tracial and provides a power separation above the N^−1 near-fixed scale. Existing all-proper-projective operator-norm results alone would not give it. It does not exclude scalar-by-finite or arbitrary finite subgroup models that carry **no** polynomial-dimensional invariant Lie algebra. The dimensions at the ends cannot both be dropped: h={0} and h=su(N) each have full unitary normalizer and zero distance.

The positive covariance completion supplies an exact Lie algebra on its entire weighted support, but tiny weights can carry almost all Lie directions. The normalizer bound here prohibits replacing it with any polynomial-dimensional true Lie model at the common near-Heisenberg physical error; it does not itself construct such a model. In particular the actual mixed four-leg spectral-tail witness from the companion is still not lower-bounded, and terminal signed covariance is not evaluated.
