# The antipodal outlier channel of true circular heat: exact local fluctuations and maximal failure of a two-source OU comparison below the spectral gap-closing time

Fix a physical time 0<t<4 on U(N), with E B_t=e^{-t/2}I. Let the input have one eigenangle γ_N and its other N−1 eigenangles zero. They may instead be any distinct angles in a symmetric interval of radius N^{-2} about zero. The observation is the **entire spectrum**, with *one arbitrary common rotation allowed*. In the observation divide every eigenvalue by the phase of its first trace (on a zero trace choose any convention); this is an intrinsic gauge independent of common rotation wherever the trace is nonzero. Below, angles in a neighborhood of the antipode are parametrized in (π−η,π+η), without a cut at π.

**Local channel.** With probability tending to one there is exactly one recentered eigenangle θ_out in a sufficiently small fixed arc about π. If sqrt(N)(γ_N−π)→h, then
```
 sqrt(N)(θ_out−π) ⇒ Normal((1−t/4)h, t(1−t/4)).                               (1)
```
The theorem describes this one genuinely observable outlier, not a local asymptotic normality assertion for the full eigenvalue law. For every δ_N↓0 with sqrt(N)δ_N→∞, the two full laws with γ_N=π and π+δ_N have **projectively optimal TV tending to one**, while their entire oriented independent trace-OU×determinant predictions can be made TV-indistinguishable. Both input arrays may be simple and have exactly the same prescribed determinant. In fact the *same* pair of arrays with δ_N=N^{-1/4} gives this maximal mismatch for **each fixed** t in (0,4); there is no claimed simultaneity of approximation as t approaches 4. In the conventional experiment involving one arbitrary source versus Haar or a heated clock, both starts may be easy to detect; that comparison remains intact.

## 1. Primary hard edge and the weighted secular equation

