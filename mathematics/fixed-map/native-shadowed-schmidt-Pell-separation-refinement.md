# Pell anisotropic separation of assigned periodic cycles: stronger explicit Schmidt corridor

**Registry:** BGS-TRACE-1822. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Prospective stronger refinement of immutable reviewed 1814 companion** `native-quadratic-shadowed-schmidt-delocalization.md` SHA256 `93abb4099f7fde9fda4f6958b3a11186a1a8a052faac0dec49c2f1d85e11566b`. The earlier optional sketch was historically identified as `native-shadowed-schmidt-informative-cycle-refinement.md`, SHA `caa883ffad6b76a52944ef0ab0e30fb19a0f3e7a82873d30a4169daf5af0da75`; it is unavailable in the maintained repository and its historical bytes have not been independently recovered. It is not a load-bearing input: the informative-date and norm-drift reasoning needed here is reproduced below. The new key strengthening is **arithmetically stronger spacing among the actual assigned character centers**, using their permutation-cycle length budget and the fixed L-invariant anisotropic quadratic form. No broader arbitrary-rank joint gap or new registry adoption is implied.

## Statement

Fix literal physical τ=10^-80, N=41^n, actual traceless one-copy space K^0, Q and two fixed original anchors as in the reviewed companion. Let S⊂K^0 have dimension d∈[1,K], η the maximal forward leakage of Q and both anchors outside S. There exist c,κ>0 independent of K,N and S such that for every sufficiently large actual N and all K≥1,

  η + N^-κ/2 ≥ c K^-3 λ^-K/2 / log N,                            (1)

where λ=3+2√2 and `λ^-K/2` means λ raised to exponent −K/2. Uniformly K≤κ log N/(2 logλ), the inverse-power term absorbs and η≥c' K^-3 λ^-K/2/log N. For any finite spectator and unit X as in the reviewed companion, set K=ceil(4/||sqrtρ||_op²), where ρ is its first-factor reduced density and D summed product test defect. Then

  K^{3/2}D+N^-κ/2 ≥ c K^-3 λ^-K/2/log N .                        (2)

Fixed exact Schmidt rank≤K₀ within that dimension range gives D≥c K₀^-9/2 λ^-K₀/2/log N by direct spectral gap extraction. Substantial traceless factor weight allows the same normalized projection restriction. Max Schmidt weight→0 for D=o(log N^-1) and O(1/log N) for inverse-power residual remain, with explicitly improved dimension constants. This improves the reviewed bound's λ^-3K to λ^-K/2, without altering any native analytic word or cutoff exponent. All earlier source assumptions and actual physical scope remain; no assertion for a diffuse large-rank spectrum or full higher-copy monitored half-gap.

## 1. Fixed quadratic compression and exact assigned cycles

Use the reviewed companion §§2–3 unchanged up through uniform periodic shadowing, Hall matching and assignment of true centers y_i to the d coefficient slots of the finite model. Recall the small internal compressed relation error ε=C(η²+N^-κ), fixed native word errors and uniform physical intertwiner at cost C(η+N^-κ). The produced commuting units have exact diagonal phases e(e_j·y_i) after correction O(K² sqrt ε), where π is one permutation of d slots and y_{π(i)}=L y_i exactly on torus, L=B^{-T}=((3,-4),(-2,3)). If i lies in a cycle of length p, y_i∈Fix(L^p). These are assigned centers, not the entire union of all periodic points with periods at most K. Equal centers in different cycles are permitted. For any coefficient q_{ji} of the finite clock's unitary polar, the two phase mismatch times |q_{ji}| are bounded by C K² sqrt ε. We must delete coefficients only when y_j≠L y_i (equivalently L^-1 y_j≠y_i), then polar-normalize the remaining square character blocks.

## 2. Pell quadratic form and assigned spacing ∼λ^-K/2

Let F(v)=v_1²−2v_2². Direct expansion gives F(L v)=F(v), and L real has simple eigenvalues λ,λ^-1. In its fixed stable and unstable coordinates the form F is a nonzero constant times the product of those two coordinate components: pure eigenvectors have F=0 by invariance and λ²≠1, the bilinear cross coefficient nonzero by nondegeneracy. Therefore for every positive integer p,

  F((L^p−I)v)=det(L^p−I) F(v).

Its determinant has modulus Δ_p=λ^p+λ^-p−2≤λ^p and is nonzero. Likewise products of these commuting factors multiply F by the determinant product. For any nonzero integer vector n, F(n) is a nonzero integer (irrationality of sqrt2, including both axis cases), hence |F(n)|≥1. For a real vector v, |F(v)|≤3||v||∞². The same applies to the centered torus lift of a difference of two centers.

Take two **different points** y_i,y_j, assigned to slots (their torus difference nonzero). If their slots lie in the same permutation cycle of length p≤d≤K, then for any real lift v of their difference `(L^p−I)v=n∈Z²`. Real invertibility gives n≠0. Thus

  1 ≤ |F(n)| = Δ_p |F(v)| ≤ 3 λ^p ||v||∞²,

so their torus sup distance ≥3^-1/2 λ^-p/2 ≥3^-1/2 λ^-K/2 by choosing its centered lift. If their slots lie in different cycles of lengths p,q, **p+q≤d≤K**; each point is killed modulo integers by its own factor, the factors commute as integer matrices, and consequently `(L^p−I)(L^q−I)v=n∈Z²`. The real product is invertible, so n≠0 and

  1≤|F(n)|=Δ_p Δ_q |F(v)|≤3 λ^{p+q}||v||∞².

