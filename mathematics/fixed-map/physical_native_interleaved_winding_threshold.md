# Interleaved two swaps: exact winding, an exclusion threshold, and the mass above it

**BGS-TRACE-598.** 12 December 2026. **Only the interleaved two-swap permutation** is considered. This is a geometric and absolute-mass result for the physical map, not a signed estimate or a conclusion about all primitive interference. See the [exact execution record](../../evidence/executions/20261212/native-interleaved-winding/README.md).

## 1. Statement

Use the original physical orbit map F (the inverse-map convention), fixed literal coupling τ=10⁻⁸⁰, L=S⁻¹=((3,−4),(−2,3)), λ=3+2√2 and H=log λ. The eigenbasis E has columns (√2,1) and (−√2,1), stable then unstable for L. Distances use the quotient of the sup norm in these coordinates. Denote the conjugacy from L to F by χ and its inverse by J. Put
\[
 B_+=\lambda+10^{-70},\quad B_-=\lambda-10^{-70},\quad
 \alpha=H/\log B_+,\quad \gamma=\log B_-/H,\quad \eta=3\cdot10^{-70}.
\]
Take odd N, m comparable to N. Orient the source so the last gap d is a longest one. For **any** positive integers a,b,c,d summing to m, with d≥m/4, set
\[
 p=a+b,\quad q=b+c,\quad T=a+b+c,\quad
 g=\gcd(p,q),\quad n=T-g.
\]
Use the four arcs of x∈Fix(Fᵐ) cut at 0,a,p,T. The reordered partner starts with the c-arc and follows the arcs in lengths c,b,a,d. Assume only
\[
 d_F(x_p,x_0),\,d_F(x_T,x_a)\le\delta,\qquad
 \delta=R\sqrt{\log N/N}\ \text{or}\ R/\sqrt N,\qquad x_j=F^j x.
\]
Here d_F is the stated flat torus distance; R>0 is fixed. The reordered pseudoword has four defects of size ≤δ and determines a unique nearby periodic shadow y. Let M_off denote the sum of |β(x)|² over these rooted sources for which y is not a cyclic rotation of x. The following claims are uniform in the gaps:

1. There is an **exact integer winding** h. Its vanishing is equivalent to y=x at the specified alignment, not to equality of unrooted orbits. Consequently M_off=0 if
\[
 n<2\log(1/\delta)/\log B_+-C.
\]
2. Without annuli, whenever there are off-diagonal sources,
\[
 M_{\rm off}\ \le C\delta^{\alpha(4-8\eta/H)}+O(e^{-c_0m}).
\]
The same upper bound holds for every source satisfying the interior annuli of the original note, even before deleting diagonal pairs. For that version it suffices to impose the lower bound on the first unstable gap and the upper bound on the second, after fixing the orientation.
3. For the unsectioned event, if
\[
 n>2\log(1/\delta)/\log B_-+C,
\]
then
\[
 M_{\rm off}\ \ge c_0\delta^{(4+8\eta/H)/\gamma}.
\]
One may also require both orbits to be primitive. This lower estimate is for a **positive mass**, not a signed sum; it does not assert an annular lower bound. The two thresholds have slightly different slopes; one must not state an exact sharp threshold.

The upper bound is O((log N/N)^θ) with θ=(2H−4η)/log B_+>2−10⁻⁶⁸. The statements survive replacing |β(x)|² by |β(x)β(y)| up to absolute constant factors by the local shadow comparison in §6 below. Constants depend on the fixed map and cutoff but not on the lag lengths.

## 2. Conjugacy and the exact winding identity

The forward strip derivative bound in physical_exact_tripling_pressure_sign.md and physical_edge_sine_variance.md §2 is ‖D(F⁻¹)−S‖≤1.2·10⁶τ in eigenbasis norm. Invert by Neumann series to obtain ‖DF−L‖≤λ²·1.2·10⁶τ/(1−λ·1.2·10⁶τ)<10⁻⁷⁰. In particular both maps have Lipschitz bound B_+. For two sufficiently close lifted points in the unstable cone, the shortest difference expands under F by at least B_- while the lifts remain small, and stays in that cone. The corresponding stable-cone statement holds under F⁻¹, because each small difference is its linear image plus a vector of norm ≤10⁻⁷⁰ times its own norm.

The inverse J is α-Hölder: keep the physical trajectories of two nearby points within a small continuity threshold for ±⌊log(ε₀/distance)/log B_+⌋ dates. Their label differences then have small lifts evolving exactly by L; use lattice injectivity and expansion in one of the two directions. Conversely, for two nearby labels keep their tracks close for ±⌊log(ε₀/distance)/H⌋ dates. The physical differences are small by continuity of χ. Use the dominant forward or backward cone just described to obtain χ Hölder of exponent γ. Neither assertion requires differentiability of the conjugacy.

