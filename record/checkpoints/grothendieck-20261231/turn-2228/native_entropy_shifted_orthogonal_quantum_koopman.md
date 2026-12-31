# Entropy-shifted orthogonal quantum Koopman normal form

**Theorem, scope.** In the same quantized smooth area-preserving uniformly hyperbolic map class with physical entropy χ strictly below linear structural entropy H, exact finite digit routing and the fixed-time coherent/Weyl calculus established in the native sources, fix β<H/(2χ), β>0. For the actual fixed map at base zero there is an exact common orthogonal PVM, with a number of blocks bounded by N^{2βχ/H+ε} for every fixed ε>0 sufficiently small (the construction depends on ε), negligible bad-block rank, and representatives y_j on the structural torus, such that all true routed holonomies on the box |l|≤N^β are, up to their scalar phases, polynomially close in normalized Hilbert--Schmidt norm to the commuting exact representation

    Z_l = Σ_j e(l·y_j) P_j,   Z_l Z_k=Z_{l+k}, Z_l*=Z_{−l}.

Moreover the SAME PVM admits a polynomially accurate sparse block approximation of the true U_N, with uniformly bounded row and column graph degree given by the linear structural map and one negligible bad block. This genuinely upgrades the mere covariance low-dimensional span to a commutative orthogonal algebra. It does NOT control operator norm or eigenphase motion on the microscopic scale. No Sine₂, J₂ or Half claim follows.

## 1. Typical physical Planck neighborhoods contract in structural coordinates

Use the notation and derivative bootstrap in `native_entropy_shifted_critical_holonomy_frame.md`. Pick β<γ<t0<H/(2χ), χ<a<H/(2t0), and small positive physical radius loss ε_phys, derivative loss κ and mollification loss κ₀ with

    a t0/H+2κ+κ₀ < 1/2−ε_phys.

Let T=floor(t0 log N/H). The common good area set A_N (for both signs and all long subsegments through ±T+2) has polynomially small complement by fixed map Gibbs LDP. The derivative bootstrap on good centers ensures that for x∈A_N and every y within r=N^-1/2+ε_phys physical distance,

    sup_{|j|≤T} dist(G^j x,G^j y)≤C N^κ exp(aT) r=o(1).

In fact the smallness condition N^{2κ} exp(aT)r=o(1) proves the nonlinear variation-of-constants induction; all short subsegments already accounted for by N^κ. Uniform continuity of the structural conjugacy h gives structural distance o(1) at all signed dates. Choose the unique small periodic lift of each difference. The integer discrepancy in d_{j+1}=S d_j mod Z² then vanishes, since both S d_j and d_{j+1} have norm o(1). Uniform linear hyperbolicity and both endpoint bounds yield

    dist(h(x),h(y))≤C λ^-T ≤ C N^-t0.

This is a typical local variation statement at a physical neighborhood larger than a coherent Planck radius; it is not a global regularity improvement of h.

## 2. Structural grid and exact positive-frame defect

Let M=ceil N^γ, shift the square torus mesh of side M^-1 uniformly over one mesh cell. The two-sided typical Gibbs cylinder cover of μ=h_*area at date T has exceptional μ mass at most N^-c and number of cylinders ≤C exp((χ+δ)(2T+1)) ≤ C N^{2t0(χ+δ)/H}<N^{1−c1} for sufficiently small δ. Each cylinder's structural diameter ≤C λ^-T is much less than the mesh side; every cylinder therefore intersects O(1) half-open mesh cells uniformly over shifts. Keep those cells individually and merge all remaining cells to one exceptional block. The union of kept cells has μ mass ≥1−N^-c. For any two torus points the probability over the shift that their original cells differ is at most C min(1,M dist). Merging cannot increase this mismatch.

Use the actual exact coherent frame N∫|g_x><g_x|dx=I; g_x need not be exactly normalized. The frame kernel K_N(x,y)=N|<g_x,g_y>|² is a probability coupling, with marginals ||g_x||²=1+O(e^-cN), and coherent tail beyond r=N^-1/2+ε_phys exponentially small. For the cell POVM B_i=AW(1_{h^-1 C_i}), we have the exact defect

    D=(1/N)Σ_i Tr(B_i−B_i²)
      =∫∫ K_N(x,y) 1_{cell(hx)≠cell(hy)} dxdy.

