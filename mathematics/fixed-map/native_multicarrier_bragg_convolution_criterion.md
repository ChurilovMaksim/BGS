# A two-sided multi-carrier Bragg algebra at a vanishing unit-void scale

This is a deterministic spectral theorem, in particular applicable to the literal zero-characteristic $U_N(10^{-80})$, $N=41^n$. There is no orbit, coupling or eigenvalue randomization. Its new content is a **two-sided** norm and simultaneous complex cross-carrier relation at divergent $NH_N$, not the preceding one-sided carrier bound or the bounded-$NH_N$ limit of TRACE2284. No strict actual violation of the relation, positive limiting void, or Heisenberg-time limit is asserted.

Let $N\ge8$, and write the points, including multiplicity, in cyclic order on the unfolded circle of length $N$, with lifts $u_{i+N}=u_i+N$, gaps $d_i=u_{i+1}-u_i$, and
$$
 t_m=N^{-1}\sum_i e^{2\pi i m u_i/N},\quad
 H=N^{-1}\sum_i(d_i-1)_+=\frac1{2N}\sum_i |d_i-1|,\quad M=NH.
$$
Use the positive Fourier convention $\mathcal F f(j)=N^{-1}\int_0^N f(x)e^{2\pi i jx/N}\,dx$. Fix $2\le K\le N/4$ integer. For every integer $q$, let
$$
 A_q(j)=\mathbf1_{\{|j|\le K\}}t_{qN+j},\qquad
 s_q(x)=e^{2\pi i q u_i},\quad u_i\le x<u_{i+1}.
$$
Null gaps need no definition. At seams take either neighboring value; this does not change Fourier coefficients. Define
$$
 E_q=4H\sqrt{2K+1}+4\pi |q|H\sqrt{2K}
       +\min\left(\sqrt{12\pi |q| M/K},\,\frac{2\sqrt2 |q|M}{\sqrt K}\right).
$$
Then
$$
 \|A_q-\mathcal F s_q\|_{\ell^2(\mathbb Z)}\le E_q,\qquad
 |\|A_q\|_2-1|\le E_q. \tag{1}
$$
Every coefficient of the entire complex convolution obeys
$$
 \|A_q*A_r-A_{q+r}\|_{\ell^\infty}
 \le E_q+E_r+E_qE_r+E_{q+r}. \tag{2}
$$
In the opposite-carrier case the sharper form is
$$
 \sup_{\ell\in\mathbb Z}
 \left|\sum_j A_q(j)\overline{A_q(j-\ell)}-\mathbf1_{\{\ell=0\}}\right|
 \le 2E_q+E_q^2. \tag{3}
$$
In (2)–(3) the $A_q$ are the **literal complex traces**, including every eigenvalue and no conditional winding average. The sum in (3) uses exactly the common support where both factors lie within the cutoff.

Consequently, with $K=\lfloor N^{2/3}\rfloor$ (eventually $K\le N/4$), if $H=o(N^{-1/3})$, (1)–(3) converge to their unit-mass and zero-defect forms, simultaneously for all fixed integer carriers, even if $M\to\infty$. An order-one violation of any one of these relations on a subsequence at this $K$ would force $H\gg N^{-1/3}$ there. This is conditional on a physical trace-band defect lower bound that is not presently available.

A more precise common bandwidth criterion is: for $Q_N\ge1$, if
$$
 K=o(N),\quad (1+Q_N)H\sqrt K=o(1),\quad Q_N NH/K=o(1),
$$
the same conclusions are uniform for $|q|,|r|\le Q_N$ (use the bound for $2Q_N$ to include $q+r$). At the critical canonical scale $H=O(N^{-1/2})$, take $K=\lfloor N^{3/4}\rfloor$: then for fixed $q$, $E_q=O_q(N^{-1/8})$; this remains $o(1)$ uniformly for $Q_N=o(N^{1/8})$. Thus a critical spectrum may have a nontrivial off-integer energy from rare clusters, but its **narrow integer-carrier profiles** still all come from powers of the same unit-modulus physical gap field in the precise sense (2)–(3). No full-cell convergence is claimed.

## Proof
The raw unit interval field with the same phase weights is
$$
 g_q(x)=\sum_i e^{2\pi i q u_i}\mathbf1_{[u_i,u_i+1)}(x),
$$
with periodic interpretation. For each label, the interval in $s_q$'s gap-partition expression has length $d_i$, whereas the interval in $g_q$ has length one and the same left endpoint. Their symmetric difference has length $|d_i-1|$, including zero gaps, and all their weights have modulus one. The triangle inequality, before summation over labels, gives
$$
 N^{-1}\int_0^N |g_q-s_q|\le 2H. \tag{4}
$$
On every integer Fourier mode,
$$
 \mathcal F g_q(j)
 =c_{j,N} t_{qN+j},\qquad
 c_{j,N}=\int_0^1e^{2\pi i j y/N}\,dy.
$$
Here $c_{0,N}=1$, and for $j\ne0$,
$c_{j,N}=e^{\pi i j/N}\sin(\pi j/N)/(\pi j/N)$.
For $|j|\le K\le N/4$, $|c_{j,N}|\ge1/2$, and
$|c_{j,N}-1|\le\pi |j|/N$. Also
$$
 \mathrm{TV}(s_q)\le \sum_i2\pi|q|\,|d_i-1|=4\pi|q|M, \tag{5}
