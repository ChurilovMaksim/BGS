# A genuine spectral boundary cusp for the soft quantum return matrix

This is a candidate companion to 08984e0f, using actual moving-hole direct guide observation f0f0c22a on the unchanged native U. The positive soft aperture C=AW(g) uses a moving ball with an inner near-one plateau and a buffered annular near-1/2 plateau of radius comparable to the admitted inverse iterated-log hole radius. Such radial profiles are available from the pair categorical contour construction 6a97ed5f (majority smoothing preserves 1/2 on the buffered interior up to the super-small heat tail). Only one ball is needed. Let a=tr_N C≈δ². C satisfies the stronger relative averaging used in 08984e0f by the same norm-uniform short-time Egorov plus actual classical mixing: choose T=c log N, ||K_T(C)−aI||²_{2,N}=O(a loglogN/T)+N^−ε, so σ²/a=O(loglogN/(a²T))+o(1)→0 and T/r→0. Its exact A=(I−C)U is spectrally inside disk (deep inner-hole damping). Thus the soft return S(z) has actual microscopic weak-process equivalence at target1.

## 1. Uniform complex soft occupation contraction with an exact loss
Let D_w=(I−C)+wC. For w=e^{iφ}, D_w is an exact contraction commuting with C, with loss
    I−D_w*D_w = 2(1−cos φ) C(I−C).
Let P_mid=1_[1/4,3/4](C), Q_mid=I−P_mid. Then C(I−C)≥(3/16) P_mid by spectral calculus, with no h-dependent subtraction. Choose a smooth positive contraction B=AW(χ), inner near-one plateau in a physical ball strictly inside the buffered annulus where g≈1/2. Ordinary AW product calculus gives ||B(C−1/2)||=O(N^−1 polylog)+super-small (its classical product vanishes up to the heat/majority error). On Q_mid, the spectral gap |C−1/2|≥1/4 gives
    ||B Q_mid||≤4 ||B(C−1/2)||=ε_N=N^−1+o(1).
Set W_w=(I−B)D_w U. Its product guiding symbol is (1−χ)(1−g+wg), unit-bounded on real slice and genuinely deep on the observation ball of χ. The analytic moving-hole direct damped estimate f0f0c22a, uniform in w on unit circle, gives for some J=(log N)^(1+o(1)) (enlarge the verified window by a fixed or slowly growing factor)
    ||W_w^J||≤1/4
uniformly. The replacement of the AW product by AW of the product has op error O(h polylog), telescoping J contractions (or 1+O(h polylog) norms) is o(1). Uniformity in w follows from its compact unit circle and fixed Fourier derivative bounds; no hard-projector semiclassical calculus is used.

For any unit v, let v_j=(D_w U)^j v and E=1−||v_J||². Exact loss gives
    Σ_{j<J} ||P_mid U v_j||² ≤ E/[c sin²(φ/2)]
for sin(φ/2)≠0. D_w commutes with P_mid. Comparing soft iteration to W_w via telescoping yields
    ||v_J−W_w^J v|| ≤ Σ_{j<J} ||B D_w U v_j||
                         ≤ sqrt(J E/[c sin²(φ/2)]) + J ε_N.
If ||v_J||≤1/2 then E≥3/4. Otherwise the left side ≥1/4, and J ε_N=o(1). Therefore, **with no small-loss h threshold, for every φ**,
    1−||(D_{e^{iφ}}U)^J||² ≥ c sin²(φ/2)/J.             (1)
At φ=0 this only gives trivial loss, as it must. Iterating gives trace power bound CN exp(−c m sin²(φ/2)/J²) uniformly, an actual finite quantum operator estimate rather than a W6 signed-transfer approximation. The stronger two-sided comparator may eliminate one J loss but is not needed here.

## 2. Cusp eigenvalue estimate for the actual soft return, all Θ
Let ξ=ρ_ξ e^{iψ}≠0 be any eigenvalue of S(z) at |z|=1; 0<ρ_ξ≤1. Put w=ξ^-1=ρ e^−iψ, ρ≥1. The exact determinant identity (1) of 08984e0f implies D_w U has eigenvalue z^-1 on unit circle. Take w_0=e^−iψ. Then
    ||D_w U−D_{w_0}U||≤ρ−1,  ||D_w U||≤ρ,
and by J-fold telescoping,
    ||(D_w U)^J−(D_{w_0}U)^J||≤J(ρ−1)ρ^{J−1}.
The first power has norm ≥1. If ρ−1≥1/J the desired lower bound is automatic. In the remaining case ρ^{J−1}≤e, so by (1)
    eJ(ρ−1) ≥ 1−||(D_{w_0}U)^J|| ≥ c sin²(ψ/2)/J.
It follows, accounting separately for ρ≥2, that every ξ satisfies
    1−|ξ| ≥ c sin²(arg ξ/2)/J².                            (2)
This is a genuine parabolic boundary cusp, uniform in Θ and every eigenvalue, with unique possible contact at the fixed target 1. If ξ=0 the bound is trivial and angle can be arbitrary. The cusp holds for a nonnormal Schur spectrum and does not rely on eigenvalue Lipschitz stability.

## 3. Exact meaning for central interference
The physical occupation coefficients in (4) of 08984e0f are exact for this same soft S. Estimate (2) forces boundary-layer eigenvalues, relevant to high return powers, into a shrinking angular neighborhood of 1. For example |ξ|≥1−ε implies circular distance from arg ξ to 0 at most C J√ε. The microscopic local law lives in this cusp and is still equivalent to full original common-origin weak law; no comparison of unitary hard and soft marked traces is needed. However (2) is only a confinement bound: it does not determine the phase correlations within the boundary skin. At ε≈1/r this angular width is ~J/√r, containing potentially ≫1 microscopic levels. Signed occupation trace interference remains the missing estimate. No new value of J₂, Sine₂, or pair uniform integrability follows just from the cusp.
