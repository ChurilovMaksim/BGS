# Actual near-cubic logarithmic monitored singular rank from Haar measure on the conjugacy SUM graph

**Registry:** BGS-TRACE-1818. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**New actual fixed-physical-strength rank lower bound, complementary to the diffuse area-marginal quasimodes of TRACE1817.** At literal tau=10^-80, N=41^n, actual balanced two-copy ordinary clock Q=U_N⊗U_N⊗overline U_N⊗overline U_N, actual integer-loop R_l, TRUE ordinary broad total-Weyl hard mask P of radius 2048 tau N (TRACE1603), and Haar fixed permutation projection Π, put E=ran P∩Π^⊥ and A=P Q P|_E. This theorem uses a different exact invariant classical measure, Haar on the six-dimensional linear equal-SUM graph transported to physical coordinates. It does NOT assert area-flat one-leg marginals for this new ensemble. It concerns true singular values at a specified logarithmic block, not eigenvalues or longer-time transfer powers.

Let b=b_tau=(1+10^-70)^-1 be the established global Hölder exponent for the actual h, hF=Lh, from the literal source geometry (TRACE1307 directly uses this exponent for h; TRACE1290 gives the value). Then there exist fixed positive constants c,C,a,γ such that for H=floor(c log N), m=2H, and all large actual tower levels:

1. At least c' N^{3b} singular values of A^m are ≥1−C N^-γ. More strongly a linear subspace S_N⊂E of dimension ≥c' N^{3b} satisfies for every unit vector V∈S_N

    sum_{|l|_∞≤N^a} ||(R_l−I)V||² ≤ C N^-γ,
    ||A^m V||² ≥ 1−C N^-γ.                                  (1)

2. For EVERY |z|=1 separately, uniformly in z, there is a linear S_{N,z}⊂E of dimension ≥c' N^{3b}/log N on which every unit vector satisfies (1) and

    ||(Q−z)V|| ≤ C/log N.                                    (2)

No orthogonality or simultaneous intersections between the S_{N,z} are claimed, nor any upper bound on the number of near-lossless singular values. The exponent 3b=3−O(10^-70) is genuinely near-cubic, much larger than the N²/log N lower bound for the different ensemble of TRACE1817. Both survive a fixed positive multiple of log N, not superlogarithmic times. The independent all-periodic finite future transfer upper rank at polynomial clocks (TRACE1309) is a different operator/time regime.

## 1. An exact native classical graph and a uniform high-dimensional ball cap

Write T² for the linear h-coordinate torus, with normalized Haar ℓ. Define compact subgroup

    S_h={ (p1,p2,q1,q2)∈(T²)^4 : p1+p2−q1−q2=0 }.

The map (p1,p2,q1)↦(p1,p2,q1,p1+p2−q1) is a continuous group isomorphism from (T²)^3 onto S_h. Its inverse is projection onto the first three factors. Let μ_G be its normalized Haar probability (i.e. first three coordinates independent ℓ), and η=(h^-1)^×4_* μ_G. Simultaneous L^×4 is a group automorphism on S_h and preserves μ_G, so η is exactly F^×4-invariant. Each of the four h-coordinate marginals is ℓ (last coordinate also Haar by adding an independent Haar coordinate). It is not assumed that h^-1_*ℓ is physical area, which would generally be false at the literal nonlinear kick.

Use a fixed physical product maximum torus metric d, equivalent to the adapted coordinates. For any center x∈(T²)^4, any 0<r≤1, each physical coordinate within r maps under h to a torus ball of radius C r^b by the stated global Hölder bound, with ambient fixed constants. In particular all first three coordinates of a graph point in B(x,r) lie in these three h-balls, independent Haar under μ_G. Since a Haar two-dimensional torus ball of radius Cr^b has mass ≤C' r^{2b} (adjust constant for large r),

    η(B(x,r)) ≤ C r^{6b}                                    (3)

uniformly at **every** center x, whether on S or outside. This uses no pressure, conditional Gibbs measure regularity, or generic dimension formula. The graph is the actual full nonlinear equal-holonomy relation in physical coordinates. Near-identity structural conjugacy and its fixed adapted margin in TRACE1259/1286/1317 imply exactly the same strict ordinary-total aperture buffer as in TRACE1812 §7 and TRACE1817 §6 at every graph point (not just almost every point under the area-product self-joining). Thus all η packets at all classical dates lie inside that fixed smaller ordinary aperture.