No normalized-vector correction is needed for this identity. By §1, the good and close pairs contribute at most CN^{γ−t0} on averaging over the shift. Other pairs cost at most C area(A_N^c)+C exp(−cN^{2ε_phys}). Thus the mean D is polynomially small; merging improves it.

## 3. Naimark rounding, dimension-free uniform functional calculus

For any finite POVM (B_i), let W v=(B_i^{1/2} v)_i, an isometry, P=WW*, Q_i the orthogonal coordinate blocks and E0=Σ_i Q_i P Q_i. Then

    ||P−E0||_F²=Tr(E0−E0²)=ND.

The threshold projection P'_0=1_{E0≥1/2}, commuting with all Q_i, has ||P'_0−E0||_F²≤ND and rank difference from N at most 2ND, using |1_{t≥1/2}−t|≤2t(1−t). Correct its rank within coordinate blocks to get rank-N P' at cost ≤sqrt(2ND). Thus ||P'−P||_F≤(2+sqrt(2))sqrt(ND). By principal angles choose an isometry V onto P' with ||V−W||_F≤||P'−P||_F. Then P_i=V* Q_i V is an exact orthogonal PVM summing to I. For any weights |z_i|≤1, subtraction of compressions of the one diagonal contraction Σ z_i Q_i gives

    ||Σ z_i(P_i−B_i)||_{2,N}≤2||V−W||_F/sqrt(N)≤C sqrt(D).

Also Σ||P_i−B_i||_1/N≤2||V−W||_F/sqrt(N) by factorization of each difference and Cauchy over the i-block Hilbert--Schmidt norms. In particular tr_N P_bad≤μ(bad)+O(e^-cN)+C sqrt(D)=o(1).

For each good cell choose y_j in that torus cell and for the merged bad cell choose any fixed y_bad. The model Z_l given above is exactly unitary and exactly multiplicative for ALL integer labels; on |l|≤N^β, the L²(μ) distance of the cell character from e(l·y) is bounded by CN^{β−γ}+2sqrt(μ(bad)). Anti-Wick normalized HS contractivity and the rounding bound give uniform polynomial HS approximation of AW(e(l·h)). The true projective trace approximation from balanced digit access through |j|≤β log N/H+O(1) in the entropy-shifted source, with bounded operator norms, supplies the same for the true H_l. The phase is label-dependent actual cocycle, not chosen as a fitted macroscopic random variable. The number of PVM blocks is ≤C N^{2t0(χ+δ)/H}, and choice of t0 arbitrarily close to β and δ small gives the stated exponent upper. The sharp fixed-captured-mass rank theorem also forces at least N^{2βχ/H-o(1)} nonzero blocks for these accurate PVMs, with no purity exponent claim.

Exact zero-base clock routing transports this PVM by U^j for a boosted label box, with the same errors. It does not show simultaneous diagonalization in one PVM for independent high boosts or all real base points. Integer deck transport carries the entire construction to the corresponding conjugate frame. Fixed-HS closeness is not an op homotopy, so it does not contradict small-label native Bott index one.

## 4. Actual bounded-degree sparse quantum Koopman block form

For fixed-time exact U_N and its correct state-map orientation F (F=G^-1 in the convention of the routed source, hF=S^-1h), consider the coupling

    K_U(x,y)=N|<g_x,U_N g_y>|².

Its marginals are the same as K_N by unitarity and frame resolution. Fixed-time anti-Wick Egorov and coherent localization give ∫K_U dist(x,F(y))²≤C/N: dominate squared torus distance by a fixed smooth nonnegative trigonometric distance squared centered at F(y), with C^k norms uniform in y; the classical composed symbol vanishes quadratically at y and the Egorov/coherent expectation error is O(N^-1). Thus probability outside physical r-neighbors of F(y) is O(N^-2ε_phys). F preserves area, so F(y) lies in the good set except polynomial small probability. On good/near pairs, dist(hx,S^-1 h(y))≤C N^-t0. Averaging over the same random grid shift makes the event that the cell of hx differs from cell of S^-1 h(y) polynomially rare. Pick a SINGLE shift for which both this mismatch and defect D are polynomially small by expectation of their sum; then merge the exceptional cells as before.

