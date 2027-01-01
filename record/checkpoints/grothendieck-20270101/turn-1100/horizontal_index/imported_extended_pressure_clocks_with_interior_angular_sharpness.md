# Extended native calibrated pressure clocks: automatic finite-band temporal orthogonality and sharp interior angular mean

**Authenticated publication:** BGS-publications snapshot `2ea30e24d7c2795061d1abf4c785f4fce9c734a5`, `papers/14-collision-pressure-singular-ranks/paper.pdf` (07b), Git blob `dee1aed670e5aacd69d16668ad2cc94bdf2b50c8`, SHA256 `3d3b5b32dc052c1b5dcc637dc2d0ba80b10981d7ab34c6099aeaae295f0e5b3f`, Thm17.1 and Cor17.2–17.4 pp.49–53, finite ground state §12. Main TRACE1826/1830/1837/1838 has shorter colored calibrated corridor and capped rank, not full longer angular mean. Article's angular-mean lower bound is d_N e^{-cT}/T². The new proof below improves it to d_N e^{-cT}/T for every radius r≥r0 including infinity, and all the way to d_N e^{-cT} for r≤1. It uses no new physical input, only a finite operator consequence of the exact survival and terminal extinction already in the paper. Upper rank is unchanged; no phase-uniform lower bound in the longer corridor.

## 1. Physical inputs and exact finite calibrated counts

Keep the article's fixed-degree aperture, padded D=P_N Q_{N,k} P_N contraction dimension d_N=N^d, H=log λ, collision exponent D_k and pressure c=HD_k/2>0. Fix 0<α<1/D_k, larger α1 in same corridor. For even m≤2α1 log N/H, Theorem6.1 supplies a near-unit right-singular subspace of D^m of dimension ≥c0 d_N e^-cm, squared singulars ≥1−N^-γ with arbitrarily fixed large γ. Theorem7.1 supplies rank-O_A(d_N e^-cm) operator approximants to D^m of error O_A(N^-A), for any fixed A>0. Passing to padded D adds fixed pairing directions and zero exterior; d_N e^-cm grows since α1 D_k<1. Uncapped stopped rank approximant on m0=O_η(logN) with margin independent of accuracy has rank O_η(N^{d−1+η}). All are stated exact native power estimates, no leave-it-as-orbitwise chronology assumptions.

Fix r0∈(0,1). Let J_m be forward nilpotent shift of length m, s_m(r)=σ_min(J_m−rI), b_m(r)=(r²−s_m(r)²)/(2r), K_{r,ζ}=Re(conj(ζ)D)−D*D/(2r), |ζ|=1. At infinity K∞=Re(conj(ζ)D), b_m∞=cos(π/(m+1)). Finite identity (D−rζI)*(D−rζI)=r²I−2r K identifies inclusive upper pencil count C_N(T,r,ζ)=#{λ(K)>=b_T(r)} with lower inclusive singular count #{σ(D−rζI)<=s_T(r)}. The source §12 defect observation O_m x=(sqrt(I−D*D)D^j x)_{j<m}, O_m*O_m=I−D^{*m}D^m, reverses nilpotent shift up to last terminal observation. On kernel of power approximant, O_m is almost isometric and terminal error polynomially small. Thus upper count at T>m supported by approximant rank provided error below relative calibration gap s_{m+1}²≤s_m² m/(m+1) for r≤1, and b_{m+1}−b_m>=c1 m^-3 uniformly exterior. Taking preceding even m=T−1 or T−2, and A large fixed, recovers uniform upper C d_Ne^-cT over T≤2α logN/H. Taking stopped m0 and using monotonic s_T↓, b_T↑ gives all-later ceiling O(N^{d−1+η}), no later-time propagation used. Upper proof unchanged from article.

## 2. Automatic off-diagonal temporal correlations (new)

