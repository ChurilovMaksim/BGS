# Two spectral-array comparators: weak Poisson + identical divergent factorial exponents + strong short trace suppression do not determine fixed high-clock form factor

**Stable claim:** BGS-TRACE-1180


## 1. Base construction at size M along 41-power tower

Choose 0<α<1/2, β<1, β>1−α, β>α, e.g. α=.3, β=.9. Define K=floor(M^α), T=floor(M^{β−α}), R=KT. Then R/M→0 but (R/M)K→∞. Use same uniform iid bulk phases θ_1,...,θ_{M−R} in both arrays (later choose one good deterministic realization for each tower size). Add R rare labels in either model:
(A) dense block: phases j/(M K), 0≤j<R; spacing 1/K in unfolded units, support unfolded length R/K=T.
(B) clustered comb: at each phase j/T, 0≤j<T, put K labels (initial exact repetition); period in unfolded units M/T→∞.

For both, local maximum number of rare labels in any fixed unfolded interval O_L(K). Both have same rare label mass R/M, and both can be perturbed arbitrarily little later. Both have all local factorial correlations on any nonnegative compact g positive near origin growing at precise polynomial order
R_M^(r),F(g) ≍ (R/M)K^{r−1} = M^{β−1+α(r−1)+o(1)}
(up to constants depending g,r and asymptotic floors); r≥2, exponent positive. Lower: model A any rare anchor away from O_L(K) block endpoint labels has ≥c_g K other rare points in tiny fixed unfolded radius around anchor, choose r−1 distinct giving c R K^{r−1}; model B every rare anchor has K−1 labels exactly coincident, same count. Normalize 1/M. Upper will follow bulk cap below. For later tiny perturbations, lower unaffected because g bounded below on a neighborhood, choose narrower interior radius.

## 2. Existence of simultaneous deterministic bulk with local Poisson, high form factor and local cap

Let B=M−R. For compact continuous h≥0 on R, uniform root Y∈R/Z, empirical Laplace functional of bulk periodic process unfolded by full M:
Φ_M(h)=∫_0^1 exp(−Σ_{i≤B}Σ_{k∈Z} h(M(θ_i−Y+k))) dY.
Expectation equals (1−M^−1∫(1−e^−h)dx)^B→exp(−∫(1−e^−h)) since h support length <M eventually. Replacing one phase can change integrand only on root sets total length O_h(1/M), so |ΔΦ|≤C_h/M. Efron–Stein gives Var≤C_h/M. Along M=41^j summable, Borel-Cantelli for countable dense nonnegative compact continuous tests, with expected count under root exactly (B/M)|I|, gives bulk weak local stationary Poisson intensity1 for almost every realization sequence (standard Laplace functional or approximation by local h; deterministic once fixed).

Let f≥0 bounded continuous compactly supported in (a,b)⊂(0,∞), write p_m^bulk=Σ_{i≤B} e(mθ_i). For positive m,k,
E|p_m|²=B, Cov(|p_m|²,|p_k|²)=B(B−1)1_{m=k}.
Proof expand off-diagonal terms indexed ordered pairs; only reverse pair with equal clocks survives independent phase integration; identical pair same sign gives nonzero coefficient, other arrangements have singleton phase. Hence
E[M^−2 Σ_{m≥1} f(m/M)|p_m^bulk|²]→∫f,
Var = M^−4 B(B−1)Σ_m f(m/M)²=O_f(1/M).
Borel-Cantelli gives deterministic good tower sequence high form factor→∫f, simultaneously countable tests if desired; use nonnegative continuous majorants to extend all compact supported continuous f via positive weighted measure. For canonical f=16(1−4|t−3/2|)_+², ∫f=8/3.

Local cap: partition phase circle into M equal cells. Each bulk cell occupancy binomial mean≤1. Probability any cell exceeds C log M ≤ M(e/(C logM))^{C logM}, summable along tower by standard binomial subset union bound. Therefore eventually every cell O(log M), fixed unfolded length interval crosses O_L(1) cells, bulk cap O_L(log M). Choose one realization sequence satisfying all three good properties (probability1). No randomness in final deterministic spectral arrays.

Add each rare group to bulk: uniform-root expected number of rare labels in any compact interval exactly (R/M)|I|→0 by periodization. Thus its local point process disappears in probability, both full arrays same weak Poisson as bulk. Factorial upper: rare anchor at most C_g(K+logM) candidate labels per coordinate, normalized contribution ≤C (R/M)K^{r−1}. Bulk anchors within fixed unfolded gap radius of rare support counted ≤C_g (R/K+1)log M, since model A dense block length R/K, model B T=R/K teeth with fixed radius, each cover O(R/K+1) unit cells. Their contribution ≤ C (R/M)K^{r−2}logM, lower-order. Other bulk anchors only O(logM) neighbors, contribution O(log^{r−1}M)=o((R/M)K^{r−1}). Thus stated exact polynomial order upper and lower for every fixed r/test g; cap total O_L(K+log M). Full simple-label factorial definition excludes same label, counts repeated eigenvalues as distinct labels; later remove exact degeneracy via tiny perturbation.

