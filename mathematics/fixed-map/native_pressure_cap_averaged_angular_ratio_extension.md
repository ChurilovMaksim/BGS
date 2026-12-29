# Averaged angular extension of the actual centered determinant ratio from the native pressure cap

Keep the original literal physical unitary $U_N$, $\tau=10^{-80}$, zero characteristic, $N=41^n$, with determinant $D_N(z)=\det(I-zU_N)$. Let $a>0$ be fixed, $x=e^{-a/N}$, $r=\sqrt x$. The actual exact center-averaged ratio is
$$
 Z_N(x,T,T')=\int_0^{2\pi}
 \frac{D_N(rT e^{i\theta})}{D_N(r e^{i\theta})}
 \overline{\frac{D_N(r\overline{T'}e^{i\theta})}{D_N(r e^{i\theta})}}
                 \frac{d\theta}{2\pi}.
$$
The bar convention uses $T,T'$ as independent analytic variables. This theorem concerns this original ratio of the unchanged pin; the integral is its existing exact center coefficient selection, not an additional physical sampling or a coupling/twist average.

Write $R_N=N/\log(2N)$. The native actual pressure-prefix bound TRACE632 implies a fixed $C_{\rm cap}$ such that, for large $N$, every angular arc of length $R_N/N=1/\log(2N)$ contains at most $C_{\rm cap}R_N$ eigenangles, counting multiplicity. Indeed take Fejér order comparable to a sufficiently small fixed multiple of the native pressure prefix length $\lfloor\log N/P\rfloor$. Its spectral integral is at most 2 eventually by the exponentially bounded unnormalized native short traces below that length, divided by $N$; its kernel is bounded below by a fixed positive multiple of its order on arcs of inverse-order length. Cover the stated arc by a fixed number of those subarcs. No microscopic pair-count estimate is used.

For each of $T,T'$ define $c=r|T|$, $\phi=\arg T$ (principal angle), $\delta=N|\phi|$; analogously for $T'$. When $r\le c\le1/r$, let $c_*=\min(c,c^{-1})\in[r,1]$ and put
$$
 \Gamma=N^2(r+r^{-1}-c_*-c_*^{-1})\ge0 .
$$
This radial buffering parameter is bounded by a constant depending on $a$; for $c_*=r+u/N$ it is comparable to $a u$ uniformly on the fixed radial corridor. At either endpoint it vanishes.

**Theorem.** There is an explicit $\eta=\eta(a,C_{\rm cap})>0$ such that, independently for $T$ and $T'$, either of the two conditions
$$
 \delta\le\eta\,\frac{\log(2N)}{R_N},
 \qquad\text{or}\qquad
 \delta\le\eta\,\sqrt{\frac{\Gamma\log(2N)}{R_N}}                 \tag{1}
$$
together with $r\le c\le1/r$ ensures the genuine two-variable bound
$$
                |Z_N(x,T,T')|\le e^a(1+O_{a,C_{\rm cap}}((\log(2N))^3N^{-3/8})).
                                                                    \tag{2}
$$
One may take the smaller of the two positive explicit constants in the proof. Thus the raw angular width at the radial endpoints is of order $(\log N)^2/N^2$; at any fixed interior unfolded radial buffer with $\Gamma\asymp_a1$ it is of order $(\log N)/N^{3/2}$. This is an averaged (actual $Z_N$) bound; the pointwise-in-center uniform widths furnished by the same calculation are smaller by logarithmic factors.

These scales are sharp in order under just the coarse arc and exponential pressure-prefix upper guards: an explicit nonnative replicated clock-cluster sequence obeying both those guards can make the same positive ratio diverge if the endpoint scaled angular width is asymptotically larger than $\log M/M$, or the interior scaled width is larger than $\sqrt{\log M/M}$, where $M\asymp N/\log N$. This comparison diagnoses the strength of the coarse inputs; it is not a counterexample to the literal map and it does not preserve the exact native short complex traces.

## 1. Exact center envelope and its two different budgets

First take $c\in[r,1]$. For each eigenphase, let $\theta_i\in[-\pi,\pi]$ be its actual angle relative to the center $e^{i\theta}$, and $y_i=N\theta_i$. Put $Q_r(\theta_i)=r+r^{-1}-2\cos\theta_i$ and $\gamma=\Gamma/N^2$. Elementary algebra gives the exact squared factor identity
$$
 \frac{|1-c e^{i(\theta_i+\phi)}|^2}{|1-r e^{i\theta_i}|^2}
 =\frac cr\left(1+z_i\right),\qquad
 z_i=\frac{2(\cos\theta_i-\cos(\theta_i+\phi))-\gamma}{Q_r(\theta_i)} .
$$
It remains valid at a numerator zero. Since $1+z_i\ge0$, the entire numerator/denominator modulus square is at most $(c/r)^N\exp E$ for $E=\sum_i(z_i)_+$. For $N$ sufficiently large depending on $a$, $1-r\ge a/(4N)$ and
$$
 N^2Q_r(\theta_i) \ge a^2/16+4y_i^2/\pi^2
                         \ge u_a(1+y_i^2),\quad
 u_a=\min(a^2/16,4/\pi^2)>0 .
$$
The sine addition inequality gives $2|\cos\theta_i-\cos(\theta_i+\phi)|\le2|\phi||\theta_i|+\phi^2$. When $\delta\le1$, this proves the endpoint envelope, also valid throughout the radial corridor,
$$
 (z_i)_+\le \frac{2\delta|y_i|+\delta^2}{u_a(1+y_i^2)}
             \le A_a\frac{\delta}{1+|y_i|},\qquad A_a=6/u_a .    \tag{3}
$$

For each center, the cap controls at most $3C_{\rm cap}R_N$ labels in $|y|\le R_N$ and at most $C_{\rm cap}R_N$ labels in each of the two signed annular intervals of length $R_N$. There are at most $K_N=\lceil\pi\log(2N)\rceil$ intervals on either side. Summing (3),
$$
 E_{\max}\le A_a C_{\rm cap}\delta\{3R_N+2(1+\log K_N)\}
            \le5 A_a C_{\rm cap}\delta R_N                         \tag{4}
$$
for large $N$. More important for the actual **averaged** ratio, each individual $y_i=N\arg(\lambda_i e^{i\theta})$ is uniform on the interval of length $2\pi N$ under this very same center integral. Integrating (3) and summing $N$ labels gives
$$
           \int E\,\frac{d\theta}{2\pi}
              \le \frac{A_a\delta}{\pi}\log(1+\pi N)
              \le 2 A_a\delta\log(2N).                            \tag{5}
$$
No randomness of relative eigenphases enters (4) or (5).

For the buffered case $\Gamma>0,\ \delta^2\le\Gamma/2$, positive excess requires $2\delta |y|+\delta^2>\Gamma$, so $|y|>\Gamma/(4\delta)\ge\delta/2$ if $\delta>0$. Using the denominator lower by $4y^2/\pi^2$ and $\delta^2\le2\delta|y|$ on this support gives
$$
            (z_i)_+\le \pi^2\delta/|y_i|
                         \le4\pi^2\delta^2/\Gamma .
$$
When $\delta=0$ the excess is identically zero. Splitting near and far cells as above,
$$
       E_{\max}\le 12\pi^2 C_{\rm cap}R_N\delta^2/\Gamma
                   +2\pi^2 C_{\rm cap}\delta(1+\log K_N).        \tag{6}
$$
The integrated bound (5) still applies. Also $\Gamma\le a^2/2$ at large $N$, directly from the hyperbolic cosine of $a/(2N)$. The buffer comparability follows by integrating $t^{-2}-1$ from $r$ to $c_*$, which lies between constant multiples of $1-t$ for large $N$.

## 2. Integrate the exponent and obtain the independent two-variable domain

For the first line of (1), choose $\eta\le(40 A_a C_{\rm cap})^{-1}$. Then (4) gives $E_{\max}\le \log(2N)/8$, while (5) is $O_{a,C_{\rm cap}}((\log(2N))^3/N)$. Since $e^E-1\le E e^{E_{\max}}$, integration gives $O((\log(2N))^3N^{-7/8})$ for the mean excess of $e^E$ over one.

For the second line of (1), choose $\eta\le(192\pi^2 C_{\rm cap})^{-1/2}$. At large $N$, either $\Gamma=0,\delta=0$, or $\delta^2\le\Gamma/2$ and (6)'s first term is at most $\log(2N)/16$. Its second term is $o(1)$, since $\Gamma$ is bounded and $\delta=O_a(\log(2N)/\sqrt N)$, so again $E_{\max}\le\log(2N)/8$. The mean (5) is $O((\log(2N))^2/\sqrt N)$. The same exponential integration yields $O((\log(2N))^2N^{-3/8})$. In both cases $\delta\le1$ eventually. This is where the extra logarithmic angular width over the pointwise estimate comes from: a large exponent at some centers is paid against its small integrated mass.

For $r\le c\le1$, the radial factor $(c/r)^N\le e^{a/2}$. When $1<c\le1/r$, use the exact finite self-inversive modulus
$$
                 |D_N(c e^{i\vartheta})|
                          =c^N|D_N(c^{-1}e^{i\vartheta})|
$$
before applying the analysis with $c_*=c^{-1}$. The combined squared radial factor $c^{2N}(1/(cr))^N=(c/r)^N\le e^a$. This yields the common upper (2) for the positive paired ratio $Z_N(x,T,\overline T)$. For independent $T,T'$ use Cauchy--Schwarz in the exact center integral between the two numerator ratio functions, each satisfying its own domain condition. Conjugating one has no effect on the angular magnitude or buffer. This proves (2) on the stated independent two-variable region.

There is also a full but narrower complex polydisk around the exact evaluation point $T=T'=1$. If $c=r+v/N<r$ with $|v|\le1$, the same factor formula has a negative radial buffer whose scaled magnitude is at most $C_a |v|$, by the mean value theorem on $r-1/N\le c\le r$. Thus (3) holds with a larger $A_a$ and $\delta+|v|$ in place of $\delta$; the radial factor is now at most one. Repeating (4),(5) shows a uniform bound when $\delta+|v|\le c_a\log(2N)/R_N$. Together with the endpoint right-side estimate, this includes a complex disk about $T=1$ of radius $c_{a,C_{\rm cap}}(\log(2N))^2/N^2$ in each variable. It is still much smaller than the Planck radius $1/N$ required for a useful Cauchy bound on the $N$-clock form factor. For example its direct mixed derivative bound is of order $N^4/(\log N)^4$, weaker than the known pressure-based order $N^3/\log N$ on the positive Abel statistic. The interior enlarged region does not provide a larger disk at the endpoint.

## 3. Sharp coarse-input obstruction for the angular scales (nonnative only)

This is the existing root-of-unity replication comparison device specialized to the ratio. Choose $L=41^j\asymp\log N$ dividing $N=41^n$, large enough that $A^L\ge N$ for a fixed $A>1$ in the native coarse trace guard. Put $M=N/L$ and take all $L$-th roots of unity with multiplicity $M$ each. Its determinant is exactly $D_N(z)=(1-z^L)^M$; every nonzero power trace either vanishes or has modulus $N$ at a multiple of $L$, hence obeys $|p_m|\le A^m$ for $m\ge1$. Every arc of width $1/\log(2N)$ contains $O(1)$ of the $L$ sites, giving the same cap $O(N/\log N)$. This intentionally does not match the nonzero actual first trace.

For $c=e^{-b/N}$, $0\le b\le a/2$, and $\phi=\delta/N$ with $\delta>0$, its exact positive ratio is
$$
 Z_N(x,T,\overline T)=\frac1{2\pi}\int_0^{2\pi}
 \left|\frac{1-c' e^{i(\theta'+\delta/M)}}{1-r'e^{i\theta'}}\right|^{2M}\,d\theta',
 \qquad c'=e^{-b/M},\ r'=e^{-a/(2M)} ,
$$
using $\theta'=L\theta$ and periodicity; $T=(c/r)e^{i\phi}$. The base $M$-scale factor formula from Section 1 applies with $M^2\gamma'\to G_*=a^2/4-b^2$.

If $b<a/2$ is fixed, $G_*>0$. Take $\delta=\delta_N\to0$ with $M\delta^2/\log M\to\infty$, and $\theta'=y/M$ on $K/\delta\le y\le2K/\delta$, where $K>0$ is sufficiently large depending on $a,b$. Then $y/M=o(1)$ uniformly. The exact sine product identity for the cosine difference gives
$$
 2M^2\{\cos(y/M)-\cos((y+\delta)/M)\}
 =4M^2\sin((y+\delta/2)/M)\sin(\delta/(2M))
 \ge (8/\pi^2)K,
$$
by the small-positive-angle chord bound. Choose $K$ so large that subtracting $M^2\gamma'$ leaves a fixed positive constant. The denominator $M^2 Q_{r'}(y/M)\le C_a+y^2\le C_{a,b}\delta^{-2}$, hence the squared factor ratio is at least $1+c_{a,b}\delta^2$, because $c'/r'\ge1$. Integrating this interval gives
$$
        Z_N\ge\frac{c_{a,b}}{M\delta}\exp(c'_{a,b} M\delta^2)
                                      \longrightarrow\infty .
$$
Similarly at the endpoint $b=a/2$, $\gamma'=0$. For $\delta\to0$ with $M\delta/\log M\to\infty$, choose $y\in[a/2,a]$, so the scaled angular numerator is bounded below by $c_a\delta$ and its denominator above by a fixed constant. The squared factor is at least $1+c_a\delta$; the interval in $\theta'$ has length $a/(2M)$. Thus $Z_N\ge(c_a/M)\exp(c'_a M\delta)\to\infty$. These establish the interior and endpoint sharp scales in the sense stated. The same lower bounds hold with sufficiently small distinct perturbations of the repeated roots at each dimension, by continuity on the indicated compact integration arcs (the denominator has no zero for $r'<1$), if one wants simple comparison spectra. This does not turn them into the literal fixed map.

The actual uniform complex extension (2) exploits native coarse pressure and the exact physical center average, but still does not reach a dimension-independent scaled angular neighborhood at the endpoint. The comparison precisely diagnoses the insufficiency of those coarse inputs for an extension of that size. The complete lower secular channel, actual Abel directional deficit, canonical form factor and Sine law remain unresolved by this estimate.
