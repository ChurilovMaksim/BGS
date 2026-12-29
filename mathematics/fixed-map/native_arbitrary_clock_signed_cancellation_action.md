# The cancellation action for arbitrary true physical clocks: two-sided, heterogeneity-sensitive and valid near the collective threshold

Let the actual distinct clocks satisfy \(N<m_i<2N\) for odd \(N\), with arbitrary positive integer orders \(r_i\), \(R=\sum r_i\) and \(k\log(2+R)=o(N)\). Use the actual geometric shared-multiplicity strata \(D\), their complete signed-sector counting variation \(V=\sum |D|\), and their exact unrestricted signed residual \(J=\sum D=\prod x_i^{r_i}/r_i!\), \(x_i=|\operatorname{Tr}U_N^{m_i}|^2/A_i,\ A_i=m_i(1+O(e^{-cN}))\), as in TRACE2169. The clocks need not belong to one consecutive block. This statement takes their literal native trace intensities as deterministic input; no assertion of independence is made.

Define the nonnegative action on \(0<t<\infty\) by \(\psi(t)=\log(2/t)+t/2-1\) for \(t<2\), and \(\psi(t)=0\) for \(t\ge2\). Let \(L=\sum\log(1+r_i)\), \(\xi_i=x_i/r_i\). Uniformly for all \(x_i>0\) and all sufficiently large \(N\) in the indicated growth range,
\[
 \left|\log\frac{V}{J}-\sum_i r_i\psi(\xi_i)\right|\le C L .
\]
If one \(x_i\) is zero then \(J=0\) while \(V>0\); this is the exact zero case rather than a logarithmic error estimate. In particular \(\log(V/J)/L\to\infty\) is equivalent to \(\sum_i r_i\psi(\xi_i)/L\to\infty\), with the logarithm asymptotic to that precise heterogeneous action in this regime. The action need not be positive at every individual clock.

**Uniform scalar comparison.** Write \(H_r(x)=\sum_{q=0}^r\binom rq |V_q(x)|\), \(V_q=(-1)^qL_q(x)\) for ordinary Laguerre, and \(F(t)=\log 2+t/2\) for \(t\le2\), \(1+\log t\) for \(t\ge2\). We prove \(|\log H_r(x)-rF(x/r)|\le C\log(1+r)\) globally. The weighted adjacent Christoffel–Darboux floor in cb2627ed (the scalar portion of candidate TRACE2175) gives \(H_r(x)\ge c2^r e^{x/2}/(1+r)^3\) if \(x\le2r\). If \(x\ge2r\), the unrestricted diagonal symbol identity \(\sum_q\binom rq V_q=x^r/r!\) gives \(H_r\ge x^r/r!\ge c\exp[r(1+\log(x/r))]/\sqrt{1+r}\).

For the upper bound no clock input or polynomial asymptotics are needed. For \(q\ge1\) the exact coefficient
\[
 V_q(x)=q![u^q v^q]\exp(\sqrt{x}(u+v)-uv)
\]
is bounded by \(C\sqrt{1+q}\exp B(q,x)\) from the circular coefficient contours \(|u|=|v|=\sqrt p\). Indeed the maximal real exponent is \(p+x/2\) when \(p=q,\ x\le4q\); if \(x>4q\) take \(p=q\rho\) with \(x/q=(1+\rho)^2/\rho,\ 0<\rho<1\), giving maximum \(p+2q\). Including the factorial-radius prefactor \(q!/p^q\) gives \(B=x/2\) in the first case and \(B=q(1+\rho-\log\rho)\) in the second. For \(q=0\) use \(V_0=1,\ B=0\). When \(t=x/r\le2\), \(B\le x/2\) directly, whence the binomial sum bound. For \(t>2\) consider the exponent \(h(u)+B(ru,x)/r\), \(u=q/r\), with \(h\) binary entropy, extended to the endpoints. In the frozen interior its derivative is \(\log((1-u)/u)-\log\rho\), with \(\rho\) increasing in \(u\). Its unique maximum occurs at \(u=1-1/t\) (then \(\rho=1/(t-1)\)). This point lies in the frozen interval, by \((t-2)^2\ge0\). In the oscillatory interval \(u\ge t/4\), if nonempty, \(h'(u)\le0\), so no higher maximum occurs there. Substitution gives \(1+\log t\). Thus \(H_r\le C(1+r)^{3/2}\exp[rF(t)]\) via \(\binom rq\le \exp[rh(q/r)]\). All constants are uniform even near the moving edge or individual polynomial zeros.

**Actual transfer and aggregate gap.** The arbitrary-clock true variation theorem (stage11 source cb2627ed, with 1306edef) implies \(V=(1+O(e^{-cN}))\prod_i H_{r_i}(x_i)\). This relative comparison, not an absolute error in \(J\), controls the log. Stirling for each exact positive residual factor yields \(\log(x_i^{r_i}/r_i!)=r_i(1+\log\xi_i)+O(\log(1+r_i))\) uniformly even for tiny positive \(x_i\). Subtract and sum. The two-sided estimate proves both implications of the action criterion. Since \(0\le J/V\le1\), the result must not be read as positive growth when its action is within its \(O(L)\) uncertainty.

By convexity of \(\psi\) (continuous derivative zero at \(t=2\), with \(\psi''=1/t^2\) on \((0,2)\)), putting \(\Xi=\sum_i x_i/R\) gives
\[
 \log(V/J)\ge R\psi(\Xi)-C L
 \ \ge \tfrac18 R(2-\Xi)_+^2-C L .
\]
The coefficient \(1/8\) in this scalar quadratic lower bound is optimal as \(t\uparrow2\) by Taylor expansion; this is not sharpness of the physical threshold. The aggregate need not determine the action: an equal split of ratios 1 and 3 has \(\Xi=2\) but strictly positive weighted action. Conversely a cap on \(k\) alone gives no such lower bound.

In a true TRACE632 logarithmic interval the HS Bessel budget gives \(\sum_i x_i\le B_N=(1+O(\log N/\sqrt N))N^2/m_{\min}\). Hence the lower bound is useful at a *moving* threshold, whenever \(\epsilon_N=2-B_N/R>0\) and \(R\epsilon_N^2/L\to\infty\), with \(J/V\le\exp[-(1/8-o(1))R\epsilon_N^2]\). For instance at \(R\sim N^2/(2m_{\min})\) in such a block, if \((R-N^2/(2m_{\min}))/(\sqrt N\log(2N))\to\infty\) (meaning the ratio tends to infinity), the Gram-budget uncertainty is absorbed and the actual cancellation rate diverges faster than \(L\). This improves the fixed positive margin without imposing per-clock lower orders. For widely separated clocks the scalar action remains valid, but the stated short-block bound \(B_N\) need not. No result here evaluates the unrestricted order-one signed pair or proves the pinned BGS law.