Take even m with fixed integer m−T in [L,L+1], L to be chosen independent of N,T,r. Choose A and γ sufficiently large for all fixed inverse polynomial errors (since m=O(logN), s_m(r)≥r0^m/m in interior). Choose fixed even M so that rank upper approximant at m+M is at most c0 d_N e^-cm/2. Intersect its kernel with the near-unit right-singular subspace of D^m. This gives E, n_E=dim E≥c0 d_N e^-cm/2 with, for any ξ∈E,

    ||D^j ξ||² ≥(1−ε_N)||ξ||², j≤m; ||D^{m+M} ξ||≤a_N||ξ||,
    ε_N=N^-γ, a_N=C_A N^-A.                                    (1)

For arbitrary ξ,η∈E and 0≤j≤k<m+M with j<m and k−j≥M, set x=D^j ξ,y=D^kη, C=D^{m−j} (contraction). The identity <x,y>−<Cx,Cy>=<sqrt(I−C*C)x,sqrt(I−C*C)y> and (1) imply

    |<D^j ξ,D^k η>| ≤ (a_N+sqrt ε_N)||ξ||||η||.                   (2)

Indeed ||Cx||=||D^m ξ|| near ||ξ||, loss ≤ε_N||ξ||², and ||Cy||=||D^{m+k−j}η||≤a_N||η||. This is automatic long-lag orthogonality across the whole E, independent of orbit mechanism; there are no pairs of late dates j,k≥m separated by M within indexing up to m+M−1. For early pairs j,k<m, the same identity with C=D^j applied to ξ and D^{k−j}η shows

    ||(D^j|E)*(D^k|E) − P_E D^{k−j}|E||≤ε_N, j≤k<m,             (3)

using survival of both through time m to bound both losses by ε_N. Adjoint gives signed lags. Thus early Gram approximate Toeplitz, with all long lag coefficients uniformly small. This is a new elementary result not using article's short colored temporal orthogonality. In applications M may be large but fixed depending on margins/accuracy; L is chosen only after M.

## 3. Synthesis norm and T^-1 angular improvement, all radii

Normalize positive exact Jordan ground vector u=(u_0,...,u_{m−1}) by u_{m−1}=1 and set B_m=Σu_j². Extend u_j=r^-1u_{j−1} for m≤j<m+M. Write

    S_ζ=Σ_{j<m+M} ζ^-j u_j D^j|E,   E_ζ=Σ_{j<m} ζ^-j u_j D^j|E.

For r≤1 early u≤1, late u bounded by r0^-M, B_m≥1. For r≥1 late u≤r^-1≤1, B_m≥1 (article proves B_m≳m as well); regardless of early coefficient sizes, Σ all u_j²≤C_{M,r0} B_m. By (2), any coefficient vector of this length satisfies squared operator synthesis norm bounded by (2M−1+O(m(a_N+√ε_N))) times its squared coefficient norm: for near pairs |j−k|<M use Cauchy and sum fixed-width bands, for far pairs use (2) and (Σ|u|)²≤(m+M) Σu². In particular

    ||S_ζ||², ||E_ζ||² ≤ C_{M,r0} B_m,                             (4)

uniform all finite radii and ζ. This improves the article Eq.(17.4) by an entire m factor and is valid for any phase. Angular mean (17.5) gives <Tr_E S* S>≥n_E(1−ε_N)B_m.

For interior r≤1, exact residual (D−rζI)S has early coefficients a_j=u_{j−1}−r u_j, u_-1=0, late coefficients cancel, terminal term small by (1). Angular orthogonality gives mean trace shifted squared loss ≤n_E(s_m² B_m+O_{M,r0}(a_N²)). Since s_m²/s_T²≤T/(T+1) for m≥T+1, the projection Π_ζ onto σ(D−rζI)≤s_T(r) obeys <Tr S*Π S> ≥c n_E B_m/m. Formula (4) now gives mean inclusive rank ≥c n_E/m instead of n_E/m². This argument alone proves improvement T^-1.

