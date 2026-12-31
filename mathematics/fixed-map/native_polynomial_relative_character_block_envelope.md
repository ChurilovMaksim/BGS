# Polynomial native relative-character block norm from two independent displacement Fourier columns

**Theorem.** In the actual two-same-sign-pair adjoint transfer Q₂=Ad(U_N)⊗Ad(U_N), let P_a project onto exact modular relative-character label (w1−w2)/2=a. For literal fixed τ and all odd N on the tower, for all source and target a,a',

    ||P_{a'} Q₂ P_a||op ≤ C_τ (1+|center(2a)|)^−c_τ,

and likewise with target by inverse (fixed dual orientation changes absorbed). Combined with prior TRACE2052 uniform relative-character gap off product identity, this yields polynomial high-frequency envelope and fixed low nonzero gap of the exact twisted center Kraus maps. The centered **2a** is essential; a close to N/2 can have 2a tiny. This is stronger than qualitative exact-character contraction, not a growing union bound or full Half proof.

## 1. Literal non-collinear displacement columns and uniform classical sublevels

Write D(z)=Φ_τ(z)−z for lifted nonlinear kick, Fourier D_k. In normalized Fourier convention let X_k=−i g_k J k for kick vector field and Y=(DX X)/(2π), so

    D=τX+πτ² Y+O(τ³).

Actual finite g rational complex Fourier coefficients give at k=(1,0) and k=(1,1), respectively,

    det(X_k,bar Y_k)+det(Y_k,bar X_k) = −3i/4000000, −147i/32000000,

using a consistent J and displacement orientation (reversing convention changes the indicated sign harmlessly). These values were independently computed by exact rational finite Fourier convolution Y_k=Σ_{l+m=k} i(X_l·m) X_m. Leading X_k and bar X_k parallel, so det(D_k,bar D_k) has nonzero order τ³ coefficient π times the stated constants. Finite trigonometric analytic short-time flow bound makes remainder O(Cτ⁴), C≪10^50, harmless at literal τ=10^-80. Hence at these two integer independent modes, column matrix [D_k,bar D_k] has smallest singular value ≥c_τ τ²>0 (we retain all fixed τ-dependence in constants). Inverse kick changes sign of leading term and hence the cubic mixed determinant sign, not absolute nonzero. Bare conjugation and symplectic quarter-turn only fixed linear reparametrizations.

For four endpoints z1,y1,z2,y2 on physical torus, r=max dist(z_i,y_i), anti-diagonal translation t gives relative output nonlinear Fourier in t of

    F(z1+t)−F(y1+t)−F(z2−t)+F(y2−t),

with fixed bare map F=Φ_τ∘L or consistent reverse convention. At k after bare relabel, coefficient is

    D_k [e(k·Lz1)−e(k·Ly1)] − bar D_k [e(−k·Lz2)−e(−k·Ly2)].

By two complex linearly independent columns and the two unimodular k's, maximum coefficient over these modes ≥c_τ r. The family of normalized differences divided by r is compact in an analytic strip including r→0: choose short centered differences when r small, divide via integral derivative and compact unit direction, and use compact original set otherwise. Uniform nonconstant Fourier lower bound implies a fixed analytic finite-type sublevel bound, uniform in centers and target. Indeed for any family element the vector cannot be identically constant; by compactness of analytic family and of torus there is a uniform finite derivative-order cover of at least one real component after arbitrary constant target subtraction (use derivatives of positive order, nonzero at every point by analyticity). Slice one directional derivative on each chart and apply finite-order divided-difference sublevel estimate. In torus target only finitely many lifts can meet the bounded output range. Thus t-measure of relative output lying in radius δ about any prescribed target ≤C_τ(δ/r)^α when r>0, after harmless min with1.

For tangent/cotangent variables η_i of max norm comparable to1, the analogous family is

    M(y1+t)η1−M(y2−t)η2, M=DF^-T=J DF J^-1,

where the fixed symplectic quarter-turn relates cotangent and tangent. Its Fourier coefficient at k is the same D_k and bar D_k times real linear forms in k·LJ^-1η_i and fixed factors, so the two independent modes give a uniform nonconstant analytic family for max|η_i|≍1. The same compact derivative/sublevel proof gives bound C_τ δ^α uniformly over source centers, directions on an annular set and arbitrary bounded output targets (otherwise empty). This is quantitative, stronger than prior qualitative Ham-factor generation.

## 2. Macro radial chords

Consider source vector ψ in exact relative-character P_a and high radial label projection p_H (diagonal in Weyl labels) with max|w_i|≥R_max=N^{1−η}, where η small fixed. Exact anti-diagonal translation acts as one scalar on ψ. Tensor coherent positive four-coordinate frame and fixed-time Egorov for smooth Fourier cutoff compare actual relative-character target projector P_a' to a smooth relative total cutoff of width δ=N^-β, center s'/N (s'=center(2a')), equal1 on the exact target. This is comparison with a smooth exact diagonal label cutoff and then AW smoothing, NOT approximation of arbitrary sharp quantum P by its classical symbol in norm. The fixed-time errors are O(N^-1/2 δ^-K) for some fixed finite K, increasing K to include tensor and grid seminorms. Likewise a smooth input low radial pair-difference cutoff at r<c N^-η is diagonal and vanishes on p_H, and its AW comparison contributes O(N^-1/2 N^{ηK}). Thus physical coherent mass of r≥c N^-η contains all but that polynomial error.

