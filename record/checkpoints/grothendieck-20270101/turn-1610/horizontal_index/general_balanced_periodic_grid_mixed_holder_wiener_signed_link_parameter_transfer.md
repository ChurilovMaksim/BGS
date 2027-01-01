# Balanced periodic-grid mixed Hölder–Wiener theorem for signed complete-core error transfer

**General theorem and actual use.** This is a new exact analytic criterion for the principal gap in *linked* fresh-flight insertion into unrelated complete primitive cores. Unlike multiplying a small pointwise physical error by the raw exponentially large half-density mass, it uses the true all-character trace cap on the balanced periodic group and costs only the Hölder regularity deficit of an endpoint-parameter error. We prove the grid theorem, its tensor/multiple distinct-name signed transfer, and a sufficient mixed-regularity criterion for open-flight endpoint approximation errors. This is not yet a full actual linked bridge reconstruction: the physical finite-shadow error and intrinsic recovery against additional unrelated core tracks require further control, explicitly distinguished below.

## 1. Exact single periodic-grid Hölder–Wiener bound

Let L be any fixed real hyperbolic diagonalizable integral determinant-one 2×2 matrix with eigenvalue moduli λ,λ^-1, λ>1 (the actual BGS L qualifies). For m≥1 with L^m−I invertible put G_m=ker(L^m−I) in T², M_m=|G_m|≈λ^m, and normalized Fourier coefficients over its finite character group

    fhat(χ)=M_m^-1 Σ_(x∈G_m) f(x) conjugate χ(x),
    ||f||_A(G_m)=Σ_χ |fhat(χ)|.

For 0<α<1 and a function f on G_m, use the *intrinsic discrete physical torus distance* in its Hölder norm:
    ||f||_(α,G)=||f||∞+sup_(x≠y∈G_m) |f(x)−f(y)|/dist(x,y)^α.

Then uniformly in m,

    ||f||_A(G_m) ≤ C_α λ^((1−α)m/2) ||f||_(α,G_m).        (1)

At α=1 the RHS is instead C(1+m)||f||_(1,G_m). No continuous extension, choice of smooth interpolant or extra logarithmic mesh loss needed.

**Balanced lattices.** Put s=floor(m/2), B_m=(L^m−I)^−1 L^s. Since L^s unimodular integral, B_m Z² is exactly the lift lattice of G_m, containing Z². In fixed stable/unstable eigenbasis the two singular scales of B_m are ≍λ^-m/2, since its eigenvalues along the expanding/contracting lines have moduli λ^s/|λ^m−1| and λ^-s/|λ^-m−1| (the signs in the negative-eigenvalue case are harmless). Thus both ||B_m|| and ||B_m^-1||^-1 comparable to Δ=λ^-m/2. Every point of T² has a grid point within CΔ. Characters are integer frequencies modulo the annihilator B_m^-T Z²; choose representatives in the balanced centered dual fundamental parallelogram B_m^-T[-1/2,1/2)^2. They satisfy |r|≤C Δ^-1 and |r·b_i|≤1/2 for the two columns b_i of B_m. This is the actual full periodic group, not a sampled square approximation.

**Dyadic shell energy.** For 1≤R≤κ Δ^-1 with κ fixed sufficiently small, consider a frequency shell R≤|r|<2R. For real v uniformly distributed in the disk radius 1/R, choose a nearest lift lattice point b(v)∈B_m Z², with |b(v)−v|≤CΔ (break ties deterministically); reduce to torus translation in G_m. Uniformly for r in shell,
    E_v |e(r·v)−1|² ≥ c>0.
Indeed after rescaling the integral is continuous in r/R on compact annulus, strictly positive by nonconstant linear phase. Replacement by e(r·b(v)) changes each factor by ≤C RΔ≤Cκ, so the same positive lower bound. Also dist(b(v),0)≤C/R. Apply normalized finite Parseval to f(x+b)−f(x), then average in v:
    Σ_(r in shell)|fhat(r)|² ≤ C E ||Δ_b f||²_(L²(G_m))
                           ≤ C ||f||²_(α,G_m) R^(−2α).
The number of frequency representatives in shell is ≤C R² because they are distinct integer frequencies. Cauchy–Schwarz gives shell Fourier ℓ¹ ≤C||f||_α R^(1−α).

For the remaining top region κΔ^-1≤|r|≤CΔ^-1, use the two fixed basis translations b_i themselves. Since r is a centered dual rep, max_i |r·b_i|≥cκ and each ≤1/2. Hence Σ_i |e(r·b_i)−1|²≥cκ'>0. Parseval bounds top ℓ² energy by C||f||²_α Δ^(2α); top count O(Δ^-2) gives ℓ¹≤C||f||_α Δ^(α−1). Sum dyadic shells, including the zero mode bounded by sup. For α<1 the geometric series gives (1); for α=1 there are O(1+m) shells. Constants account for finitely small m.

