# The full Abel crossover of a Gaussian-broadened Pell clock

**Claim ID:** `BGS-TRACE-368`

**Statement.** Along odd \(r\to\infty\), \(N=h_r\) with \((1+\sqrt2)^r=h_r+v_r\sqrt2\), use the fixed physical *symbol and quantization*, but a varying coupling \(\tau_N\). Define \(\kappa_N=N^2\tau_N/\sqrt r\) and \(\sigma^2=1650797/4000000\). If \(\kappa_N\to\kappa\in\mathbb R\), then for the **entire** Abel transform, uniformly for \(s\) in compact subsets of \((0,\infty)\),
\[
 \frac rN L_N(\tau_N;s)\longrightarrow
 \mathcal C(s,\kappa)=\mathbb E\frac{2s}{4s^2+\kappa^2 Z^2}
 =\int_0^\infty e^{-2su-\sigma^2\kappa^2u^2}\,du,
 \qquad Z\sim\mathcal N(0,2\sigma^2).                                   \tag{1}
\]
All \(m\ge1\), all levels, and their multiplicities are included. Gaussian expectation denotes evaluation of a deterministic limiting measure, not a phase or coupling average. If \(|\kappa_N|\to\infty\) with \(\kappa_N^2r^2/N\to0\), the same normalized Abel statistic tends to zero. This last assertion is not a bound for unscaled \(L_N\). Neither assertion treats the physical sequence \(\tau_N\equiv10^{-80}\); its finite certificates are reported [separately](pinned_abel_second_order.md).

**Inputs and distinction.** [The Pell Gaussian theorem FM-002](fixed_model_pell_crossover.md) is used for the fixed moments of the averaged generator. Its single-return crossover is on the different scale \(N\tau_N\sqrt r\) and its Abel application is a lower bound. Here the observable, normalization, scale and use of clock-*block* measures are specified separately. Our proof gives a full Abel limit, not a direct fixed-coupling universality claim; external priority is not asserted.

### Uniform Gaussian velocities within every level

Rotate \(M_N\) by a scalar to make its \(r\)-th power the identity; \(L_N\) is unchanged. For its level projections \(P_l\) write \(n_l=\mathrm{Tr}P_l\). Put \(Q=r^{-1}\sum_{j<r}\operatorname{Ad}_{M_N}^j A_N\), \(X=\sqrt r Q\). These operators preserve each level. The [kernel calculation](pinned_abel_second_order.md) gives, uniformly for \(0<j<r\) and all marks \(w\), \(|\mathrm{Tr}(T(w)M_N^j)|\le N^{1/3}\), and \(n_l=N/r+O(N^{1/3})\).

The sum of moduli of Weyl coefficients of \(X\) is at most \(\sqrt r\sum|c_w|\), since Egorov permutes the labels. The Weyl product cocycle has unit modulus, so for fixed integer \(p\ge0\), \(|\operatorname{Tr}(M_N^j X^p)|\le N^{1/3}(\sqrt r\sum|c_w|)^p\) for \(0<j<r\). Fourier inversion implies
\[
 \mathrm{Tr}(P_l X^p)=r^{-1}\mathrm{Tr}(X^p)+O_p(N^{1/3}r^{p/2}).
\]
After division by \(n_l\) the error versus the global normalized moment tends to zero uniformly in \(l\), since \(r=O(\log N)\) and the global moments are bounded at each fixed order. The FM-002 moment theorem therefore implies convergence to \(\mathcal N(0,\sigma^2)\) of the eigenvalue measures of \(X|_{P_l}\) **uniformly over all levels**: otherwise take an offending sequence of levels, use the bounded second moment for tightness, and higher fixed moments to pass moments to each weak limit; the Gaussian is moment-determinate.

### Replacement by a commuting clock, with the Abel error paid

