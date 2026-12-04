# Extensive charge participation in the proper pure-\(J\) sector

This is a quantitative refinement of the [charged plus neutral determinant bound](pure_j_charged_neutral_cancellation.md). It concerns distinct **indexed eigenphases carrying nonzero total charge**, not relative-contour count, geometric defect, or individual orbit words. Use the same literal fixed kicked cat, genuine original smooth weight, and \(\beta=N/L\). Let \(G_{m,N}(v)\) mark a nonzero net eigenphase index with one factor of \(v\), and set
\[
W_N(v)=N^{-2}\sum_{1\le m\le2N} w(m/N)G_{m,N}(v)
      =\sum_{j=0}^{M_N} a_{j,N}v^j,\qquad M_N\le2\beta .
\]
Then \(a_{0,N}\) is the indexed-neutral subtotal and \(W_N(1)\) the full proper pure-\(J\) subtotal. On either of the [signed subsequences](indexed_neutral_original_weight.md) with \(|a_{0,N}|=\exp[(\lambda_2+o(1))\beta]\), if \(d_N=\lfloor .001\beta\rfloor\), then
\[
\liminf \beta^{-1}\log\sum_{j\ge d_N}|a_{j,N}|
\ \ge\ \lambda_2-.001\log(10^8)-2\log(1+10^{-8})\ >\ 1.1544 .
\tag{1}
\]
Thus at least one such \(j\) has an exponentially large **internally signed** contribution. The theorem does not assign that \(j\) in advance, determine its sign, or determine the whole tail evaluated at \(v=1\).

## Exact marking

In the unprojected determinant notation let \(t=Yz^L/N\), \(k\in[0,1]\), and \(d_j=1-tg_j/(1+ktg_j)\). Its constant angular component for eigenphase index \(j\) is
\[
d_0=1-tH,\qquad
H=\left[1+2kt\frac{1+z}{1-z}+(kt)^2\right]^{-1/2},
\]
on the branch equal to one at \(t=0\). Replace each \(d_j\) before angular averaging and coefficient extraction by \(d_0+v(d_j-d_0)\). This exactly marks nonzero total eigenphase harmonics, since \(d_j-d_0\) has no constant harmonic in that index. Every marker includes one \(t\), and hence at least \(L\) steps on the common clock. The degree bound is therefore coefficientwise, after taking the time coefficient, not a bound for the untruncated determinant at a numerical point.

## A complex disk around the physical parameter

Let \(r=10^{-8}\) and \(|v-1|\le r\). With \(c_v=1-(1-v)tH\), the actual factor is
\[
d_0+v(d_j-d_0)=c_v\,\frac{1+s_v t g_j}{1+ktg_j},\qquad s_v=k-v/c_v.
\]
Use the same finite positive Gauss–Laguerre quadrature and same pole-free common-clock circles as in the [full proper pure-\(J\) estimate](pure_j_charged_neutral_cancellation.md). The true denominator is unchanged. The mean \(H\) is holomorphic in each filled disk by its angular representation and the established denominator argument. Potential zeros of \(c_v\) inside a disk are not poles of the original polynomial expression. Nonvanishing of \(c_v\) is needed only on the evaluation boundary.

On that boundary \(|H|\le40000\) for all sufficiently large \(N\). For \(|\Im W|\le32\) this follows from the limiting certified denominator lower bound \(\alpha_k>1/2000\) and
\[
\left| \sqrt{1+4kB/W}\right|
  =2\left|\sqrt{W^2/4+kBW}\right|/|W|,\qquad |W|<33 .
\]
For larger angles it follows from the same coth estimate as in the unmarked proof. Since \(|B|<.65\), \(|c_v-1|\le26000r/L\) and \(|s_v-(k-1)|\le2r\) eventually. The scalar factor \(c_v^N\) adds at most \(26000r\) to the normalized exponential upper bound.

For bounded angles use \(X_s=|\Re\sqrt{W^2/4+sBW}|^2\). The function \(X_s=(|D|+\Re D)/2\) of \(D=W^2/4+sBW\) is \(1\)-Lipschitz. Thus the change in \(X_s\) is at most \(43r+o(1)\). The numerator's logarithmic contribution \((2/\kappa)\log(2\cosh(\kappa\sqrt X/2))\) has derivative at most \(\kappa/4\), including at zero, so the cost is at most \(100r+o(1)\). For \(32\le|\Im W|\le\pi L\), the reciprocal-root equation from the unmarked proof remains valid along the short complex segment \(k-1\) to \(s_v\). Its derivative with respect to the shifted root parameter differs from \(1\) by less than .05 there: use \(|\coth(W/(2L))|/L\le(2+o(1))/32\) and the uniform root displacement \(<.68\). Implicit differentiation gives an absolute-real-part change \(<2r\); the numerator log potential is \(1\)-Lipschitz in that parameter. No division at a numerator zero occurs in either range. The unchanged denominator and its actual spectral lower bracket therefore give
\[
\sup_{|v-1|\le r}|W_N(v)|\le \exp[(1.151+o(1))\beta].
\tag{2}
\]

## Consequence for high signed orders

Let \(P(v)=\sum_{j<d_N}a_{j,N}v^j\). The reverse polynomial of \(P(1+rz)\), applied at \(z=-r\), gives
\(r^{d_N-1}|P(0)|\le\sup_{|v-1|\le r}|P(v)|\).
The high-order terms on that disk are bounded by \((1+r)^{2\beta}\sum_{j\ge d_N}|a_{j,N}|\). Hence
\[
 r^{d_N-1}|a_{0,N}|
 \le \sup_{|v-1|\le r}|W_N(v)|+
 (1+r)^{2\beta}\sum_{j\ge d_N}|a_{j,N}|.
\]
On the stated subsequences the left side has rate \(\lambda_2-.001\log(10^8)>1.1544>1.151\). This proves (1); there are only \(O(\beta)\) possible charge counts. It requires the actual complex disk (2), and cannot be inferred merely from a difference between two real evaluations.
