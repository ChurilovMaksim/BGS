# Physical loss for moving two-clock interclass correspondences

This fixed-coupling result bounds selected geometric orbit-pair families by their absolute mass. It uses
the [affine-normalizer Gibbs cylinder estimate and amplitude
comparison](physical_affine_normalizer_partner_suppression_20261202.md), [fixed rational-correspondence
rigidity](rational_correspondence_rigidity_20261202.md), [its sparse-defect
counterpart](physical_near_affine_shadow_partner_suppression_20261202.md), and the [horizontal winding
comparison](physical_arithmetic_radical_suppression_20261204.md). It is neither a coordinate-history
bound nor an evaluation of the full signed pair sum.

## 1. The theorem

Let L=S⁻¹, F_m=Fix(L^m), N<m<2N, N odd, β true forward stationary marked amplitudes. Take an integer nonsingular 2×2 matrix A commuting with L with |det A|>1. Set H=log(2+||A||), for a fixed submultiplicative operator norm; qdist(j)=min(j mod m, (−j) mod m). There are fixed positive constants c,C,ε depending on the literal map such that, if H≤c m^{1/3} and qdist(j)≥CH, then for every v∈F_m,

    Σ_{x∈F_m} |β(x)β((A+L^j)x+v)| ≤ C exp(−c m/H).       (1)

The same bound with new constants holds over all x,y∈F_m with d_T(L^t y, A L^t x + L^{t+j}x + L^t v)≤ε
except at b prescribed-or-not clocks, provided b log(em/b)+b log K ≤ c m/H; K is a fixed finite cell
count and b=0 is allowed. No charge smoothing or statistical independence of two physical orbits. A
finite union of these graphs including arbitrary root choices remains negligible when its cardinality
including m² reroot cost is at most exp(c m/(2H_max)), with c taken from the final estimate. In
particular **all lags** meeting the spacing test and all matrices up to the allowed height can be
enumerated jointly with any fixed or sufficiently limited list of offsets: crude number of matrices
≤exp(4H+O(1)).

With A=2I this is Ce^(−c m) **for all j and all v**. Indeed the remaining bounded circular lags are
finitely many slopes 2I+L^s, |s|≤C', on F_m; each has determinant 5+2 tr(L^s)>1. The published
fixed-rational-slope theorem and its sparse-defect version cover these uniformly after taking finitely
many minima. For j and m both proportional to N, (1) does not follow by applying a theorem with arbitrary
slope-dependent constants.

## 2. A uniformly separated Fourier centre

ν=(H_conj⁻¹)_* area is the L-invariant mixing Gibbs probability for the physical negative unstable log Jacobian; it has strictly positive entropy: pressure zero and uniform unstable expansion in the appropriate metric give h(ν)=∫log J^u dν>0. The explicit physical calculation supplies 0<|z|<1 at k=e₁, z=∫e(−k·x)dν. Full support gives strictness at 1. Crucially

    ρ := sup_{A nonsingular integral, AL=LA} |∫e(−k·Ax)dν| < 1 .           (2)

Every η_A=A_*ν is L-invariant and has h(η_A)=h(ν) by finite-to-one invertible-system factor entropy
(conditioned on the full base orbit there are at most |det A| initial lifts, independently of time). If
(2) fails, a weak limit η of such measures has a first Fourier coefficient of modulus one. Hence η-a.s.
k·x is a single fixed residue. By invariance, (L^T k)·x is the same residue a.s.; since k and L^T k are
independent over ℝ, their simultaneous fibre is finite. Thus η has zero entropy. For completeness choose
a partition of the torus of diameter strictly less than expansivity, with boundary disjoint from the
finite orbit support of η. It is a two-sided generator for each η_A. For any fixed n the n-time partition
atom masses converge along the subsequence (all finitely many boundary translates have η-mass zero).
Therefore h(ν)≤(1/n) H_η(∨_{t<n}L^{-t}partition)≤(1/n)log |supp η|; n→∞ contradicts positivity. This
proves a uniform, qualitative Fourier gap without claiming Fourier decay in a direction or explicit
constants.

Write z_A=∫e(−k·Ax)dν, and c_t=e(−k·L^tv). In an independent pair of draws from ν, the product input
character has centre c_t z_A z, whereas the output character has centre z. Consequently D_t=z−c_t z_A z
satisfies |D_t|≥δ=|z|(1−ρ)>0 uniformly. We only use this independent comparison to bound tails under the
single orbit measure: it is not an independence ansatz for the actual map.

## 3. Crossing-order-safe sampled tail