Keep directed good-to-good edges j←i whenever the structural target cell j intersects S^-1(source cell i), allowing boundary intersection in the closure. The number of incoming/outgoing good edges is uniformly bounded because S and S^-1 are fixed invertible linear maps and mesh cells are squares; torus boundary wrapping changes only a constant factor. The transitions involving a bad endpoint have total weight ≤2μ(bad)+o(1) by marginals. Thus

    Σ_{nonedges} tr_N(B_j U_N B_i U_N*) ≤ C N^-c.

Indeed tr_N(B_j U B_i U*) is exactly K_U mass for those endpoints. Replacing the two POVMs by PVM changes the whole transition law in l¹ by at most 2 Σ_i ||B_i−P_i||_1/N: split the difference by endpoint; for Hermitian D, positive C, |Tr D C|≤Tr |D| C, then sum the opposite positive POVM to I. Hence actual U_N obeys

    U_N^sharp=Σ_{good edges j←i} P_j U_N P_i,
    ||U_N−U_N^sharp||_{2,N}²≤C N^-c,
    ||U_N^sharp||op≤C.

The first estimate is the orthogonality identity of all block entries, the second is rectangular row/column degree Cauchy with each block norm ≤1. U_N^sharp is generally not unitary, not proved close in unnormalized trace norm, and its eigenangles are not a stand-in for those of U_N. The model is a controlled quantum graph/orthogonal algebra normal form at entropy shifted resolution; exploiting intra-block evolution and its long signed interactions remains essential.

Independent general and reconciliation workers provided and checked §§1–4, including the fixed-time Gaussian moment and bounded-degree sparse extension. This constructive result uses the native proved χ<H, fixed-time calculus and exact digit routing, not an ensemble averaging substitute.

### Stronger positive transition statement (independent audit)

Define the classical structural joint law π_ji=μ(C_i∩S C_j) in the state-map orientation hF=S^-1h, including bad merged cells. The same chosen random grid mismatch proof yields l¹ distance at most twice the mismatch plus exp-small marginal error between π_ji and the POVM law tr_N(B_j U B_i U*). Indeed couple the true y-marginal by x versus deterministic F(y); when their target cells agree the complete endpoint pair agrees. Merging cells contracts this distance. Rounding then gives

    Σ_{i,j}|tr_N(P_j U P_i U*)−π_ji|≤C N^-c.

Thus the exact positive quantum block transition probabilities (squared block HS norm /N) approximate the classical structural joint distribution in total l¹ at resolution beyond the bare half-clock, not merely a support graph. This does not identify multi-clock interference or the unmarked eigenphases.

A second route for Fourier coarse transport: the full-box one-step exotic good-symbol approximation and fixed-time Egorov transfer give ||U AW(f_l)U*−AW(f_{Ll})||_{1,N}≤N^-c for |l|≤CN^β (with consistent exact dual convention). Compare exact routed H_{Ll}=U H_l U*, and the two projective approximations; since the AW character has trace norm near one, the scalar phase choices agree up to O(N^-c). The model phases consequently satisfy ||U Z_l U*−Z_{Ll}||_{2,N}=O(N^-c). Average the squared scalar transition discrepancies with positive product Fejér weights on the label box. This yields a positive quadratic cutoff transport bound

    Σ_{i,j} tr_N(P_j U P_i U*) min(1,N^{2β}dist(y_i,S y_j)^2)≤C N^-c,

again with the orientation chosen consistently; no deterministic unique target is asserted at the finer grid resolution or at Heisenberg times.

## 5. Fixed signed tensor sum PVM: real improvement, precise correlation obstruction

