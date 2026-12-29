# The entire sharp signed cost spectrum, extremizer profiles and the exact positive zero-path price

Use the genuine short native pulse \(Y\), its actual law \(\mu=\mu_N\), assumption (1), notation \(D=N^2-1\), and the complete-channel equations of the signed short-prefix proof:
\[
       \mathbb E_\mu w=1,\qquad \mathbb E_\mu[w\,\operatorname{Ad}_Y]
                             =\operatorname{Ad}_V.                 \tag{1}
\]
The following holds uniformly for arbitrary prescribed \(V\in U(N)\). For \(1<p\le\infty\) **fixed**, let \(r=p/(p-1)\) (that is \(r=1\) for \(p=\infty\)), \(X\sim\mathrm{Exp}(1)\), and let
\[
  s_r=\arg\min_s\mathbb E|X-s|^r,\qquad
  c_r=(\mathbb E|X-s_r|^r)^{1/r}>0.
\]
There is a unique \(s_r\): strict convexity for \(r>1\), and the unique median for \(r=1\). Then the exact real signed representations of the **entire** target channel have cost
\[
              \min_{w\text{ solving (1)}}\|w\|_p
                                     =(c_r^{-1}+o(1))D.            \tag{2}
\]
At \(p=2\), \(r=2,\ s_2=1,\ c_2=1\). At \(p=\infty\), \(s_1=c_1=\log2\). The two endpoints are consistent with the separate Gram and sharp-cap results; the full finite-\(p\) interval and the uniform description of all nearly minimizing densities below do not follow from interpolation of those endpoint constants. Complex weights do not lower any of the norms, since taking real parts preserves (1) in a real Hermitian basis.

More precisely, write \(Z=|\operatorname{Tr}(V^*Y)|^2\). Every real feasible sequence attaining (2) to relative \(1+o(1)\), not just an optimizer specially chosen by an existence proof, satisfies, for \(1<p<\infty\),
\[
 \left\|\frac{w}{D}
 -\frac{\operatorname{sgn}(Z-s_r)|Z-s_r|^{r-1}}{c_r^r}
       \right\|_{L^p(\mu)}\longrightarrow0.                       \tag{3}
\]
At \(p=\infty\), the corresponding median-sign statement holds in **every fixed finite** \(L^a(\mu)\), \(1\le a<\infty\) (no general near-optimizer \(L^\infty\) convergence is claimed there). In particular all these optimizers have
\[
     D^{-1}\mathbb E|w|\ \longrightarrow\
        \frac{\mathbb E|X-s_r|^{r-1}}{c_r^r},                     \tag{4}
\]
where the numerator at \(r=1\) is one. For example the least-square density has variation \((2/e+o(1))D\), while every asymptotically least-capped density has variation \((1/\log2+o(1))D\).

**Sharp cost.** For a real one-adjoint coefficient \(f(Y)=c+\sqrt D\langle A,O(Y)\rangle\) with \(c^2+\|A\|_{\mathrm{HS}}^2=1\), the short-prefix proof gives uniform Haar exponential tails and convergence of *all fixed scalar moments* between \(\mu\) and Haar uniformly on this growing-dimensional coefficient family. The same compactness/determinacy argument as its (8) now gives uniform relative \(1+o(1)\) comparison of \(\|f\|_{L^r(\mu)}\) and \(\|f\|_{L^r(H)}\) for every fixed real \(r\ge1\): uniform larger even moments give uniform integrability of \(|f|^r\) on both sides; Haar \(\|f\|_1\) is uniformly bounded below and hence so is \(\|f\|_r\). No fixed-order estimate is extrapolated to \(r=r_N\).

Finite-dimensional real Hahn--Banach duality identifies the minimum in (2) with the norm of evaluation at \(V\) on the coefficient subspace of \(L^r(\mu)\), namely \(\sup_{f\ne0}|f(V)|/\|f\|_r\). Replacing \(\mu\) by Haar costs relative \(1+o(1)\) by the preceding uniform comparison. Haar left translation and conjugation averaging reduce this supremum to \(f(H)=c+b(|\operatorname{Tr}H|^2-1)\), using convexity/Jensen in \(L^r\) and irreducibility of the adjoint, leaving
\[
 \max\left(1,\ \sup_{s\in\mathbb R}
 \frac{|N^2-s|}{(\mathbb E_H||\operatorname{Tr}H|^2-s|^r)^{1/r}}\right).
\]
The denominators converge uniformly on compact \(s\)-sets to \(\|X-s\|_r\): fixed moments give convergence with uniform integrability, and norm triangle makes the functions 1-Lipschitz in \(s\). Values with \(|s|\to\infty\) do not contribute to the leading normalized supremum since the denominator is at least \(|s|-\||\operatorname{Tr}H|^2\|_r\) and that last norm is bounded for fixed \(r\). This proves (2). For any finite support pulse the minimum is attained; a finite-dimensional real convex program computes a witness without the passive long clock if \(V=U^\ell\).