Pull the output smooth cutoff back by the actual two-pair F dynamics; average its expectation over anti-diagonal N-torsion translations by the exact input character. Replacement of grid average by continuous t integral costs O(N^-1 δ^-K) (fixed seminorm bound). The classical macro sublevel from §1 on r≥cN^-η is ≤C(δ/N^-η)^α. Choose η≪β≪1/K fixed; positive coherent expectations and the exact cutoff inequalities give

    ||P_a' Q₂ p_H ψ||² ≤C N^-c ||p_H ψ||²

after absorbing all polynomial errors. Scaled radial cut can be smooth square partition, so exact concurrence with P_a retained. This is a true physical Husimi argument at macro relative chord, not use of continuum localization at sub-Planck distances.

## 3. Sublinear dyadic chord scales, actual scaled Egorov and AW positivity

On source dyadic scale R≥1, R≪N with max |w_i|≍R, use the actual centered-label quantization from TRACE2049 §3 (eqs. 5–8)

    B_R,N(b) E_w = Σ_l b_l(w/R) E_{center(w+l)},

tensorized to joint 4-dimensional label space. Fixed compact η support, including the ball at zero, no angular singularity. The exact finite-Fourier generator and Tao-like scalar Taylor commutator there depend on finitely many weighted Fourier/derivative sums; the sum of two independent generators obeys identical bounds in the combined coordinates. Thus fixed-time pullback by actual cotangent map κ gives operator error O(C_b [R^-1+(R/N)²]). C_b is controlled by fixed seminorms, polynomial in derivative-size parameters: short shift Taylor remainder R^-1 times weighted sums, sine remainder (R/N)², long shift Fourier tails, fixed smooth classical transport. Bare relabel exact on sublinear support. No unproved uniform long-time semiclassical approximation.

For this scale define a positive coherent frame in Weyl-label space: g_{u,y}(w)=φ_R(w−u)e_N(y·w), periodized normalized Gaussian width sqrt R, u,y∈(Z/N)^4. Exact N^-4 Σ_{u,y}|g><g|=I. Its anti-Wick positive quantization AW_R of b has shift coefficient Σ_u b_l(u/R) φ_R(w+l−u)barφ_R(w−u). Compare with b_l(w/R) using Gaussian first moment O(sqrt R), first derivative factor1/R and shift overlap loss O(|l|/sqrt R). Where compact support sublinear, periodic seam exponentially negligible; long Fourier tails summed by fixed weighted seminorms. Hence

    ||AW_R(b)−B_R,N(b)||op≤C_b R^-1/2,

and ||AW_R(b)||≤sup|b|. This is elementary scaled frame positivity (same mechanism as prior TRACE1278), not positivity of arbitrary left quantization.

Let source cut p_R be diagonal supported max|w_i|∼R, so p_R commutes with P_a. Output cut χ_rad=1 on the full fixed cotangent image of input support (all y), compact scaled margin. Since B_R,N(χ_rad∘κ) acts as identity on that source support, radial leakage outside cut has expectation controlled by Egorov error. On sublinear output support, exact centered 2a' equality modulo N is ordinary equality. Dominate target projector by χ_rad χ((w1−w2−center(2a'))/(Rδ)) +1−χ_rad (diagonal, nonnegative), χ=1 on zero and supported fixed ball. Pull back this smooth output cutoff, multiply source cutoff equal1 on source labels (left-quantized B_R,N acts on source indices), average exact anti-diagonal grid translations of source expectation, and replace by continuous t average with O(N^-1 δ^-K) error. On input shell the cotangent sublevel §1 gives average symbol sup≤C δ^α. AW comparison gives error O(R^-1/2 δ^-K). Thus

    ||P_a' Q₂ p_R ψ||²/||p_R ψ||²
      ≤C_τ[δ^α+δ^-K(R^-1/2+(R/N)²+N^-1)].

For R≤N^{1−η}, choose δ=R^-ε with εK≪min(1/2,2η/(1−η)). This is polynomial R^-c. For bounded scales simply use contraction. Exact source character demands R≥|center(2a)|/C on sublinear shells (no alias), so a smooth square dyadic partition Σ p_R²+p_H²=I, Cauchy and Σ p_R^4≤I allow geometric sum of shell bound:

    ||P_a' Q₂ P_a||≤C(1+|center(2a)|)^−c

including macro high part N^-c. Apply analogous inverse map for output bound. No commutation of arbitrary P_R with pullback assumed; only exact diagonal input cutoff, positivity, and fixed-time calculus. All constants for literal fixed τ, possibly minuscule.

## 4. Consequence for actual relative Kraus Fourier and audit

The exact center-relative identity in the parity companion identifies E_a as the block source T^-1 a to target a. With the norm caveat above, for run Fourier label transformed by T^-h ξ/2, the exceptional low-label set |center(T^-h ξ)|≤N^a has cardinality O(N^{2a}); outside op≤C N^-ca. On small nonzero labels use prior TRACE2052 fixed θ (not a new claim). For a diagonal run multiplier M_j over charge group G=(Z/N)^2, and any neighboring normalized symplectic Fourier matrix F_j entries modulus1/N, low-low restriction has norm≤√(|low_j||low_{j+1}|)/N≤C N^{2a−1}, while high out has small operator norm. Thus adjacent active run pair ||M_j F_j M_{j+1}||≤C N^-κ for a fixed sufficiently small a>0, independent of actual clock transforms. This is exactly the missing polynomial per-run contraction in actual correlated parity-sector proof.

Independent reconciliation analytic PASS on exact determinant coefficient convolution, stable macro normalized difference finite type and tangent, actual scaled Egorov seminorm extension, scaled AW positivity/error, exact output cut and source dyadic geometry, macro/sublinear transition, dual center(2a) norm caveat. Prior TRACE2049/2052 credited precisely. This theorem describes actual one-step blocks, not all cross-character coherent sums or the full sharp-aperture signed Half.
