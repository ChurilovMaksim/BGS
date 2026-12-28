# Flat Clark first-return infrared mass: positive coordinate-monitor transfer and native logarithmic bound

**Registry:** BGS-TRACE-1599.


**Status.** The actual fixed \(N=41^n\), \(\tau=10^{-80}\), zero-characteristic map is retained throughout the native applications. We obtain a bounded probability formulation exactly equivalent to the mesoscopic relative L1 density condition, and finite positive inequalities transferring a genuine averaged physical-coordinate first-return estimate to the flat spectral seed, including stable logarithmic Krylov seed replacement. The actual scaled early-return bound at \(T=\epsilon N\) remains unproved. The established native estimate below reaches logarithmic clocks only. No independence, coordinate-weight flatness, or bound on long coherent return is presumed. Prior native inputs: TRACE-651 (raw short trace), TRACE-1062 (position seed and short Krylov residual), TRACE-1115/FM-008 (cyclicity/simplicity), TRACE-1563 (flat spectral seed and its rank-one exterior). The general analytic and measurement identities are not asserted as external-priority claims.

## 1. Scalar return probability and Herglotz bounds

For a unitary \(W\), normalized seed \(v\), and its spectral probability measure \(\mu_v\) on the unit circle, put
\[
 g_v(z)=\langle v,(I-zW)^{-1}v\rangle,\qquad
 H_v(z)=2g_v(z)-1,\qquad B_v(z)=\frac{H_v(z)-1}{H_v(z)+1}=1-g_v(z)^{-1}.
\]
All three are analytic in the disk, \(\operatorname{Re}H_v>0\), \(H_v(0)=1\), \(|B_v|\le1\), and \(B_v(0)=0\). Denote \(B_v(z)=\sum_{k\ge1}b_{v,k}z^k\),
\[
 P_v(T)=\sum_{1\le k\le T}|b_{v,k}|^2,\qquad E_v(r)=\int|B_v(re^{i\theta})|^2\,\frac{d\theta}{2\pi}=\sum_{k\ge1}r^{2k}|b_{v,k}|^2.
\]
Both are bounded by one, without any count moment. If \(p_v(r,\theta)=\operatorname{Re}H_v(re^{i\theta})\), define \(e_v(r)=\int|p_v(r,\theta)-1|d\theta/(2\pi)\). There are absolute constants for every seed, dimension and \(0<r<1\):
\[
 \boxed{\qquad e_v(r)\le8\sqrt{E_v(r)},\qquad E_v(r)\le C e_v(r).\qquad}                    \tag{1}
\]

For the first inequality use the mean-one positive real part, so \(e_v=2\int(1-p_v)_+\). On \(p_v\le1\) and \(|B_v|\le1/2\), \(|H_v-1|=2|B_v|/|1-B_v|\le4|B_v|\); on \(|B_v|>1/2\) simply \(1-p_v\le1\le2|B_v|\). Cauchy--Schwarz gives (1).

For the reverse inequality one can avoid any logarithm from the weak harmonic estimate by using the squared imaginary part. For a finite positive measure \(\sigma\) of mass \(M\) on the circle, its Herglotz transform \(J(z)=\int(1+z\bar\lambda)/(1-z\bar\lambda)\,d\sigma(\lambda)\) has positive real part and \(J(0)=M\). For \(t>0\), the nonnegative harmonic function \(\arg(J-it)+\pi/2\) has circular mean \(\arctan(M/t)\le M/t\) and is at least \(\pi/2\) where \(\operatorname{Im}J\ge t\). The lower tail is identical with the sign reversed. Split a signed real measure into positive/negative parts. It follows at every inner radius that
\[
 \Pr(|\operatorname{Im}J|>t)\le C\|\sigma\|_{\rm TV}/t.
\]
For smooth boundary densities pass to the boundary by continuity (or the inner-radius limit with strict thresholds). The holomorphic function \(H_v(rz)-1\) has the signed Herglotz representation with boundary density \(p_v(r,\theta)-1\), by Fourier coefficients. Its mean is zero, and this density has TV mass exactly \(e_v(r)\). Hence \(\Pr(|\operatorname{Im}H_v(r\cdot)|>t)\le C e_v(r)/t\). Write \(H=x+iy\), \(x>0\); then
\[
 \operatorname{Im}B=\frac{2y}{|H+1|^2},\qquad |\operatorname{Im}B|\le\min(1,2|y|).
\]
An analytic function vanishing at zero has orthogonal real and imaginary harmonic parts of equal L2 norms, by Fourier coefficients. Thus \(E_v(r)=2\int(\operatorname{Im}B_v)^2\). Integration of the squared weak tail gives
\[
 \int\min(1,|y|^2)=\int_0^1 2t\Pr(|y|>t)\,dt\le C e_v(r),
\]
proving the second part of (1). In particular there is no spurious L1 logarithm in this bounded positive return-probability response.

