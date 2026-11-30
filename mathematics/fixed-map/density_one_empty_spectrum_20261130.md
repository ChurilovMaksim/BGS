# Empty local spectrum in density under shrinking coupling

Consider the [literal deterministic Weyl model](fixed_map_path_model.md), with the kick allowed to depend on the odd dimension. Put \(L_N=\log\log N\), \(M_N=L_N\log L_N\), and
\[
 A_\lambda=-1+\sum_{q\ {\rm prime}}\frac{\log q}{(q-1)^2},
 \qquad C_*=2\log2-A_\lambda.
\]
For every fixed \(C>C_*\) there is a relative-density-one subset of odd dimensions on which the following holds, uniformly over
\[
 |\tau_N|\le N^{-3/2}\exp((M_N-CL_N)/4).
\]
Under a uniform origin the unfolded spectrum converges to the empty process. Its restriction to any deterministic window of length at most \((\log N)^B\) converges in total variation to the empty configuration for \(0\le B<C-C_*\). The expected count remains exactly the window length at each dimension. By contrast, the next spacing from an eigenlevel sampled uniformly with multiplicity tends to zero in probability, and each fixed positive one-sided window from that sampled level contains a diverging number of further levels in probability.

The arithmetic argument below uses [Erdős–Pomerance–Schmutz, Theorem 2 and §3](https://math.dartmouth.edu/~carlp/PDF/lambda.pdf) for context on \(A_\lambda\), not as an assumption on the normal order of the actual matrix period. The only prime-distribution input beyond the ordinary prime number theorem is the [Siegel–Walfisz theorem](https://doi.org/10.1007/BF01218882). No conclusion is drawn for a fixed nonzero coupling.

## A deterministic ordered-return-to-void comparison

Let \(r=\operatorname{ord}_N S\) and \(R=r/N\), and let \(\rho I\) be the unperturbed \(r\)-step return. Write \(\delta^2=\|\rho^{-1}U_N^r-I\|_2^2\) in normalized Hilbert–Schmidt norm. For a uniformly translated window of unfolded length \(0<w\le N\), denote the hit probability by \(h_w\) and set \(b=(h_w-wR)_+\). Then
\[
 2\bigl(b-\sin(\pi b)/\pi\bigr)\le w\delta^2,
 \qquad h_w\le\min\{1,wR+(3w\delta^2/4)^{1/3}\}.
\]
In fact the folded coordinate \(rx/N\) of the random center is uniform modulo one. Its circular distance \(d\) to the bare scalar phase has density 2 on \([0,1/2]\). Any eigenlevel hitting the window has squared chord cost at least \(4\sin^2(\pi(d-wR/2)_+)\), since circular distance is 1-Lipschitz and the window radius is \(w/2\). The integral of all actual costs over centers is \(w\delta^2\), as each level enters with probability \(w/N\). Over a hit set of measure \(h_w\), the lower-cost integral is minimized by taking the smallest folded distances. It gives \(8\int_0^{b/2}\sin^2(\pi u)\,du\); if \(wR\ge h_w\) the stated bound is trivial. Since \(\sin(\pi u)\ge2u\) on \([0,1/2]\), the cubic estimate follows. The total variation distance to the empty restriction is exactly \(h_w\).

## The arithmetic envelope for the return period

Write \(K(N)=\prod_{p\mid N}(1+1/p)\), \(\mathcal D(N)=\sum_{d\mid N}\varphi(d)/d\), \(\omega=\omega(N)\), and \(G_N=K(N)2^\omega R\mathcal D(N)\). For each \(\eta>0\),
\[
 \log G_N\le -M_N+(C_*+\eta)L_N
\]
on a relative-density-one set of odd \(N\). Here and below density is taken inside the odd positive integers.

At an odd prime \(p\) use \(b_p=p-(2/p)\), where \((2/p)\) is the Legendre symbol. Local orders at \(p^a\) divide \(p^{a-1}b_p\), by the split and inert norm-one groups and their congruence kernels. Thus \(R\le{\rm lcm}_{p\mid N}(b_p)/\prod_{p\mid N}p\). Take a uniform odd \(N\le X\), put \(y=\log\log X\), and fix \(T>1\). Count only primes \(p\in(\exp(y^4),X^{1/y}]\) that divide \(N\). For each prime power \(d\le Ty\), let \(C_d\) be the number of these primes with \(d\mid b_p\). Stripping these prime powers from the selected orders and restoring their lcm loses exactly
\[
 S=\sum_{d\le Ty}\Lambda(d)\bigl(C_d-\mathbf1_{C_d>0}\bigr)
\]
in the log of the product of all \(b_p\). The lcm divides that stripped-and-restored product: the unselected orders are retained whole, and each selected order is a product of its remainder and its own stripped factor. Consequently
\[
 \log G_N\le 2\log K(N)+\omega\log2+\log\mathcal D(N)-S.
\]

For each odd prime power \(d\), the eligible primes are \(p\equiv1\bmod d\) in the two split classes mod 8 and \(p\equiv-1\bmod d\) in the two inert classes; their reduced-class density is \(1/\varphi(d)\). For powers \(2,4,2^j\ (j\ge3)\), respectively all odd primes, the classes \(1,3\bmod8\), and the class \(1\bmod 2^j\) qualify, again giving \(1/\varphi(d)\). For two distinct prime-power bases, the simultaneous density is \(1/[\varphi(d)\varphi(d')]\): apply CRT separately in the relevant classes mod 8, including the allowed parity classes for powers of 2. For the same base use the larger power.

By partial summation, Siegel–Walfisz on the selected interval gives the reciprocal-prime mass of any reduced class, uniformly for moduli \(O_T(y^2)\), as \((y-5\log y)/\varphi(m)+O_T(e^{-c y^2})\). These moduli are below a fixed power of \(\log(\exp(y^4))\). A union of a bounded number of classes has the corresponding sum. The unoccupied-weight correction will be handled separately.

Let \(W=\sum_{d\le Ty}\Lambda(d)C_d=\sum_{p\mid N}f(p)\), with \(f\ge0\) supported on the selected range and \(f(p)\le\psi(Ty)=O_T(y)\). Then
\[
 \mathbb E W=y\Bigl(\log y+\log T-\gamma+
        \sum_q\frac{\log q}{(q-1)^2}\Bigr)+o(y).
\]
Indeed \(\sum_{q^j\le Ty}\log q/\varphi(q^j)=\log(Ty)-\gamma+\sum_q\log q/(q-1)^2+o(1)\). The \(j=1\) sum is \(\sum_{n\le Ty}\Lambda(n)/n+o(1)\): the difference is the tails of the geometric sums over prime powers, which are \(o(1)\) by splitting at \(\sqrt{Ty}\). The ordinary prime number theorem with its classical error gives convergence of \(\sum_{n\le x}\Lambda(n)/n-\log x\), and the Abelian limit of \(-\zeta'/\zeta(1+s)-1/s\) identifies its constant as \(-\gamma\). The \(j\ge2\) contribution is the absolutely convergent sum displayed.

Actual divisibility moments for selected distinct primes differ from the independent model by \(O(1/X)\) per pair, using the count of odd multiples of their product. Therefore \({\rm Var}\,W\le \sum_p f(p)^2/p+O_T(y^2 X^{2/y}/X)=O_T(y\log^2y)\). For the first sum expand the square: different bases are bounded by the square of \(\sum_{q^j\le Ty}\log q/\varphi(q^j)\), and the same-base terms are \(O(\sum_{q\le Ty}\log^2q/q)=O_T(\log^2y)\), using \(\sum_{j\ge1}j/\varphi(q^j)\ll1/q\). So \(W-\mathbb E W=o(y)\) in probability.

## Subtract only the prime powers that actually occur

The occupied weight at prime powers of exponent at least two is deterministically \(o(y)\) since \(\sum_{q^j\le Ty,\ j\ge2}\log q=o(y)\). The occupied prime weight below \(\varepsilon y\) is at most \((\varepsilon+o(1))y\), for fixed \(0<\varepsilon<T\). For primes \(q\in[\varepsilon y,Ty]\), the set of eligible selected primes has reciprocal mass \(y/q+o(1)\) uniformly. For distinct such \(q,q'\), the reciprocal mass of the intersection is \(O_{T,\varepsilon}(1/y)\).

For any one eligible set, or a union of two, the probability of no prime divisor from it is the exponential of minus its reciprocal mass, up to uniform \(o(1)\). To see this, for a fixed factorial-moment degree \(k\), sum divisibility probabilities over distinct \(k\)-tuples. The floor errors total \(O(X^{k/y}/X)\); repeated primes in the independent mass products cost \(o(1)\), because the least selected prime tends to infinity and the mass stays bounded by \(2/\varepsilon+o(1)\). Apply upper and lower Bonferroni truncations at fixed degrees and then let the degrees grow, using uniform convergence of the exponential series on that bounded mass range. This argument also gives covariance \(o(1)\) uniformly for the two occupancy indicators, by the negligible intersection mass. Their weighted sum, divided by \(y\), has variance \(o(1)\); diagonal terms are \(O_T(\log y/y)\) and off-diagonal terms use the uniform covariance and \(\sum_{q\le Ty}\log q=O_T(y)\). By the prime number theorem its mean converges to the Riemann integral of \(1-e^{-1/t}\) on \([\varepsilon,T]\). Letting \(\varepsilon\downarrow0\) proves that the full occupied weight is \(y(R_T+o(1))\) in probability, where
\[
 R_T=\int_0^T(1-e^{-1/t})\,dt
     =T(1-e^{-1/T})+\int_{1/T}^\infty e^{-u}\,du/u .
\]
Integration by parts gives the equality. Splitting the last integral at 1 and using the standard integral for Euler's constant (or the expansion of \(\Gamma(s)-1/s\) at \(s=0\)) gives \(R_T-\log T\to1-\gamma\). Accordingly, for fixed large \(T\) the coefficient in \(S-y\log y\), divided by \(y\), is arbitrarily close to \(A_\lambda\).

For clarity, \(\omega=y+o(y)\) in probability by elementary first and second moments: truncate to primes up to \(X^{1/4}\) for the variance bound, with at most three larger divisors. Also \(\mathbb E\log K=O(1)\) and \(\mathbb E(\log d(N)-\omega\log2)=O(1)\) from summing reciprocal prime powers. Hence \(\log\mathcal D\le\omega\log2+o(y)\) in probability. Taking \(T\) large first and then \(X\) large affords any specified positive slack. Except on a negligible fraction of very small \(N\), \(L_N=y+O(1)\), which changes \(y\log y\) by only \(O(\log y)\). The asserted envelope and its explicit relative-density-one set follow.

## Spectral limits and the sampling distinction

The [log-free estimates](log_free_chronological_return_20261130.md), with the [totient weights](totient_weighted_return_20261130.md), give \(a=O(|\tau_N|N^{3/2}\sqrt R)\), \(z=O(\tau_N^2N^3\sqrt{G_N})\) and \(\delta^2\le a^2+26az+(11/2)z^2\), with absolute constants for the fixed symbol. As \(R\le G_N\), \(a\) and \(R\) decay faster than any fixed power of \(1/\log N\) on the density-one set. Substituting the coupling envelope gives \(\delta^2=O((\log N)^{-C+C_*+\eta})\). Given \(B<C-C_*\), choose the slack \(0<\eta<C-C_*-B\). The hit comparison now shows \(h_w\to0\) uniformly for \(w\le(\log N)^B\), and total variation and vague-process convergence follow. The set can be chosen for all fixed \(B<C-C_*\) by a standard diagonal selection of the slacks. More explicitly, if \(|\tau_N|\le N^{-3/2}\exp(cM_N)\) with \(c<1/4\), the leading term also permits \(w\le\exp(\beta M_N)\) for \(0\le\beta<\min\{1,1-4c\}\). The minimum retains the necessary separate constraint \(wR\to0\) when \(c<0\).

Finally let \(g_j\ge0\) be the consecutive unfolded cyclic gaps, including zeros for multiplicities, with \(\sum_jg_j=N\). Directly by counting the part of each gap before its right endpoint, \(h_w=N^{-1}\sum_j\min(w,g_j)\). For a uniformly chosen index \(J\), \(\Pr(g_J\ge w)\le h_w/w\). Thus \(g_J\to0\) in probability, although its exact mean is one. For any fixed number of consecutive gaps, shift-invariance of the uniform index and a finite union bound show their sum tends to zero in probability. This gives the stated level-centered divergence, counting neighboring indices with multiplicity. It is compatible with an almost surely empty window under uniform-origin sampling in the limit because that sampling is different and the counts are not uniformly integrable.
