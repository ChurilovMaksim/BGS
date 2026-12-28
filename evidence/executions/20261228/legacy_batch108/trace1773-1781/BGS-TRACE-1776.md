# An optimal large-sieve obstruction after the exact signed winding deletions

**Registry:** BGS-TRACE-1776. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scoped comparator theorem; not a native fixed-symbol counterexample.** The current actual winding results TRACE1701–1702 remove complete signed shadow unions and the old long-blank family with superpolynomial accuracy. The pointwise native winding bound is exponentially small for every nonzero displacement. It is natural to attempt an aggregate bound on the remaining dense winding sector from those facts, Fourier magnitude data, positive Fourier inversion, or a Parseval/large-sieve inequality. The following finite theorem shows quantitatively that these data alone cannot determine the pin, even if strengthened to **exact zero on all deleted directions and essentially the smallest possible residual Fourier ℓ² mass compatible with a maximal pin**. It uses the actual finite winding group and its fixed half character; the two arrays constructed are not asserted to be the native quantum map or a temporally consistent competing cocycle.

## 1. Exact optimal Fourier comparators on the actual winding group

Let N=41^n, canonical m, D_m=Fix(L^m) on the real two-torus, Δ=|D_m|=λ^m+λ^{-m}−2, λ=3+2√2. Write C=widehat D_m for its full Bloch character group, paired by the exact convention of TRACE1701/old winding calculus. Let any subset B⊂D_m contain zero, be invariant under inversion and L, and satisfy N²|B|/Δ→0. Put R_0=D_m\B, M=|R_0|, K=N². Choose a nontrivial order-two character χ_*∈C fixed by the dual L action. Such characters are genuine: L≡I mod 2, D_m contains the half-grid, so D_m has nontrivial 2-primary quotient. Each order-2 character is fixed since (L−I)/2 is an integer matrix commuting with L and hence preserves D_m. Equivalently a nonzero fixed half point of S gives a nontrivial actual half Bloch shift (N odd). Set
```
b = sum_{a∈R_0} χ_*(a) ∈ Z,             |b|≤|B|,
D_R(χ) = sum_{a∈R_0} χ(a) ∈ R.
```
The latter is real by inversion symmetry; D_R(1)=M, D_R(χ_*)=b. Full finite character orthogonality gives |D_R(χ)|≤|B| for **every** χ≠1, since the total character sum is zero there.

Choose real rational c,d by
```
c M + d b = K−1,             c b + d M = −1.
```
These have unique solution for large N (M>|b|), with simpler exact sums
```
c+d=(K−2)/(M+b) >0,          c−d=K/(M−b)>0 .
```
Define F(χ)=1+c D_R(χ)+d D_R(χχ_*) and F'(χ)=F(χχ_*). Then
```
F(1)=N², F(χ_*)=0, F'(1)=0, F'(χ_*)=N².
```
At any other χ, |F(χ)−1|≤(|c|+|d|)|B|≤K|B|/(Δ−2|B|)=o(1); same for F'. Hence both are in [0,N²] at every character, and both are L-invariant (B,R and χ_* invariant). Their normalized Fourier coefficients at zero equal 1, all nonzero directions in B have coefficients exactly zero, and for a in R_0:
```
widehat F(a)=c+d χ_*(a),      widehat F'(a)=χ_*(a) widehat F(a).
```
Consequently **their entire Fourier magnitude arrays are identical**, every residual coefficient has absolute value ≤K/(Δ−2|B|)=O(N² λ^{-m}), and
```
(K−1)^2/M ≤ sum_{a≠0}|widehat F(a)|²
       ≤ K(K−1)/(Δ−2|B|).
```
Proof: each coefficient of F on R_0 is strictly positive by the exact c±d values, and their sum is K−1. Apply Cauchy for the lower and the maximum coefficient times their sum for the upper. The bounds have ratio 1+o(1) for K→∞, |B|/Δ→0. Thus the array has essentially the **optimal (smallest) ℓ² residual size compatible with its pin sum**, not merely an example with large hidden individual Fourier coefficients. Parseval gives exponentially small mean-square fluctuations of F,F' from one; at the same time their pin values differ by N². Every weighted signed sum supported on B\{0}, every intersection or difference of deleted families there, vanishes exactly for both arrays. This includes arbitrary χ_0 phase factors and all masks of any Wiener norm supported there. Their positive values individually are even realizable as squared traces of unitaries of the actual dimension N: choose one eigenvalue 1 and (N−1)/2 conjugate pairs with cos θ=(sqrt(F)−1)/(N−1), similarly for F'. No temporal consistency or prescribed matrix symbol follows.

One may repeat this independent construction at every canonical clock; the synthetic peaked sequence has canonical weighted sum (1/N²)Σ_m w(m/N)F_m(1)=Σ_m w(m/N)~(8/3)N, while the shifted sequence has zero. This last assertion concerns only consistent scalar ranges at each clock, not a single Floquet spectrum across clocks.

## 2. Simultaneous zero on all of the current relevant deleted sectors

