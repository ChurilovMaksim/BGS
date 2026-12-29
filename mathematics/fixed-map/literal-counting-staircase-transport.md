# Sharp counting-staircase criterion for growing native spectral transport

**Registry:** BGS-TRACE-1867. Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


Let $N=41^n$, with unfolded circumference $N$, and let $X=(x_j)_{j=1}^N$ be any labelled spectrum. Multiplicities are allowed. Put $Y=M_N$ for the *actual* bare spectrum, including its singleton and eight copies of each clock of length $5\cdot41^{s-1}$, $1\le s\le n$, all with the common phase (TRACE1458). Let $f_X$ be the unique mean-zero periodic distributional primitive of $\sum_j\delta_{x_j}-dt$, and use $N^{-1}dt$ for Lebesgue norms. Write $\psi(u)=\{u\}-1/2$ off integer discontinuities. Then
\[
 f_X(t)=-\sum_j\psi((t-x_j)/N).                                      \tag{1}
\]
All boundary choices are immaterial for Lebesgue integration. The following conditions are equivalent, allowing a different cutoff in each condition:

* There is a mass-preserving matching of $X$ to $Y$ with shortest unfolded distances $s_j$ and a cutoff $L_N\ge1$ such that $L_N\log(2+L_N)=o(\log N)$ and $N^{-1}\sum_{s_j>L_N}s_j=o(1)$.
* There is $H_N\ge1$ with $H_N\log(2+H_N)=o(\log N)$ and $N^{-1}\int_{|f_X|>H_N}|f_X(t)|\,dt=o(1)$.

In particular the latter, hence the former, follows if for some fixed $p>2$ and $0\le\gamma<p-1$,
\[
 \|f_X\|_p^p=O((\log N)^\gamma).                                   \tag{2}
\]
For $X$ equal to the genuine fixed positive-coupling pinned spectrum $U_N$, this would imply the weak native harmonic criterion
$\sum_{1\le m<N/4}|\operatorname{Tr}U_N^m|^2/m=o(N\log N)$ by the sharp growing-cutoff transport companion, which has the bare squared-unit-bin and additive-discrepancy bounds $9N$ and $8n+1$ and the earlier exact bare harmonic bound $P(M_N)=O(N)$. This is a genuine conditional statement. No estimate (2) or either equivalent tail criterion has been proved here for that positive-coupling tower.

## 1. Exact signed displacement law of the staircase

Choose an origin containing no labels and use increasing lifts $x_i$, extended by $x_{i+N}=x_i+N$. Let $C(t)=\#\{i:0<x_i\le t\}$ on $[0,N)$ and extend by $C(t+N)=C(t)+N$. For any real $c$, define the nondecreasing lifted quantile $T_c(u)=x_i$ on $(i-1-c,i-c]$, extended periodically with increment $N$. The increasing stair-graph with coordinates $(t,u)$ consists of horizontal pieces at $u=C(t)-c$ and vertical pieces at $t=x_i$ traversed in label order, and moves from $(0,-c)$ to $(N,N-c)$ over one period. For every continuous $g$ on the finite range of graph differences, with primitive $G$, integrate the exact differential $dG(u-t)=g(u-t)(du-dt)$ on this graph. The endpoint differences agree. The horizontal and vertical contributions therefore give
\[
 {1\over N}\int_{-c}^{N-c}g(u-T_c(u))\,du
 ={1\over N}\int_0^N g(C(t)-t-c)\,dt.                               \tag{3}
\]
Zero-length horizontal pieces at repeated labels do not change this argument. Taking $c=N^{-1}\int_0^N(C(t)-t)dt$ gives exactly the distribution of $f_X$ on the right, and $T_c$ pushes Lebesgue probability to the equally weighted labelled spectrum. Equality of distributions follows from continuous tests on a compact interval and then holds for all bounded Borel tests and tail tests on this interval. Geodesic displacement is no larger than the absolute lifted displacement. This does not claim that a particular geodesic matching minimizes every possible cost; the explicit lift suffices.

## 2. Actual bare centred staircase: exact digit structure and subGaussian tails

