# Exact cross-marker compression for arbitrary primitive periods and repetitions when the number of distinct excess names is logarithmically sparse

**Candidate physical theorem (independent review required).** Combine the finite-old-arc connector cf69869f with the positive conditional fresh product 97d410d1. Group all excess repetitions of one primitive into a single old arc; normalize by its exact ground eigenvalue rather than approximating trace. A uniform ground-resolvent coefficient estimate and marker-tail bound remove dependence on the repetition count. The actual primitive count bounds force a growing geometric mean of primitive durations for many distinct names, which supplies calibration capacity even using fixed small comparable apertures. This extends exact selected cancellation to arbitrary short, long, repeated excess profiles, even d=1, provided total number k of DISTINCT occupied excess names≤c_0 N/logN for a sufficiently small fixed c_0. All common laps and strict reflected/partial masks retained. The unused upper single-pair reservoir, terminal clocks, and possible high-distinct-name profiles beyond this c_0 remain open. No unweighted full W6/J2 claim.

## 1. Uniform ground-normalized multiplicity coefficients

Use actual TRACE1208 §1 Gaussian ground splitting Tγ=αγ Pγ+Bγ, mixed products zero; Pγ rank-one spectral projection, ground scalar αγ nonzero and includes exact winding/old phase; normalized transverse ||Bγ/αγ||≤q^d, ||Bγ/αγ||_1≤C q^d with fixed q=.175, d primitive period≥1. Also |αγ|≤.415^d (ground spectral radius ≤ actual monodromy op bound) and old repeated traversal r has exact ground scalar αγ^r. For the one-shore polynomial P_(γ,j)(T^d), write t=T^d and normalize ξ by y=αγ ξ:

    Σ_(j≥0) (P_(γ,j)(t)/αγ^j) y^j
        = [(1−yt)/(1−y)] Hγ(y,t),
    Hγ(y,t)= det(I−yt Bγ/αγ)/det(I−y Bγ/αγ).                          (1)

This follows exactly from ground/residual determinant factorization; no conjugation ensemble. On fixed |y|=2, |T|≤r_*>1 sufficiently near1, both determinant log series in H absolutely geometrically bounded (2(r_*q)^d<1 and trace norm uniform). Hγ−1 holomorphic bounded uniformly, degree of y^l coefficient h_l(t) at most l because numerator marker polynomial, h_0=1. Cauchy in y and t radius r_*^d gives weighted polynomial coefficient norm (weight r_* per T degree)

    ||h_l(T^d)||_(r_*) ≤ C(l+1)2^−l,   l≥1.

Multiplication by ground factor gives exactly for j≥1

    P_(γ,j)(T^d)/αγ^j = h_j(T^d)+(1−T^d) Σ_(l=0)^(j−1) h_l(T^d).

Thus uniformly ALL d,j≥1 (j=0 exact1),

    ||P_j/αγ^j||_1 ≤C,        ||P_j/αγ^j||_(r_*) ≤C r_*^d.             (2)

The crucial point is independent of j, even when j proportional to N for a fixed short primitive. Transverse determinant coefficients retained exactly. This also supplies exponentially decaying distribution in total marker degree relative to the single primitive length d, not repeated arc length jd.

## 2. Exact old profile scalar, improved if distinct-duration sum small

Fix compact separated I=[α,β], I'=[β',γ'] in (5/4,7/4), β<β', both positive length. Any actual balanced nonempty signed excess vector e of p=Σ eγ^+ dγ=Σ eγ^- dγ, p/N∈I. Let k=#supp e (DISTINCT names, positive/negative disjoint, k≥2), S=Σ_(γ∈supp e)dγ ≤2p, arbitrary eγ integer multiplicities. Define ground-phase product

    Z_e=Π_(γ∈supp e) αγ^(eγ^+) conjugate(αγ)^(eγ^-), nonzero.