For a fixed tensor common label F_l=⊗_a H_{ε_a l}^{(possibly conjugated)} on dimension d=N^k, use the signed structural sum y=Σ_a ±h(x_a), with signs of the actual character. The product coherent frame and same typical neighborhoods give the random grid defect proof verbatim for this structural factor. For the actual plus pair (dimension N²), the structural law ν=μ*μ has a nonzero Fourier coefficient because μ does, and product fixed Gibbs LDP gives the Haar rare-set grid count already proved in §5 of `native_entropy_shifted_critical_holonomy_frame.md`. Choose β>.5 sufficiently close to .5, γ>β and t0>γ still below the entropy propagation margin; choose a separate LDP clock t_LDP∈(0,γ) near .5 with 2γ−c_H t_LDP/H<1. The factor grid of mesh N^-γ then has J=o(N) retained blocks, exceptional rank o(N²), and uniform normalized HS projective approximation of F_l by an exact commuting PVM model on |l|≤N^β. This is stronger resolution than the previous coarse sum witness construction.

But the J=o(N) count is under AMBIENT product trace law ν, not the law of arbitrary correlated surviving reduced densities. Flat one-leg marginals let one replace each individual H_l by AW/PVM on a vector with squared error at most ||error||_{2,N}²+4||ρ_i−I/N||_1. They do NOT ensure the ambient bad sum block captures little mass for ρ_14: a correlated density can put all its weight in rank o(N²). Thus the tensor sum algebra alone does not bound Heisenberg peripheral rank. Products of individual PVMs avoid this marginal problem but their sum-cell count need not remain <N without a product-law hypothesis. This is a genuine distinction between ambient covariance, orthogonal structural approximation, and signed surviving correlations.

Finite verification: reconciliation worker reported 80 independent random POVM cases, 24 rank-correction controls, 1600 random shifted-grid controls; root script `check_entropy_pvm_stationary_freeze.py` replayed 150 independent PVM/sparse block systems. All passed. These are bounded finite kernel checks, not numerical verification of fixed tiny-τ asymptotics.

## 6. Precision and word-scale barrier for local nonlinear Ward tests

After scalar correction, suppose the uniform one-copy HS error on the entropy box is ε_N=O(N^-c). For every finite word in these marks and inverses, comparison with the corresponding Z_l word by unitary telescoping costs ≤word length·ε_N in normalized HS. Consequently any noncommutative polynomial of such words whose evaluation on the commuting representation vanishes has HS norm ≤ε_N times the sum of absolute coefficients times word lengths. At normalization N^α, α<c, and suitably subbudget length, ALL such finite-word commutative anomalies disappear in normalized HS. This does not control their scaled physical trace at finer normalizations, nor op Bott integers. Thus a local Ward method at stronger scale must amplify the genuine quantum defect, leave the entropy box, or use extra information.

The actual graph-free log-survival witnesses of the earlier sum-cell construction can be strengthened qualitatively in mark range: choose β<γ_sum<γ_one within the allowed entropy propagation margin, form exact product PVM from one-copy cells, group products by a randomly shifted coarse sum grid, and take unitary block-Haar V on these sum blocks. Each sum block character approximates the true plus tensor mark uniformly in normalized HS at polynomial rate for |l|≤N^β. The exact side-flat vec(V) therefore obeys simultaneous polynomial-small multiplicative defects throughout a genuinely supercritical box. Its conditional joining and uniform graph avoidance persist by one-body PVM summed trace error and the random sum-grid boundary mismatch, following the prior relative-independent construction. This is only at the new small exponent c, NOT the much sharper N^-.4 or N^-.5 defects of a true Heisenberg peripheral state. It is not a native Heisenberg survivor. It shows why increasing the mark range without improving the precision and long signed control is insufficient.

Independent sparse/transition replay subsequently added 100 random unitary and POVM/PVM joints, exact nonedge residual error ≤7.78e−16 and row-degree ratio≤.89585. Bare-cat coherent quadrature controls N≤61 checked exact mass error≤1.79e−14; no extrapolation to literal τ. Independent stationarity freeze finite replay in the companion packet: 3700 positive coefficients, 200 atomwise dyadic quadratures and 250 preconditioned log-derivative rounding checks all passed.