## 2. Uniform Gaussian Gram spectral cap at quantum resolution

For each physical tuple x choose nearest actual Gaussian coherent mesh point in each coordinate, with fixed deterministic rounding and error ≤C/N. Let Ψ_0(x) be their normalized tensor product, conjugating the incoming leg coherent vectors exactly as native vectorization. Its Hilbert norm is one. Let Ω_G=∫ |Ψ_0(x)><Ψ_0(x)| dη(x). Then tr Ω_G=1.

The actual fixed adapted discrete Gaussian overlap bound, proved by periodized Gaussian Poisson calculation in TRACE1286, is

    |<ψ_w,ψ_{w'}>| ≤ C exp(−cN dist(w,w')²)+C exp(−cN)

for physical grid centers in centered torus distance. The conjugate legs have the same absolute overlap. The product overlap of Ψ_0(x),Ψ_0(y) is bounded by the largest-distance factor (other absolute overlaps≤1). Since rounding changes distance by at most C/N, the elementary inequality (d−s)_+²≥d²/2−s² gives uniformly

    |<Ψ_0(x),Ψ_0(y)>| ≤ C exp(−c' N d(x,y)²)+C exp(−c' N).    (4)

Equation (3) and dyadic annuli centered at x yield

    sup_x ∫ |<Ψ_0(x),Ψ_0(y)>| dη(y) ≤ C N^{-3b}.              (5)

