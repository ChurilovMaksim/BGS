# No isolated exponential sites: a quantitative complex long-trace bound by localizing the positive Fourier kernel

Use the unchanged W6 Heisenberg band, notation $T,C,A,\mu,d,l,J,s,M_N$ and exact fluctuation theorem of `native_global_band_single_probe_fluctuation_classification.md` (762e7cdf). In particular $M=M_N$ is maximum occupancy in an arc of length $1/N$, $s$ is the **unnormalized** standard deviation numerator (2), and $M=o(N)$; on the actual tower $M\le C N/\log N$ by FM-007. No pair tightness or estimate for $V_N$ at its target scale is assumed. The proof here is deterministic.

**Theorem.** Uniformly in every circle center, including centers not in the spectrum,
\[
 \sup_{\theta\in\mathbb R/\mathbb Z}
 \frac{\left|\sum_m v_m\operatorname{Tr}(U^m)e^{-2\pi i m\theta}\right|}{s}
 \ \le\ C\{(M/N)^{1/4}+N^{-1/10}\}.                                  \tag{1}
\]
The **full complex** scalar waveform appears despite the real Gram matrix used by the band measurement. In particular $\|l\|_\infty/s\to0$ automatically for this positive Fourier band; on the prescribed map the right side is $O((\log N)^{-1/4})$. There are no heavy site variables to retain in the Gaussian replacement of the earlier classification. At large $N$ the full standardized band law is asymptotically that of
\[
          W=(l^Tg+2d\,\mathbf1^T h+g^TJg)/s,                          \tag{2}
\]
with $g,h$ independent standard real Gaussian vectors. For Haar probes the error of each fixed characteristic function is $O_t((M/N)^{1/4}+N^{-1/10})$. For the actual short balanced design the characteristic-function difference tends to zero (no uniform increasing-order estimate, and no rate from moment determinacy is asserted there). Consequently its non-Gaussian modes come from the quadratic spectrum and its accompanying Gaussian linear coordinates. An exponential *law* can of course arise as the sum of two equal centered Gaussian squares: what is excluded is a noninfinitesimal individual original Dirichlet site. The remaining normality condition is $\|J\|_{\rm op}/s\to0$; the companion short-arc Rayleigh criterion identifies its scalar occupancy equivalent. This estimate does not give the value $8/3$ or bound $V_N$ independently of $s$.

## Deterministic localization

Unfold the phases to $x_i=N\theta_i$ on a circle of circumference $N$, with circle distance $|\cdot|_N$. Let
\[
 K(x,y)=T^{-1}\sum_m v_m e^{2\pi i m(y-x)/N},\quad
 F(x)=\sum_j K(x,x_j),\quad P=A/T,\quad S=s/T,\quad B=\#\{(i,j):|x_i-x_j|_N\le1\}.
\]
Then $K$ is Hermitian positive semidefinite with $K(x,x)=1$, $|K(x,y)|\le C/(1+|x-y|_N)^2$ by finite second differences of the W6 weight, and $\Re K(x_i,x_j)=C_{ij}/T$. The proof will use positivity of the **complex** $K$ and row information only on $\Re F(x_i)$. A fixed displacement shell of width one contains at most $C B$ ordered pairs by cyclic bin-shift Cauchy. It follows that $0\le P\le C B$, while trivially $B\le C N M$ and $B\ge M^2$.

We also need $B\le C S^2$ and $S\gtrsim\sqrt N$. Since $\mu/T=o(1)$ and $d/T\to1$ (previous theorem), the diagonal term $4N(d/T)^2$ gives the latter. For a fixed sufficiently small $c>0$, all separations $\le c$ have $\Re K\ge1/2$ by the actual compact positive band. On off-diagonal such pairs the contribution $(J_{ij}/T)^2$ is bounded below by a positive constant. The number of all pairs within $c$ controls $B$ up to a constant: use $\lceil N/c\rceil$ bins of length at most $c$ and bin-shift Cauchy for the bounded number of shifts covering width one. The diagonal is already controlled. This proves $B\le C S^2$. By the definition of $l$,
\[
          \big\|(\Re F(x_j)-P/N)_j\big\|_2\le S/2 .                \tag{3}
\]
In particular $P/(NS)\le C\sqrt B/N\le C\sqrt{M/N}$.