Write X=Jx and take small bare lifts
\[
 v=(L^p-I)X\bmod\mathbb Z^2,\qquad
 w=L^a(L^q-I)X\bmod\mathbb Z^2.
\]
They have norms ≤r=C₀δ^α. Introduce the commuting integer matrices
\[
 D=L^g-I,\qquad P=(L^p-I)D^{-1},\qquad Q=L^a(L^q-I)D^{-1}.
\]
The quotients are geometric sums. Then h=Qv−Pw is integral, since QPD=PQD. If Y₀=Jy, let e_j be the small lift of its label error from the reordered bare word at date j. Uniform continuity of J and physical shadowing imply max |e_j|=o(1). The successive defects at dates c,q,T,m are −w,−v,+w,+v, and zero otherwise. Thus e_j=L e_{j−1}−defect_j holds as a real lifted equality, since all differences are small and L is fixed. Telescoping e_m=e₀ gives
\[
 \boxed{(L^m-I)(v+e_0)=L^{m-T}\big[L^a(L^q-I)v-(L^p-I)w\big]
                          =L^{m-T}D h.}
\]
Since v+e₀ lifts Y₀−X and is o(1), invertibility of the three real matrices gives h=0 iff y=x with this specific alignment. The estimate does not identify a different cyclic alignment. See the finite counterexample below.

In the eigenbasis,
\[
 1\le P_s\le C,\quad \lambda^{p-g}\le P_u\le C\lambda^{p-g},\qquad
 \lambda^{-a}\le Q_s\le C\lambda^{-a},\quad
 \lambda^n\le Q_u\le C\lambda^n,
 \qquad C=(1-\lambda^{-1})^{-1}.
\]
Hence |h_s|≤2Cr, |h_u|≤2Crλⁿ. Every nonzero integer vector has |h_s h_u|=|2h₂²−h₁²|/8≥1/8. Thus **r²λⁿ≳1** for any nonzero offset. With r=C₀δ^α this is the first exclusion threshold. The constraint is imposed on the lag before any symbolic enlargement.

## 3. Haar estimate via a unimodular change of variables

By the subtractive Euclidean algorithm on exponents, the two differences L^p−I and L^q−I generate D over the integer polynomial ring in L: subtract L^{p−q}(L^q−I) from the larger-index term when p≥q, and iterate. Since L is an integer unit, dividing by D gives commuting integer matrices U,V with UP+VQ=I. Equivalently
\[
 t=Uv+Vw,\quad h=Qv-Pw,\qquad v=Pt+Vh,\quad w=Qt-Uh.
\]
For bare Haar X, DX mod 1 is Haar because D is an integer nonsingular endomorphism, and t mod 1 equals DX mod 1. Conversely v,w from this inverse at any integer h give exactly the correct residues for t mod 1 whenever v,w are small. Small representatives are unique, so distinct h patches are disjoint modulo the t lattice.

At fixed h, two feasible values of t have |Δt_s|≲r and |Δt_u|≲rλ^{-n} by P_s and Q_u. Thus each offset has t-area O(r²λ^{-n}). Offsets in the rectangle |h_s|≲r, |h_u|≲rλⁿ number O(1+r²λⁿ): two distinct offsets have unstable separation ≳1/r by the same irrational product bound on the difference. Consequently the entire Haar event at any fixed enlargement of r has mass
\[
 O(r^4+r^2\lambda^{-n})=O(r^4)
\]
once the necessary lag constraint holds on the original event. This uses neither a density assumption for independent short pieces nor a Fourier cutoff; it covers p=q as well.

For a matching **inner** estimate take r₋=c₁δ^{1/γ} with c₁ small. Whenever r₋²λⁿ is larger than a sufficiently large fixed constant, take integer offsets with |h_s|≤c₂r₋ and c₂r₋λⁿ≤h_u≤2c₂r₋λⁿ. Here c₂>0 is small and fixed. Applying L^{-⌊n/2⌋} balances this rectangle into a parallelogram of both dimensions comparable to r₋λ^{n/2}, without changing the integer lattice. Counting unit squares in its interior gives ≳r₋²λⁿ offsets. For each, allow |v_s|,|w_u|≤c₂r₋ independently and solve
\[
 w_s=(Q_s v_s-h_s)/P_s,\qquad
 v_u=(h_u+P_u w_u)/Q_u.
\]
All coordinates are ≤r₋/2 in modulus if c₂ is sufficiently small. The t-area equals a fixed coordinate-volume factor times the area of that (v_s,w_u) box divided by P_s Q_u; it is ≳r₋²λ^{-n}. The t patches are injective modulo the lattice since they have small diameter and disjoint across h by uniqueness of short lifts. Their total bare Haar mass is ≳r₋⁴. Moreover h_u remains strictly positive if all four marked endpoints move by at most εr₋ for a sufficiently small fixed ε, by the coefficient bounds above. This robust inner construction is why an arbitrary symbolic boundary enlargement does not reintroduce the aligned diagonal in the lower bound.

