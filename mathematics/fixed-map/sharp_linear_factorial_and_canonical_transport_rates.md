# Optimal linear microscopic transport stability: local factorial hierarchy and the global canonical pair test

**Registry:** BGS-TRACE-1984. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion with general linear rate and a separate global Fourier test.** Retain the general matched unfolded N-circle framework of [sharp local factorial moment transport hierarchy](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/sharp_local_factorial_moment_transport_hierarchy.md) (independently reviewed exact SHA5ca070287438c270f21240e2d68187d0ebe6f6ec5245900dfe0493611717fe42). For fixed finite real s≥1 put e=e_s=(N^-1∑|δ_i|^s)^{1/s}, with real lifted unfolded displacements, and suppose 0≤e≤1. Let c_j count ORIGINAL points in unit half-open bins. Then:
* For fixed k≥2, under the exact sharp count hypotheses of the local theorem (finite p with k<s+1 and p(s+1−k)≥k(s−1)+1; or a uniform source cap with k≤s+1), the difference of each fixed compact common-origin local kth factorial test is **O(e)**. This linear rate is optimal even for simple spectra with a uniform bin cap, in the fixed interval factorial test class.
* The global weighted canonical squared trace (not merely compact local moments) is also O(e)-stable under precisely the **sharp pair threshold**
\[
    s>1,\quad p\ge (2s-1)/(s-1),\quad\sum c_j^p\le C_p N,
       \qquad\text{or }s=1\text{ with uniform source bin cap},               \tag{1}
\]
with a cap also admissible for every s>1. Here the clock weight w is the literal compact canonical test, or a fixed continuous weight compactly supported in (0,∞), sampled pointwise in its continuous representative, whose distributional second derivatives of w and xw are finite measures. The threshold is sharp for the literal w: in every failing finite-p regime e→0 and bounded source p moment do not imply canonical stability. The linear rate is optimal for the literal w even for uniformly bounded, simple source spectra. In particular at s=2 the source cubic theorem's earlier O(√e+e) bound sharpens to O(e).
None of these general thresholds establishes source crowding or transport estimates for the actual fixed-coupling native spectrum.

## 1. Sharp linear rate for the local factorial hierarchy

Retain the good/bad distinction |δ_i|≤1 versus >1, and the incoming bad occupancy proof of the preceding local hierarchy. Under the finite p hypothesis for k let
\[
 D=p(s+1)-1,\qquad b=k(p-1)/D .
\]
That proof gives normalized kth local bad count moments O(e^{s b}) at destination and O(e^{s(p-k)/(p-1)}) at source. The two exponents are at least k−1. Indeed
\[
 \begin{aligned}
 sb-(k-1)&=\frac{p(s+1-k)-k(s-1)-1}{D}\ge0,\\
 \frac{s(p-k)}{p-1}-(k-1)
   &=\frac{p(s+1-k)-k(s-1)-1}{p-1}\ge0.
\end{aligned}
\tag{2}
\]
Use a fixed bounded origin window containing the test support and let G(u),B(u) be good and bad occupancies at either endpoint. The original source p moment and the good fixed-radius bin convolution give ||G||_{L^p(du/N)}≤C. Each bad label belongs to this window for an origin length bounded by a fixed constant, so ||B||_1≤Ce^s. We just proved ||B||_k^k≤Ce^{k-1}. For bad-good mixed tuple cost use conjugate exponent q=p/(p−k+1), for which 1/q=1−(k−1)/p, 1<q≤k since p>k. Interpolation between L¹ and L^k with weight θ=1−k/p on L¹ yields
\[
 \begin{split}
 \|B\|_q
 &\le\|B\|_1^{1-k/p}\|B\|_k^{k/p}\\
 &\le C e^{s(1-k/p)+(k-1)/p}
      = C e^{s-[k(s-1)+1]/p}\le C e^{k-1}.                   \tag{3}
 \end{split}
\]
The last exponent inequality is exactly (2)'s threshold inequality divided by p. By Hölder the mixed contribution with any nonzero number of bad labels is bounded in absolute value by C ∫[BG^{k−1}+B^k]du/N≤Ce^{k−1}, using (3). The binomial estimate bounds all mixed terms simultaneously, not just exactly one bad label: for nonnegative B,G, every monomial B^j G^{k-j} with 1≤j≤k is ≤ B G^{k−1}+B^k by comparing B/G to one. The factorial distinct-label subset is bounded by these ordinary powers.