$$
because $q$ is integer and $e^{2\pi iq d_i}=e^{2\pi iq(d_i-1)}$. The derivative-measure Fourier identity gives $|\mathcal F s_q(j)|\le \mathrm{TV}(s_q)/(2\pi |j|)$ when $j\ne0$. Thus the restriction to $|j|\le K$ of the difference $t_{qN+j}-\mathcal F s_q(j)$ has $\ell^2$ norm at most
$$
 4H\sqrt{2K+1}+\frac{\mathrm{TV}(s_q)}N\sqrt{2K}
 =4H\sqrt{2K+1}+4\pi|q|H\sqrt{2K}. \tag{6}
$$
In particular there is no cutoff-only additive $K/N$ error.

For the tail outside $K$, summing squares of the derivative-measure bound and using $\sum_{j>K}j^{-2}\le1/K$ gives $\|\mathbf1_{|j|>K}\mathcal F s_q\|_2\le \mathrm{TV}(s_q)/(\sqrt2\pi\sqrt K)$. A better bound at large variation uses the normalized Jackson kernel $J_k=F_k^2/\int F_k^2$, $F_k(t)=k^{-1}|\sum_{j=0}^{k-1}e^{2\pi ijt}|^2$, on the circumference-one coordinate, with $k=\lfloor K/2\rfloor+1$. Its degree is $2k-2\le K$; $\int F_k^2=(2k^2+1)/(3k)$ and $\int |t|J_k(t)\,dt\le3/(4k)$, as proved in TRACE2284. Translation of a BV field in normalized circle measure costs at most $|t|\mathrm{TV}(s_q)$ in $L^1$. Since both $s_q$ and its positive normalized convolution have supremum at most one, their squared $L^2$ difference is bounded by twice that $L^1$ difference. Orthogonal Fourier projection minimizes the squared $L^2$ error, so the squared tail is at most $3\mathrm{TV}(s_q)/(2k)\le3\mathrm{TV}(s_q)/K$. Combining the two estimates with (6) proves (1); use Parseval and $|s_q|=1$.

Write $S_q=\mathcal F s_q$. The exact physical fields satisfy $s_qs_r=s_{q+r}$ and $s_q\overline{s_q}=1$. For any offset the convolution of their $\ell^2$ Fourier coefficient sequences converges absolutely by Cauchy--Schwarz and equals the coefficient of the product. For clarity, this follows by replacing one factor by its finite Fourier partial sum, converging in $L^2$, multiplying by the other $L^2$ factor and passing to $L^1$. Thus $S_q*S_r=S_{q+r}$ coefficientwise and $S_q*S_{-q}=\delta_0$. For any two $\ell^2$ sequences, $\|a*b\|_\infty\le\|a\|_2\|b\|_2$. Expand $A_q*A_r-S_q*S_r$ using (1) and $\|S_q\|_2=1$. Its supremum is bounded by $E_q+E_r+E_qE_r$; comparison with $A_{q+r}$ costs $E_{q+r}$. Since $t_{-m}=\overline{t_m}$, $A_{-q}(j)=\overline{A_q(-j)}$. Taking the exact $\delta_0$ instead of $A_0$ proves (3). All limiting statements now follow from the finite formula.

## Boundary of the two-sided claim
At the transition $M\asymp N^{2/3}$, the two-sided low-band mass assertion is not generally valid even when $K\asymp M$. This genuine counterexample is not the native operator. Start with a simple $N$-clock, remove $M=\lfloor N^{2/3}\rfloor$ consecutive sites far from 0, retain site 0, and insert $M$ distinct sites in $(0,\eta_N)$ with $\eta_N\to0$. Then $NH=M$ exactly: there is one gap of length $M+1$, and all other gaps are at most one. For each fixed $q\ne0$ and offsets $K/2\le|j|\le K=\lfloor N^{2/3}\rfloor$, the removed run contributes at most $N/(2|j|)=O(N^{1/3})$ by its geometric-series formula. The inserted group contributes $M(1+o(1))$ uniformly because $|q+j/N|$ stays bounded. The original clock trace is zero at these clocks. Hence $|t_{qN+j}|=(1+o(1))M/N$, and the sum of their squared amplitudes tends to one (there are $K+O(1)$ such offsets). At the carrier center, $t_{qN}=1+o(1)$, since all retained clock phases equal one and the inserted phases approach one. Therefore the full window has liminf mass at least two, not one. For $K\gg M$, $K=o(N)$, the analogous terminal half-window contributes far more. In the opposite direction the earlier two stretched-clock runs of TRACE2284 forbid a universal mass-one assertion for $K=o(M)$ at this scale. This explains why the bandwidth and small-void restrictions cannot simply be dropped.

## Exact native arithmetic and remaining gap
For $q\ne0$, $K<N/4$, the actual mass $\|A_q\|_2^2$ is a positive finite aggregate of distinct nonzero clock energies with rational coefficients, after replacing negative clocks by their conjugate positive clocks if necessary. TRACE1474 establishes its transcendence for each literal level, so the equality $\|A_q\|_2^2=1$ is excluded at every finite native level. This strict finite nonvanishing gives no uniform defect lower bound. Equations (1)–(3) are now stronger necessary signed-coherence conditions than one carrier mass lower bound: an actual strictly positive limiting defect of these explicit quadratic cross-clock expressions would exclude the subcritical void regime. The known zero-pressure diagonal is only $O_q(K/N)$ in each carrier mass; the signed distinct-orbit contribution is not controlled by positive diagonals or by the fixed short-clock Egorov stripe. The actual p-adic and qualitative phase-independence results do not supply a uniform archimedean lower bound on these expressions. Thus neither $H\not=o(N^{-1/3})$ nor an order-one limiting void nor $J_2\to-4/3$ has been proved.