Choose a common centered Markov coding radius R≥1 of size C_δ H so that the observables e(−k·x), e(−k·Ax)
have oscillation ≤κ on each coding 2R+1 block, κ fixed sufficiently small compared with δ². This follows
from geometric decay of coding diameters, since their Lipschitz norms are ≤C(1+||A||). Use actual single
Gibbs periodic masses π_m(x)=Λ_m(H_conj x)⁻¹/Z_m, with Z_m uniformly bounded above/below. The published
§3 multiplicative mixing lemma for separated cylinder windows supplies atomwise upper bound
(1+Cθ^d)^{s−1} times the product of individual cylinder probabilities, for s windows separated by d. Fix
d (depending only on δ) to be chosen large enough below; take D=2R+d+3. If both j and m−j modulo m are
≥D, there exists T⊂Z/m of size q≥cm/H such that all 2q positions {t,t+j:t∈T} are D-separated circularly,
with their ordinary representatives at least R+1 slots from the seam 0/m. Delete at most 4R+O(1) initial
t for the seam, then greedily choose each t, removing at most 3(2D+1) indices in its neighborhoods
translated by 0, ±j. For bounded small m adjust C. The theorem's spacing and height imply eligibility for
all large m. There is NO noncrossing-order constraint.

Compare the following real scores:

    Y(y)=Re Σ_{t∈T} conj(D_t) e(−k·L^t y),
    X(x)=Re Σ_{t∈T} conj(D_t)c_t e(−k·A L^t x) e(−k·L^{t+j}x).

In symbolic sampling under π_m, interpret t+j modulo m, valid exactly on periodic points. Their ideal
centres differ by Σ|D_t|² ≥ qδ². Under the product of the q or 2q independent cylinder marginals,
respectively, the summands in each score (built from distinct disjoint single or paired sampled
coordinates) are independent and bounded. Their centres differ from the displayed ideal ones by ≤Cκq.
After cylinder approximation, any nonnegative event function of *all* sampled coordinates is dominated by
its product-law expectation times (1+Cθ^d)^{2q}, by summing the atomwise estimate above over the
corresponding cylinder tuples. This explicitly handles interleaved pairs, which need not define disjoint
time *intervals*. Hoeffding, with κ chosen sufficiently small and d sufficiently large, gives error
O(exp(−c_δ q)) for deviations ≥qδ²/4 of each score under the Gibbs law.

To transfer to π_m, take the customary disjoint fixed-padded cylinders [-R₀,m−1+R₀] for lifts of each
x∈F_m, R₀ fixed large enough for expansivity; these have Gibbs probability ≥c Λ_m(H_conj x)⁻¹ with c
independent of m,R,A. All selected 2R+1 subwindows lie inside [0,m−1]; so the scores on each chosen
cylinder differ from their values on the orbit by ≤Cκq even when R grows. Use the fixed lower mass and
Z_m bounds to get the same tails for π_m, changing thresholds slightly. Choose approximation errors by
first reserving half the threshold in Hoeffding. In a bad-clock version edges satisfy |Y−X|≤Cε q+4b;
choose ε and b so this is strictly less than δ²q/3. Hence every admitted pair has at least one endpoint
on a wrong tail, of π_m-mass at most C exp(−c q).

## 4. Small kernel despite large maps

P=A+L^j maps F_m to itself. For ℓ>0, L^j x=−A x on ker(P|F_m) implies L^{ℓj}x=(−A)^ℓ x because A commutes
with L. Choose Q=floor(√(m/H))≥1; circle pigeonhole gives 1≤ℓ≤Q and s≡ℓj mod m with |s|≤⌈m/Q⌉. Then
(L^s−(−A)^ℓ)x=0. This integer matrix has nonzero determinant: the centralizer over ℚ of L with its
irreducible quadratic eigenpolynomial is ℚ[L]≅ℚ(√2). Equality of even one eigenvalue means equality in
this field, hence equality in the other embedding too, implying 1=|det A|^ℓ, impossible. Norm bounds on
L^s and A^ℓ now give

    K_m=|ker(P|F_m)| ≤ |det(L^s−(−A)^ℓ)| ≤ exp(C√(mH)).

This argument needs no GCD lower bound and applies irrespective of the arithmetic of m or j. On an exact
graph, row degree 1, column degree ≤K_m. On a bad-clock graph, after fixing x, encode y by its
unprescribed bad-time mask (≤b sites) and a cell of a fixed partition of diameter < expansivity at each
bad time for L^t y. Two y with the same code have close images at every time (distance ≤2ε off the mask),
hence are equal by expansivity and periodicity. The column uses P x in place of y and ≤K_m antecedents.
Maximum degrees are B and BK_m, B=Σ_{i≤b}binom(m,i)K^i. For events on either endpoint use Cauchy–Schwarz
on the edge set, giving ≤B√K_m times the square root of the wrong-tail mass, for the sum of
√(π_m(x)π_m(y)). Exact amplitudes contribute only factor C exp(Cm/N²), by the published Gaussian modulus
bound. Choose constants in H≤c m^{1/3} and in log B≤c m/H small enough to absorb both log√K_m and log B
into the loss c_δ m/H. This proves (1) and the defect extension.

