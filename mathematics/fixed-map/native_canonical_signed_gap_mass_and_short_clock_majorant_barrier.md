# Signed mass of the full physical eigenphase sum, and failure of stable short-clock majorization

Use the actual unmarked zero-characteristic unitary $U_N$, with eigenphases $x_j/N$ in turns, lifts $0\le x_j<N$, $p_m=\operatorname{Tr}U_N^m$. Nothing is randomized. The proof works for every circle spectrum; its conclusions on the actual native sequence do not evaluate the net signed result. Write $u_{ij}=[x_i-x_j]_N\in[-N/2,N/2]$, $v(t)=16(1-4|t|)_+^2$, $w(t)=v(t-3/2)$ and
\[
 g_N(u)=N^{-1}\sum_{m\in\mathbb Z}w(m/N)\cos(2\pi m u/N),\quad W_N=g_N(0)\to8/3,
 \qquad V_N=N^{-1}\sum_{ij}g_N(u_{ij}).
\]
All distinct labels below mean $i\ne j$; simplicity is unnecessary. Denote the two *positive magnitudes* of the positive and the negative off-label terms, each with the $N^{-1}$ factor, by $P_N,M_N$. Their difference is exactly $V_N-W_N$.

## An extensive two-sign requirement even on a plateau

Define $H(t)=v(t)/2+[v(t-3)+v(t+3)]/4$ and $T_N=N^{-2}\sum_k H(k/N)|p_k|^2$. Then, unconditionally,
\[
 T_N\ge8,\qquad P_N\ge (T_N+V_N)/2-W_N-O(N^{-1}),\qquad M_N\ge(T_N-V_N)/2-O(N^{-1}).                 \tag{1}
\]
In particular on any actual subsequence where $V_N\to8/3$, both the positive and the negative off-label masses are at least $8/3-o(1)$. Their signed net may tend to zero; their *absolute* sum must be at least $16/3-o(1)$. The lower certificate includes genuine nonnegative short and third-harmonic native clock energies, not just the $k=0$ term.

Indeed $\phi(u)=\int v(t)e^{2\pi itu}\,dt=16(z-\sin z)/z^3$, $z=\pi u/2$, with $\phi(0)=8/3$. It is strictly positive, even, and at most $C/(1+u^2)$. Symmetry of the grid of $m-3N/2$ and elementary shifted periodization give, including odd $N$,
\[
 g_N(u)=\cos(3\pi u)\phi_N(u),\qquad \phi_N(u)=\sum_{k\in\mathbb Z}(-1)^{3Nk}\phi(u+kN).
\]
For example the right-hand series converges absolutely and has exactly the Fourier samples of the shifted lattice; its series after the half-integer frequency correction is periodic. Thus $\phi_N(u)-\phi(u)=O(N^{-2})$ uniformly for $|u|\le N/2$. Consequently $|g_N(u)|\ge\phi(u)\cos^2(3\pi u)-O(N^{-2})$. Periodizing the last nonnegative kernel onto circumference $N$ costs another $O(N^{-2})$ uniformly on the centered interval; its Fourier coefficients are $H(k/N)/N$ by direct integration. Summing over ordered pairs gives $N^{-1}\sum_{ij}|g_N(u_{ij})|\ge T_N-O(N^{-1})$. All coefficients in $H$ are nonnegative, and $H(0)=8, p_0=N$. Subtracting the $N$ self-pairs, then using the exact signed difference, proves (1).

The unconditional constant eight for the full variation cannot be increased for arbitrary spectra using only this argument or even in truth: at even $N$ take $x=2j,\ 2j+7/6$ for $0\le j<N/2$. All within-sublattice cosines equal 1 and all cross cosines vanish. Here $p_k=0$ unless $N/2\mid k$; $p_{3N}=p_{-3N}=0$. In the support of $H$ only $k=0,\pm3N$ could contribute; hence $T_N=8$. In this example replacing $|g_N|$ by the periodization of $\phi\cos^2(3\pi\cdot)$ is equality up to $O(N^{-2})$ per pair, so the full variation is $8+O(N^{-1})$. This is an even-dimensional nonnative sharpness check, not a physical plateau example.