Translate the common origin of the bare clock to $0$, without changing distributions. For uniform $u=t/N$ on $(0,1)$, the clock decomposition and the elementary sawtooth sum give
\[
 f_Y(Nu)=-\psi(u)-8\sum_{s=0}^{n-1}\psi(5\,41^su).                  \tag{4}
\]
(The sawtooth sum over an $l$-clock is $\psi(lu)$ off its discontinuities, by fractional parts.) The uniform random variable $v=\{5u\}$ has independent digits $D_j\in\{0,\ldots,40\}$, each uniform, in base $41$; the null ambiguity of terminating expansions is discarded. Precisely, any finite digit cylinder has length $41^{-k}$, giving independence. The sum in (4) equals
\[
 S_n=\sum_{j\ge1}c_j(D_j-20),\qquad
 c_j=\sum_{s=0}^{\min(n-1,j-1)}41^{-(j-s)}.
\]
For $j\le n$, $c_j=(1-41^{-j})/40$; for $j>n$, $c_j=41^{-(j-n)}(1-41^{-n})/40$. In particular $\sum_jc_j^2\le(n+1)/1600$. For a centred variable $Z\in[-20,20]$, convexity of $e^{tZ}$ bounds its expectation by $\cosh(20t)\le e^{200t^2}$ (compare the factorial series). Applying this to the independent digits, and taking the absolutely convergent infinite-tail limit, gives $\mathbb E e^{aS_n}\le e^{(n+1)a^2/8}$. The singleton sawtooth has modulus at most $1/2$; no independence from $v$ is needed. Consequently
\[
 \Pr\{|f_Y|>r+1/2\}\le2e^{-r^2/[32(n+1)]},\qquad r\ge0.             \tag{5}
\]
Integrating the tails gives each fixed $p$ moment $\|f_Y\|_p^p\le C_p(1+n)^{p/2}$. Moreover the discrepancy really is typically growing: the difference between $S_n$ and $40^{-1}\sum_{j=1}^n(D_j-20)$ is uniformly bounded in $n$ by the explicit geometric tails, and $\operatorname{Var}(D_j)=140$. By the ordinary independent bounded-variable CLT (or Taylor expansion of the characteristic function of the finite uniform digit),
\[
       f_Y/\sqrt n\ \Longrightarrow\ \mathcal N(0,28/5).              \tag{6}
\]
This is the spatially uniform law of the deterministic *bare counting staircase*, not that of the native eigenvalue process or a Floquet phase noise model. Its exact Gaussian variance normalization follows from $8^2\cdot140/40^2=28/5$. For completeness the exact finite variance follows directly from clock correlations. For any positive integer $q$, conditioning $u$ on $\{qu\}$ leaves $q$ equally likely inverse points, so $\mathbb E(\psi(u)\mid\{qu\})=q^{-1}\psi(\{qu\})$ by the arithmetic mean of their fractional parts. Consequently $\operatorname{Cov}(\psi(au),\psi(bu))=a/(12b)$ when $a$ divides $b$. Applying this to the singleton, the $5\cdot41^s$ clocks and every nested pair yields
\[
 \operatorname{Var}f_Y=\frac1{12}+\frac{16}{60}\sum_{s=0}^{n-1}41^{-s}
 +\frac{64}{12}\left(n+2\sum_{d=1}^{n-1}(n-d)41^{-d}\right)
 =\frac{28}5 n+O(1).                                               \tag{6a}
\]
This checks the shared-origin correlations, not a fictional independent-clock model. In particular, at every cutoff $(\log N)^b$ with $1/2<b<1$, the truncated first moment of $|f_Y|$ tends to zero by (5).

## 3. Equivalence of the two tail criteria