The density hypothesis holds for the actual shadow and long-blank selectors, with their chosen large constants, not just for low representatives of the dual group. TRACE1701 §8: D_m contains a square mesh of denominator q≈λ^{m/2}, bounded index. A successful H-edge cylindrical shadow at a fixed start and reference is a translated convex two-ended rectangle intersection of area O(λ^{-H}), perimeter O(1); mesh count at most C(Δ λ^{-H}+√Δ), uniformly in translation. This is valid for H≤m (the error term then retained explicitly, without assuming H=o(m)). The same bound for the old zero-digit blank follows using the centered half-open square and its unwrapped end row tests. Hence the union of all old blank runs of length B_0=ceil(C_D log(2N)) has density ≤Cm(λ^{-B_0}+Δ^-1/2), making N² times this tend to zero when C_D is sufficiently large, as in the actual deletion theorem.

For rational shadows at ALL permitted lengths and denominators, fix any positive σ and take integer H≤m, Q≥2 satisfying log(2N(Q+1))≤σ H/log²(2N) (as in TRACE1702, σ sufficiently small for its claimed signed estimate). Group denominators Q into dyadic ranges [2^j,2^{j+1}). Each such family is contained in the one with maximal Q_j=2^{j+1} and minimal H_j=ceil(σ^-1 log(2N(2^j+1)) log²(2N)) (decreasing H enlarges the selector; this is a geometric count only, not a signed monotonicity). O(Q_j³) rational templates and m starts give density ≤Cm Σ_j Q_j³(λ^{-H_j}+Δ^-1/2); only j with H_j≤m used. The first term is a rapidly decaying geometric sum giving exp(−c log³N) up to polynomial factors. The second is bounded by poly(m) exp(O(m/log²N))Δ^-1/2=o(N^-D) for every fixed D. Thus the union of **all** such shadow selectors simultaneously obeys N² times its density→0. It covers all fixed polynomial-conductor families with appropriately long H, and all allowed growing-conductor sublinear H regimes of TRACE1702. This also covers the original N-grid templates. No assumption of exact independence of overlapping shadow windows is used.

The low-wrap-support library (≤m/(1000log(2N)) nonzero digits) has exp(o(m)) count by the fixed bounded digit alphabet and injectivity of the periodic real lift solution given its digit word; divide by Δ. Include it, any bounded-polynomial size torsion family (size≤N² for N-torsion), and if desired all previous low-representative frequency sets whose counts are e^{ηm} for η<log λ. Include their inversions and cyclic L translates, at most factor 2m (all old cyclic families already invariant under L). The union B thus contains zero and satisfies the required density. This allows complete simultaneous vanishing of every presently removed signed family, their overlap tests and arbitrary subsets, while both arrays meet the pointwise exponential winding bounds much more strongly and have exactly identical full Fourier magnitudes.

## 3. Exact conditional deck averages and optional marked marginal comparators

The actual full compatible base cover is X={x∈T²:(R^m−I)x∈X_N}, where X_N=N^-1 Z²/Z², R=S. Quotient by X_N identifies Y=Nx∈Fix(R^m) with the full compatible Bloch parameter. Let A_m=R^m−I. The class of deck h=N A_m x modulo A_m (Z/N)^2 defines a surjective homomorphism
```
q: Fix(R^m) -> (Z/N)^2 / A_m (Z/N)^2 .
```
Indeed changing the lift x by a/N changes h by A_m a, and the original affine fibres exist for every h. For each fixed h, its affine fibre pushes uniformly onto q^{-1}([h]): for each such Y the lifts giving exactly h are one coset of ker(A_m mod N), so their number is independent of Y. Under the established perfect Bloch pairing with D_m, include the annihilator of ker(q) in B, of size at most N² and invariant under dual time action (A_m commutes with R). Then the Fourier coefficients of F/F' there are exactly those of constant one, so each affine deck average equals one **exactly**. Because the quotient has odd order, the order-two χ_* belongs to its kernel and its translation preserves those fibres. Thus even the true affine-fibre scalar-average constraints hold simultaneously for these synthetic arrays.

One can also realize compatible *mixed* unitary marginals of all marks, without making any deterministic or iteration claim: at each χ put mass F(χ)/N² on identity and remaining mass on the uniform nonzero ordinary Weyl unitaries. The unmarked squared trace expectation is F(χ), while every nonzero mark k has expectation (N²−F(χ))/(N²−1) by exact Weyl trace orthogonality. Sum of all marks is pointwise N², all means one, and their nonconstant Fourier coefficients vanish on B and are even smaller on R_0. Substituting F' gives the same complete **mixed** unitary distribution averaged separately over every affine deck because the deck mean of F or F' is one. This is not a Haar-law comparator, nor a deterministic common product family; it simply checks marked completeness and exact distributional deck-indistinguishability at the level of finite randomized data.

## 4. Boundary and implication

TRACE504 gives single Fejér peak/null comparisons hiding low frequencies and independent analytic but uncontrolled time-consistent comparators. The new comparison simultaneously hides the entire actual signed shadow/blank library and all submasks **exactly**, preserves all residual Fourier magnitudes across a fixed physical half shift, and has residual ℓ² mass asymptotically attaining the Cauchy minimum for its extreme pin. In particular a purported aggregate estimate from those magnitudes and signed deleted-family facts alone must retain the full exponential cardinality factor; an improved large sieve needs additional native phase-sensitive information not expressible as those facts. The argument does not imply the native actual winding coefficients align this way, reproduce actual fixed Fourier dynamics, meet high-degree Haar data, or prove that BGS fails. It identifies exactly why Fourier norm and positivity information cannot by itself control the coherent residual.
