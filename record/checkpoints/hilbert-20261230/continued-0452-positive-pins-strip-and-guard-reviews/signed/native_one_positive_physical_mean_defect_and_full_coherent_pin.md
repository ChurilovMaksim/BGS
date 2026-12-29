# A single positive physical benchmark pins the full canonical energy and its coherent coupling response

Use the actual fixed generator, native tower, $\tau=10^{-80}$, and normalized one-clock amplitudes $q_m(h)=N^{-1}\operatorname{Tr}[(e^{ihA_N/N}U_N)^m]$, $x=m/N\in[5/4,b],\ b=7/4$, $V_N(h)=\sum_m w(x)|q_m(h)|^2$. A real $h$ changes **only** the physical strength by $h/N^2$. Take one fixed $a>0$ and throughout the one actual probability density $p_a(h)=2a^3/[\pi(a^2+h^2)^2]$. No shrinking of $a$ is needed. There are no independent phases per row, date, eigenvalue or tensor copy.

Let $X_N$ be uniform on the unfolded circle of length $N$, the **same origin** at every $h$. With eigenangles in turns let $\Xi_{N,h}=\sum_{j,k}\delta_{N\theta_j(h)-X_N+kN}$. Set $\phi(y)=e^{3\pi i y}\operatorname{sinc}^2(\pi y/4)$, $\widehat\phi=\sqrt w$ with the $2\pi$ convention, and $Z_N(h)=\Xi_{N,h}(\phi)$. For complex $z$ define its finite Hilbert-space continuation by
\[
 Z_N(z)=\sum_{m\ge1}\sqrt{w(m/N)}\,q_m(z)e^{-2\pi i m X_N/N},\qquad
 \|Z_N(h)\|_{L^2(X_N)}^2=V_N(h).
\]
For real $h$ these definitions agree by Fourier periodization. This is the actual full-band vector in the orthonormal clock basis, not an ensemble covariance estimator.

**One-window defect bound.** Suppose the law of the *one complex variable* $Z_N(h)$ with independently selected $h\sim p_a$ and the single uniform origin converges in distribution to $Z$. Alternatively it suffices to suppose the corresponding averaged **whole point-process law** converges weakly to a stationary law $\nu$; then set $Z=\nu(\phi)$ in distribution, meaning the integral of $\phi$ against a sample from $\nu$. Let
\[
 A=\limsup_N\int_{\mathbb R}V_N(h)p_a(h)\,dh<\infty,\qquad E=\mathbb E|Z|^2.
\]
Then $E\le A$. Write $W_{1/4}=\operatorname{diam}\{u:J(u)\le\Lambda/4\}$ for the separate-shore energy-deficit set of the physical pressure companion. For **every** bounded sequence $s_N\to s$ of real physical offsets,
\[
 E\ \le\ \liminf_N V_N(s_N)\ \le\ \limsup_N V_N(s_N)
 \ \le\ E+K_a(s,bW_{1/4})[A-E],                                      \tag{1}
\]
\[
 K_a(s,W)=1+\frac{s^2}{a^2}+\frac{(a^2+s^2)^2}{4a^3}\,W.             \tag{2}
\]
The right quantity is a fixed, explicit *linear multiplier of the excess above the limiting pulse energy*, not a multiplier of the whole already positive energy. Replacing $bW_{1/4}$ by a full frequency interval containing every one-shore amplitude and zero gives a version needing no pressure cut. At $s=0$ the multiplier simplifies to $1+abW_{1/4}/4$. Formula (2) is exact for evaluation over unrestricted dense band frequencies; (1) is an upper bound, not a sharpness statement for native defects.

**Saturation and coherence.** If the single positive physical ceiling $A\le E$ holds, then the actual deterministic energy converges to $E$ locally uniformly in real $h$. Substantially more is true: for any compact $K\subset\mathbb C$,
\[
 \sup_{z,z'\in K}\|Z_N(z)-Z_N(z')\|_{L^2(X_N)}\to0,\qquad
 \sup_{z\in K}\|\partial_z^j Z_N(z)\|_{L^2(X_N)}\to0\quad(j\ge1).
                                                                    \tag{3}
\]
In particular the entire reflected analytic canonical energy
$\sum_m w(x)q_m(z)\overline{q_m(\bar z)}$ tends locally uniformly to $E$ and its positive-order derivatives vanish. On the real line the first statement measures the sum of the **squared differences of the complex weighted clock traces** at two actual couplings, not just equality of their two scalar squared norms. The norms in (3) have the original canonical normalization, not $N/\log N$.