For exterior r≥1 use exactly article §17 pp.51–52 quadratic calculation: write S=E_ζ+C_ζ, DS=B_ζ+rζ C_ζ+T_ζ where B_ζ has early coefficients ζ^{1−j}u_{j−1} and T_ζ is terminal. Exact cancellation leaves early quadratic expression, nonnegative late part (r/2−b_m)C* C, and early/late terms whose **angular mean is zero** because index sets disjoint. The early ground equation leaves mean energy error bounded by C n_E m³ ε_N (u_j≤j+1), terminal errors ≤ C n_E m⁴ a_N uniformly r≥1 since late u≤r^-1 and terminal≤r^-M a_N. The uniform exterior calibration gap b_m−b_T≥c m^-3 then gives

    <Tr S*(K_{r,ζ}−b_T I)S> ≥c n_E B_m m^-3.

Any contraction D obeys K_{r,ζ}≤(1−1/(2r))I, and maximum excess above b_T≤1−cos θ_T ≲T^-2, so K−b_T≤C T^-2 Π_ζ. Again <Tr S*Π S>≥c n_E B_m/m. Apply (4) for mean rank ≥c n_E/m uniformly all finite exterior radii. At infinity inclusive limiting counts ≥limsup finite counts by ordered Hermitian eigenvalue continuity; reverse Fatou (finite-dimensional bounded counts) transfers the same lower bound. Thus for every r≥r0 including infinity,

    <C_N(T,r,ζ)> ≥c d_N e^-cT / T.                               (5)

Constants may depend on fixed M,L,r0 etc., but m−T is fixed and α1>α absorbs extra dates. No claim phase-uniform lower.

## 4. Sharp interior mean via exact reversal and Toeplitz cancellation (new)

For every r∈[r0,1], the actual ground state residual vector a=(J_m−rI)u equals −s_m(r) R u, where R is coordinate reversal. Proof: R(J_m−rI)R=(J_m−rI)*, so R u is a normalized left least singular vector (unnormalized norm sqrt B_m); simplicity and positivity of the inverse matrix after negation determine the negative sign. More explicitly (J_m−rI)^−1 has every on/below-diagonal entry −r^{-j} and maps strictly positive vector to strictly negative, so a cannot be +s_m R u. Therefore its real autocorrelations are exactly s_m² times those of u at every signed lag. This is the mechanism eliminating the T division: substitute approximate Toeplitz identity (3) before removing phase. Let G_ζ=E_ζ* E_ζ, F_ζ be residual Gram of early a-synthesis, using phases ζ^{1−j}. Then

    ||F_ζ−s_m² G_ζ|| ≤2 ε_N s_m² m B_m,                         (6)

uniform all ζ, since exact Toeplitz sums for reversed sequence coincide, and absolute Gram replacement error ≤ε_N (Σ|u|)² and similarly for a. All errors are in operator norm on E, not traces.

The actual terminal residual has norm ≤C a_N (r≥r0,M fixed). By (4) and (6) the early residual norm ≤C s_m √B_m, so choosing A large before M, its terminal cross/square errors after division by s_m² are o(1), uniformly m≤2α logN/H. Thus with R_ζ=(D−rζI)S_ζ,

    R_ζ*R_ζ ≤ s_m²(G_ζ+o(1)I).                                 (7)

For early/late synthesis cross, at most M² near-lag pairs, all their coefficients bounded by C_{M,r0}; far correlations O(a_N+√ε_N) by (2) with O(mM) pairs. Late squared norm is positive. Consequently fixed C0 gives

    S_ζ*S_ζ ≥ G_ζ−C0 I                                         (8)

for all large N. We have angular mean Tr G_ζ≥(1−ε_N)n_E B_m and uniform ||G_ζ||≤C1 B_m. Hence for spectral subspace R^good_ζ=1_{[B_m/2,∞)}(G_ζ), angular mean dimension ≥c1 n_E by splitting trace at B_m/2. If B_m≥4max(C0,1), (8) on this subspace ensures S is injective, and combining (7) with (8) gives quotient

    ||(D−rζI)S ξ||²/||S ξ||² ≤ s_m²(1+C2/B_m),     ξ∈R^good_ζ\{0}.     (9)

