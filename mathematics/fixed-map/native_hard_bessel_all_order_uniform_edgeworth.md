# A uniform all-orders hard-occupation saddle expansion and its two sharp physical correction regimes

Use the true once-counted hard geometric mass \(M_r\) of the native W6 operator and its exact saddle representation from 4c9ae2df. The original, unchanged odd-dimensional band \(N<m<2N\) is retained. The next estimates in fact hold for **any finite probability list** \(q_\gamma\), ignoring zero entries. Thus they allow any dependence of the order on the dimension, including superexponential orders. This is a relative expansion of the unfiltered hard mass, not of an unknown one-body trace.

Write \(F(v)=\sum_{k\ge0}v^k/(k!)^2\), \(D=v\,d/dv\), \(a=D\log F\), \(b=D^2\log F\). Choose the unique \(t>0\) with \(\sum_\gamma a(tq_\gamma)=r\) and put
\[
 V=\sum_\gamma b(tq_\gamma),\qquad \kappa_j=\sum_\gamma(D^j\log F)(tq_\gamma),\qquad
 M_r^{(0)}=\frac{(r!)^2 A^r\prod_\gamma F(tq_\gamma)}{t^r\sqrt{2\pi V}} .
\]
Then \(r/2<V<r\), with both constants sharp over arrays. For every fixed \(M\ge0\), uniformly as \(r\to\infty\),
\[
 \frac{M_r}{M_r^{(0)}}=\sum_{\ell=0}^M V^{-\ell} B_\ell+O_M(V^{-M-1}),\qquad B_0=1.              \tag{1}
\]
The bounded real coefficients, not presumed to converge for arbitrary arrays, are explicit:
\[
 B_\ell=\!\!\sum_{\substack{n_3,\ldots,n_{2\ell+2}\ge0\\\sum (j-2)n_j=2\ell}}
   (-1)^{d/2}(d-1)!!\prod_{j=3}^{2\ell+2}
        \frac{(\kappa_j/(Vj!))^{n_j}}{n_j!},\qquad d=\sum j n_j .
\]
In particular the first relative correction is \(\kappa_4/(8V^2)-5\kappa_3^2/(24V^3)\) with absolute relative remainder \(O(r^{-2})\); no minimum number of occupied labels is required. In the native saturation range \(r\ge(e+\delta)N^2/A\) the same expansion holds for \(-U_r/M_r^{(0)}\), where \(U_r=|\operatorname{Tr}U_N^m|^{2r}-M_r\). Indeed the established unitarity comparison adds only \(O(e^{-c_\delta r})\) in relative scale. This does not estimate the ordinary \(r=1\) physical remainder.

**Two opposite sharp regimes.** If the largest \(tq_\gamma\to0\), then \(V/r\to1\) and \(r[M_r/M_r^{(0)}-1]\to-1/12\). If the smallest positive \(tq_\gamma\to\infty\), then \(V/r\to1/2\) and this corrected difference tends instead to \(-1/24\). Both regimes can occur along the actual native arrays if the order is chosen accordingly: at polynomially growing \(r\), the native \(q_*\le Cm5^{-m}\) gives \(t\sim r\); for each finite \(N\) the positive list has a positive minimum and the strictly increasing saddle tends to infinity as \(r\to\infty\), so a diagonal sequence with minimum \(tq\to\infty\) exists. No explicit growth ceiling or estimate of the smallest physical weight is used in this latter existence statement. Thus the leading relative \(O(r^{-1})\) bound in (1) is genuinely sharp, while its coefficient is not universal.