For sufficiency, enlarge $H_N$ if needed to $\max(H_N,(\log N)^{3/4})$, which preserves the defining rate and can only decrease the nonnegative tail cost. On a common uniform source parameter $u$ modulo $N$, use the two separate centred quantile lifts from (3), and reduce the output points modulo $N$. Each signed displacement $u-T_c(u)$ is $N$-periodic despite the distinct centering constants. Each labelled preimage has Lebesgue measure one on that period (if labels coincide keep the separate intervals). Therefore the joint law of their label indices is a scaled doubly stochastic matrix. The geodesic displacement $s$ between outputs is at most the sum of their two absolute lifted displacements $a,b$. If $s>2H_N$, then $a>H_N$ or $b>H_N$, and $s\le 2\max(a,b)$; hence
\[
 s\,1_{s>2H_N}\le2a\,1_{a>H_N}+2b\,1_{b>H_N}.
\]
By (3),(5) its mean is $o(1)$. A doubly stochastic matrix is a convex combination of permutations (e.g. iterative perfect matching in its positive support by the elementary Hall count), so one actual mass-preserving matching has no larger mean for this *single nonnegative cost*. There is no invocation of independent minimizing matchings or a substitution of nearest-tooth distance. Set $L_N=2H_N$.

For necessity, suppose a matching satisfies the first criterion, enlarge its cutoff to $L=\max(L_N,(\log N)^{3/4})$, and compose it with the centred uniform-to-$Y$ coupling from (3). The same pointwise two-term inequality and (5) give a coupling from uniform Lebesgue to $X$ whose shortest distance $s$ has $\int s1_{s>2L}=o(1)$, with probability normalization. Use measure of total mass $N$ for the following flux construction. For each transport pair take an oriented shortest arc (choose either sign on a tie); let $J(t)$ be the signed integral of arc indicators. For an arc from source $a$ to target $b$ with forward orientation, the signed indicator has distributional derivative $\delta_a-\delta_b$, and this also holds for a backward arc with negative indicator, including seam wraps. Thus $J' =dt-\sum_j\delta_{x_j}$ and $-J=f_X+c_*$ for some constant $c_*$. Split $J$ at distance $2L$. At any point a short arc crossing it has source within geodesic distance $2L$, a source set of length at most $4L$. Even with overlapping signed paths, the absolute short flux is therefore at most $4L$ by the source marginal $dt$. For the long part, Fubini gives $N^{-1}\int|J_{long}|\le\int s1_{s>2L}=e_N=o(1)$. Hence $\|(|f_X+c_*|-4L)_+\|_1\le e_N$, and, since $f_X$ is centred, $|c_*|\le4L+e_N$. Therefore $\|(|f_X|-8L-e_N)_+\|_1\le e_N$. Using $z1_{z>2A}\le2(z-A)_+$ at $z=|f_X|$, $A=8L+e_N$, we obtain the second criterion with $H_N=16L+2e_N$. All enlarged cutoffs are $o(N)$ and obey the same $H\log(2+H)=o(\log N)$ rate. Thus arbitrary good discrete matchings force the centred (not phase-selected or density-reweighted) staircase criterion.

Finally (2) implies the second criterion by taking $H_N=(\log N)^b$ with $\gamma/(p-1)<b<1$. Indeed the truncated first moment is at most $H_N^{1-p}\|f_X\|_p^p=o(1)$. The CUE-like exponent $\gamma=p/2$ works by this Markov-tail estimate exactly when $p>2$; this does not exclude other sufficient energy estimates at $p=2$. This allows a diverging mean and is not the previously refuted bounded-mean native transport route.

## 4. Equivalently, a local-radius complex determinant target

Let $U_X$ have eigenvalues $e^{2\pi ix_j/N}$ and define $\mathcal D_X(z)=\log\det(I-zU_X)$ on $|z|<1$ by the analytic logarithm vanishing at $0$. For $r=e^{-\theta/N}$, fixed $\theta>0$, set $f_{X,r}(t)=\pi^{-1}\Im\mathcal D_X(re^{-2\pi it/N})$. Equation (1) and $1-e^{-2\pi i u}=2i e^{-\pi iu}\sin\pi u$ on $0<u<1$ give the exact identity $f_{X,r}=\mathcal P_r*f_X$, with periodic probability Poisson kernel
\[
 \mathcal P_r(t)={1-r^2\over N(1-2r\cos(2\pi t/N)+r^2)}.
\]
The unwrapped analytic logarithm is essential; replacing it by a principal phase ruins the staircase. We have, for every fixed $1\le p<\infty$,
\[
 \|f_{X,r}\|_p\le \|f_X\|_p\le C_{\theta,p}(1+\|f_{X,r}\|_p),           \tag{7}
\]
uniformly for arbitrary spectra and multiplicities, thus a bound at this **one** genuine Planck-radius determinant suffices for (2). Here is a proof of the nontrivial reverse estimate.

