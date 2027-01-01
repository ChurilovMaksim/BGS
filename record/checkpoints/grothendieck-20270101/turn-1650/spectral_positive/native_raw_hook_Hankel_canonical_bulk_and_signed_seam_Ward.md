# Raw hook Hankel bulk and signed seam Ward on the canonical physical band

**Exact finite result; no native estimate.** This is an alternative to the rationally renormalized line/seam identity 2c23445d. It removes the matched rational inverse and all low output-clock hook amplitudes before taking the canonical scalar. In particular it separates bounded bulk weights from a signed seam covariance, whose Haar mean is negligible for odd N. The primitive matched evaluation is not needed to derive this raw formula, and may still be subtracted separately.

Let the true unitary determinant be D(z)=Σ c_a z^a and 1/D(z)=Σ h_j z^j. For p≥1 write A_{p,a}=Σ_{j≤a} c_j h_{p-j}, with a=0,…,min(N−1,p−1), zero outside. This is the signed hook character. Define g_{p,a,b}=A_{p,a} overline(A_{p,b}), G_{p,L}=Σ_{a+b=L}g_{p,a,b}, H_{p,L}=Σ_{a+b=L}ab g_{p,a,b}. The raw neutral ratio at every positive p is exactly (1−T)(1−S) times this Gram. For a real compact supported weight w in (1,2), put w_j=w(j/N) for all integers, zero outside support. Canonical w is the repository's piecewise quadratic square tent (supported [5/4,7/4]). The square tent is C^1 at its support endpoints but has a slope jump at its central peak 3/2. For a general C^1,1 weight the bulk below is uniformly bounded; the actual canonical weight has in addition an explicit two-row moving kink term, retained below.

## 1. Raw finite projected response

The unscaled response Σ_m w_m |Tr U^m|² equals the exact raw lower-source response with reconstruction of STRICT reflected upper. For one raw coefficient at degree (p,a,b) this response is

    K(p,a,b)=ab w_p 1_{a+b≤N} +(N−a)(N−b) w_{p+N−a−b} 1_{a+b<N}.

Indeed the low numerator (a,b) contributes mixed derivative ab at input neutral clock p; the reflected numerator at (N−b,N−a) contributes (N−a)(N−b) at clock p+N−a−b, with no second copy on equality. This applies to the low raw source only; here K itself zeros every other raw coefficient. The x^0 constant lower source reflects to pure determinant at clock N, absent because support w⊂(1,2). Using exact double marker division gives

    Σ_m w_m |Tr U^m|² = Σ_{p≥1,a,b≥0} g_{p,a,b} Δ_aΔ_b K(p,a,b).       (1)

All indices finite by compact support. No R division, low connected logarithmic powers, or secondary coefficient transfer. In particular every nonzero summand has p≥(inf supp w−1)N (for canonical p≥N/4), exactly: every nonzero K before forward differences has a+b≥0 and its output m≤p+N, while each shifted (a,b) only decreases reflected output. Also p≤(sup supp w)N. Thus this sufficient comparison needs *no hook amplitude at sublinear neutral clocks p*. Internal constituent periods of a high-clock hook character can still be small, and cannot be dropped.

## 2. Bounded bulk kernel and seam covariance

Write L=a+b,x=N−a,y=N−b,m=p+N−L. For L≤N−3 all four reflected corners admitted; finite differencing yields exact bulk kernel

    k_bulk=w_p + xy(w_m−2w_{m−1}+w_{m−2})
                +(x+y)(w_{m−1}−w_{m−2})+w_{m−2}.                           (2)

Since |xy|≤N², |x+y|≤2N, this is uniformly bounded in N for a globally C^1,1 weight. The actual canonical square tent has one derivative jump J=w'(3/2+)−w'(3/2−)<0. Write for the backward second difference

    w_m−2w_{m−1}+w_{m−2}=b_m+(J/(2N)) [|m−r|−2|m−1−r|+|m−2−r|], r=3N/2,

where |b_m|≤C/N² globally because subtraction of (J/2)|t−3/2| makes the derivative globally Lipschitz. For odd N, the bracket equals one at the TWO integers m=(3N+1)/2,(3N+3)/2 and zero elsewhere. Thus (2) consists of a uniformly bounded kernel k_0 using b_m, plus a signed moving anti-diagonal kink term k_K=(J/(2N))xy times these two row indicators. Both are retained. The direct part is just w_p. The boundary L=N−2 has the two singly shifted reflected corners but omits their double shift, L=N−1 has only the unshifted reflected corner, L=N has no reflected corner. Thus

    k_{N−2} = w_p + xy w_{p+2} − (2xy−x−y) w_{p+1},
    k_{N−1} = w_p + (ab+N)(w_{p+1}−w_p),
    k_N     = ab w_p,      k_{L>N}=0.                                      (3)