## 4. Symbolic comparison, independent of the span of the three gaps

Use a genuine mixing Markov partition of L of arbitrarily small diameter ρ in the flat eigenbasis metric and its transport under χ, not a redundant digit parametrization. Use a partition of diameter below expansivity. Its coding is onto and uniformly finite-to-one; no assertion about the coding period of a boundary orbit is needed. The bare Parry law ν projects to Haar. The Gibbs measure μ for the physical negative unstable potential has pressure zero and projects to physical area. One may use the forward potential in the same source, read for inverse dynamics: the closed sums agree by determinant one, and uniformly bounded endpoint coboundaries do not change Gibbs constants. Equivalently use the physical inverse unstable scalar directly in the eigenbasis gauge. Its slope is in the invariant cone, so the one-step derivative bounds above give |log r₁−H|≤η. Hölder regularity follows by the projective graph transform or the cited physical estimates. The periodic weights satisfy |β(x)|²=e^{-S_m φ(x)}(1+O(N⁻¹)) uniformly by that note, equations (1)–(4); no global absolute O(1/N) approximation is used.

For a set E defined by at most four marked intervals of total specified length j, first merge overlaps. For a nonempty atom of those intervals,
\[
 C^{-1}e^{-\eta j}\nu(E)\ \le\ \mu(E)\ \le\ C e^{\eta j}\nu(E),
\]
and the same follows by summing disjoint tuples of words. Indeed, the Gibbs cylinder estimate compares each specified word to its Parry weight with factors e^{±η length}. For separated words, the measure of a realizable concatenation is uniformly comparable to the product, with constants for a bounded number of words: the upper follows by summing arbitrary admissible bridges and applying the Gibbs estimate to their pieces. For the lower, sum admissible bridges with required endpoint transitions. A fixed primitive connection length suffices to pad an arbitrary middle word at both ends of a long bridge, with bounded Gibbs cost and an injective completion as the middle word varies. For short attainable bridges choose one from finitely many possibilities. Thus their total allowed weight is uniformly bounded below. This also applies to the Parry measure, or use its transition matrix. The comparison depends on the specified length, **not the total span**.

Place the cyclic seam well inside the last gap d≥m/4. The four radius-R₁ endpoint cylinders then fit into a single m-block, with a large free closing interval, whenever R₁=O(log N). For the upper bound choose any symbolic lift of each physical m-root, not necessarily m-periodic. Distinct physical m-roots cannot share its full m-word: their whole periodic trajectories would remain within the partition diameter, contradicting expansivity. The chosen disjoint full cylinders have Gibbs mass bounding the corresponding weight from below. For the lower, close each admissible specified spanning word by all admissible long bridges. Their total Gibbs mass is uniformly bounded below relative to that spanning cylinder by the bridge estimate; each legal cyclic word gives a rooted periodic code and hence a physical m-root. Uniform finite-to-one coding bounds the total multiplicity at any point, and the Gibbs upper bound for each full cyclic cylinder compares its mass with the physical weight. There is one full cylinder for each rooted code, including imprimitive words, and no separate factor m divided by the least period. Summing disjoint tuples gives the stated comparison without a geometric boundary-root exception. No rate of transfer mixing for observables of degree exp(T) is needed.

For the upper let R₁=⌈log(1/r)/H⌉+O(1). A centered label block has diameter ≤ρλ^{-R₁} by the small-lift argument. Take the union of word tuples realized by the target event. In bare labels the union satisfies the two enlarged displacement cutoffs. The lag constraint has already been imposed. Since j≤8R₁+4, §3 and the preceding comparison give mass O(r^{4−8η/H})+O(e^{-c₀m}). For the lower choose R₁=⌈log(1/r₋)/H⌉+C₃ to make the diameter ≤εr₋. Take all tuples meeting the robust inner patch of §3. Every element still has h≠0 and satisfies the physical cutoffs by the γ-Hölder bound on χ. Apply the lower comparison and inner Haar mass to get ≳r₋^{4+8η/H} before removing exceptional rotations and nonprimitive sources. The condition for the inner construction is the stated upper threshold on n.

## 5. Removing rotations and nonprimitive roots