Let $n_j$ count labels in the unit bins $[j,j+1)$, $0\le j<N$. Since $f_{X,r}'=\sum_l\mathcal P_r(t-x_l)-1$, its derivative is at least $-1$. The Poisson density is at least $c_\theta=2\theta e^{-2\theta}/(\theta^2+4\pi^2)>0$ whenever $d(t,0)\le1$: use $1-r^2\ge (2\theta/N)e^{-2\theta/N}$ and $1-2r\cos(2\pi t/N)+r^2\le(\theta^2+4\pi^2)/N^2$ in the shortest representative. For $u\in[j-1,j]$, $v\in[j+1,j+2]$ in the periodic lift, integrate the lower bound contributed by the entire $j$th bin on $[j,j+1]$ to find $c_\theta n_j\le3+f_{X,r}(v)-f_{X,r}(u)$. Average the $p$th power inequality over these two unit intervals and sum their translates. This gives
\[
 (N^{-1}\sum_jn_j^p)^{1/p}\le C_{\theta,p}(1+\|f_{X,r}\|_p).          \tag{8}
\]
Choose a real even smooth compactly supported function $b(\xi)$ with $b(0)=1$. Periodize the inverse Fourier transform of $b$ to a kernel $J$ on the length-$N$ circle. Its convolution multiplier is $b(m/N)$ and $\int J=1$, and its absolute first moment plus absolute integral are bounded uniformly by the Schwartz decay on the real line. For $s$ lifted in $[-N/2,N/2]$, the difference $|f_X(t)-f_X(t-s)|$ is at most $|s|$ plus the count on the intervening arc. Cover that arc by at most $\lceil|s|\rceil+2$ consecutive unit bins starting at the bin of $t$ or an integer offset thereof; under uniform $t$ each indexed bin has the uniform bin distribution. Minkowski yields $\|f_X(\cdot)-f_X(\cdot-s)\|_p\le C(1+|s|)(1+(N^{-1}\sum n_j^p)^{1/p})$. Integrating against $|J|$ proves the same bound without $s$ for $\|f_X-J*f_X\|_p$.

Next periodize the inverse Fourier transform of $b(\xi)e^{\theta|\xi|}$, called $J_\theta$. This function of frequency is compactly supported and piecewise smooth; its distributional second derivative is a finite measure (just one finite derivative jump at $0$). Two integrations by parts give pointwise inverse-transform decay $O_\theta((1+|s|^2)^{-1})$. Thus periodization converges in $L^1$, has uniformly bounded $L^1$ norm, and its Fourier multiplier is exactly $b(m/N)e^{\theta|m|/N}$ by integration on the real line. This proves $J*f_X=J_\theta*f_{X,r}$ and its $L^p$ bound by convolution. Combining with (8) proves (7). No boundary regularity of the empirical spectrum has been assumed.

For the useful case $p=4$ one may instead estimate the centred **real** logarithm $a(t)=\Re\mathcal D_X(re^{-2\pi it/N})$ and $b_0(t)=\Im\mathcal D_X(re^{-2\pi it/N})$. Since the analytic logarithm has zero constant term, its fourth power has zero mean on the radius-$r$ circle. Taking real parts gives $\int b_0^4=6\int a^2b_0^2-\int a^4\le6\|a\|_4^2\|b_0\|_4^2$ with probability integration. Hence $\|b_0\|_4\le\sqrt6\|a\|_4$, and symmetrically the reverse. In particular a genuine native $\|\Re\log\det(I-e^{-\theta/N}e^{-2\pi it/N}U_N)\|_4^4=O((\log N)^\gamma)$ for any $\gamma<3$ would suffice, without invoking ensemble averaging or any unproved phase choice. This single-particle logarithm is not the positive doubled-adjoint radial determinant studied in the separate prefix-equivalence result.

## 5. Priority and actual unresolved step