Let \(t=N\tau_N\), let \(A=A_N\), and set \(B=r^{-1}\sum_{j<r}(r-1-j)\operatorname{Ad}_{M_N}^j A\). Then \(B-\operatorname{Ad}_M B=A-Q\) and \(\|B\|\le (r-1)\|A\|/2\). After conjugating \(U=e^{itA}M\) by \(e^{-itB}\), its factor preceding \(M\) is \(e^{-itB}e^{itA}e^{it\operatorname{Ad}_M B}\). Put \(D=A-Q=B-\operatorname{Ad}_M B\). We use the improved all-real-\(t\) bound
\[
 \big\|e^{-itB}e^{itA}e^{it(B-D)}-e^{itQ}\big\|
 \le t^2\left(\|[B,A]\|+\tfrac12\|[B,D]\|+\tfrac12\|[A,D]\|\right)
 \le (2r-1)t^2\|A\|^2.
\]
To prove it, factor the product as
\((e^{-itB}e^{itA}e^{itB})(e^{-itB}e^{it(B-D)})\).
The first parenthesis differs from \(e^{itA}\) by at most
\(t^2\|[B,A]\|\), using Duhamel and
\(\|e^{-itB}Ae^{itB}-A\|\le |t|\|[B,A]\|\).
The second factor is the propagator with generator
\(-e^{-itB}De^{itB}\), so it differs from \(e^{-itD}\) by at most
\(t^2\|[B,D]\|/2\), by integration. Likewise \(e^{itA}e^{-itD}\)
has generator \(A-e^{itA}De^{-itA}\) and is within
\(t^2\|[A,D]\|/2\) of \(e^{itQ}\). Sum these bounds, noting
\(\|D\|\le 2\|A\|\), \([A,D]=-[A,Q]\), and
\(\|B\|\le(r-1)\|A\|/2\). In contrast to merely bounding second derivatives of all product factors separately, this pays only one power of \(r\).

The entire Abel tail admits a stronger multiplicative comparison using its resolvent, avoiding loss in estimating each time separately. On the \(N^2\)-dimensional Hilbert space of matrices with the Hilbert–Schmidt inner product let \(R_W=(I-q\operatorname{Ad}_W)^{-1}\), where \(q=e^{-2s/N}\). Write \(\|\cdot\|_{\mathrm{F}}\) for the Frobenius norm of an operator on this Hilbert space. Diagonalizing \(W\), or expanding the geometric series, gives exactly
\[
 1+2L_N(W;s)=\frac{1-q^2}{N^2}\|R_W\|_{\mathrm{F}}^2 .
\]
Here \(L_N(W;s)\) denotes the Abel statistic evaluated at the unitary \(W\). For two unitaries \(V,W\), the conjugation actions differ in operator norm by at most \(2\|W-V\|\), and \(\|R_V\|\le(1-q)^{-1}\). Set \(\delta=2q\|W-V\|/(1-q)\); the resolvent identity gives \(R_V=(I-qR_V(\operatorname{Ad}_W-\operatorname{Ad}_V))R_W\). For \(\delta<1\) this gives
\[
 (1+\delta)^{-2}\le
 \frac{1+2L_N(W;s)}{1+2L_N(V;s)}
 \le(1-\delta)^{-2}.
\]
This estimate pays for the **whole** Abel tail. For the conjugated actual matrix \(W\) and the commuting \(V\) above, \(\delta=O_K(Nt^2r)=O_K(\kappa_N^2r^2/N)=o(1)\) in the two regimes. The boundedness of \((r/N)(1+2L_N(V;s))\), established below, thus transfers its limit to \(W\).

### Evaluating the commuting clock

For eigenangles \(\theta_a\), exactly \(1+2L_N=N^{-2}\sum_{a,b}P_q(\theta_a-\theta_b)\), where \(P_q(x)=(1-q^2)/|1-qe^{ix}|^2\). The angles of \(V\) in level \(l\) are \(2\pi l/r+t\mu_{l,a}\) where \(\mu_{l,a}\) are the eigenvalues of \(Q|_{P_l}\). In both regimes \(|t|r=o(1)\) and \(|\mu|\le\|A\|\); different levels therefore remain separated by \(\gg1/r\). Their contribution to the scaled Poisson sum is \(O_K(r^3/N^2)=o(1)\), and the constant \(-r/(2N)\) vanishes.