At L=N−2 put X_p=H_{p,N−2}+2N G_{p,N−2}, at L=N−1 put Y_p=H_{p,N−1}+N G_{p,N−1}, and define the signed seam difference

    J_p=H_{p,N}−H_{p,N−2}−(N−3)G_{p,N−2}+G_{p,N−1}.

Writing δw_p=w_{p+1}−w_p and δ²w_p=w_{p+2}−2w_{p+1}+w_p, the whole seam exactly combines into

    S=Σ_p [w_p J_p + δw_p((N+2)G_{p,N−2}+Y_p) + δ²w_p X_p].             (4)

Thus the O(N²) opposite seam weights cannot be estimated as independent absolute contributions: their difference is a signed off-diagonal covariance. For odd N, L=N−2,N are odd and have no diagonal a=b term. Equations (1)–(4) are an exact single bulk and seam expression; upper output hook bulk was eliminated by original raw reflection, so do not project again. The signed seam includes the O(N) derivative contribution from equality-adjacent L=N−1, not only odd off-diagonal terms.

For comparison, let g^H_{p,a,b}=δ_ab on its true hook support. This is the exact expectation for Haar by irreducible character orthogonality (not an assumption on actual U). This yields E_H|Tr U^m|²=min(m,N) by A_p(1)=−Tr U^p and the sum of supported diagonal hook terms. For odd N=2n+1, in the nonzero seam-clock support p>N/2 all G_{p,N−2},G_{p,N},H on these odd lines vanish under Haar mean, while G_{p,N−1}=1,H_{p,N−1}=n². Consequently Haar mean S=Σ_p w_p+(n²+N)Σ_p δw_p=Σ_p w_p. Here compact support stays away from p≤n, so full telescoping δw holds. Hence S_H/N²→0 and the full bulk Haar expectation/N² tends ∫w (the moving kink is included). Its Haar kink is not automatically negligible: along each kink row m, a=b gives p=m−N+2a and x=y=N−a, with O(N) supported a and coefficients of size O(N). In fact its exact continuum mean is J∫_0^{1/2}(1−x)² dx=7J/24, since every a=0,…,(N−3)/2 is admitted for each of the two kink clock rows. For the canonical normalization ∫w=8/3 the square tent coefficient is 256 and J=−256, so this kink mean is −224/3. The bounded-weight bulk mean is therefore 232/3, while the seam mean vanishes. This substantial signed cancellation occurs even in the orthogonal Haar hook Gram and forbids treating the moving kink as a lower-order seam error. For canonical square tent this is 8/3, and the known matched evaluation 4 therefore would leave J2=−4/3.

A useful sufficient native test at this level is the three aggregate estimates (for a smooth probe the kink term is absent):

    N^−2 Σ_{p,a+b≤N−3} k_0 (g_{p,a,b}−g^H_{p,a,b}) →0,
    N^−2 Σ_{p,a+b≤N−3} k_K (g_{p,a,b}−g^H_{p,a,b}) →0,
    N^−2 S →0.                                                             (5)

A single signed sum of these, with S_H removed, would suffice and is the sharp scalar condition. The split (5) is stronger, deliberately not asserted necessary; it avoids any requirement of pointwise Haar, absolute low-clock agreement, or unbounded positive hook-energy convergence. For fixed probe it asks only for three actual averaged covariance amplitudes in a high neutral-clock shell. The bulk kernel is signed and Hankel-like (depends on a+b and ab), not positive even though g_p is an exact rank-one PSD Gram. In particular estimating bulk by absolute entries or diagonal positive character energy is neither necessary nor supplied by unitarity. The exact seam is where the bounded-bulk approach must retain quantitative cancellation; a generic arbitrary-unitary adverse family can have huge hook Gram and highly canceling seam.

## 3. Adverse controls and remaining actual issue

Rigid clock D(z)=1−c z^N has p_m identically zero in the canonical support, hence both exact responses sum to zero, not the Haar value. Its strict interior connected marker Ward remains identically Haar (8ed02ad8). Complete cluster U=I has p_m=N and response N²Σ_m w_m; the raw hook Gram instead consists of products of alternating signed hook dimensions, and the exact boundary cancellation is essential. Neither family is literal BGS. Both satisfy all the raw algebra and exact self-inverse reflection, so those identities alone do not provide (5). In particular the bulk, although its coefficient bound is uniform, is not a bounded observable of a local spectrum, and no UI follows from weak Sine2. This source is a sharp finite scalar organization of the remaining true hook amplitude, with an explicit low-clock exclusion, a macroscopic moving kink amplitude, and a Haar-negligible odd seam target, not a proof of the required native cancellation.