Thus if the one $p_a$-averaged physical common-origin point-process benchmark tends weakly to Sine$_2$ and $\limsup\int p_a V_N\le8/3$, then the unchanged literal spectrum has weak Sine$_2$, $V_N(0)\to8/3$, the signed complementary subtotal tends to $-4/3$ when the known direct subtotal tends to four, and (3) holds. **No fourth moment, count uniform integrability, or convergence rate of either benchmark is assumed.** Only canonical convergence/response, not full point-process universality, follows if one assumes only the scalar pulse law. Neither of the two physical benchmarks is established by this theorem.

## Why the positive benchmark weak law transfers to each nearby literal coupling

On every fixed real compact, choose continuous piecewise analytic eigenphase branches through possible crossings. The physical eigenphase-transport and path-tightness proofs TRACE416/420 give the fixed-generator RMS velocity at this scale. Explicitly off branch junctions, the unfolded positions $y_j(h)=N\theta_j(h)$ satisfy $y'_j=(2\pi)^{-1}\langle\psi_j,A_N\psi_j\rangle$. This also follows from the actual physical current note `native_full_physical_canonical_current_and_symmetric_coupling_stability.md`: for $T=\lfloor\kappa\log N\rfloor$, the empirical mean square of those diagonal expectations is at most $(\sigma_g^2+o(1))/T$, uniformly on fixed real compacts; the estimate holds in any eigenbasis at fixed strength. Cauchy in the labels and integration give
\[
 N^{-1}\sum_j|y_j(s)-y_j(t)|\le C|s-t|/\sqrt T .
\]
For any $f\in W^{1,1}(\mathbb R)$ with a continuous representative and absolutely summable periodization as here, integration over the shared uniform origin and all periodic images gives
\[
 \mathbb E_{X_N}|\Xi_{N,s}(f)-\Xi_{N,t}(f)|
    \le N^{-1}\sum_j |y_j(s)-y_j(t)|\,\|f'\|_1 .                       \tag{4}
\]
Indeed $\|f(\cdot+d)-f\|_1\le |d|\|f'\|_1$. In particular this holds for smooth compact point tests and for $f=\phi$, since $\phi,\phi'\in L^1$. Also $\mathbb E_{X_N}|Z_N(h)|\le\|\phi\|_1$ at **any real strength**, independently of the size of $h$.

Hence the bounded-Lipschitz distance for the pulse between any bounded moving $s_N$ and the $p_a$-averaged pulse tends to zero (cut the tight $h$ tail first). For point processes, use finitely many compact smooth tests in a bounded metric for the vague topology, then truncate its summable remainder. This gives the analogous weak-law transfer for the entire process, without invoking ergodicity of the limiting stationary law. If starting with process convergence, approximate $\phi$ in $L^1$ by smooth compact cutoffs. The finite-origin processes have intensity one and any weak stationary limit has intensity at most one by lower semicontinuity of nonnegative compact integrals, giving the same uniform tail approximation at the limit. Weak convergence and bounded truncations of the square give $\liminf V_N(s_N)\ge E$. Under the averaged law the same truncation gives $E\le A$. For Sine$_2$, the established pulse Parseval/structure-factor computation in `positive_canonical_pin.md` gives $\mathbb E|Z|^2=\int w=8/3$ (all Fourier frequencies exceed one). No point-count upper moments enter these arguments.

## Exact shifted evaluation and removal of the shared bulk pulse

