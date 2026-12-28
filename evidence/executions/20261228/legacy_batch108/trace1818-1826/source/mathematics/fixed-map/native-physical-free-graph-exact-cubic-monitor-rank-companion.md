# Exact cubic native logarithmic near-lossless singular rank by invariant physical-free SUM graph measure

**Companion to BGS-TRACE-1818.** Exact cubic improvement: first three physical area points independent, last endpoint determined by nonlinear conjugacy signed sum, equivariant invariant graph. Exact free-three coherent marginal I/N³ and pointwise last projection≤I, hence cap N^-3; same actual packet/monitor loss and phase sine forms yield ≥cN³ unfiltered rank and ≥cN³/logN joint phase rank, uniform z. General fixed balanced r exponent2r−1 with stated true mask buffer, no last-leg area flatness or >log.

**Stronger companion to** `native-haar-sum-graph-near-cubic-monitor-singular-rank.md` SHA fd159a5d487e049fa5a25257b993c9f7501f0f264fd844f51adc6b2981910a3b. The previous measure was Haar on the linear conjugacy SUM graph and used physical Hölder ball caps, yielding rank N^{3b_tau}. Here select the independent **physical area** coordinates on the same nonlinear graph instead, eliminating all Hölder dimension loss and even the need for a Gaussian Schur estimate. Exact ordinary coherent resolution gives the covariance bound N^-3 directly. This proves an exact-order **cubic lower bound** on the number of near-lossless genuine complementary monitored singular directions at a fixed positive logarithmic clock; it does not assert a cubic upper bound or a superlogarithmic result.

Use the same literal tau=10^-80, N=41^n, actual balanced two-copy Q and R_l, actual hard broad total-label P at radius 2048 tau N, Haar permutation projector Π with PΠ=Π and QΠ=Π, E=ran P∩Π^⊥, A=P Q P|_E, as in the previous source and TRACE1817. There are constants c,c',a,γ>0 and C such that with H=floor(c log N), m=2H, all sufficiently large actual tower levels satisfy:

- A true subspace S_N⊂E of dimension ≥c' N³ on whose unit vectors V, ||A^m V||²≥1−C N^-γ and sum_{|l|_∞≤N^a}||(R_l−I)V||²≤C N^-γ. Thus at least c'N³ singular values of actual A^m are ≥1−C N^-γ.
- Uniformly every unit phase z, separately a true subspace S_{N,z}⊂E of dimension ≥c'N³/log N with the same two estimates and ||(Q−z)V||≤C/log N for all its unit vectors. No common intersection or mutual orthogonality across phases claimed.

These are true ordinary physical Hilbert-space singular-rank statements, not average transfer ranks; no physical area marginal of the dependent last leg is inferred. No full balanced Haar or pinned BGS conclusion.

## 1. Independent physical free coordinates and exact coherent covariance

Let m_0 be normalized physical area, invariant under F. With hF=Lh, define the continuous map

    G(x1,x2,y1)=h^-1(h(x1)+h(x2)−h(y1))

on three free physical torus points. Then G(Fx1,Fx2,Fy1)=F G(x1,x2,y1) exactly by linearity of L and conjugacy. Thus the probability η_free obtained by independent m_0 sampling of x1,x2,y1 and adjoining dependent y2=G(x1,x2,y1) is exactly F^×4-invariant. Its support is in the actual nonlinear equal-signed-conjugacy-sum relation, and lies in the same fixed ordinary total aperture interior margin used in TRACE1812/1817 and previous Haar-SUM graph proof. There is no assumption μ=h_*m_0 is Haar. Fourth marginal h^-1_*(μ*μ*check μ) need not be area. The first three physical coordinates are by construction independent area.

Round all physical coordinates to their nearest fixed equal-area mesh cells (ties irrelevant for each free area coordinate), and take the ordinary covariant Gaussian packet Ψ_0(x)=tensor of unit coherent vectors at these mesh points with conjugation on incoming arms. This is exact normalized packet as in TRACE1817. Put Ω_free=∫ |Ψ_0(x)><Ψ_0(x)| dη_free. Then tr Ω_free=1. Since the first three **free** physical coordinates remain independently uniform over the N² grid points after rounding, exact actual coherent resolution N^-1 sum_w |ψ_w><ψ_w|=I gives

    Tr_last Ω_free=(I/N)⊗(I/N)⊗(I/N)=I_free/N³ .

(The conjugated third packet has same resolution.) More strongly each integrand is a product of four rank-one positive projections, with the last projection≤I_last pointwise. Tensor positive order and integration therefore give exactly

    0≤Ω_free≤(I_free/N³)⊗I_last,  ||Ω_free||_op≤N^-3.        (1)

This simple inequality is stronger than needing a geometric Schur cap N^-3b_tau; no Gaussian overlap exponential estimate or ball cap required. The underlying physical ball cap is also exactly Cr^6 by the three area marginals' independence, but (1) is stronger with no constants. The ensemble is distinct from TRACE1817's relative-independent area-pair joining; that joining supplied classical area-product on *both* same-sign shores, while this free measure gives only the three independent free endpoints (thus outgoing area-product and the first incoming leg area). The price is not asserting the last marginal equals area or the selected quantum state is same-sign flat. That distinction is deliberate and essential.

## 2. Deterministic packet and free-date covariance transfer, including phases

