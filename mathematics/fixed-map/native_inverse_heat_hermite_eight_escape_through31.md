# Direct inverse-secular Mahler escape on the literal map through level 31

**Finite physical theorem.** Take the unchanged zero-character \(U_N=e^{iN10^{-80}A_N}M_N\), \(N=41^n\), its true coefficients \(a_{j,N}\) in \(\det(I-wU_N^*)\), and the attractive secular polynomial \(D^-_{N,s}=\sum_{j=0}^N a_{j,N} e^{2\pi^2s j(N-j)/N^2}w^j\). Let \(m_N(s)\) and \(L_N(s)\) be its number of inside-disk roots and its circle log Mahler integral as in the [escape-flux theorem](native_inverse_heat_mahler_escape_flux.md). At the **same fixed microscopic age** \(s_*=(1/200)^2=1/40000\),
\[
 \begin{array}{c|c|c}
 n & m_N(s_*)/N & L_N(1)\\\hline
 1 & \ge16/41 & >2.45\\
 2\le n\le23 & \ge800/1681 & >2.99\\
 24\le n\le30 & >0.443 & >2.78\\
 31 & >0.415 & >2.60
 \end{array}                                                               \tag{1}
\]
For every inside root an outside reciprocal exists. The counted roots at \(s_*\) have positive imaginary unfolded heights in the four disjoint intervals \(\sigma(c_j-.1,c_j+.1)\) for \(c_j=.54,1.64,2.80,4.15\), \(\sigma=1/200\). There is one root in each disk for each certified true cluster. The squared Mahler lower bound actually holds for **all** \(s\ge s_*\): \(L_N(s)^2\ge4\pi^2(s-s_*)[m_N(s_*)/N]^2\). The largest dimension covered is \(41^{31}=99151561540870339022484588445237129558214701225241\). This is a lower estimate on a full physical determinant, not a phase-averaged or bare substitute; only the observable is thermally filtered. It agrees with the sign of a necessary Sine test, but also arises here from eight-fold near-Cartan clusters, a non-Sine mechanism. The finite range gives **no** conclusion about unheated \(n\to\infty\) or the signed canonical complement.

## 1. A quantitative eight-root collision test on a periodic real secular function