## No stable sub-Heisenberg one-sided certificate on the actual nonstationary carrier

Let $p$ be any real $L$-Lipschitz function on the unit circle in turns. Assume **only at the actual off-label spectral gaps** that $p((x_i-x_j)/N)\ge g_N(u_{ij})$ for $i\ne j$. No majorization or normalization at the diagonal is required. There exist absolute constants $c,C>0$ such that, for every spectrum and all sufficiently large $N$,
\[
 \frac1N\sum_{i\ne j}p((x_i-x_j)/N)\ \ge\ c\frac{N}{1+L}-C.                         \tag{2}
\]
Thus a bounded stable sub-Heisenberg clock majorant with $L=o(N)$ cannot give even an order-one upper bound for the complete signed **off-label** contribution at the native pin, whether or not its actual $V_N$ is bounded. In particular any real trigonometric clock certificate $p=\sum a_k e(k\cdot)$ with $\sum |k a_k|=o(N)$ has this obstruction. This does not forbid large-cancellation short-clock inversion, arbitrary nonlinear functions, or using the true Heisenberg coefficients.

Proof. Divide the unfolded circle into $\lceil N/24\rceil$ equal spatial intervals and bins for the fractional parts $\{3x_j/2\}$ in six intervals of length $1/6$. By Cauchy the number of ordered distinct pairs sharing both bins is at least $N^2/(6\lceil N/24\rceil)-N\ge2N$ for large $N$. Such pairs have $|u|\le24$, $\cos(3\pi u)\ge1/2$. Strict positivity of $\phi$ on that fixed compact interval and the uniform alias bound yield a fixed $0<d<1$ with $g_N(u)\ge d$ there. Thus $p(0)\ge d-24L/N$, *inferred from a distinct pair* even if the native spectrum is simple. If $L\le dN/96$, take $b=dN/(8(1+L))\le N/8$; then $p(u/N)\ge d/2$ for all actual $|u|\le b$.

Partition the circle further into $\lceil 2N/b\rceil$ cells, widths in $[b/3,b/2]$, occupancies $n_j$. Every same-cell ordered distinct pair contributes at least $d/2$. For the exterior $|u|>b$, the negative part of $p$ on actual off-label gaps is at most $C/(1+u^2)$ by its assumed domination and the alias bound (since $|u|\le N/2$). For cells at cyclic index-distance $h$, $|u|\ge (h-1)b/3$. Thus the total exterior negative cost is at most $C b^{-2}\sum n_j^2$: at each offset use $\sum_j n_j n_{j+h}\le\sum_j n_j^2$, apply the exterior restriction for $h\le2$, and sum the convergent $h^{-2}$ tail. If $b$ exceeds a fixed constant the retained coefficient of $\sum n_j^2$ is at least $d/4$. Discard all other near pairs, subtract the $N$ self-pairs from this same-cell lower estimate, and apply $\sum n_j^2\ge N^2/\lceil2N/b\rceil\ge bN/3$. This proves (2) in the stated large-$b$ range. For bounded $b$, or $L>dN/96$, $N/(1+L)$ itself is bounded; the exact off-label lower bound by $V_N-W_N\ge-W_N$ supplies the adjusted absolute constant. In deriving that fallback no $p(0)$ term is subtracted from the hypothesized majorant.

This is a no-go for one-sided *phase-gap* approximations of the exact native spectral carrier. It does not assert that physical short-time data determine or fail to determine $U_N$ by other means, control W6 cross phases, resolve whether the true $V_N\to8/3$, or imply Sine2. These absolute costs concern spectral-gap sums; they are not the integrals of positive and negative raw orbit weights.