## 5. Genuine interclass, no-word applicability and sharp caveat

For x∈F_m put n(x)=(L^m−I)x modulo (L^m−I)Z², using any lift. n₁ mod 2 is well defined, unchanged by
re-rooting and by sign since L≡I mod 2. If A≡0 mod 2 and n₁(v) is odd, every exact edge has n₁(y)≡n₁(x)+1
mod 2. This excludes every Λ=4Z×Z displacement and same-orbit pairing, on both parities of m, including
the actual v=(L^m−I)⁻¹ e₁. The set of eligible v has exactly |F_m|/2 elements (first coordinate induces a
surjection on the winding quotient). For masks with arbitrary bad clocks the conclusion refers only to
the explicitly selected interclass portion, which is bounded by the unrestricted absolute estimate.
Consequent bounds hold for distinct primitive geometric cycles with either ordering and *all* root
choices, by monotonicity of the absolute bound and a factor ≤2m². No double-counting lower bound or phase
assumption is used.

The theorem is not just a long synchronous shadow in different notation. Select v uniformly from
odd-parity winding offsets and x uniformly in F_m. Conditional on x, y is uniform on the opposite parity
coset. For any two root choices, the initial difference is uniform on a parity coset. If its next r
iterates all lie inside a small fixed torus neighborhood of zero (sup norm <1/9 suffices since ||L||∞=7),
its centered lifts evolve linearly on that interval; they occupy in the fixed fundamental square a
parallelogram of unstable width O(λ^{−r}) and stable length O(1). Uniform F_m has mesh cells of diameter
O(λ^{−m/2}): put B=L^{-floor(m/2)}(L^m−I), both singular values ≍λ^{m/2}, since ||B||≲λ^{m/2} and |det
B|≍λ^m, and use B⁻¹Z². Hence the probability for a given pair of starting clocks is O(λ^{−r}+λ^{−m/2}).
Even after all ≤m² pairs of clocks, taking r≥(2+ε₁)log m/log λ with r=O(log m) makes this tend to zero.
The same implication holds for sufficiently small physical neighborhoods by uniform continuity of the
fixed conjugacy inverse. Proper-period endpoints have vanishing counting fraction. Averaging proves that
for 1−o(1) of eligible offsets, 1−o(1) of their edges (by arithmetic counts, not Gibbs weight) are
distinct primitive pairs **without** such a long small synchronous approach, and (1) bounds their
absolute subtotal as well. This does not claim that most edges have no shadow for the *particular*
v=(L^m−I)⁻¹e₁, nor that all offsets can be added simultaneously: such a sum contains a macroscopic part
of the full question.

The large-lag restriction for the general A theorem cannot simply be dropped: take A=L−I (|det|=4, even
integral entries), j=0, P=L, and the same horizontal v=(L^m−I)⁻¹e₁. By cyclic invariance the full
positive graph overlap is W(v), bounded below uniformly. From the stable/unstable Green kernel, centered
lifts of L^t v are O(λ^{−t}+λ^{−(m−t)}) away from the seam, so all but O(1) centered digits vanish; the
published Hölder potential comparison then gives W(v)≥c_τ>0 on the band. Removing imprimitive endpoints
costs exponentially little for this permutation graph; all remaining edges are interclass. This is a true
physical counterexample to a uniform **absolute** exponential bound absent the lag/rigidity proviso, not
to the conjectured signed law.

## Exact checks and status

Companion independent elementary arithmetic replay: 12,870 kernel/divisibility cases, m=1…65 and every
lag, six concrete nonsingular centralizers; 90 explicit G_m enumerations (up to m=5) for independent
kernel-vs-minors comparison; 1,089 odd m/lag four-way-kernel checks for I+L^j and 25,740 interclass
parity tests. Maximum actual computed kernel size 32,752, demonstrating why assuming bounded fibres for
moving A in all parities would be false. The [standalone exact
replay](../../computations/verification/physical_moving_two_clock_interclass_replay.js) checks these
arithmetic identities, not the Gibbs or amplitude estimates. The full fixed-coupling pair law, the signed
joint aggregate over all offsets, and Sine₂ remain open. No Lean certificate is claimed.