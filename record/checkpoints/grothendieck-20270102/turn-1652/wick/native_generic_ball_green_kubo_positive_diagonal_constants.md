# Actual generic moving-ball Green–Kubo constants and universal two-variable positive occupation covariance

Strengthening the positive diagonal part of 150fee95. For a fixed generic physical center (full area measure), take the actual heat-majority soft aperture g_N from a fixed smooth radial nonincreasing profile G on the shrinking radius ρ_N of f0f0c22a, with genuine buffered unit and half plateaux and support within R0ρ_N. Set a=tr_N AW(g), b=g(1−g), and σ_g²=Σ_{j∈Z}Cov(g,g∘F^j) as in 150fee95. Then
    σ_g² = ∫g² dx + o(a).
In particular (σ_g²+∫b)/a→1, and τ_g=lim ∫g²/a exists as the explicit ratio of the limiting majority-threshold profile integrals. For the actual literal W6 same-geometric pair,
    D_m^{geo}(e^{is/√(ma)},e^{it/√(ma)})/m
      = exp[i(s−t)√(ma) − (s²+t²)/2 + τ_g st] (1+o1)
for fixed s,t and proportional m. This is the actual positive bivariate occupation Gaussian law: both marginal variances one, correlation τ_g from the shared orbit. Not the signed complete covariance.

## 1. Short recurrence from a precise established primary-source estimate