A useful uniform stability statement concerns two probability spectral measures \(\mu,\nu\), whether or not they have the same support. Write \(d=\|\mu-\nu\|_{\rm TV}\) for the total variation *mass* (twice the usual probability TV distance). Then
\[
 \boxed{\quad\sup_{0<r<1}\|B_\mu(r\cdot)-B_\nu(r\cdot)\|_2^2\le C d,\qquad
 |\sqrt{P_\mu(T)}-\sqrt{P_\nu(T)}|\le C\sqrt d\quad\text{for all }T.\quad}                \tag{2}
\]
Indeed \(H_\mu-H_\nu\) has real part of L1 norm at most d by the positive Poisson convolution and imaginary weak tail \(C d/t\) as above. The exact difference of Schur transforms is
\(B_\mu-B_\nu=2(H_\mu-H_\nu)/[(H_\mu+1)(H_\nu+1)]\). Both denominator factors have modulus at least one, and \(|B_\mu-B_\nu|\le2\). Integrate its square by the squared real and imaginary truncated bounds, using \(\min(1,x^2)\le|x|\) for the real part. This gives the first assertion. Let r increase to one in its Parseval expansion, then restrict to the first T coefficients and apply the reverse triangle inequality. No minimum gap, radial pole bound or coordinate positivity lower bound is used.

## 2. Bounded infrared mass is exactly mesoscopic relative density