Again distance≥3^-1/2 λ^-K/2. This spacing bound holds also when one assigned point is the zero character, when actual periods divide cycle length, and for L^-1 y_j versus y_i since L^-1 y_j is the character of the predecessor slot **in j's same cycle**. Duplicate exact centers need not be separated or deleted. No LCM of the two periods, no product of two independently maximal λ^K denominators, and no loss from unassigned periods is used. Importantly, the minimal separation scale in the preceding proof can be improved by a factor λ^{3K/2} before any control of character phases at later dates.

At least one coordinate of every nonzero mismatch therefore has chord magnitude ≥c λ^-K/2 (since 2|sin πt|≥4|t| for centered |t|≤1/2). Divide the weighted phase mismatch bound into this gap. Every offending coefficient q_{ji} has modulus ≤C K² λ^{K/2} sqrt ε. Delete all such coefficients, op norm change ≤C K³ λ^{K/2} sqrt ε. The retained blocks S_y→S_{Ly} are square from the selected exact permutation; small perturbation of q makes each invertible and block polar yields exact unitary q' mapping them. All same smallness alternatives as in the reviewed source remain valid, now under the weaker requirement C K³ λ^{K/2} sqrt ε sufficiently small. Hence physical intertwiners are bounded by

  δ=C K³ λ^{K/2}(η+N^-κ/2).                                    (3)

If any previous clustering, compression, or block-smallness condition fails, δ already exceeds an absolute fixed constant (increase C), which is stronger than the lower bound shown below. This follows since K sqrt ε and K² sqrt ε are dominated by the displayed scale while physical preliminary errors are O(η+N^-κ); no unknown dimension-dependent native comparison.

## 3. Uniform informative phase and modulus norm drift, no denominator or √K loss

Choose occupied character y, exact period p≤K; a unit eigenvector v of q'^p on S_y gives embedded unit traceless F_j=J q'^j v with F_{j+p}=ξF_j and true physical one-step Q defect ≤δ; primitive phased anchor defect ≤δ at y_j=L^j y, original fixed anchors similarly O(δ) from the fixed word law. If y=0 direct phase-uniform joint gap gives δ≥c/log N. If y≠0, choose radius r*=1/20. Were all periodic L^j y in centered sup ball of radius r*, consecutive lifts would obey exact real L recurrence because difference is integer of sup norm≤8r*<1. The real two-sided bounded hyperbolic orbit is zero, contradiction. Thus some date j* has one primitive phase α with |1−α|≥2 sin(πr*)>0, absolute constant, regardless of p or y.

The two actual moduli traceless pieces Y_j=(I−P_sc)|F_j|, Y'_j=(I−P_sc)|F_j*| are exactly periodic. Their true Q temporal defects and original unphased anchor defects are O(δ). Periodic DFT as in reviewed companion §4 and phase-uniform actual one-copy gap yield

  p^-1 Σ_j (||Y_j||²+||Y'_j||²) ≤ C (log N)² δ².

Choose one good average-date j0 with the sum of squared norms no greater than the average. Since Q is unitary, each successive norm difference is at most its temporal defect ≤Cδ, for both sequences. Move along at most p≤K steps to the separate informative date j* to obtain `||Y_j*||+||Y'_j*||≤C(log N+K)δ`. Both moduli have norm one; for G=F_{j_*}, positive Pythagoras and Schatten Hölder then control `||G*G−I/N||_1+||GG*−I/N||_1≤C(log N+K)δ`. For actual primitive W at informative α, use exact cyclic trace identity and fixed nonzero normalized primitive trace to get

  c ≤ |1−α| |tr_N W| ≤ C(log N+K)δ .

Thus irrespective of chosen cycle δ≥c'/(log N+K), with no λ^-K phase residue or √K prescribed-date factor. Together with (3), this proves

  η+N^-κ/2 ≥ c K^-3 λ^-K/2/(log N+K).

For K≤κ log N/logλ denominator ≤C log N, giving (1) with adjusted fixed c. Otherwise λ^-K/2≤N^-κ/2, and (1) automatic by its inverse-power term. In range K≤κ log N/(2logλ), RHS≥c K^-3 N^-κ/4/logN≫N^-κ/2, proving desired genuine uniform lower bound. Reviewed companion's arbitrary spectator extraction gives η≤C K^{3/2}D; direct exact rank K₀ spectral threshold same with K₀, and normalized traceless projection cost D/√w for chosen weight w. These transfer (2) and all advertised fixed/variable Schmidt restrictions without any further native ingredients.

**Audit boundary.** New arithmetic input is the exact indefinite Pell norm of an integer vector, applied only to actual assigned cycle slots under total length K budget; this is elementary here and does not rely on an external Diophantine/transcendence theorem. New final phase argument uses existence of one informative visit and true modulus norm-drift telescope, not a density or uniform per-date lower bound. Together these remove five-sixths of the previous exponential exponent, while remaining an effective-rank condition. Arbitrarily flat high-Schmidt-rank modes and the fixed-pin microscopic limit still unresolved. Separate immutable reviewed companion remains valid and unchanged; this stronger draft requires independent exact review and finite guards before any adoption.