In the same level put \(y=\sqrt r\,(\mu_{l,a}-\mu_{l,b})\), so the argument is \(\kappa_N y/N\). For bounded \(\kappa_N\to\kappa\), \(P_q(\kappa_N y/N)/(2N)\to2s/(4s^2+\kappa^2 y^2)\) locally uniformly in \(y,s\). The kernels are bounded by a constant depending only on \(K\). The empirical difference measure of each level is exactly the law of the difference of two independent draws *from that finite empirical measure*, including the diagonal labels; no independence of eigenvalues is assumed. By the uniform block limit, these difference measures converge weakly, uniformly over levels, to \(\mathcal N(0,2\sigma^2)\). Uniform tightness controls the tails. The weights in the scaled sum are \(r n_l^2/N^2\); their sum tends to one by the uniform rank estimate. This proves (1); its integral expression follows by integrating the cosine against \(e^{-2su}\).

In the stated unbounded-\(|\kappa_N|\) regime, every same-level argument still has magnitude \(O(|t|)=o(1)\). Uniformly on the actual support, \(P_q(\kappa_N y/N)/(2N)\le C_K/(1+\kappa_N^2 y^2)\) by the elementary sine bound. Outside \(|y|\le\eta\) this tends uniformly to zero. Inside, the uniform weak limit bounds the limsup mass by \(\Pr(|Z|\le\eta)\), which tends to zero with \(\eta\). This proves the final statement without a growing-order moment or local-CLT assertion.

At \(\kappa=0\), (1) is \(1/(2s)\). The coefficient of \(-\kappa^2\) in its expansion is \(\sigma^2/(4s^3)\), independently matching the [scaled second-order loss](pinned_abel_second_order.md). Pointwise crossover convergence need not control a vanishing difference to second order; that separate Taylor argument is what justifies the latter result.

### The limiting trace-energy measure and where its mass lives

Put
\[
 \nu_N=\frac rN\sum_{m\ge1}|\operatorname{tr}_N U_N(\tau_N)^m|^2\delta_{m/N}
\]
on the **closed** half-line. In the finite \(\kappa\) regime, there is vague convergence including the origin,
\[
 \nu_N\ \longrightarrow\ e^{-\sigma^2\kappa^2 u^2}\,du .
\]
In particular there is no atom at zero in this normalization. To see the convergence directly from (1), push \(e^{-2u}\nu_N(du)\) to \([0,1]\) by \(x=e^{-2u}\). Its \(j\)-th moments for \(j\ge0\), including its total mass, are (1) at \(s=j+1\) and converge to those of the corresponding weighted Gaussian density. Polynomial approximation on \([0,1]\) proves weak convergence there. For any continuous compactly supported test on the half-line, multiplication by \(e^{2u}\) and extension by zero at \(x=0\) transfers that convergence back. In the escape regime, the same argument gives the zero measure (also immediate from the \(s=1\) bound on every compact interval).

Moreover, when \(\kappa\) is finite the same limit is obtained by keeping **only** the multiples of \(r\). For the commuting surrogate and \(r\mid m\), the clock phase from \(M^m\) is one, and its normalized trace is the global characteristic function of \(X\) at \(m\kappa_N/N\). Weak Gaussian convergence gives uniform convergence of characteristic functions on compact frequency intervals, by tightness and equicontinuity there. The normalized squared trace is therefore uniformly \(e^{-\sigma^2\kappa^2(m/N)^2}+o(1)\) on bounded time intervals at these times; the error between surrogate and actual traces is at most \(O(m t^2r)=o(1)\) there. The \(r\)-multiple times give Riemann sums of mesh \(r/N\). Subtraction from the full positive measure now gives, for every fixed \(T<\infty\),
\[
 \frac rN\sum_{1\le m\le TN,\ r\nmid m}
 |\operatorname{tr}_N U_N(\tau_N)^m|^2\longrightarrow0.
\]
Indeed, use a compactly supported continuous majorant of \(1_{[0,T]}\) on the closed half-line and positivity. This localization is a statement about total off-clock energy, stronger than convergence at an individual chosen clock multiple. It does not extend the coupling regime.