Chazottes–Collet arXiv:1007.0171v2, Proposition 4.1 (printed p15–16, definition R2 p4) proves a bound for Σ_{j=1}^{p−1} μ(B_ρ(c)∩F^-j B_ρ(c)). In the exponential Young tower case, their displayed error (polynomial powers of ρ, powers of log, Ω of positive multiples of log(1/ρ) or log²(1/ρ), plus p times such terms, with Ω exponentially decreasing) implies for p=floor(C log(1/ρ)), any fixed C, a bound μ(B_ρ) o(1) outside an exceptional center set of measure O(ρ^b') for some b'>0 (decrease b' to absorb logs). This specific pair-recurrence estimate is stronger information than distributional Poisson convergence alone; the proposition, not just its Main Theorem, is used. Its assumptions are the actual Axiom A surface SRB case verified in 1b22 and 94aed: literal mixing smooth Anosov torus map, one-dimensional unstable, exponential tower.

Choose radii exp(−√j), exceptional masses summable. At a.e. fixed center the estimate holds for all sufficiently large j, and nested-ball monotonicity of the **nonnegative intersection sum** extends it to every smaller radius sequence by comparing to nearest larger sampled radius (ratio→1). The integer p at that radius can be increased by a fixed constant factor, harmless. Thus for our support radius R0ρ_N (enlarge R0 slightly to absorb buffered tails) and p=C log(1/ρ_N),
    Σ_{1≤j≤p} μ(B_{R0ρ_N}(c)∩F^-j B_{R0ρ_N}(c))=o(a).
This is an a.e. fixed center result, not uniform arbitrary moving center or periodic point.

## 2. Uniform long-lag mixing independent of steep heat-majority derivatives

Use the allowed genuine radial nonincreasing fixed raw profile G (unit core, buffered half annulus, exterior zero). The exact heat-majority construction ef6d1d7f has Euclidean heat width s_N=√h(logN)^K and odd majority polynomial degree P_N fixed polylog, derivative bound at real arguments ≤P_N. Center coordinates take a centered torus fundamental square. The periodized heat convolution differs there from the Euclidean convolution of G(x/ρ) by at most C exp(−c/s_N²) from noncentral lattice copies (all raw supports distance ≥fixed positive constant from centered square). Applying the majority polynomial preserves super-small error (P_N polylog). Euclidean convolution with radial decreasing Gaussian preserves radial nonincreasing profile: use layer cake of radial ball indicators and radial decreasing Gaussian, whose intersections/integrals decrease under translation (elementary intersection-of-two-balls volume monotonicity). Majority polynomial is nondecreasing on [0,1]. Therefore g_N differs in sup by e^-c/s_N² polylog from a radial nonincreasing profile on the centered square. Truncate that profile outside radius R0ρ_N with deep exterior error E_N=e^-cN(logN)^2 by the same audited plateau filter; choose R0 larger than raw support by a fixed buffer. The truncated profile q_N is a genuine mixture of indicators of concentric balls of radii≤R0ρ_N via layer cake,
    q_N(x)=∫_0^1 1_{B_{R_{s,N}}(c)}(x) ds
(up to convention on null boundaries). Uniform ||g_N−q_N||∞≤e^-N^c0 for fixed c0>0. No assertion that g_N has globally radial exact torus analytic form.

For any two physical balls of radii ≤R0ρ_N (and any centers), smooth their indicators on transition width e^{-η j} with sup≤1, L1 error O(e^{-η j}) uniformly by the area of metric ball annulus on flat torus, even when radius below that width. Fixed Hölder norms O(e^{η j C}) uniformly. Actual exponential Hölder mixing with η sufficiently small yields
    |Cov(1_B,1_{B'}∘F^j)|≤C e^{-c j}
uniform across radii. Integrating layer-cake and comparing to g_N gives the same bound plus C e^-N^c0 for j≤N. For j>N instead use direct actual g_N Hölder mixing with fixed polylog seminorms, giving exponentially small tail in N. Consequently
    Σ_{j>p}|Cov(g_N,g_N∘F^j)| ≤ C e^-c p + exp(−N^c1).
Choose C in p=C log1/ρ large so this is o(a). This step is essential because direct g_N derivative bound is polylog N, and p=O(log1/ρ) on the literal inverse iterated-log scales cannot absorb that derivative bound. Layer cake avoids the false uniform derivative assumption.

For j≤p the support and short recurrence estimate bound Σ ∫g(g∘F^j) by o(a)+C p e^-N^c0; subtracting p ḡ² costs O(a² log1/ρ)=o(a). Negative lags equal positive by stationarity. Therefore σ_g²=Var(g)+o(a)=∫g²+o(a).

## 3. Exact limiting profile and pressure covariance

At scaled radius |x−c|/ρ=y, Euclidean heat width s_N/ρ→0. For raw G(y)≠1/2, odd-majority binomial convergence gives g_N→1_{G(y)>1/2}, because G continuous and majority degree→∞. On the interior of the genuine raw half plateau, heat smoothing error is exponentially small in distance²/s_N², and majority derivative at most P_N, so g_N→1/2 there. Choose the smooth raw radial profile with strictly monotone transition except its specified buffered plateaux, so boundaries of the 1/2 level set have planar measure zero. The limiting profile is
    G_*(y)=1 if G(y)>1/2, 1/2 if G(y)=1/2, 0 otherwise.
By dominated convergence inside fixed R0 and deep exterior tail, ρ^-2 ∫g_N→∫_{R²}G_*, ρ^-2 ∫g_N²→∫G_*². AW trace versus area error negligible. Thus
    τ_g=(∫G_*²)/(∫G_*)∈(0,1)
exists; the nontrivial half plateau gives τ_g<1, unit core gives positive. In simple core area A1 and half plateau area Ahalf in the thresholded scaled profile, τ_g=(A1+Ahalf/4)/(A1+Ahalf/2).

Insert σ_g²/a→τ_g and ∫b/a→1−τ_g into actual relative complex pressure diagonal law of 150fee95:
    −(s²+t²)(1−τ_g)/2−(s−t)²τ_g/2
      =−(s²+t²)/2+τ_g st.
No randomization of the physical map. This evaluates the true positive geometric comparator and its shared rare-visit covariance for generic fixed center, not the signed rank-one kernel. In particular it cannot evaluate F_m(1) or force central occupation phase alignment; J₂ remains open.