This bound is a discrete finite-period analogue of the usual Sobolev/Besov Fourier embedding with a finite balanced top scale. The point here is exact unaliased character reps and genuine finite differences within G_m: no extrapolation of continuous Hölder Fourier ℓ¹ convergence at the two-dimensional critical exponent.

## 2. Tensor mixed Hölder upgrade, no full-dimensional isotropic penalty

For finitely many periods m_1,…,m_r, function f on ∏_i G_{m_i}, and 0<α_i<1, define mixed Hölder norm

    ||f||_(mix α)=max over S⊆[r] and nonzero shifts b_i∈G_(m_i), i∈S
          ||(Π_(i∈S) Δ^(i)_{b_i})f||∞ · Π_(i∈S) dist(b_i,0)^(-α_i),

with empty set sup. It controls simultaneous differences, not merely separate Hölder norms with all other variables frozen. Then

    ||f||_A(∏ G_(m_i)) ≤ C_(r,α) ||f||_(mix α)
                                  λ^(Σ_i(1−α_i)m_i/2).   (2)

Proof: on a product dyadic shell for nonzero frequencies in coordinates S, choose independent averaging translations (or independent uniform choices from the two basis translations in top shells) as §1. Apply Parseval to the product difference operator Π Δ_i, whose Fourier multiplier is the product of individual e(r_i b_i)−1. Expected squared multiplier uniformly bounded below on this product shell. The mixed increment bound gives ℓ² energy ≤C||f||²_mix Π R_i^-2α_i in non-top coordinates and analogous Δ_i factors in top. Product integer shell counts give ℓ¹≤C||f||_mix Π R_i^(1−α_i). The zero-frequency coordinates simply use no difference. Sum product geometric series. The same proof allows α_i=1 with the corresponding factor C(1+m_i). No tensor probability independence of physical roots or phases is assumed.

## 3. Exact signed complete primitive-root transfer

In the actual literal BGS original fixed operator all-twist identity TRACE1958 §1 (and the exact all-character root transform used in TRACE1888 Eq9), for each finite character χ on G_m the signed full rooted amplitude β obeys

    |Σ_(x∈G_m) β_(N,m)(x) χ(x)| ≤ N.                    (3)

Common unit phases do not matter. For m in a fixed positive proportional clock band the proper-repeat absolute root sum O(1) (TRACE1888, TRACE1208) allows the same bound N+C on primitive roots. The complete primitive **rooted** sum is maintained here, not a selected arbitrary representative of each orbit. Any physical formula using all possible cut origins has such a rooted sum, with its exact known labeling/cut normalization kept separately.

For fixed r original independent core primitive rooted legs of periods m_i∼N, arbitrary positive/negative signs (conjugate β where appropriate), and any mixed-Hölder error f in their bare conjugacy root labels,

    |Σ_(all primitive root legs) f(x_1,…,x_r) Π_i β_i^(sign)(x_i)|
          ≤ (N+C)^r ||f||_A(∏G_m)
          ≤ polynomial(N) ||f||_mix λ^(Σ_i(1−α_i)m_i/2). (4)

The first inequality is exact finite Fourier expansion and factorization of the COMPLETE signed sums for each character, not replacement of raw phases by independent random characters. The same bound with a possibly larger polynomial holds if any same-period pairs of legs must be geometrically distinct. On each character product, enforce distinctness by inclusion-exclusion over the finitely many required pair inequalities. In a block with ≥2 legs forced to refer to the same primitive orbit of period m, write all roots as L^j times one representative; at most m^(blocksize−1) choices per rooted representative (overcount allowed for absolute estimate), all character products unit modulus. Since β is cyclically invariant, the block sum absolute ≤ m^(b−1) Σ_x |β(x)|^b ≤ C m^(b−1), using actual full squared amplitude mass O(1) and bounded max amplitude for b≥2. Singleton blocks still obey (3), and different periods cannot identify geometric primitive names. Inclusion-exclusion finite since r fixed, then sum Fourier ℓ¹. This also covers any prescribed fixed partition of complete equal-period pair groups. There is no bound here for an arbitrary selected individual primitive subset; completeness of each signed block is essential.

If an actual linked-insertion ideal-versus-true coefficient difference has mixed Hölder norm E_N in these r core root parameters, including arbitrary further polynomial count factors, a sufficient absolute smallness condition is

    E_N · exp[(logλ)/2 · Σ_i (1−α_i)m_i] ≤ N^-A

for every required fixed A (or with an explicit adequate polynomial exponent). This is much weaker than the naïve exp[(logλ)/2 Σ_i m_i] half-density absolute budget if α_i near1. For example E_N=exp(−cN) permits any fixed exponents with c>(logλ)/2 Σ_i (1−α_i)(m_i/N). If only E_N=e^-c√N, fixed α_i<1 at m_i∼N is NOT enough; one must instead obtain stronger regularity or faster actual error. This explicit rate distinction is why the criterion cannot be used to silently delete the generic bad geometry from earlier √N-atom estimates.

## 4. General endpoint atom transfer yields a small mixed parameter norm, under a precise joint regularity hypothesis