Take \(v_*=N^{-1/2}\sum_a\varphi_a\) in any Floquet eigenbasis of the actual simple unitary. Its scalar spectral measure is the uniform eigenlabel probability, its Herglotz transform is \(H_*(z)=2\operatorname{tr}_N(I-zU)^{-1}-1\), and its Schur return \(B_*\) is the degree-N finite Blaschke product of TRACE-1563. More generally the same probability density argument below does not require simple spectrum. In the simple case, boundary modulus one and boundary phase winding N give the exact quantum recurrence identities
\[
 \sum_{k\ge1}|b_{*,k}|^2=1,\qquad \sum_{k\ge1}k|b_{*,k}|^2=N.                              \tag{3}
\]
For the second, integrate \(\overline{B_*}(zB_*')\) on the unit circle; its real value is the winding by innerness, and its Fourier expression is the displayed sum. The finite rational inner function is analytic on a neighborhood of the closed disk for this fixed N, so there is no endpoint interchange problem.

Let \(X_N\) be the unfolded eigenlabel configuration on \(\mathbb R/N\mathbb Z\), \(B_R\) its circular box kernel of mass one and width \(R<N\), and define
\(\epsilon_N(R)=N^{-1}\|B_R*X_N-1\|_{L^1(\mathbb T_N)}\). Up to reflection, \(p_*(e^{-a/N},\theta)\) is the circular Poisson-smoothed density. In unfolded coordinates its convolution kernel is
\[
 P_{N,a}(x)=\frac1N\frac{\sinh(a/N)}{\cosh(a/N)-\cos(2\pi x/N)}.
\]
For \(1\le a\le N\), on \(|x|\le N/2\), \(P_{N,a}(x)\le C a/(a^2+x^2)\), \(\|P'_{N,a}\|_1\le C/a\), and its mass is one. Hence
\[
 e_*(e^{-a/N})\le \epsilon_N(R)+CR/a,\quad
 \epsilon_N(R)\le e_*(e^{-a/N})+C\frac aR(1+\log(R/a))\quad(1\le a\le R<N/2).            \tag{4}
\]
The first inequality holds separately for every $1\le a\le N$ and $1\le R<N/2$; the restriction $a\le R$ applies only to the second. For the first compare \(P*X_N\) to \(P*B_R*X_N\): normalized L1 difference is at most \(\|P-P*B_R\|_1\le CR/a\), since \(X_N\) has mass N and the translation cost is controlled by \(P'\). Convolution of \(B_R*X_N-1\) is an L1 contraction. The second follows by first smoothing the box with P: \(\|B_R-B_R*P\|_1\le\int P(x)\min(2,2|x|/R)dx\), bounded by the stated Cauchy-tail integral. Same constants for all N large enough; parameters are fixed before the N limit.

Equations (1) and (4) prove equivalence of the following three targets in their stated orders:
\[
\begin{split}
 &(D):\quad\lim_{R\to\infty}\limsup_N\epsilon_N(R)=0,\\
 &(E):\quad\lim_{a\to\infty}\limsup_N E_*(e^{-a/N})=0,\\
 &(P):\quad\lim_{\epsilon\downarrow0}\limsup_N P_*(\lfloor\epsilon N\rfloor)=0.
\end{split}                                                                           \tag{5}
\]
For E versus P, exact Parseval gives \(P_*(\lfloor\epsilon N\rfloor)\le e^{2a\epsilon}E_*(e^{-a/N})\), while \(E_*(e^{-a/N})\le P_*(\lfloor\epsilon N\rfloor)+e^{-2a\epsilon}\) since total coefficient mass is at most one. Choose a large first in the former direction, epsilon small first in the latter. These are bounded first-return probabilities, not unbounded trace-square sums or number variances. Neither (3) alone nor a qualitative degree-N cyclicity proof implies (5).

## 3. Positive transfer from true physical-coordinate monitors

For any orthonormal basis \(e_x\) (in particular the actual fixed position coordinates), \(H_*=N^{-1}\sum_x H_x\), where \(H_x\) is the genuine scalar spectral transform of \(e_x\) for the same U. Consequently \(e_*\le N^{-1}\sum_x e_x\). From (1) and Cauchy--Schwarz,
\[
 \boxed{\qquad E_*(r)\le C\left(\frac1N\sum_{x=1}^N E_x(r)\right)^{1/2}.\qquad}           \tag{6}
\]
There is a finite unsmeared positive comparison with a longer physical monitor horizon \(T'\ge T\ge1\):
\[
 \boxed{\ P_*(T)\le C e^{2\sqrt{T/T'}}\left( \frac1N\sum_x P_x(T')
                   +e^{-2\sqrt{T'/T}}\right)^{1/2}.\ }                                  \tag{7}
\]
Take \(r=e^{-1/\sqrt{TT'}}\) in (6). The \(k\le T\) coefficients contribute at least \(r^{2T}P_*(T)\); the coordinate coefficients beyond \(T'\) contribute at most \(r^{2T'}\) since their total coefficient mass is at most one. This proves (7) for every finite N without needing a trace estimate at all. In particular a genuine native averaged coordinate survival bound \(N^{-1}\sum_x P_x(\lfloor\eta N\rfloor)=o_\eta(1)\) in the iterated limit would prove (P), e.g. choose \(T'=\lfloor\sqrt\epsilon N\rfloor\), \(T=\lfloor\epsilon N\rfloor\). The comparison itself does not establish that survival bound.

One should not assert ordinary convexity of first-return probability in the seed measure. For the exact two-point spectrum \(\{1,-1\}\) take a real orthonormal basis whose spectral weights are \((1\pm x)/2,(1\mp x)/2\), with \(x=1/\sqrt2\). For a coordinate seed the first two return coefficients are \(x,1-x^2\) (or \(-x,1-x^2\)); hence \(P_x(2)=3/4\). The flat seed has \(B_*(z)=z^2\) and \(P_*(2)=1\). This is an exact finite fixture against the tempting direct Jensen inequality.

## 4. Native monitors, Krylov residual and short positive bounds

For any seed \(v\) let \(Q_v=I-vv^*\). The first detection amplitudes are exactly
\[
 b_{v,k}=\langle v,W(Q_vW)^{k-1}v\rangle,\qquad
 P_v(T)=1-\|(Q_vW)^T v\|^2.                                                             \tag{8}
\]
The recurrence follows by expanding the first departure/return Schur complement, or algebraically by writing
\((Q_vW)^T v=W^T v-\sum_{k=1}^T b_{v,k}W^{T-k}v\) recursively, then taking the next return amplitude. Orthogonality of the detected component to the surviving component gives exact telescoping of norms in (8). This proof treats true sequential projection, not an incoherent classical Markov return.

Write \(q_{v,k}=\langle v,W^k v\rangle\). Since \(B_v=(g_v-1)/g_v\) and \(1/g_v\) has H-infinity norm at most two, retaining the positive coefficients through T yields
\[
 \boxed{\quad P_v(T)\le 4\sum_{k=1}^T|q_{v,k}|^2.\quad}                                \tag{9}
\]
Indeed the truncated product with \(\sum_{k=1}^Tq_{v,k}z^k\) has the same first T coefficients, multiplication has Hardy L2 norm at most two, and coefficient projection is a contraction. This is a finite positive comparison; there is no absolute long renewal-path expansion. There is also the useful independent Krylov bound, valid even before assuming invertibility of a Gram matrix:
\[
 P_v(T)\le1-\beta_{v,T+1},\qquad \beta_{v,T+1}=\operatorname{dist}(W^Tv,\operatorname{span}\{v,Wv,\ldots,W^{T-1}v\})^2.          \tag{10}
\]
The explicit survival vector in (8) lies in the affine coset of \(W^Tv\) modulo previous powers, so its squared norm is at least the squared distance. With full rank, \(\beta\) is the last Schur residual \(\det G_{T+1}/\det G_T\). It is concave in the spectral probability because it is the infimum over monic polynomials of degree T of their squared norms, linear in that probability. In particular
\[
 P_*(T)\le \frac1N\sum_x(1-\beta_{x,T+1}).                                               \tag{11}
\]
This is a second exact finite positive transfer, with the Gram-residual cost rather than measured return probability; the latter cannot be substituted in (11) in the opposite direction.

For the native actual unitary, TRACE-651 supplies constants \(c,\gamma>0\) with \(|q_{*,k}|\le C N^{-\gamma}\) for \(1\le k\le L=\lfloor c\log N\rfloor\). Thus (9) yields the actual unconditional
\[
 P_*(L)\le C L N^{-2\gamma}=o(1).                                                        \tag{12}
\]
For the physical coordinate seeds in the TRACE-1062 position aperture the bound \(|q_{x,k}|\le C200^k/\sqrt N\) at the stipulated short clocks gives the sharper squared geometric sum \(P_x(T)\le C200^{2T}/N\) in that range, in particular \(O(N^{-5/6})\) at \(T=\lfloor\log N/(12\log200)\rfloor\) (or its predecessor if needed for the excerpt's strict endpoint). The corresponding normalized residual seed \(v_x=p_x(U)e_x\) after k-1 logarithmic Krylov directions has spectral measure \(h_x\mu_x\), \(h_x=|p_x|^2=1+O(k\epsilon_N)\) uniformly on the circle by TRACE-1062's Wiener estimate, with \(\epsilon_N=O(N^{-5/12})\). This is TV mass \(O(k\epsilon_N)\) and (2) gives, uniformly in *all* horizons, including T of order N,
\[
 |\sqrt{P_{v_x}(T)}-\sqrt{P_x(T)}|\le C\sqrt{k\epsilon_N}.                              \tag{13}
\]
There is no claim of an approximate rank-one opening being the same physical aperture: \(v_x\) is the true residual seed and its exterior has the exact deep-companion/actual Krylov triangular factor of TRACE-1062. The Schur/Herglotz response (13) requires no estimate of exterior resonance widths. If all position coordinate seeds of an orthonormal basis are in the scope of the same uniform native short-entry bound, the averaged residual spectral measure is TV \(O(k\epsilon_N)\) close to the flat measure simply by averaging, since \(N^{-1}\sum_x\mu_x=\mu_*\). Equivalently, the residual vectors are within \(O(k\epsilon_N)\) of \(U^{k-1}e_x\) individually and their averaged rank-one frame is trace-norm close to \(I/N\). These facts permit using genuine logarithmically deflated monitor returns in (6)--(7) with an \(o(1)\) seed replacement cost. This does not equate any single physical seed with the flat one.

**Long-clock gap.** The true survival flux identity of TRACE-1073, \(j_A=(r^2-|B_v|^2)/(N(1-r^2))\) for rank one, makes the remaining early-return bound equivalent to saturation of the outgoing flux at broad heights. Its available pointwise upper bound does not give that saturation. The exact outgoing near-tight frame before open propagation does not sum the long return series because each coordinate opening propagates with its own contraction. The rank-one identity (8) can also be expressed via trace survival differences: if \(A=Q_vW|_{v^\perp}\), \(c=Q_vWv\), then \(I-AA^*=cc^*\) and \(1-P_v(T)=\|A^{T-1}c\|^2=\operatorname{Tr}(A^{T-1}A^{*(T-1)}-A^TA^{*T})\) for \(T\ge1\). The simple rank/contractivity trace lower bound is only \(\operatorname{Tr}A^TA^{*T}\ge N-1-T\), and bounds the average accumulated loss by T, not the desired early probability. Thus (8)--(13) establish a rigorous native logarithmic bound and positive long-clock reduction, but do not infer (P) at \(T\le\epsilon N\).

## 5. Sharp remaining obstruction to log-only recurrence arguments

TRACE-114 already constructs, from the actual physical spectrum, same-eigenbasis balanced rounding to \(K=N^\alpha\) root-grid positions, \(1/2+\gamma'<\alpha<1\), preserving all unnormalized traces through \(N^{\gamma'}\) to o(1) and spectrum simple after tiny splitting. Its operator perturbation \(O(N^{-\alpha})\) preserves the native short Egorov, coordinate-return and Krylov estimates within inverse-power tolerances. The finite rank-one and flux identities above hold for it too. At the rounded grid clock \(K\), every eigenvalue power differs from one by \(O(KN^{-4})\); hence the normalized trace at \(K/N\to0\) is asymptotically one. Its uniform-origin count on any width \(R_N=o(N/K)\) (including \(R_N\to\infty\) slowly) is zero except on a set of probability at most \(K(R_N/N+O(N^{-4}))=o(1)\). Since the count/R_N still has exact mean one, the relative L1 discrepancy tends to two. Equivalence (5) forces failure of the scaled early-return probability bound in this comparison. It is not a counterexample to the literal defining map: the actual bare operator is altered. It proves that even the stated very accurate short raw traces, native-log return estimates and Krylov/positive-measure transfers cannot furnish a general extrapolation to (P); a genuinely new quantitative native long recurrence mechanism is needed.

## 6. Independent finite replay

Generated 13 independent complex unitary fixtures of dimension 19, checked three coordinate seeds and horizons 1--9: return conjugate-recursion versus explicit monitored evolution maximum error 3.45e-16; probability plus survival conservation error 4.22e-15; maximal \(P/(1-\beta)=1+3.15e-14\) (roundoff) and \(P/(4\sum|q|^2)=.3893\). For independently generated dimensions 11 and 37, normalized Herglotz-transform quadrature over 1024 origins gave maximum coordinate \(E/e=.48373,.45547\), flat \(E/\sqrt{\operatorname{avg}E_x}=.22995,.32366\), and flat \(e/\sqrt E=1.19583,1.22771\); exact real/imaginary Parseval identities agreed within 1.39e-17. For TV-perturbed spectral weights (one percent cyclic redistribution), measured \(\|B_\mu-B_\nu\|_2^2/\|\mu-\nu\|_{\rm TV}=.002404,.003243\). The exact \(\{1,-1\}\) example in §3 guards against false same-horizon Jensen convexity. These are finite checks of algebra and normalization only, not claims about native asymptotic return statistics.