Use Q=2N separate shore cutoff. Extract exact old degree x^p and normalized excess core

    E'_e = Π_(γ∈supp e) Σ_(j≥0) x^(jd) P_(j+eγ^+)(T^d) P*_(j+eγ^-)(S'^d)
                          /(αγ^(eγ^+) conjugate(αγ)^(eγ^-)),

where S' denotes the lower marker (not distinct-duration sum S). This keeps all common j on own names; unmatched other-name factors are actual Gγ. By (2), and |αγ|≤.415^d, ordinary ||E'_e||_1≤exp(Ck). On fixed coefficient weight radius 1<r≤r_* sufficiently near1, each supported-name normalized block norm≤C r^(2d), since extra common j factor |αγ|^(2j) r^(jd) geometric; normalized marker factors each ≤C r^d independent j and e. Hence ||E'_e||_r≤exp(Ck) r^(2S). All cutoffs exact.

The remaining matched factor over names NOT in e can be written rigorously

    Π_(γ∉supp e) Gγ = R_match(x,T,S') · L_(e,N),

with ||L_(e,N)||_1, ||L_(e,N)||_r ≤exp(Ck) on one fixed r>1. To avoid any short-name inverse falsehood, use the actual fixed-radius light construction of TRACE1249 with exact pressure zero from native_exact_quantum_modulus_pressure_zero_bloch_transfer. It is product of finitely many short Gγ factors (unlogged), times uniformly bounded exponential analytic light remainders including subtraction of corresponding reference short periods. Choose short threshold d0 fixed large, such that for every d≥d0 actual Gγ−1 has fixed-radius coefficient norm <1/2 by TRACE1208/1249. For excluded supported short names, simply OMIT their factor from the finite unlogged short product. No division at possible zeros. For excluded supported long names, multiply by Gγ^-1 in this coefficient norm, each ≤2 by geometric series. The remainder light stays the same, uniform analytic bound on fixed larger tridisk, implies weighted ℓ¹ on smaller r. Hence claimed norm ≤C 2^k. This is an exact germ identity, not dropping old phase/transverse factors, and all common other-name multipliers restored.

Thus the old actual full projected canonical subtotal is W_e=Z_e Xi_e, Xi_e response of x^p R_match L_(e,N) E'_e. As in c735a8b4 §1/8bf513d6, raw response of any monomial after R_match is O(N²) unscaled EXCEPT the unpaired equality mask A+B=N, which may cost O(N³) (all other partial/reflected and paired seams and central kink already bounded O(N²)). Since p0≥p≈N and marker support nonnegative, apply that precise bound to all coefficients of L E'. Its ordinary norm≤e^(Ck), weighted norm≤e^(Ck) r^(2S). Equality mask total marker degree exactly N has ordinary coefficient mass≤r^−N weighted norm. Therefore

    |Xi_e| ≤ e^(Ck) [1+ N r^(2S−N)],     and also ≤N e^(Ck).            (3)

In particular if S≤N/4 then |Xi_e|≤C e^(Ck), independent of N and repetition lengths; any exponential marker tail suppression only used on the actual unpaired equality row rather than full absolute marker sum. If S>N/4 use the coarse N e^(Ck). Xi_e invariant under independent overall primitive phase changes, since P_j and α homogeneous, common j phases cancel, and all matched factors invariant. No actual phase randomization.

## 3. Fresh loop slot count and finite old arc phase capacity

Impose k≤c_0 N/logN for sufficiently small fixed c_0>0 depending I,I', physical constants. Root each distinct primitive name ONCE at any of its dγ cuts (not e dγ cuts), and use its |eγ| repeated traversals as ONE old closed reference arc duration |eγ|dγ on its sign shore. Slot order deterministic. Thus root multiplicity exactly Π dγ; no factorial of repetitions. Choose target integer P/N∈I', L=P−p≈N and k common reference bridges of lengths floor/ceil L/k. Choose c_0 sufficiently small so every fresh length≥C_f logN with arbitrarily large fixed C_f needed by 97d410d1 per-flight positive atom/guard proof, using J=C_J logN and ratio C_f/C_J large. All fresh arcs long, old arcs can now have arbitrary positive finite durations. Even if all short gaps d=1, any length-5J comparison crosses only boundedly many seams, as old gaps alternate with fresh long intervals.

Use fixed sufficiently small macro comparable aperture Δ_0>0 (independent N, all chart support margins), common tangent-scaled boxes [.8Δ_0,1.0Δ_0], as finite-old connector cf69869f. The true prescribed old entry=(f^-1(u),s), exit=(u,g(s)); local prequantum relative phase after factoring old-root action is exact area A_x(u,s)−A_x(f^-1(u),s) (shore sign). Uniform monotone phase derivative ≍Δ_0 at every old duration≥1. Exact finite old scalar correction O(Δ_0^α), with uniform Hölder modulus, via two-ended contraction, not approximating old finite arc by independent infinite tails. Take fixed Δ_0 small enough that this single-slot scalar phase variation fits within angular margin. Ground old normalization α^r exactly as §1; long true target β ground comparison exp-small. Actual endpoint errors only from adjacent fresh long tails: full branch contraction and finite-connector response, polynomial (N,k) exp(−c min fresh) =o(1) by C_f large. All future/past local fresh half-seams retained; actual modulus factor bounded c^k..C^k relative to old ground and positive shared reference weights. No old long-tail assumption.

Use per-flight normalized smooth bump conditional product of 97d410d1 §§2–3 at J=C_J logN, min fresh≥C_f logN; atom relative errors e^(−cJ+O(logN)) and e^(−cm+C'J) are arbitrarily small polynomial with constants chosen. Fixed charts simplify positive endpoint conditioning (masses ≍Δ_0² constants). Total angle gate conditions one fresh stable coordinate, includes all exact finite old/scalar phases; uniform positive fraction from area sweep NΔ_0²≫1. Actual reference guard against ANY fixed old orbit track and fresh self/cross applies one/two normalized factors only; if an old gap short it cannot itself host an entire long false track, comparison against its periodically extended fixed reference only strengthens the imposed guard. No old-old constraints. Total guard failure o(1) via polynomial N union and large C_J. Actual strict cones hold branchwise. Exact two-cone finite positive calibration yields per-root weighted relative target sum ζ κ_k Z_e/N^k with κ_k=(c_* NΔ_0²)^k, as before. Summing roots/chart partitions yields exact presentation coefficient

    ζ (c_* Δ_0²)^k (Π dγ) Z_e.                                         (4)

No exponential old phase sum multiplied by approximation.

## 4. Finite-old gap recovery and global normalization

At insertion chart the incoming aligned fresh bridge seam discrepancy is in unstable label u−f^-1(u), outgoing aligned fresh bridge discrepancy is in stable label s−g(s). Under actual uniform one-step contraction margin <1/2 (near-linear fixed map normalized physical charts, can take <.3) these have comparable magnitudes ≥cΔ_0 and ≤CΔ_0, uniformly every positive old duration, including shortest. Narrow comparable offset interval and normalize tangent scales as in strict threshold 6dcdb98b; adjacent internal dates contract by actual >5 margin, giving one universal strict common threshold separating seam mismatch from inside close dates. Fixed Δ_0 chosen sufficiently small for nonlinear chart/tail margins; finite fresh endpoint errors o(Δ_0). Thus each bridge identified as exact full maximal aligned run, same as previous proof, without replacing f^-1(u) by u0 or g(s) by s0.

Primitive/distinct target proof compares any hypothetical cyclic equality on a fresh long bridge. In a length-5J subrun, opposite target hits only boundedly many fresh intervals (their lengths≥C_f logN≫5J) and one intervening old gap between consecutive fresh intervals, even when old gaps arbitrarily short. A long piece in old gap contradicts fresh-vs-old guard; different fresh/offset contradicts joint goodness; same exact offset forces zero cyclic shift or strict seam violation. Thus genuine primitive pair.

For fixed target pair and k distinct-name slots, candidate fresh intervals length≥cN/k with overlap≥CJ forcing same maximal true run by identical comparison. Others overlap<CJ and starts separated ≥c'N/k by chosen c_0, so ≤Ck candidate intervals across all e, shifts. Choose subset of k runs, cyclic order fixed, ≤k starting choices. Gap on one shore is finite old closed repeated reference arc; exact old trajectory recovered by same branch closure/expansivity along its whole gap, EVEN if duration short: if two old periodic roots track target gap with small fixed tolerance at all its dates, periodic extension repeats those comparisons, so expansivity gives same root. Least primitive period recovered from that exact repeated reference trajectory, hence multiplicity r=gap length/d, and distinct old names/signs recovered. Branch lift closure unique likewise. Cyclic gap order determines old slot order, no factorial ambiguity. There are ≤k C_1^k presentations (chart partition product total≤1), normalize M_k≥4k³C_1^k; sum across k≤∑1/(4k²)<1. Thus global actual target profile weights legal. This recovery uses true finite branch closeness O(Δ_0) to old reference (uniform two-ended estimate), not exponential old interior tail approximation.

## 5. Primitive counting supplies capacity even for short periods

By actual finite hyperbolic symbolic/linear conjugate primitive orbit count, #primitive names of period≤d ≤C Λ_+^d for fixed Λ_+>1. For any k distinct names, choose q_k=floor(c log k) with small fixed c>0, so at most C sqrt k names have d≤q_k. Hence

    Π dγ ≥ (c' log k)^(k−C sqrt k)

for all sufficiently large k; deleting any one name leaves the same lower bound with exponent k−1−C sqrt k. In particular these products beat exp(C k) for ANY fixed C eventually, no signed orbit statistics. For bounded k simply use dγ≥1 and S≤k max dγ.

Target high pair scalar Θ_N(P) bounded c≤Θ≤C as c735a8b4 (full matched/direct admitted). If Xi≠0 choose ζ=−Xi_e/|Xi_e|, normalized phase-invariant by §2. Exact per target clock negative ratio after M_k of (4) to old W_e is

    r_N(e,P) ≥ exp(−Ck) (Π dγ)/|Xi_e|,

absorbing fixed Δ_0 and M_k into C. This has a fixed positive lower bound independent of large N and every e in scope:
* If S≤N/4, use (3) |Xi|≤C exp(Ck), so ratio≥exp(−C'k) Πd. For large k product beats exponential; for bounded k positive fixed lower bound.
* If S>N/4, choose a name with d≥N/(4k), use |Xi|≤N exp(Ck). For large k remaining product beats exp(C'k) k; for bounded k product≥N/(4k) gives fixed positive lower.

Thus only O(1) distinct target clocks sufficient to reach ratio1, uniformly; positive leftover exact scaling. Arbitrary per-e weights/subsets canceled exactly, since (4) true per-root and no accumulated signed error. Full common assignments restored on both original and target old profiles. This is stronger capacity than required by Θ(N) available clocks.

**Boundary.** Covers arbitrary primitive periods incl fixed short orbits, arbitrarily many excess repeats per name, exact own common laps, all old partial/reflected/equality masks, if number of DISTINCT occupied names≤c_0 N/logN and p in compact separated lower interior. The explicit c_0 is small to guarantee sufficiently long fresh bridges; general crude period count bounds k≤C N/logN but not with the required small constant, so a real remaining high-distinct-name sector survives (unless different physical surgery removes it). Terminal clocks, unused upper reservoir, common-dependent weights for arbitrary small k remain open. The new finite-arc connector, ground-normalized uniform multiplicity, marker-tail removal of amplified equality for short total distinct duration, and period-product capacity are all actual structural gains; none evaluates the full native signed residual or J2/Sine2.