**Sharp dispersion.** The power series gives \(vF''+F'=F\), hence \(b(v)=v-a(v)^2\) exactly. If \(H(v)>0\) solves \(H^2+H/2=v\), then \(H\sim2v>a\sim v\) at zero. At a first positive contact where \(H=a\), one would have
\(v(H'-a')=H/[4(2H+1/2)]>0\), contradicting approach from above. Hence \(b(v)>a(v)/2\) everywhere. The Bessel-product Bernoulli representation in the antecedent gives \(b=\sum p_i(1-p_i)<\sum p_i=a\) for positive v. Sum at the saddle. The sharp limits are verified below.

**Uniform integer-mean expansion.** In the antecedent, occupation at v is a sum of independent Bernoulli variables of probabilities \(p_i(v)=v/(d_i+v)\), \(d_i=j_{0,i}^2/4\). Combining all orbits gives a summable independent list of total mean r and variance V, whose sum T satisfies \(M_r/M_r^{(0)}=\sqrt{2\pi V}\Pr(T=r)\). This exact centering at the integer mean is essential; an offset of the saddle lattice produces additional Hermite terms.

For \(p\in[0,1]\) let \(K_p(z)=\log(1+p(e^z-1))-pz\), using the branch zero at zero. On \(|z|\le1/4\) this branch is analytic, \(K_p(0)=K_p'(0)=0\), and
\[
 K_p''(z)=\frac{p(1-p)e^z}{(1+p(e^z-1))^2},\qquad |K_p''(z)|\le C p(1-p).
\]
Cauchy's estimate on the smaller disk bounds every fixed Taylor coefficient and the order-n Taylor remainder of \(K=\sum K_p\) by \(C_nV\) and \(C_n V |z|^{n+1}\) respectively (for \(|z|\le1/8\)). Summability follows also for countably many Bessel Bernoullis. For \(j\ge2\) these derivatives equal \(\kappa_j\) above by the generating functions. Write \(\epsilon=V^{-1/2}\). For real \(y\) with \(|y|\le\sqrt{C_M\log V}\),
\[
 K(i\epsilon y)=-y^2/2+\sum_{j=3}^{2M+3}(\kappa_j/V)(iy)^j\epsilon^{j-2}/j!
       +O_M(\epsilon^{2M+2}|y|^{2M+4}) .
\]
On this interval the finite sum and remainder after the Gaussian term are o(1) uniformly. Expand their exponential through total \(\epsilon\)-weight \(2M+1\): first expand the ordinary exponential through power \(2M+1\), using its bounded Taylor remainder, then expand the finite powers and discard monomials of larger weight. After restoring the Gaussian, all discarded terms are at most \(C_M\epsilon^{2M+2} e^{-y^2/2}(1+|y|)^{C'_M}\), so integration has no logarithmic loss. For the part \(\sqrt{C_M\log V}<|y|\le\pi\sqrt V\), the exact Fourier modulus is bounded by \(\exp[-V(1-\cos(y/\sqrt V))]\le e^{-2y^2/\pi^2}\); choose \(C_M\) sufficiently large for all tails of this integrand and the finitely many Gaussian polynomials to be \(O_M(V^{-M-1})\). Exact integer-mean Fourier inversion gives (1): an odd-weight monomial has odd y-degree and integrates to zero, while a monomial of weight \(2\ell\) gives the displayed Gaussian moment. The proof is quantitative uniformly with no individual bound on the number, mean, or largest variance of the orbit occupations.

**Coefficient limits without differentiation of an asymptotic formula.** For one Bernoulli let \(u_1(p)=p\), \(u_{j+1}(p)=p(1-p)u_j'(p)\); the one-orbit j-th cumulant is \(\sum_i u_j(p_i(v))\). Each \(u_j(p)=p+O_j(p^2)\) near zero and \(|u_j(p)|\le C_j p\) on [0,1]. Consequently all fixed cumulants divided by the mean tend uniformly to one as \(v\downarrow0\). For \(v\to\infty\) use the already cited [DLMF 10.21.19](https://dlmf.nist.gov/10.21.E19): \(d_i/i^2\to D_0=\pi^2/4\). Ordinary Riemann sums give
\[
 v^{-1/2}\sum_i u_j(p_i(v))\to D_0^{-1/2}\int_0^\infty u_j(1/(1+x^2))\,dx .
\]
Indeed use mesh \(\sqrt{D_0/v}\), compact interior uniformity from \(d_i/i^2\to D_0\), and the bound \(C_j/(1+x^2)\) for the tails; a small initial compact portion has arbitrarily small measure and finitely many exceptional initial zeros cost \(o(1)\). For \(p(x)=1/(1+x^2)\), \(u_{j+1}(p(x))=-(x/2)(d/dx)u_j(p(x))\); both endpoint boundary terms vanish. Consecutive integrals are therefore in ratio \(1/2\). Thus at large v the j-th cumulant divided by the mean tends to \(2^{1-j}\). In either uniform array regime, take weighted means over the positive orbits. Substituting these limits into \(B_1=(\kappa_4/V)/8-5(\kappa_3/V)^2/24\) gives precisely the two constants, using \(r/V\to1\) or \(2\). The claims concern fluctuations of true hard-list occupancies, never a phase-randomized version of the native operator.