Under a uniform source cap, G is uniformly bounded, ||B||_1≤Ce^s, and the earlier cap transport estimate gives ||B||_k^k≤Ce^{sk/(s+1)}. Since k≤s+1, both exponents are at least k−1 (s≥k−1 and sk/(s+1)−(k−1)=(s+1−k)/(s+1)≥0). Hence the same O(e^{k−1}) bad contribution holds; for s=1,k=2 all exponents are exactly one. The earlier good-good bound, using actual common-origin averaged endpoint differences and Hölder, is already O(e) for compact Lipschitz tests (including fixed Fourier modulation) and hard interval products. Therefore the total change is
\[
                     |\mathcal M_{k,N}(x';f)-\mathcal M_{k,N}(x;f)|
                                \le C(e+e^{k-1})\le C'e.       \tag{4}
\]
No uniform dependence on growing k or growing test supports/frequencies is asserted.

**Rate sharpness.** Along N divisible by k put k DISTINCT points at offsets 0,1/[2(k−1)],…,1/2 inside each of N/k disjoint unfolded blocks of length k (origins 0,k,2k,…). Every unit interval intersects at most one such cluster, since the following block starts at least k−1/2>1 from the last point. For I=[0,1), the kth falling-factorial contribution of one cluster is k! on a set of common origins of length 1/2 and zero otherwise. Move the last point of every cluster by a small positive unfolded distance \(\epsilon\in(0,1/4)\) forward, matching all other labels unchanged. Clusters remain simple, no interval crosses between clusters, and the length of origins containing all k points decreases by ε. Thus the exact normalized local factorial moment changes by −(k−1)! ε. The matched transport norm is e=ε/k^{1/s}. For any ε_N→0 this gives a nonzero constant times e, under a fixed uniform source unit-bin cap; no uniform o(e) replacement of (4) is possible even for this strong source condition. This is a sharp rate assertion for the stated local test class (it need not be sharp for every individual test).

## 2. Global canonical pair trace kernel under general L^s transport

Here and below, samples of each weight are taken from its continuous representative. For $g=w$ or $g(x)=xw(x)$, write $\mu_g=D^2g$ for its finite distributional second-derivative measure and $h=N^{-1}$. For the continuous representative,
\[
g((m+1)h)-2g(mh)+g((m-1)h)
=\int_{\mathbb R}(h-|mh-t|)_+\,d\mu_g(t).
\]
Since $\sum_{m\in\mathbb Z}(h-|mh-t|)_+=h$ pointwise, the sum of the absolute sampled second differences is at most $h\|\mu_g\|_{\rm TV}$. This justifies the summation by parts; distributional regularity alone does not constrain arbitrary changes of point values on the sampling grid.

For the circle angles θ_i=2πx_i/N and actual unfolded displacements δ_i (x_i' = x_i+δ_i modulo N), the exact weighted pair scalar, including diagonal terms, is
\[
 V_N(x)=N^{-2}\sum_{i,j}F_N(\theta_i-\theta_j),\qquad
 F_N(\phi)=\sum_{m\ge1} w(m/N)e^{im\phi}.
\]
This is a global Fourier test and is not inferred from convergence of the fixed compact local tests. The derivative-free and derivative kernel estimates in the independently reviewed cubic canonical theorem ([native rms canonical transfer and bare cubic window](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_rms_canonical_transfer_and_bare_cubic_window.md) exact final SHA799810a3e426bc60bd9112483e44107c4a2df9848c4d913e3520820b3bed8f3f, eq. (4)), proved by discrete second differences of w,xw, give uniformly summable bin envelopes K,K': for points in arbitrary unfolded bins j,l, |F_N|≤CN K(j−l). For both endpoints good (|δ|≤1 unfolded), along their matched angular interpolation |F_N'|≤CN² K'(j−l), since any angular change is at most 4π/N. Thus the good-good normalized pair difference is bounded by
\[
 C N^{-1}\sum_i |\delta_i| y_{j_i},\qquad y=K'*c,             \tag{5}
\]
after summing partners using symmetry. For s>1, finite p≥p_c=(2s−1)/(s−1)=1+s/(s−1), the normalized source count p and fixed-window/ℓ¹ kernel Young bound give
\[
 N^{-1}\sum_j c_j y_j^{s/(s-1)}\le C .
\]
Indeed apply Hölder with p_c and p_c/(p_c−1), and use p≥p_c (normalized counting). Hölder over the matched labels i in (5) now costs only C e. If a uniform original cap holds, y is uniformly bounded and (5) costs C e for every s≥1.

The earlier local factorial transport proof for k=2 gives the **bin occupancy bounds themselves** (before origin integration):
\[
 N^{-1}\sum_j b_j^2,\ N^{-1}\sum_j (b'_j)^2\le C e,
 \qquad N^{-1}\sum_j b_j=N^{-1}\sum_j b'_j\le e^s ,
\]
both for the finite p pair threshold and the cap case (the actual exponents in (2) are at least one). Here b,b' are original and arrived bad counts. The good occupancy vectors g,g' have bounded normalized counting L^p norms by a fixed-radius convolution of the source c; under the cap they have bounded sup norms. The summable absolute kernel K implies that the normalized absolute bad-bad pair score of either spectrum is at most C \(N^{-1}\langle b,K*b\rangle\) ≤ C e, using ℓ² Young, and the same for b'. For bad-good use Hölder at conjugate p/(p−1),p on normalized counting. The interpolation from ℓ¹ to ℓ² is exactly (3) with k=2, giving ||b||_{p/(p−1),N}≤C e since s−(2s−1)/p≥1. Hence \(N^{-1}\langle b,K*g\rangle\)≤Ce, and likewise at destination. In the cap case sum the bad mass times a bounded good-kernel row to get Ce^s≤Ce. Adding the two endpoints' absolute bad-containing scores to (5) proves
\[
                         \boxed{|V_N(x')-V_N(x)|\le C_{w,p,s} e.}           \tag{6}
\]
All counts are actual label occupancies including multiplicities. There is no assumption of target crowding, maximum matched displacement, a random origin-independent eigenbasis, or nonnegative Fourier kernel (we used the absolute bound for bad pairs and exact differentiation for good pairs). Under the cap the constant can depend on that cap instead of p.

## 3. Sharp global canonical threshold for the literal compact tent-square w

If the finite-p condition (1) fails, choose the source and matched collapse construction from the local hierarchy with k=2. Explicitly take 0<α<min(1/2,1/(2s)) with p/2−(p−1)α≤1. Such a choice exists for 1≤p≤2, and for p>2 precisely if (s−1)p<2s−1 (including all finite p when s=1). Let q=floor(N^α), r=floor(√N/q), M=qr∼√N. Use the same uniform (N−M)-point unfolded background in both spectra. The first adds r copies at each of q adjacent unit-bin centers j+1/2 for j=0,…,q−1; the second collapses all added points to 1/2. Then the original source p moment is at most C[N+q(r+1)^p]=O(N), while
\[
                 e_s^s\le C_s M q^s/N=O(N^{s\alpha-1/2})\to0.
\]
There is no failed cap regime for the pair test for s≥1.

For every clock m in the support of literal w, m/(N−M) lies strictly between 1 and 2 for large N, so the exact uniform background trace is zero. The initial added cluster trace has modulus ≤Cr by its N-grid geometric sum (m/N stays uniformly separated from integers). Its canonical squared trace tends to zero as O(r²/N)=O(q^-2). The collapsed cluster has amplitude M at every supported clock, so its canonical squared trace is (M²/N) times the Riemann sum N^-1∑ w(m/N)→8/3. These two limits differ although e_s→0 and the stated weaker source p moment is bounded. Simple configurations can be obtained by arbitrarily small distinct unfolded jitters (e.g. ≤N^-3); the original cluster centers have interior bin margins and the background spacing exceeds a bin width by order M/N≫N^-3, keeping the p moment. Matched transport change is at most twice the jitter. The per-label angular jitter is O(N^-4); the elementary scalar power-trace Lipschitz bound |p_m'-p_m|≤m N·O(N^-4), |p_m|≤N, and O(N) clocks show the canonical difference from jitter itself is O(N^-2), immaterial. This counterexample is general, not a purported literal native realization.

**Optimal rate even with a uniform original cap and simple phases.** Let N be even, T=N/2, and superpose two uniform T-point angular clocks with offsets 0 and c/N, where c=π/3. Their phases are distinct, and original unit unfolded bins contain at most two labels (each clock has spacing two unfolded units). Keep the first clock fixed and move the second clock by an additional angular ε/N, with ε→0 and real positive, both clocks remaining distinct. The unfolded transport norm is e=ε/(2π · 2^{1/s}). Only the supported clock m=3N/2 is a multiple of T. Thus exactly
\[
   V_N(\mathrm{source})=8(1+\cos(3c/2)),\qquad
   V_N(\mathrm{destination})=8(1+\cos(3(c+\epsilon)/2)).
\]
The difference is −8 sin(3ε/2)=−12ε+o(ε), whose modulus is a nonzero constant times e. This proves sharpness of the uniform O(e) canonical modulus of stability even for bounded source counts, hence in every admissible finite-p and cap regime. It is an allowed simple spectral construction, not a claim about a fixed quantum map.

## 4. Native relevance and formal limits

For the actual bare 41-adic comb, all fixed finite p moments are uniformly bounded. The previous native arithmetic RMS matching and actual vanishing-coupling theorem t=o(N^-5/3) continue to hold; (6) improves the quantitative canonical transfer error to O(e₂), not the window exponent, since e₂→0 was already sufficient. The exact bare non-CUE value in that window persists. The actual literal phase-perturbation family TRACE1953 and its logarithmic improvement supply certain weak common-origin RMS transport bounds, but the original microscopic p moment required in (1), even the cubic p=3 at s=2, is not known at the fixed literal coupling. Higher local factorial transfer similarly requires the precise matching L^s and original moment hypotheses of the hierarchy. No UI, weak Sine₂, canonical 8/3, or fixed-pin universality assertion follows without such missing estimates.

Dependencies: independently reviewed sharp local factorial transport hierarchy exact source5ca07028…, sharp cubic canonical RMS theorem final source799810a3…, elementary Hölder interpolation, summable finite Fourier difference kernels and explicit finite clock geometric series. Numerical and Lean checks verify finite interpolation/exponent/rate constituents only, not the native fixed-scale spectral law.