If h≠0 but y is a rotation of x, the alignment gives a nonzero offset j mod m on the last d≥m/4 consecutive dates, where x and its shift stay o(1)-close by physical shadowing. In bare labels take z=(L^j−I)X, rotating the start as needed. Small lifts along the run imply |z_s|≲1 and |z_u|≲λ^{-d}. For f=gcd(m,j)≤m/2, R=∑_{i=0}^{m/f−1}L^{if} sends z to an integer vector with eigen-coordinate dimensions O(1),O(λ^{m−f−d}). There are O(1+λ^{m−f−d}) such vectors by a unit-square enlargement, each with at most |Fix(L^f)|≲λ^f preimages. Union over shifts costs O(m(λ^{m/2}+λ^{3m/4})) labels. This is exponentially negligible against the uniform weight bound C exp[−m(H−.002)] from the physical primitive-diagonal note (1),(3),(5). Nonprimitive x cost O(mλ^{m/2}) labels, and likewise nonprimitive y because for a fixed schedule the map to a rooted shadow is injective by undoing the same permutation and using expansivity. Thus these exclusions do not affect the positive lower bound.

A finite warning: with (a,b,c,d)=(1,4,2,4), m=11, X=(8317,8317)/16238 on the bare torus, v=(34,−24)/16238, w=(−34,−24)/16238, the aligned shadow Y₀=(8351,8293)/16238=L⁵X has h=(99,−70). The primitive orbit is unchanged despite nonzero h. This is a finite arithmetic check, not an assertion about exact physical amplitudes in that example.

## 6. Interior annuli and counting

For the version including all annular roots, suppose h=0. Let u=(L^p−I)⁻¹v=[L^a(L^q−I)]⁻¹w, z=X−u mod 1. Then z is g-periodic, |u_s|≲r, |u_u|≲rλ^{-T}. The whole track to Z=χz through time T is o(1)-close. Write W_i=x_i−Z_i in small lifts and M=max|W_i|. In physical moving hyperbolic frames with positive expanding multiplier r₁≥5 and reciprocal contraction, the stable forward/unstable backward recurrences have O(M²) error summed by a geometric series. Since Z_p=Z₀ and Z_T=Z_a, the endpoint bounds give |S₀|+|U_T|≤C(δ+M²), using 1−r_p(Z)⁻¹,1−r_q(Z_a)⁻¹≥24/25. Thus M≤C(δ+M²), so M=O(δ). Frames may have Euclidean or eigenbasis unit unstable vector, with the stable frame rescaled to determinant one. They are at least 1/4-Hölder here. The first and second unstable displacements in the actual endpoint frames are respectively
\[
 (1-r_p(Z)^{-1})\,U_T/r_c(Z)+O(\delta^{5/4}),\qquad
 (1-r_q(Z_a)^{-1})\,U_T+O(\delta^{5/4}).
\]
Their leading magnitudes differ by a factor at least 5·24/25=4.8 in the indicated direction. Since δ^{5/4}=o(N^{-1/2}), a first lower threshold d*/√N and second upper threshold 2d*/√N are impossible. This proof uses neither iteration of a large Taylor remainder nor differentiability of J.

For comparison of |β(x)β(y)| with |β(x)|², along each of the four unbroken arcs the same physical Green bound and O(δ) shadow estimate give ∑|W_i|^κ=O(δ^κ) for a Hölder exponent κ∈(0,1] of the physical unstable potential: raise the geometric Green inequality to κ, sum, and absorb the nonlinear contribution Cδ^κ∑|W_i|^κ. Thus the reordered unstable products agree relatively up to O(δ^κ), and the amplitude modulus correction adds O(N⁻¹). No signed action has been compared.

Even using the crude multiplicity of at most 4m cut/orientation choices per triple and at most m target rotations, the total absolute contribution over any O(N^{1−σ}) rotated triples is o(N) for σ>10⁻⁶⁸. Three gaps ≤K log N give O_K(N^{10⁻⁶⁸}(log N)^5); three gaps ≤N^β give o(N) if 3β<1−10⁻⁶⁸, for example β=0.33. These are bounds on this class alone. For a full Gaussian without a hard cutoff one must define its shadow only in a fixed small neighborhood (or provide another tail bound), then truncate at sufficiently large R√(log N/N); the polynomial number of schedules and bounded positive source mass absorb the Gaussian tail. The present conclusion is not a theorem about unselected noninterleaved patterns, or a full form-factor or spectral law.

## 7. Original weaker proof audit

In the earlier note the dual identification (u,v)↦2u+√2v does obey Lᵀ↔3−2√2; the stated algebraic norm and two-dimensional Fejér packing bound are valid. The disjoint-cylinder comparison needs a genuine mixing partition and uniform bridge constants as detailed above. The antialias argument at equal lags needs an annular lower bound only when one includes aligned self-pairs; the winding identity eliminates that restriction for actual off-diagonal pairs. The exact winding argument bypasses both the dual lattice and the small-time Taylor cutoff.