Indeed the inner ball radius N^-1/2 has mass ≤C N^-3b. On annulus 2^{j−1}N^-1/2<d≤2^jN^-1/2, j≥1, kernel bound ≤C e^(−c'4^{j−1})+Ce^-c'N, while mass ≤C 2^{6bj}N^-3b (cap by 1 if radius exceeds torus diameter). The series of first bounds is finite uniformly N; the common e^-c'N term integrated once over η total mass is harmless. No loss of log powers needed. Complex Gram kernel is Hermitian in pair arguments, so its uniform row and column absolute integrals obey (5).

Define bounded synthesis T:L²(η)→physical four-leg Hilbert space, Tf=∫ Ψ_0(x) f(x) dη(x), linear with the usual conjugation choice. Then TT*=Ω_G and T*T is Gram kernel (4). The Schur inequality follows directly by Cauchy with absolute kernel weights: ||T*T f||²≤M∫∫ |K(x,y)| |f(y)|² dη(y)dη(x)≤M²||f||² where M is (5). Consequently

    ||Ω_G||_op=||T*T||_op≤C N^{-3b}.                          (6)

This is the high-rank mechanism. The earlier product-area Gaussian covariance bound N^-2 did not exploit a six-dimensional coherent parameter distribution. Here η is a probability on the actual full invariant relation and its ball cap follows from three free torus variables. No assumption of exact independent quantum packet vectors or orthogonal Gram matrix.

## 3. Exact packet propagation, uniform subcritical winding and broad exterior at logarithmic dates

We apply the verified TRACE1817 final packet calculus, source `native-logarithmic-nonpair-packet-filter-high-rank-quasimodes-final.md` SHA 56d221550059732a8681c9869295509c31aef70613b15af22c82d8cabce3a9b2, §§2,4,6. Its deterministic estimates use only actual pointwise packet localization at dates |j|≤4H+4, the fixed Hölder char e(l·h), exact equal conjugacy sum, and genuine broad interior buffer. All of these apply pointwise to every center x in support η. They did not require area marginals for these deterministic parts. Explicitly, with r_N=N^-1/100 and sufficiently small c, true U_N^j packet Husimi mass outside the radius Cr_N about F^j x_i is ≤C N^-κ0 by actual C^8 one-step Weyl Duhamel and AW comparison. Product localization and actual holonomy approximation uniformly subcritical l give

    sup_{|l|_∞≤N^a} ||(R_l−I) Ψ_j(x)|| ≤ C N^-κ,
    ||(I−P) Ψ_j(x)||² ≤ C N^-κ,                              (7)

uniform |j|≤4H+4 and x∈S. Here Ψ_j=Q^j Ψ_0, a>0 can be decreased while κ fixed smaller than the positive initial margins; choose a tiny enough that 2a<κ/4. The second bound uses the exact two-pair positive Husimi-to-Weyl convolution with combined ambiguity variance O(N), fixed physical margin c_tau N, and true hard P, as in TRACE1812/1817. All constants fixed at the actual literal τ. No extrapolation to polynomial dates or huge-winding full common frame.

For clock filtering we also need short-return cross traces. Under η the h-coordinate of any individual leg is Haar, not the physical area law; this actually gives a simpler estimate. If physical d(F^t x_i,x_i)≤C r_N for nonzero signed t in the corridor, Hölder h gives torus distance ||(L^t−I)h(x_i)||≤C r_N^b. The integer matrix L^t−I has nonzero determinant for every t≠0; its torus endomorphism is onto and pushes normalized Haar to Haar (uniqueness of Haar, or Fourier annihilation). Hence the return probability is ≤C r_N^{2b} uniformly in all nonzero t. Invariance of η transfers to any two dates. The actual packet overlap estimate between separated centers from TRACE1817 §2 applies, bounding one selected leg and the other factors by one. Therefore there exists κ'>0 such that uniformly distinct dates in the required corridor

    |∫ <Ψ_k(x),Ψ_j(x)> dη(x)| ≤ C N^-κ'.                     (8)

The same works with one leg independently dated against the others, but no angle law is needed for the rank theorem. No determinant growth or assumption of physical area marginals in (8).

## 4. Unfiltered covariance and uniform near-lossless singular subspace of rank near N³

Let Z be any random vector of covariance Ω_G (a proper complex Gaussian suffices, but only second moments are used here; finite rounded-grid sampling also suffices). Put J=P(I−Π), x=JZ, Λ_c=JΩ_G J. Haar Π rank two, PΠ=Π and Q fixes Π exactly. From (6),(7), tr Λ_c=1−O(N^-κ'') for some κ''>0, ||Λ_c||≤C N^-3b, and E||Z−x||²=O(N^-κ''). In fact the mask loss integrates (7), the Haar loss ≤2||Ω_G||, and J is orthogonal. For every integer 0≤d≤2H, true full Q^d compares Z and x with this same squared norm expectation error; by (7),

    E||(I−P)Q^d x||² ≤ C N^-κ'',
    E||(R_l−I)x||² ≤ C N^-κ'' uniformly |l|_∞≤N^a.

Decrease a before summing to keep 2a<κ''/4. E is A-invariant since Q fixes Π and PΠ=Π; actual monitor/free recurrence for any x∈E is

    ||A^{d+1}x−Q^{d+1}x||≤||A^d x−Q^d x||+||(I−P)Q^{d+1}x||.

Apply Cauchy to its unnormalized random squared telescope to bound E||A^m x−Q^m x||²≤C m² N^-κ''. The positive leakage form L_m=I_E−(A^m)* A^m then has tr(L_m Λ_c)=E(||x||²−||A^m x||²) at most 2 sqrt(E||x||²) sqrt(E||A^m x−Q^m x||²)=O(N^-κ''' ) after decreasing exponent to absorb H. Summed winding squared defects likewise O(N^-κ'''). Define on E the positive form

    B = N^η0 [ L_m + sum_{|l|_∞≤N^a}(R_l−I)*(R_l−I)|_E ],

where restriction means compression of full positive forms and η0>0 sufficiently small. Then tr(B Λ_c)≤1/4 eventually and tr Λ_c≥3/4. Spectral projector J_good=1_[0,1](B) satisfies tr((I−J_good)Λ_c)≤tr(BΛ_c) because B≥I on that complement, no commutation assumed. Thus tr(J_good Λ_c)≥1/2; by op bound (6), rank J_good≥ c' N^{3b}. On its unit vectors each positive term bounded by 1, hence (1) with exponent η0. Min-max for (A^m)*A^m gives that many singular values ≥sqrt(1−N^-η0). Every earlier clock norm along those vectors is at least the last by contraction. This proves first theorem.

## 5. All clock phases separately and near-cubic/log joint subspaces

For arbitrary |z|=1 let a_j=sqrt(2/(H+1)) sin(π(j+1)/(H+1)), j=0,…,H−1, and F_{H,z}(Q)=sum a_j z^{-j} Q^j. Its op norm≤sqrt H. Y_z=F_{H,z}Z has covariance Λ_z, so ||Λ_z||≤C H N^-3b. Equation (8) and diagonal norm one give tr Λ_z=1+O(HN^-κ') uniformly z. The coefficients of (Q−z)F_{H,z} are the same sine Dirichlet differences up to unit phases (for coefficient Q^k, z^{1−k}(a_{k−1}−a_k), zero endpoints). Thus sum of squared moduli=4sin²(π/(2(H+1)))=O(H^-2) and squared sum absolute values≤(H+1) times that. Equation (8) yields uniform E||(Q−z)Y_z||²≤C/H². Formula (7) applied to filtered dates d+j≤3H, Cauchy over a_j, gives

    sup_{d≤2H} E||(I−P)Q^dY_z||² ≤ C H N^-κ,
    sup_{|l|_∞≤N^a} E||(R_l−I)Y_z||² ≤ C H N^-κ .

Project x_z=JY_z, exactly as §4. Haar cost≤2C H N^-3b, op cap C H N^-3b, trace 1+o(1); after absorbing harmless log factors and reducing exponents the positive loss+summed-windings expectation remains inverse-power, and expected squared clock defect stays≤C/H². Put

    B_z=H²(Q−z)*(Q−z)|_E
         + N^η0 [L_m+sum_{|l|_∞≤N^a}(R_l−I)*(R_l−I)|_E].

Then tr(B_z JΛ_z J)≤C_0 uniformly z. Spectral projector onto eigenvalues≤4C_0 has covariance mass≥1/2 eventually, rank≥c' N^{3b}/H by op cap, and all its unit vectors satisfy (1),(2) by positivity. All constants independent of z; no claim that these vectors are actual Q eigenspaces, eigenvalues of nonnormal A, or common to multiple z. This proves second theorem.

## 6. General fixed degree version and boundaries

The geometric Gram mechanism works in any fixed balanced degree r with 2r physical legs and global h Hölder exponent b: equal-SUM graph kernel of signed addition is a (4r−2)-dimensional torus, parameterized by all but one endpoint independently Haar. For the pushed-forward graph measure η_r, uniform physical ball cap C_r ρ^{(4r−2)b}, actual product Gaussian overlap Schur cap C_r N^{-(2r−1)b}. Every leg in h coordinates Haar, so uniform nonzero-date return cap remains Cρ^{2b}. The same proof gives almost-lossless rank≥c_r N^{(2r−1)b} and phase-restricted rank≥c_r N^{(2r−1)b}/log N, at a fixed positive logarithmic clock, **provided** the degree-r genuine hard ordinary signed-total mask has a fixed interior torus buffer containing that graph's physical total support and includes Haar invariants. This condition is automatic in the actual r=2 fixed radius by checked margin; for other fixed r take a mask radius sufficiently large compared with 2r times the established displacement bound and still below centered seam if feasible. The actual positive convolution for 2r endpoints is obtained by independently translating each of r opposite-sign pairs, removing distinct pair Weyl labels exactly; sum of r ambiguity vectors has centered second moment O_r(N) by cyclic triangle/Cauchy, so the same fixed margin Chebyshev bound holds. Fixed tensor product comparisons cost only a factor depending on r and all constants may depend on fixed r. No claim for growing r, too-large wraps, or a particular unverified degree-r mask.

This theorem does not impose physical area marginals, and thus does not replace TRACE1817's stronger individual diffuse-area-marginal statement; it proves a larger **true singular rank** by a different exact graph ensemble. It is not a trace moment asymptotic, does not identify a fixed-pin spectral observable or eigenvalue statistics, and does not contradict a polylogarithmic monitored half-gap or the finite future transfer subcubic upper bounds at polynomial clocks (TRACE1309). It rules out a low-rank contraction claim at this actual logarithmic block and shows that full nonlinear equal-holonomy graph geometry contains a genuinely large native quantum near-lossless sector even away from the abstract finite-model issue. No direct external theorem enters: Haar invariance, Cauchy, spectral min-max and Schur estimate are elementary, and actual pointwise packet/source calculations inherited exactly as identified. Suggested finite checks: exact modular signed-SUM graph cardinality/product coordinates, surjective nondegenerate integer matrix finite analogue where determinant invertible, Gram annulus exponent, positive projector trace/rank, phase sine coefficient boundary identity; no full analytic Lean proof claimed.