`critical_prime_power_transport_20261129.md` proves bounded mean matching to the bare hierarchy obstructs weak Sine$_2$. TRACE1600 supplies only finite true common-seam transport at $n=33$. TRACE1785 proves a related signed Poisson primitive identity for the *difference of doubled-adjoint gap measures* of two actual pins. Neither result gives the centred one-copy growing transport tail, the actual bare independent-digit staircase law or its exact one-copy radial $L^p$ equivalence. The classical centred circular empirical discrepancy/quantile statistic (e.g. Watson, *Goodness-of-fit tests on a circle*, Biometrika 48 (1961)) itself is not new; the current companion `winding_variance_critical_harmonic_interpolation.md` derives a stronger direct $p=2$ critical-energy sufficient condition, independent of the growing matching criterion. Here the exact all-cost graph law serves the **converse** growing-tail equivalence, the bare arithmetic and the one-copy radial norm bridge. The coarse Weyl-Fejér bound in TRACE1785 and the longer actual TRACE651 logarithmic prefix imply only macroscopic discrepancy $O(N/\log N)$ in unfolded units; simple normality, native common determinant, eigenbasis and these traces do not supply a Planck-radius fourth moment. The earlier finite static two-gauge comparison has small dimensionless kick $N\tau$ as a genuine hypothesis of its estimates and cannot extrapolate to fixed positive strength. No assertion of asymptotic native $L^p$, weak Sine$_2$, or actual complete harmonic criterion follows merely from the transport identity. The following exact-prefix negative control makes this lack of a scalar prefix implication explicit.

## 6. Sharp limitation of the available logarithmic trace window, even with bounded local occupancy

Use the actual consecutive complex normalized TRACE651 prefix $z_j=N^{-1}\operatorname{Tr}U_N^j$, $1\le j\le q$, $q\asymp\log N$, $\max |z_j|\le C N^{-b_*}$ for some fixed $b_*>0$. For this precise array of values there exist simple nonnative spectra on the same tower, with the same determinant and placed on the actual eigenbasis, bounded count in every unfolded unit interval, and exact matching of all those traces, yet
\[
        S_2=\sum_{k\ge1}|p_k|^2/k^2\gtrsim N^2/\log^2N,\qquad
        \|f_{X,r}\|_p\gtrsim N/\log N\quad(1\le p\le\infty) .          \tag{9}
\]
The same lower holds for the absolute $L^p$ norm of the real radial log modulus. Thus the current scalar window's coarse discrepancy scale is sharp, even under simplicity and uniform microscopic occupancy. These spectra preserve no asserted long physical sample words and are not the literal quantization.

To construct them let $d=41^{\lceil\log_{41}(2q+1)\rceil}$ and $m=N/d$. Eventually $2q<d\le41(2q+1)$ and $m\to\infty$. At each of the $d$ equally spaced angular centres $\theta_h=2\pi h/d$ put $m$ labels at offsets $\psi_j/d$, $\psi_j=\pi(j-(m+1)/2)/m$, $1\le j\le m$. These occupy just the central half of every cell, with exact spacing $1/2$ in unfolded units; the entire array has zero traces at $1\le k<d$. The gaps between envelopes are at least $m/2$. Apply precisely the centre-shift inverse already proved in TRACE1594 and TRACE632/1219, not a new moment-matching theorem: a common rotation $|\gamma|\le\pi/N$ sets the actual determinant; $B_k=m^{-1}\sum_j e^{ik\psi_j/d}$ satisfies $|B_k|\ge1/\sqrt2$ for $k\le q$ because all real cosines are at least $1/\sqrt2$. Use the actual target centre moments $Z_k=e^{-ik\gamma}z_k/B_k$. The zero-mean shift $\delta_h=\delta(\theta_h)$ is obtained by the inverse Gram for the $2q+1$ real functions $b(\theta)=(1,(-\sin k\theta,\cos k\theta)_{k\le q})$, with derivative exactly $\operatorname{diag}(1,1/2,\ldots,1/2)$ at zero by $2q<d$. The target vector in the integrated trigonometric coordinates has norm $O(N^{-b_*})$ since $\sum_{k\le q}k^{-2}\le2$. Derivative variation is $O(q^{5/2}\|\alpha\|)$ on the radius-$O(N^{-b_*})$ coefficient ball, so the elementary inverse contraction gives the exact complex moments, mean shift zero, $\|\delta\|_\infty=O(\sqrt q N^{-b_*})$, $\|\delta'\|_\infty=O(q^{3/2}N^{-b_*})$. These statements remain valid when $d$ is comparable to $q$; the exact Gram needs only $2q<d$, $B_k\ge1/\sqrt2$ was proved directly rather than by a small $q/d$ asymptotic. The determinant is unchanged by the centre shifts. The positive inter-envelope gap remains $\ge m/3$ eventually by the shift-derivative bound; labels within a cell are unchanged, so the shifted spectrum is simple with bounded local occupancy.