**Necessity of the shape, not just the norm.** Testing (1) against \(O(V)\) gives \(\mathbb E[w Z]=N^2\) and thus \(\mathbb E[w(Z-s_r)]=N^2-s_r\). Under the true \(\mu\), \(Z\Rightarrow X\) with convergence of every fixed absolute moment. For \(1<p<\infty\), normalize
\[
 u=w/\|w\|_p,\qquad v=(Z-s_r)/\|Z-s_r\|_r,\qquad
 u_0=\operatorname{sgn}(v)|v|^{r-1}.
\]
Then \(\|u\|_p=\|u_0\|_p=\|v\|_r=1\), \(\mathbb E[u_0v]=1\) and \(\mathbb E[uv]\to1\) by (2). Hölder therefore forces \(\|(u+u_0)/2\|_p\to1\). The uniform convexity of \(L^p\), \(1<p<\infty\), gives \(\|u-u_0\|_p\to0\) (its Clarkson modulus applies to every probability space, even with \(N\)-dependent atoms). Since \(\|Z-s_r\|_r\to c_r\), this is exactly (3). For \(p=\infty\), put \(B=\|w\|_\infty\). The nonnegative defect
\[
 \mathbb E\big[|Z-s_1|\{1-(w/B)\operatorname{sgn}(Z-s_1)\}\big]
   =\mathbb E|Z-s_1|-(N^2-s_1)/B
\]
tends to zero. On \(|Z-s_1|>\delta\) it controls the \(L^1\) distance to the sign; on the complement use boundedness by 2 and the limiting continuous exponential law, then let \(\delta\downarrow0\). Uniform boundedness promotes this to every fixed finite \(L^a\). This proves the claimed endpoint profile. Formula (4) follows by integrability and the uniform limiting fixed powers of \(Z\).

**The actual positive endpoint \(p=1\) is different and exactly computable.** Now take \(V=U^\ell\), zero prescribed offsets, raw physical factors \(Z^{(N/41)u_j+\epsilon_j}U\) with all \(u_j\in\mathbb F_{41}\) and all \(\epsilon_j\in\{0,1\}\) originally independent uniform. On \(N=41^n,\ n\ge2\), the all-zero combined label at a date means uniquely \((u_j,\epsilon_j)=(0,0)\), since \(N/41>1\). If a **nonnegative** normalized weight satisfies (1), the normalized Choi matrix of the target is pure. Its representation as a positive mixture then forces \(Y\) to equal \(U^\ell\) projectively almost surely under the weighted measure. The exact all-clock no-internal-raw-Weyl-deletion theorem (at the actual algebraic \(t=N10^{-80}\), both endpoint frames zero) says this happens **only** on the all-zero word. Conversely that word works. Thus under the open law its probability is precisely \(p_0=82^{-\ell}\); under the actual law conditioned on the accessible bare endpoint \(a_\ell=0\), its probability is \(p_0=82^{-\ell}/\Pr_{\rm open}(a_\ell=0)\). The unique positive density on these words is \(\mathbf1_{\rm zero}/p_0\); its exact cap is \(1/p_0\), its exact KL cost is \(\log(1/p_0)\), and its \(L^p\) norm is \(p_0^{-(1-1/p)}\). If an incompatible conditioning removes the zero word, no positive representation exists. For sufficiently large fixed \(C\) and \(\ell=\lceil C\log^2(2N)\rceil\) the known closure bound gives \(\Pr_{\rm open}(a_\ell=0)\asymp N^{-2}\); hence the positive cap is superpolynomial in either eligible law. Allowing signed weights instead makes the optimum \(L^1\) exactly 1 in these zero-word-containing laws (trivial lower bound from mean one and attained by that positive density), while every fixed \(p>1\) instead has order \(N^2\) by (2). This is not a uniform-in-\(p\) limit at \(p=1\).

The signed waveforms in (3) are conclusions about appropriate weights for the short pulse. They are not positive Gibbs mark laws and do not estimate the unevaluated long-tail covariance for the actual BGS pin.