## 3. Opposite high-clock behavior despite identical local law and divergent-moment scale

For rare dense block A, geometric sum gives for aM≤m≤bM
|p_m^rare|=|Σ_{j=0}^{R−1} e(mj/(MK))| ≤ min(R,1/|sin πm/(MK)|) ≤C_{a,b} K,
since m/(MK)∈[a/K,b/K]→0. Weighted rare square norm E_A^rare=M^-2 Σ f(m/M)|p_m|²=O_f(K²/M)→0, α<1/2. Cross bulk/rare controlled by Cauchy-Schwarz in weighted clock Hilbert norm, so full array A high form factor→∫f (canonical 8/3).

For clustered comb B, p_m^rare=R 1_{T|m} exactly, positive root phase normalizations. Thus rare band E_B^rare=(R/M)² Σ_{k≥1} f(kT/M) ∼ (R²/(MT))∫f = (R/M)K ∫f→∞ for nonnegative nonzero f. Bulk square bounded, triangle inequality upper/lower shows full E_B/E_B^rare→1. This yields divergent full high form factor despite same weak Poisson, same near-zero factorial polynomial exponents, and same local cap. No reliance on signed cancellation of separate selected contributions.

Dense block A illustrates rare near-gap clusters whose Fourier mass is low relative to prescribed high band (coherent spread over unfolded length T→∞), while comb B has enough time-frequency resonance to keep rare high energy. Weak process and divergence of all local factorial moments alone cannot discriminate.

## 4. Enforce logarithmic short trace suppression and qualitative algebraic nondegeneracy on N=41^n

Fix arbitrary desired logarithmic clock corridor J_N=C log N. Choose H_N=41-power dividing N, with J_N<H_N≤41 max(1,J_N) for large N, let M=N/H_N (also 41-power, tends∞). Use deterministic base arrays of §§1–3 at size M, replicate every base phase ψ_i as (j+ψ_i)/H_N for j=0,...,H_N−1. This yields exactly N labels. Its traces p_m=0 when H_N∤m, p_{H_N k}=H_N p_k^base. Therefore all nonzero |m|≤J_N traces EXACT zero (stronger suppression than native logarithmic short caps, not matching exact native values). All fixed-ratio high form factors EXACTLY same as M-base, because m/N=k/M and H_N²/N²=1/M². Local unfolded process identical to base: N times replicated phases=jM+Mψ_i, periodically repeated with period M; uniform root on [0,N] reduced mod M uniform. For compact local factorial support and M sufficiently large, copies of same base label in different macro periods cannot be simultaneously present, so factorial correlations identical as well. Local cap identical. Because M=N/(Θ(log N)), base polynomial exponent same logarithmic exponent in N.

To avoid exact repeated labels/algebraic ratios, perturb each phase by at most δ_N=N^-4 (circular). Generic choices in product tiny real boxes ensure all N eigenvalues e(ψ_i') linearly independent over algebraic numbers: for any fixed nonzero algebraic vector c∈overline Q^N, nontrivial real-analytic |Σ c_i e(ψ_i')|² has zero set measure zero (vary one phase with nonzero coefficient to see nontrivial on any box); countably many c, choose outside union. This implies simple spectrum and no algebraic ratio of distinct eigenvalues (take coefficients 1,−ratio). No claim their actual field/values equal native.

Short trace error ≤2pi |m| N δ_N=O(|m|N^-3), so actual strong absolute short caps |p_m|≤C C0^m on logarithmic corridor satisfied (for any fixed C0≥1 large N), and normalized fixed trace vanish. High weighted norm of difference ≤(N^-2 Σ_{m∈[aN,bN]} f |p_m'−p_m|²)^1/2=O_f(N^-5/2) by |p_m'−p_m|≤C N²δ_N=O(N^-2). Hence both high conclusions persist (triangle inequality). Deterministic local weak law preserved: unfolded shifts≤Nδ_N=N^-3, integral under uniform root of absolute difference of h sums ≤sup_{|u|≤N^-3} ||h(·+u)−h||_1→0; Lipschitz of e^−t for nonnegative h. Local factorial lower persists by narrower test neighborhood and upper by slightly enlarged fixed radius; cap persists. Thus two simple, algebraically nondegenerate spectra can have the same Poisson local weak law, same divergent all-order factorial exponents, stronger-than-native logarithmic short trace suppression, local caps well within native N/log N, but canonical high band tends 8/3 or diverges. This does NOT establish insufficiency of all actual native operator information (Egorov, exact spectral values, fixed map, pair transport etc.). It pinpoints additional needed input: rare cluster temporal Fourier profile at m~N, not merely weak law, moment blowup or short traces.

Independent audit requested: iid covariance and root-concentration, local factorial scaling upper, replication/perturbation and high norm. Elementary proof, no external priority claim.