This is a deterministic functional lemma adapted to 1403c484 §4. Let the tuple of reference bridge endpoint variables z range in a fixed compact coordinate product (or a polynomial number of physical mesocharts). A finite positive measure ν on this tuple is the exact reference-flight weight and μ the prescribed product endpoint density model. Suppose there is a partition into atoms C (e.g. products of endpoint J-cylinder atoms) of z-diameter ≤δ with positive masses, such that

    |ν(C)−μ(C)|≤ ε μ(C)   for every atom,
    μ(total) ≤ M_0.                                       (5)

Zero-mass atoms of μ must also have zero ν mass; if a separately estimated bad branch set is removed, its total absolute mass can be added to the error under the same parameter norm bound. Suppose F(x_1,…,x_r; z) has mixed Hölder parameter regularity as in §2 **uniformly** in z, and in addition

    |Π_(i∈S) Δ^(i)_{b_i}(F(x;z)−F(x;z'))|
      ≤ M · dist(z,z')^η · Π_(i∈S) dist(b_i,0)^α_i       (6)

for every subset S, including empty (η>0 fixed). Here parameter x_i is the BARE conjugacy root label if applying (4); if F is in physical leaf coordinates, composition with the actual conjugacy must preserve the claimed exponents. Hypothesis (6) is a mixed Hölder estimate between each core parameter and the endpoint variables, not a consequence of joint continuity or of separate Hölder regularity alone.

Then the endpoint integration error function

    E(x)=∫ F(x;z)dν(z)−∫ F(x;z)dμ(z)

satisfies

    ||E||_mix ≤ C M M_0 (ε+δ^η)                           (7)

(with C depending on fixed dimensions, ε<1). Proof: apply any mixed difference Δ_S to F. On each atom evaluate at one representative z_C; the contribution of the constant-on-atom differences is bounded by εM μ(C) times Π |b_i|^α_i. The variation within the atom is bounded by M δ^η times Π |b_i|^α_i by (6), and its ν+μ mass ≤(2+ε)μ(C). Sum over atoms, divide by the mixed shift factors, take sup. In particular NO count of endpoint atoms enters. If there are multiple fixed independent reference flight measures, use product atom comparison (1+O(ε))^q, max diameter still O(δ); if a finite union of chart tuples is present, sum the corresponding M_0 weights. The exact positive flight proof of 1403c484 constructs this type of relative atom mass comparison by the normalized zero-pressure transfer, endpoint cylinders and a gap in each true open flight. Within an individual fixed chart aperture whose hard boundaries are independent of core parameters, discarding boundary atoms is a separate positive error, compatible with the same uniform F parameter norm.

In connection with linked insertion: at a cut point x=(u_x,s_x) on an old core cycle and open reference flight endpoints (u,s), the exact local relative phase is the four-corner leaf rectangle
    Q(u_x,s)+Q(u,s_x)−Q(u,s)−Q(u_x,s_x)
(up to orientation), plus actual local stable/quantum feedback factors. It is natural to use smooth endpoint masks centered at x and another core point y. For any proposed linked library for which these actual seam kernels and masks obey (6) with M polynomial in N and suitable exponents, the genuine reference-flight endpoint transfer error satisfies (7) and then (4). This would remove the previous exponential raw-core absolute budget for that transfer step alone. The fixed-degree core period pattern and actual total bridge clock must permit a large enough atom/mixing loss rate to meet the inequality following (4). Uniform (6) for the full literal seam/telescope errors is NOT proved merely by the known q_c Hölder bound; it may require mixed higher regularity, anisotropic coordinates, or a more exact Wiener representation.

**Remaining actual gaps:** (a) a genuine linked closed-shadow construction must give exact coefficient comparison of cut/spliced original core actions and positive reference bridge factors with a *small mixed parameter norm* (finite cyclic shadow error in sup alone is insufficient); (b) intrinsic bridge/cut recovery for independently unrelated old cores requires controlling duplicate presentations, including false tracks between a core and fresh bridge. If a geometric exclusion depends discontinuously on the old core, (6) and (7) need not hold. A continuous soft bridge mask can have (6), but selecting or discarding a hard bad-track subset cannot be justified by this lemma without additional signed control; (c) even with transfer and recovery, need an actual local signed seam integration that produces a sufficiently flexible constant/linking operator rather than an arbitrary complex phase reweighting. The theorem supplies a mathematically explicit new *route* to solving the exponential error barrier, not a proof of any unmarked core cancellation or a substitute for these missing steps.

## 5. Sharp regularity caution

One cannot replace the mixed norm with uniform separate Hölder seminorms and retain (2) in general: arbitrary Fourier phase arrangements across many endpoint coordinates need not have products of single-coordinate energy decay. Likewise (6) is stronger than joint C^γ of F; joint Hölder regularity alone typically loses exponent when controlling the mixed differences. This matters for actual stable leaf densities and feedback, where only fixed Hölder regularity may be immediately available. No assumption of p-dependent exact analyticity, full Wiener algebra closure, or all-time smooth conjugacy is made. The finite-group proof remains valid for any exponent supported by independent native estimates.