Every point of η_free support obeys the exact total relation and fixed aperture buffer at all dates. Thus the deterministic pointwise packet calculus of TRACE1817 final §§2,4,6 applies unchanged, independently of distribution: for a small fixed c, H=floor(c log N) and packet dates |j|≤4H+4,

    ||(I−P)Q^j Ψ_0(x)||²≤C N^-κ,
    sup_{|l|_∞≤N^a}||(R_l−I)Q^j Ψ_0(x)||≤C N^-κ

for fixed κ>0 and initially small a>0, decrease them as before. This uses actual C^8 Weyl Egorov log corridor, actual quantitative subcritical holonomy symbols, and true positive coherent convolution to the ordinary hard mask. No area marginal is needed for either deterministic estimate. For common-clock sine phase filter cross traces (distinct simultaneous dates j,k), choose just one of the first three free area legs. That leg has exact area marginal and F-invariance, so TRACE1817 §3 physical short-return estimate applies, giving

    |∫ <Q^k Ψ_0(x),Q^j Ψ_0(x)> dη_free|≤C N^-κ'   (j≠k)

uniform throughout corridor: separated actual packet centers use positive localization overlap, exceptional self-return mass inverse-power; other factors ≤1. We do not need independent-clock Fourier tuple tests or return estimates on the dependent last leg. This checks every distribution-sensitive estimate used by the rank proof.

Apply Sections 4 and 5 of the previous Haar-SUM graph rank source exactly, replacing Ω_G by Ω_free: for unfiltered Z with covariance Ω_free, project x=J_E Z, J_E=P(I−Π), to true E. Trace remains 1−o(1) from pointwise exterior and Haar cost ≤2/N³. The covariance of x has op norm≤N^-3 by (1). Expected free exterior at each d≤2H and summed subcritical winding defects are inverse-power (a sufficiently decreased to absorb O(N^{2a}) terms). Exact monitor/free telescoping and positive leakage form L_m=I_E−(A^m)*A^m yield tr(L_m Λ^c)=O(N^-γ) exactly as previous §4. Positive combined compressed form N^η0[L_m+sum (R_l−I)*(R_l−I)|_E], small covariance trace, and spectral good projection yield covariance mass≥1/2 on its eigenvalues ≤1. Its rank is therefore ≥N³/2 by the op cap (1). All its unit vectors satisfy first theorem and true variational principle gives genuine singular lower count.

For arbitrary fixed |z|=1 use normalized sine phase coefficients a_j z^-j, a_j=sqrt(2/(H+1)) sin(π(j+1)/(H+1)), j=0,…,H−1. Filter op norm≤sqrt H gives covariance cap H/N³. The common offdiagonal mean trace estimate just verified and sine Dirichlet difference (up to unit scalar phases) give trace 1+o(1) and expected squared (Q−z) defect≤C/H² uniformly z. Pointwise (7)-type packet exterior/holonomy estimates for dates through 3H give small free exterior and summed winding cost after projecting; Haar cost ≤2H/N³. Thus the previous §5 positive combined form H²(Q−z)*(Q−z)|_E+N^η0[L_m+sum (R_l−I)*(R_l−I)|_E] has bounded covariance trace. The good spectral subspace has covariance mass≥1/2 and dimension≥N³/(2H) by the exact cap. Positivity gives all unit-vector bounds stated. This proves exact cubic and uniform phase-cubic/log at the native broad log block, without changing any proof of the earlier independent source.

## 3. Fixed general balanced degree, explicit geometric condition

In fixed degree r, take the first 2r−1 physical endpoints independent area and the last of the negative-sign endpoints determined by h-signed addition; exact graph equivariance and area invariance unchanged. Free endpoint coherent grid law exactly product-uniform, and pointwise last projection≤I gives exact Ω_free≤I_free/N^{2r−1}⊗I_last, independent of any Hölder dimension exponent. Thus the same proof yields rank≥c_r N^{2r−1} and phase-restricted rank≥c_r N^{2r−1}/log N at a fixed positive log clock **whenever** the degree-r genuine hard ordinary signed-total mask contains the exact physical graph's ordinary total support with fixed interior buffer and includes permutation invariants. As in earlier source, all constants depend on fixed r; pointwise product estimates and independent-pair coherent convolution cost only fixed factors. Haar cost ≤r! times covariance norm. No feasibility assertion for arbitrary growing r or masks crossing centered seams. Actual r=2 native 2048 tau N mask fully checked.

## 4. Consequences and exact boundaries

The Hölder-Schur proof for h-Haar graph remains valid and is useful when that particular invariant law is required. This physical-free measure proves strictly stronger exponent, N³, and is simpler because exact three-leg quantum resolution beats an approximate phase-space packing estimate. It is not a quantum Haar design, not an actual Gibbs area-pair joining across both shores, and not a direct method to enforce area flatness of all four marginals. The lower bound concerns true singular values of hard ordinary Q monitor at fixed logarithmic time, not eigenvalues of nonnormal A, finite future word transfer at polynomial clocks, or further turns m≫log N. It is consistent with known finite strict leakage and all presently possible polylogarithmic broad half-gaps. No higher-time trace formula or pin limit implied. All proof uses inherited native packet calculus plus exact positive marginal covariance and elementary spectral Markov; no new load-bearing external theorem.