We use Collins, Dahlqvist and Kemp, *Strong convergence of unitary Brownian motion*, [arXiv:1502.06186](https://arxiv.org/abs/1502.06186), Theorem 1.1 and §2.4, Theorem 2.5/eq. (2.12) (the law/support formula there is credited to Biane). Their generator and time normalization are the ones here. The empirical law of B_t tends to the free unitary Brownian law ν_t and its spectra approach the exact compact support in Hausdorff distance. For t<4 this support is a symmetric closed arc around +1 disjoint from −1. Choosing η>0 small gives with probability tending to one **no** eigenvalues of B_t within 3η of π. No quantitative convergence or local rigidity rates from that theorem are used. Classical finite-rank outlier theory for unitarily invariant multiplicative models includes Belinschi, Bercovici, Capitaine and Février, [arXiv:1412.4916](https://arxiv.org/abs/1412.4916); we do not claim a new general outlier existence principle.

Write Y=B_t, D_γ=I+(e^{iγ}−1)vv* for a deterministic unit vector v. Given eigenangles α_i of Y, its vector spectral weights w_i=|⟨v,u_i⟩|² have the law of independent exponentials divided by their sum, independent of the angles; group conjugation invariance supplies an independent conjugating Haar matrix, whose one row is a normalized complex Gaussian vector. Repeated eigenvalues may be grouped; at t>0 the heat has a smooth density. For z outside spec(Y), the matrix determinant lemma yields
```
 det(zI−Y D_γ)/det(zI−Y)=1−(e^{iγ}−1)⟨v,(zI−Y)^{-1}Yv⟩.
```
Writing z=e^{iθ} this vanishes precisely when
```
 F_N(θ):=Σ w_i cot((θ−α_i)/2)=cot(γ/2).                                       (2)
```
On the gap event, for |θ−π|≤2η this real function has −C_η≤F'_N≤−1/2 and bounded second derivative. Whenever F_N(π)=o_P(1), for γ_N→π the intermediate value theorem and these uniform derivative bounds imply a unique eigenangle root within η and no other root within 2η with probability tending to one. The gap event excludes denominator zeros there.

## 2. Exact fluctuation of the secular function at π

On the gap F_N(π)=Σw_i tan(α_i/2). Choose a smooth bounded real 2π-periodic odd function g equal to tan(α/2) outside the subarc of radius 3η about π; its derivative is bounded. The unweighted mean n_G=N^{-1}Tr g(Y) has expectation zero by Y versus Y* symmetry, and variance ≤C_{η} t/N². Indeed normalized trace g on U(N) is ||g'||∞/N-Lipschitz in the metric of squared norm N Tr(H²): differentiation of a class trace in a diagonal eigenbasis gives an ordinary physical normalized pairing with g' and Cauchy–Schwarz. This remains true at coincident eigenvalues by smooth spectral calculus. Heat convolution on a bi-invariant metric preserves its Lipschitz bound by coupling two starts with one Brownian increment. The Doob martingale of the terminal class function has gradient bounded by this same bound, and integrating its squared bracket gives the variance stated. Thus sqrt(N)n_G→0 in probability, without a rate for unexpected edge spectra. Also N^{-1}Tr g(Y)^2→V_t=∫tan²(α/2)dν_t(α) in probability by ordinary weak empirical convergence.

Conditionally on the angles set w_i=E_i/ΣE_i, E_i iid mean-one exponentials. Since |g| is bounded and its empirical variance tends to V_t, the centered numerator N^{-1/2}Σ(E_i−1)(g(α_i)−n_G) tends to N(0,V_t). For example multiply conditional characteristic functions and expand their logarithms to second order; the sum of cubic remainders is O(N^{-1/2}) at each fixed frequency by the exponential's third absolute moment and bounded g. The independent total N^{-1}ΣE_i→1 in probability (independence between numerator and total is not needed). Combining with the high probability gap and n_G estimate gives
```
 sqrt(N)F_N(π) ⇒ Normal(0,V_t),          F'_N(π) → −(1+V_t)/2 in probability.      (3)
```
The derivative follows by the same weighted law of large numbers for g² and cot'=-csc²/2.

Here is a short way to compute V_t in these conventions. Let H(u,z)=1+2Σ_{j≥1}m_j(u)z^j be the Herglotz function of the symmetric ν_u; m_j are its circle moments. The standard Brownian moment ODE is
```
 m'_j=−(j/2)(m_j+Σ_{1≤k<j}m_km_{j-k}),       m_j(0)=1.
```
For a direct derivation, divide genuine trace Itô by N: the split terms have coefficient j/2 and the fixed-j martingales have bracket O_t(j²/N²). Induction gives convergence on each bounded time interval to this deterministic system, which agrees with ν_u's moments by the preceding empirical convergence. Accordingly ∂_u H=−(z/2)H∂_zH in |z|<1. The support arcs for 0≤u≤t<4 avoid the *same* neighborhood of −1 by the explicit Biane support formula. The integral H=∫(e^{iα}+z)/(e^{iα}−z)dν_u is analytic nearby with derivatives bounded uniformly in u; equality to the power series uses the symmetry. By symmetry H(u,−1)=0. Differentiate the integrated PDE in z and let z approach −1 from within the disk (the uniformly bounded integral derivatives justify dominated convergence). Then D(u)=H_z(u,−1) solves D'=D²/2, D(0)=1/2, hence D(t)=2/(4−t). On the other hand direct differentiation under the spectral integral gives D(t)=(1/2)∫sec²(α/2)dν_t=(1+V_t)/2. Therefore V_t=t/(4−t). This also follows from Biane's analytic subordination map; the moment calculation avoids importing its derivative as an additional input.

Taylor's theorem in (2) now gives for γ_N=π+h_N/sqrt N with h_N→h,
```
 sqrt(N)(θ_out−π)=[2 sqrt(N)F_N(π)+h_N]/(1+V_t)+o_P(1)
```
initially before recentering. Indeed the derivative lower bound makes the root O_P(N^{-1/2}) from π, and cot((π+h_N/sqrt N)/2)=−h_N/(2sqrt N)+O(N^{-3/2}) for bounded h_N. Substitution of V_t yields exactly (1). For γ_N=π+δ_N with sqrt N δ_N→∞, use the same local Taylor formula on scale δ_N (root O_P(δ_N) and F_N(π)=o_P(δ_N)). Thus (θ_out−π)/δ_N→1−t/4>0, while at γ_N=π the ratio tends to zero.

## 3. Whole-law discrepancy survives recentering, simple spectrum edits, and matching determinant

The recentering error for either raw rank-one input is O_P(1/N): |Tr YD_γ−Tr Y|≤2, E Tr Y=N e^{-t/2}, and E|Tr Y−E Tr Y|²=1−e^{-t}. The gauge is equivariant under any subsequent scalar rotation, so both assertions on the outlier's angle hold for projective observations. If the bulk eigenangles of the input are made distinct in the stated N^{-2} interval, the product under the same heat changes by O(N^{-2}) in operator norm and its recentering angle by O_P(N^{-2}). A normal matrix spectrum changes in Hausdorff distance by at most the perturbing op norm, by the resolvent bound in each direction. The single isolated eigenvalue count is also preserved: use the continuous diagonal deformation from the repeated to the simple bulk, along which every spectrum remains within O(N^{-2}) of the unedited one and stays away from the boundary of the chosen gap arc with high probability. Hence the N^{-1/2} local scales and the test separating π from π+δ_N are unchanged by this edit. For example threshold the signed recentered outlier above (1−t/4)δ_N/2; if the expected isolated eigenvalue is absent, give the null decision. The type-I and type-II errors tend to zero. This applies to every adaptive common output rotation, because we recover the same intrinsic gauge.

Finally let the bare pair differ only in the size δ_N of the spike. Rotate one input by e^{-iδ_N/N} so their determinants are identical; if desired give both an additional common phase to prescribe their identical determinant. In the projective experiment these deterministic input rotations have no effect. Initially |Δp_j|≤jδ_N before the determinant adjustment; the extra input rotation changes it by at most (jδ_N/N)N. Thus the entire whitened squared distance of the oriented moving Gaussian predictors is ≤4δ_N² Σ_{j≥1}j/(e^{jt}−1)=O_t(δ_N²), which tends to zero. Their determinant factors are identical, and forgetting the phase only contracts distances. This establishes true TV→1 and full predictive TV→0 at the *same fixed time*, with equal determinant, simple spectra and initial op distance O(δ_N). A single microscopic trapped direction carries information unseen by the homogeneous full trace-OU comparison against another heavily displaced source. The result does not cover the critical t=4 transition, all fixed t>4, arbitrary noncentral spike backgrounds, or the bare native BGS spectrum.