Let the circle length be \(N\ge41\) and a center \(c\) have precisely eight points within distance \(\delta=10^{-4}\), and no other points within \(D/3\), \(D=41/5\). In unfolded coordinates write their offsets as \(e_j=\sigma\eta_j\), \(|\eta_j|\le1/50\). Let
\[
 H_1(c)=\sum_{a\text{ exterior}}\frac{\pi}{N|\sin(\pi(c-a)/N)|},\qquad
 H_2(c)=\sum_{a\text{ exterior}}\left(\frac{\pi}{N|\sin(\pi(c-a)/N)|}\right)^2 .
\]
Assume \(H_1\le10^5\), \(H_2\le119\). Put \(F(c+z)=C e^{hz}\prod_{j=1}^8(z-e_j)G(z)\) for the actual centered real sine determinant, with \(G(0)=1,G'(0)=0\) and \(C\ne0\). Here \(h\) is the derivative of the logarithm at zero of the nonvanishing remainder after removing the eight linear factors; it is real. For exterior points its summands are the cotangents, bounded in total by \(H_1\). For each local point the correction is \((\pi/N)\cot[-\pi e_j/N]+1/e_j\), understood by continuation at zero. Its absolute value is \(\le 2\pi^2\delta/N^2\), for instance by the derivative bounds for \(\sin u/u=\int_0^1\cos(tu)dt\) on \(|u|\le.01\). Thus \(|h|<100001\).

The full remainder has the **global** bound
\[
 |G(z)|\le e^{60|z|^2},\qquad G(z)=1+\sum_{k\ge2}g_k z^k,\qquad |g_k|\le(360/k)^{k/2}.   \tag{2}
\]
Indeed its zeros are all the periodically repeated original real zeros except the eight selected lifts. The remainder is finite exponential type since a polynomial was divided out of a finite sine product and a real exponential removed. Its Hadamard genus-one factorization, normalized at zero with derivative zero, is precisely the product of \((1-z/x)e^{z/x}\) on the remaining offsets. Each factor has logarithmic modulus \(\le |z/x|^2/2\), by \(\log(1+u)\le u\) applied to \(|1-z/x|^2\). The sum of \(x^{-2}\) over all exterior copies is exactly \(H_2\), by the standard partial fraction for \(\csc^2\) (also by twice differentiating the Euler sine product). The eight selected points contribute just their nonprincipal copies, at most \(8\cdot2\sum_{j\ge1}(jN-\delta)^{-2}<1\). Thus the total is \(<120\). Cauchy's estimate at radius \(\sqrt{k/120}\) and \(e<3\) give (2). In particular no pointwise bound on a huge unnormalized determinant or uncentered Hilbert slope is being assumed.

Write \(V=v+G_0\) for a standard real normal \(G_0\). Gaussian translation of the exponential shows that the zeros of \(A_{-s_*}F(c-s_*h+\sigma v)\) are those of
\[
 f(v)=\mathbb E\left[\prod_{j=1}^8(V-\eta_j)G(\sigma V)\right].                         \tag{3}
\]
The nonvanishing factor discarded is \(C\sigma^8\exp(h\sigma v-s_*h^2/2)\). We prove that in each disk \(|v-i c_j|<1/10\) the function (3) has exactly one zero, by comparison with \(M_8(v)=\mathbb E(v+G_0)^8\). The reflected disk contains its conjugate.

Here are explicit Rouché guards, also checked with rational interval arithmetic in the companion verifier. Put \(M_k(v)=\mathbb E V^k\); \(M_{k+1}=vM_k+kM_{k-1}\), \(M'_k=kM_{k-1}\). At \(v=iu\), \(M_8(iu)=u^8-28u^6+210u^4-420u^2+105\). Rational signs at \(c_j\pm.02\) and reflection locate each of its eight roots in the corresponding separate interval. Degree eight counts all of them. For a circle centered at \(i c\) in the upper half-plane index the eight centers \(b\in\{\pm c_j\}\). The distances to the eight roots are at least \(d_b=.08\) for \(b=c\) and \(d_b=|c-b|-.12\) otherwise. Their product is \(>17\) on each circle. Define rational bounds for the moment quotients there by
\[
 R_{8-j}=\binom8j^{-1}e_j((1/d_b)_{b}),\quad 0\le j\le8;
 \qquad R_{k+1}=(c+.1)R_k+kR_{k-1},\quad k\ge8 .                                  \tag{4}
\]
The derivative identity and the product rule for \(M_8\) imply \(|M_{8-j}/M_8|\le R_{8-j}\); the recurrence yields the higher bounds. With \(T_k=\sum_{j=0}^8\binom8j(1/50)^jR_{8-j+k}\), expanding the eight finite factors yields the following upper bound on the relative error in (3) through order 13 of (2):
\[
 T_0-1+\sum_{k=2}^{13}(360/k)^{k/2}(1/200)^k T_k < 0.85 .                            \tag{5}
\]
This is a fixed finite rational-square-root calculation, independent of spectrum and level. The four respective upper bounds rounded upwards to .01 are .49, .59, .70 and .84 (using the uniform common bound .85 is sufficient; see exact replay). Absolute signs are used for every possible perturbation of all eight local roots.

For the remaining Taylor tail, \(\|G_0\|_p\le\sqrt p\) for integers \(p\ge1\) by the Gaussian absolute-moment recurrence. Since \(|v|+1/50<4.4\), each term \(k\ge14\) is bounded in absolute value by
\[
 (4.4+\sqrt{k+8})^8\left[\frac{\sqrt{360}}{200}
         (4.4/\sqrt{k}+\sqrt{1+8/k})\right]^k .                                      \tag{6}
\]
The bracket is decreasing and \(<0.232\). The consecutive prefactor ratios are \(\le(1+1/22)^4<1.20\); the first majorant using bracket .232 is \(<.07\). Therefore the whole absolute tail is \(<.1\), less than .006 of the lower bound 17. These estimates also justify summation inside the Gaussian integral. Equations (5)–(6) prove the strict Rouché inequality, with considerable slack. The actual horizontal centers of the four disks are shifted by \(-s_*h\) from \(c\); since \(s_*|h|<2.501\), disks belonging to different \(D\)-spaced certified centers remain mutually disjoint. The vertical positions and the count per cluster are therefore valid without assuming identical exterior environments.

## 2. Many certified centers on the literal fixed map

The bare Cartan data from TRACE807 §2 and TRACE786 (equivalently TRACE2092's stated split formula) give a rotated uniform grid with \(T=5N/41\) teeth at spacing \(D=41/5\). The annulus of each conductor \(k=1,\ldots,n\) comprises eight cycles of length \(5\cdot41^{k-1}\); the site zero supplies a single root. Thus at \(n\ge2\) exactly \(40T/41\) teeth not lying on the next coarser clock have **exactly eight** bare eigenangles. At \(n=1\) four of the five teeth have exactly eight. Every tooth multiplicity is \(\le8n+1\). We need true spectral clusters, not bare roots.

For \(1\le n\le23\), the native Weyl coefficient norm bound \(\|A_N\|\le a=1.151\) (TRACE807/2092) gives an ordered matching, up to cyclic labeling, of each true angle with its bare angle with displacement at most \(aN^2 10^{-80}/(2\pi)<3\cdot10^{-7}\) **in unfolded units**. Indeed eigenangles of the differentiable path \(e^{iu A_N}M_N\) have angular velocities bounded by \(\|A_N\|\) wherever differentiable, including the compression velocities at crossings; integrate from \(u=0\) to \(N10^{-80}\). Therefore all these regular teeth have exactly their eight roots within \(\delta\) and no other inside \(D/3\). For a regular center, the exterior points at grid distance \(kD\) before the kick are at wrapped distance \(\ge8k\) afterwards, at most \(2(8n+1)\) per shell. Since \(\pi/[N|\sin(\pi x/N)|]\le\pi/(2|x|)\) for \(|x|\le N/2\), summing \(1/k\) and \(1/k^2\) gives \(H_1<10^5,H_2<119\) (already \(n=23\), \(\log T<84\) leaves a wide margin). Thus all regular centers qualify. Four upper roots per center give \(16/41\) and \(800/1681\) as in (1).

For \(24\le n\le31\), the uniform angular perturbation above cannot be used. Instead apply the genuine native barrier bound TRACE807 §1 in the explicit form of TRACE2092 equation (3), twice at the same teeth. At fractional width \(\varepsilon\in(0,1/2)\), except for a fraction at most
\[
 B(\varepsilon)=\frac{(N10^{-80})^2 a^2 N}{2\gamma^2}
    \left[\frac{\varepsilon^{-1}+2(1+\log T)/(1-\varepsilon)}3\right]^2,
 \qquad \gamma=.9,                                                                  \tag{7}
\]
exactly the bare multiplicity remains in the true arc of radius \(D\varepsilon\). Use \(\varepsilon=\delta/D\) and \(1/3\). The native guards \(aN10^{-80}\le1/2\) and \((aN10^{-80})^3T/(3\varepsilon)<1-\gamma\) hold throughout \(n\le31\) (see exact integer replay). With \(\log T<116\), \(N^3 10^{-160}<9.75\cdot10^{-11}\), \(a^2<1.325\), (7) gives the sum of the two discarded fractions \(<.061\). Through \(n=30\) replace the square-time bound by \(1.42\cdot10^{-15}\); the sum is \(<.001\). Intersecting both good events at a regular tooth ensures there are truly eight within \(\delta\) and no other point inside \(D/3\); no independence and no uniform control of the lost labels are presumed.

To bound the remote factor for enough teeth, define truncated \(H_i\) at every grid center by keeping only true points at distance \(\ge D/3\); at the classified teeth these sums include the whole exterior. For each fixed true point there are at most two grid centers with wrapped distance in \([D(k+1/3),D(k+4/3))\), \(k\ge0\), and there are no distances beyond one half-turn. The \(1/|x|\) and \(1/x^2\) bounds above, then summation over the \(N=DT\) points, yield
\[
 T^{-1}\sum_c H_1(c)\le\pi(4+\log T),\qquad
 T^{-1}\sum_c H_2(c)\le\frac{\pi^2}{2D}(9+2)<6.63.                                 \tag{8}
\]
Boundary choices at a shell may be taken half-open; a tooth at the common antipode is counted at most once. Markov discards \(<.004\) for \(H_1>10^5\) and \(<.056\) for \(H_2>119\). Consequently the fully good fraction of all teeth is larger than \(40/41-.004-.056-.001\) through level 30 and \(40/41-.004-.056-.061\) at level 31. Four disjoint upper zeros per good tooth, with \(T/N=5/41\), give the last two \(m_N/N\) bounds in (1). Finally the sharp conjugate-pair [escape flux](native_inverse_heat_mahler_escape_flux.md) integrated up to age one gives the Mahler column. There is no postselection in that column: every root contributes nonnegatively to the full circle logarithmic integral.

**Dependencies and limitations.** Direct native input is TRACE807 §§1–2 and TRACE786 in the explicit normalization already used in TRACE2092. The Gaussian factor bound and quantitative eight-point estimates above do not use a Sine theorem, quasi-invariance, a random matrix model, or hypotheses about missing secular coefficients. The heat identity and finite flux argument are enough. This establishes order-one unheated-coefficient Mahler escape on a large *finite* physical range, not on all \(41^n\) and not in the BGS limit.