The Fourier/Sobolev calculation in the companion `native_positive_physical_coupling_windows_and_signed_canonical_pin.md` identifies the $L^2(p_a)$ representer norm of evaluation on an interval of frequencies $[u_-,u_+]$ with the minimum of
\[
 \frac1{4a^3}\int_{\mathbb R}\bigl(|H''|^2+2a^2|H'|^2+a^4|H|^2\bigr)\,du
\]
over extensions of the desired frequency values. For real evaluation at $s$ they are $H(u)=e^{isu}$ (opposite Fourier sign gives the same norm). Keep these values on the interval. On either exterior half-line at distance $r$ from endpoint $u_0$ use $e^{isu_0} e^{-ar}[1+(a\pm is)r]$, with the plus sign on the right, matching both value and first derivative. The exterior differential equation $(\partial_u^2-a^2)^2H=0$ and zero boundary jets of variations prove least energy. The interior contributes $W(a^2+s^2)^2/(4a^3)$. The two exterior halves together contribute $1+s^2/a^2$: after stripping their unit phases their real and imaginary parts are $(1+a r)e^{-ar}$ and $\pm s r e^{-ar}$. On the full line the first even kernel has squared norm one. The odd extension $u e^{-a|u|}$ is the first derivative evaluation representer divided by $a^2$, of squared norm $1/a^2$ (or integrate the elementary half-line energy directly). This proves (2) for $W>0$ and the resulting upper bound also covers a singleton. The same scalar inequality holds for finite Hilbert-valued amplitudes, by an orthonormal expansion. For $z$ in a fixed complex compact a smooth extension of $e^{izu}$ multiplied by a fixed cutoff equal to one on the full bounded physical frequency interval provides a uniform finite evaluation constant; its value need not be sharp.

To gain **excess** rather than total energy, work on the same origin space at all strengths. Choose continuous $0\le\chi_M\le1$ equal to one on $|v|\le M$, zero on $|v|\ge2M$ and increasing pointwise to one, and put $Y_{N,M}=Z_N(0)\chi_M(Z_N(0))$. This bounded random variable is independent of the *parameter* $h$, not independent of $Z_N(h)$. Define
\[
 B_M=\mathbb E\{[2\chi_M(Z)-\chi_M(Z)^2]|Z|^2\}\ \uparrow E .
\]
Weak convergence of $Z_N(0)$ applies to its bounded continuous truncated products. By (4) and boundedness of $Y_{N,M}$ the real cross term $\mathbb E_X Z_N(s_N)\overline{Y_{N,M}}$ differs by $o_M(1)$ from the one at zero. Its $p_a$ average does also: first truncate $h$ to a compact, then use $2M\|\phi\|_1$ for either term at any real $h$. Expanding the genuine square therefore gives
\[
 \|Z_N(s_N)-Y_{N,M}\|^2=V_N(s_N)-B_M+o_M(1),\qquad
 \int\|Z_N(h)-Y_{N,M}\|^2 p_a(h)\,dh
       =\int V_N(h)p_a(h)\,dh-B_M+o_M(1).                               \tag{5}
\]
Here and below $o_M(1)$ tends to zero as $N\to\infty$ at **fixed** $M$. This subtraction uses a common origin, not marginal couplings independently regenerated across dates or strengths.

The separate-shore cutoff proof in the companion gives, for fixed $\eta>0$, retained amplitudes supported in an interval of single-shore means of length at most $W_{1/4}+\eta$, containing zero. Indeed $J(0)=0$ and the cutoff is one near the entire sublevel. At clock $x$ true frequencies are multiplied by $x$, so their union together with zero is in an interval of length $b(W_{1/4}+\eta)$ (endpoints of opposite sign). Its discarded Hilbert amplitude is power-small in norm both at every fixed compact real strength and in $L^2(p_a;L^2(X_N))$. This uses the strict one-shore entropy cost $>\Lambda/4$ after fixing the support margin, and the $O(H^{-3})$ tail against the global $O(N)$ squared-norm budget; no cancellation across distant clocks is presumed. Subtracting $Y_{N,M}$ adds only frequency zero. Apply the shifted one-window evaluation estimate to this **filtered, bulk-subtracted vector**, take square roots and add back the small residual by the triangle inequality. The right integral is bounded at fixed $M$, so subsequent squaring changes the right side by $o_M(1)$. Equations (2),(5), continuity in $s$, then $N\to\infty$, $M\to\infty$, and $\eta\downarrow0$ give (1).

For (3) no spectral cutoff is even required. The full finite-frequency vectors $Z_N(z)-Y_{N,M}$ all have frequencies in a common compact physical interval, since $\sup_N\|A_N\|<\infty$ and $x\le b$. The uniform complex evaluation inequality and (5) imply
\[
 \limsup_N\sup_{z\in K}\|Z_N(z)-Y_{N,M}\|^2
       \le C_{a,K}[A-B_M].
\]
If $A=E$ let $M\to\infty$ after taking the limsup. Triangle comparison at any two complex points proves the first assertion. Hilbert-valued Cauchy on a larger compact gives every positive derivative in the second assertion. The reflected scalar follows by Cauchy--Schwarz and its real pin from (1). All-order coherent response is thus pinned on the physical $N^{-2}$ parameter scale, not a conclusion about macroscopic shifts or a new estimate of either benchmark. Earlier rank-one Clark pinning concerned a different perturbation and used a special phase isometry; here the actual noncommuting generator, the true one-window mean, common-origin RMS transport, and shared-bulk subtraction are essential.