At the deliberately first mesoscopic frequency $k=d$, $B_d=m^{-1}\sum_j e^{i\psi_j}$ is real and bounded below by an absolute positive constant (for example the middle half of the label positions has cosine at least $1/\sqrt2$ and all the other cosines are positive). Also $d\|\delta\|_\infty=o(1)$, so after shifting the normalized moment is $e^{id\gamma}B_d\,d^{-1}\sum_h e^{id\delta_h}$, with modulus bounded below. Thus $|p_d|\gtrsim N$, proving the first bound of (9). The radius-$r$ Fourier coefficient at frequency $d$ of $f_{X,r}$ has modulus $r^d|p_d|/(2\pi d)$, and that of the centred real log determinant has modulus $r^d|p_d|/(2d)$. These coefficients give the other bounds of (9) by Hölder and $r^d\to1$. Assign the spectrum to actual eigenvectors in angular order, retaining the actual eigenbasis; this does not preserve the physical kick or Egorov identities. The old TRACE1594 centre inverse and macroscopic spectral-control argument also give angular operator distance $O(1/q)$, because both arrays share the exact low trace window and therefore their angular CDF discrepancies are $O(1/q)$. This confirms that norm closeness of that order, exact common determinant, macroscopic equidistribution, actual eigenbasis and bounded occupancy together still do not supply the desired determinant moment at Planck radius.

In particular, the coarse $N/\log N$ staircase norm yielded by Erdős--Turán from TRACE651's power-small normalized traces is saturated even in this controlled class. Newton identities and reciprocal-polynomial symmetry from the exact prefix/determinant do not add independent scalar information about the middle characteristic coefficients; the family above has exactly the same data. The missing improvement must use further true dynamical restrictions at nonlogarithmic times or other genuinely native information.

## 7. Genuine finite prefix bridge through $n=32$ (not an asymptotic result)

The literal TRACE997 `native_multicut_fixed_angular_transport_through32.md` provides true matched cycle-turn distances, without numerical diagonalization, $T W_1(\nu_U,\nu_M)<1.345\cdot10^{-9},3.53\cdot10^{-7},9.65\cdot10^{-5}$ at $n=30,31,32$ respectively, with $T=5N/41$. In unfolded units this is $W=(41/5)TW_1$. The verified critical transport bound (2) in `matched_wasserstein_critical_prefix_transport.md` then has $D_P^2/N\le(558J+198B)W$, $B=8n+1$, $J=\lceil\log_2(N/4)\rceil$, using the matching itself (rather than a nearest-point cost). The exact bare formula in the previous companion `literal-finite-prefix-and-sharp-comparator-defect.md` gives $13.3389305<P_M/N<13.3389307$ at these levels (the difference from its certified infinite constant is at most $(1+4n)41^{-n}+(336/41)\sum_{u\ge n}(1.8+4u)41^{-u}<10^{-36}$ for $n\ge25$, by monotonicity and the geometric sum). Consequently the three strict normalized squared difference caps are respectively $0.00150479676$, $0.4092153912$, and $115.3288098$. By the two norm triangles and rational outward square-root enclosures this gives actual intervals or caps
\[
 \begin{array}{c|c}
 n & P_U/N\\\hline
 30&(13.057,13.624)\\
 31&(9.075,18.421)\\
 32&[0,207.112)
 \end{array}                                                       \tag{10}
\]
The inequalities improve the earlier coarse $n=30$ gauge-only cap and fill the intervening dimensions before TRACE1600's $n=33$ transport companion ($P_U/N<9500$). Their derivation is the finite positive-strength transport estimate already verified for those dimensions, not a new asymptotic result or an invented actual floating spectrum.