C2 fixed. To compare calibration, use exact append of Jordan ground state of length T with u_T,− normalized last 1 and continue by reciprocal r: appending L or more terms adds zero residual, squared norm increases by ≥L, giving s_m²≤s_T² B_T/(B_T+L). The following uniform elementary bound permits a fixed L:

    B_j(r) ≍ min(j,(1−r)^−1), r∈[r0,1]                        (10)

with 1/(1−1)=∞. In sine/linear regime r≥j/(j+1), positive normalized ground sine is concave, B_j≍j. In hyperbolic regime r<j/(j+1), γ>0 solves r=sinh(jγ)/sinh((j+1)γ); if jγ≤1, sinh ratios imply B_j≍j and |log r|≤2/j. If jγ≥1, summing last terms with u_l=sinh((l+1)γ)/sinh(jγ) gives B_j≍_{r0} 1/γ, using geometric upper bound and last O(1/γ) lower terms (γ bounded by |logr0|, so B_j≥1 handles γ large). And γ≤|log r|≤γ+1/j≤2γ, since log correction is integral from j to j+1 of 2γ/(e^{2xγ}−1)≤1/x. Finally |logr| comparable to 1−r on [r0,1]. This proves (10). Therefore B_T/B_m≤C3 for m≥T and choosing fixed L≥C2 C3+1 ensures the RHS of (9)≤s_T². Minmax then gives C_N(T,r,ζ)≥dim R^good_ζ pointwise on these larger-B cases, and averaging gives ≥c1 n_E.

For bounded B_m<4max(C0,1), (10) ensures B_T bounded by fixed C4. The same append inequality yields a fixed relative gap 1−s_m²/s_T² ≥L/(C4+L)>0. Apply the angular projection trace argument in §3 with that fixed gap and (4), yielding ≥c n_E there too. The chronology of constants is noncircular: initial physical accuracy A,γ chosen to dominate all fixed powers uniformly in α1 corridor; fixed extinction lag M chosen from rank constant; fixed band constants determined by M,r0; then L chosen from these. Additional dates remain in α1 corridor. No dependence on r,N,T. Consequently

    c d_N e^-cT <= <C_N(T,r,ζ)> <= C d_N e^-cT       for r0<=r<=1.   (11)

This removes both logarithmic losses from article's interior angular mean, while (5) retains one at exterior. It does not assert phase-uniform longer-clock lower. The pointwise spectral rank in (9) is controlled only on phases with sufficient early Gram spectrum; no uniform lower across phases.

## 5. Corollaries and remaining actual-clock boundary

For fixed 0<r<1, cutoff x=N^-s with s/|logr|<2/(H D_k), inverse calibration T=(s/|logr|)logN+O(1) gives **two-sided angular mean** inclusive count ≍N^{d−s c/|log r|} without log losses, retaining uniform upper. In Robin/interior regimes of paper §13 with r≤1, same holds with corresponding inverse-clock coefficient; exterior/Hermitian regimes have lower only N^{d−c T/logN}/logN via (5). For regularized inverse moments at fixed r<1 as in Cor17.3, the angular lower CDF ≳x^β (β=c/|logr|) and uniform upper F_N(x)≲x^β hold through extended inverse-clock cutoff. Exact layer cake gives supercritical angular mean ≍N^{s(q−β)} without (logN)^2 loss, subcritical convergence and critical ≍logN as in source. All-later upper from §1 unchanged. This precise shifted singular count is not count of algebraic eigenvalues and does not give unregularized resolvent. Native aperture and fixed-degree pressure hypotheses are those of 07b, not arbitrary broad anti-root winding masks. In particular exponent d−1+η from uncapped power rank is still far above needed o(N) for four-leg spaces; extending calibration length to exp-thin thresholds only gives a ceiling, not desired exact rank or cancellation. No literal J2/weak Sine₂ closure.