Fix **arbitrary** $x$ and $2\le R\le N/4$. Choose a real cutoff $0\le h_j=h(x_j)\le1$ equal to one for $|x_j-x|_N\le R/2$, zero at distances $\ge R$, and with Lipschitz constant $2/R$. The number $n_h$ of labels within its supporting arc is bounded by both $C R M$ and $C\sqrt{R B}$: there are $O(R)$ unit bins, their squared occupancies sum to at most $B$, and Cauchy gives the latter bound. The discarded part of the one-center field satisfies
\[
 |F(x)-\textstyle\sum_j h_j K(x,x_j)|\le C M/R,
\]
using the summable tail and at most $C M$ points per unit radial shell. In units $S$ this is $O(1/R)$ since $M^2\le B\le C S^2$.

Let $E_h=\sum_{j,k}h_j K(x_j,x_k)h_k\ge0$. Including $x$ as an extra point in the PSD kernel gives $|\sum_j h_jK(x,x_j)|^2\le E_h$ by Cauchy. Since $h$ is real, the following localization identity is exact:
\[
 E_h=\sum_j h_j^2\Re F(x_j)
      -\tfrac12\sum_{j,k}(h_j-h_k)^2\Re K(x_j,x_k).                  \tag{4}
\]
Indeed expand the square and symmetrize the first two terms. The absolute second sum is $O(B/R)$: in a displacement shell $r\le|x_j-x_k|_N<r+1$ use $C B$ pairs, $C/(1+r)^2$ for the kernel, and $C\min(1,(r+1)^2/R^2)$ for the squared cutoff difference. Summing below and above $R$ gives the claimed factor. The first sum is at most $(P/N)n_h+(S/2)\sqrt{n_h}$ by (3). Therefore, using the two separate bounds on $n_h$ for the two terms,
\[
 \frac{E_h}{S^2}\le C\left\{ R\frac MN +\left(\frac RN\right)^{1/4}+\frac1R\right\}. \tag{5}
\]
For the middle term, $\sqrt{n_h}/S\le C R^{1/4} B^{1/4}/S\le C R^{1/4}/\sqrt S\le C(R/N)^{1/4}$. Set $R=\min((N/M)^{1/2},N^{1/5})$, valid for all sufficiently large $N$ under (1)'s hypotheses. Both positive powers in (5) are at most $1/R$. Cauchy and the discarded tail give $\sup_x|F(x)|/S\le C/\sqrt R$, which is (1). Combining it with the bound on $P/(NS)$ proves the site bound. In fact (5)'s middle term can be kept as $C R^{1/4}/\sqrt S$, but no optimal exponent is claimed.

## Consequence for the unchanged native band

In the blockwise normal replacement proof of the classification theorem, keep **all** sites in the light set. The largest normalized quadratic row influence is $O(M/N+1/N)$, by (6) there, and the maximum normalized linear coordinate is bounded by (1) and the displayed mean estimate. The sum of normalized site variances is at most two. The characteristic-function Taylor comparison thus costs $C_t((M/N)^{1/4}+N^{-1/10})$; the independent Gamma normalization has smaller $O(N^{-1/2})$ error. This gives (2) for Haar. Uniform high fixed moments and the fixed-neighborhood exponential integrability of its Gaussian quadratic comparator transfer the same weak asymptotic along every subsequence to the actual design, exactly as in the precursor. The convergence can be stated in the bounded-Lipschitz metric, since otherwise a tight offending subsequence would have a further common weak limit. The site bound did not follow merely from the coarse short-arc upper bound: extracting it for the complete complex waveform used the PSD real-part localization (4). It is stronger than replacing a possibly macroscopic exponential site by two statistically equivalent Gaussian squares after taking a scalar limit.
