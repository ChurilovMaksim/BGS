# A uniform equation of state for long microscopic Dyson times, with an exact one-scale density test and native signed deficit

Let \(P_t\) be normalized full circular unitary heat, \(\mathbb E B_t=e^{-t/2}I\), with one deterministic initial \(U\) of dimension \(N\ge2\) in the exact Green identity (in particular every odd native dimension). Write \(p_m=\mathrm {Tr}\,U^m\) and use a real Lipschitz test \(w\) zero-extended from a fixed \([a,b]\subset(0,\infty)\). Set
\[
 V_N(\theta;w)=N^{-2}\sum_{p\ge1}w(u)P_{\theta/N}|p_p|^2(U),\quad
 H_N(w)=N^{-1}\sum_{p\ge1}w(u)\min(u,1),\qquad u=p/N .
\]
The Brownian time \(\theta/N\) is the same at every clock. Unfold the **initial** eigenpoints at one uniform origin \(X\) on the circle of length \(N\), using the periodic lift to a measure \(\Xi_N\) on the line. Multiplicities are allowed. Its spatial first intensity is exactly one. Define the actual mesoscopic density, with no independent resampling,
\[
 c_r(x)=\frac{2r}{r^2+4\pi^2 x^2},\qquad R_r(\Xi_N)=\int c_r(x)d\Xi_N(x),\qquad
 G_N(\theta;w)=\frac1N\sum_{p\ge1}w(u)\,\mathbb E_X\min(u,R_{\theta u/2}(\Xi_N)).
\]
Here \(c_r\) has mass one, \(c_r*c_s=c_{r+s}\), \(\mathbb E_X R_r=1\). This formula uses the literal starting spectrum at just one Cauchy scale per clock, not the heated eigenvectors or an assumed point-process limit.

**Uniform equation of state.** As \(\theta\to\infty\), uniformly over every \(N,U\),
\[
                 |V_N(\theta;w)-G_N(\theta;w)|
                     \le C_w (1+\log\theta)^{-1/10}.                         \tag{1}
\]
For \(w\ge0\), \(G_N(\theta;w)\) is nondecreasing in \(\theta\), between zero and \(H_N(w)\). In particular for every \(\theta_2\ge\theta_1\) sufficiently large the *complete* physical second response satisfies
\[
 V_N(\theta_2;w)\ge V_N(\theta_1;w)-2 C_w(1+\log\theta_1)^{-1/10}.           \tag{2}
\]
There is no assertion of exact monotonicity of the original unsmoothed or finite-age heat observable. Unlike an iterated-limit identity, (1) applies to arbitrary schedules \(\theta=\theta_N\to\infty\), no condition on \(\theta_N/N\) or any initial weak limit.

## 1. Bounded Laplace transfer at finite dimension

The exact Green/conditional first-mean identity and common-time Stieltjes theorem split \(V_N=Q_N+S_N\). Here \(|Q_N|\le C_w(1+\log\theta)^{-1/10}\) uniformly and
\[
 S_N=N^{-1}\sum_{p\ge1}w(u)\int\min(u,v)d\nu_{N,\beta/2}(v),\qquad \beta=\theta u,
\]
where \(\nu_{N,\beta/2}=\sum_k|\beta_k(\beta/2)|^2\delta_{k/N}\) is the nonnegative mass-one coefficient measure of the true normalized Blaschke determinant. Its exact *symmetric* Laplace transform for \(0<A<\beta\) is
\[
 \int e^{-Av}d\nu_{N,\beta/2}(v)
 =\mathbb E_X \exp\left[-\int_{(\beta-A)/2}^{(\beta+A)/2}R_r(\Xi_N)\,dr\right].              \tag{3}
\]
This is TRACE2502 §2, equation (4) and its real-space identity (5), using symmetry; the determinant normalization \(e^{-\min(A,\beta)}\) is already in the Cauchy constant mode, not a second factor. Since \(\|\partial_r c_r\|_{L^1(\mathbb R)}\le C/r\) by scaling, stationarity and exact first intensity imply
\[
 \mathbb E_X|R_r-R_s|\le\|c_r-c_s\|_1\le C |r-s|/\min(r,s).
\]
Using \(1\)-Lipschitz continuity of \(e^{-v}\) on \(v\ge0\), for each \(A\le\beta/2\) we obtain
\[
 \left|\int e^{-Av}d\nu_{N,\beta/2}-\mathbb E_X e^{-A R_{\beta/2}}\right|
                   \le CA^2/\beta.                                         \tag{4}
\]
No second moment of the density, positive lower density, or preservation of first moments in limits is used.

On \(z\in[0,1]\) let \(f_u(z)=\min(u,-\log z)\), extended at zero by \(u\). Uniformly for \(a\le u\le b\), \(\|f_u\|_\infty\le b\) and this function is \(e^b\)-Lipschitz. Its degree-\(L\) Bernstein polynomial has uniform error at most \(e^b/(2\sqrt L)\) by binomial variance, and its sum of absolute power coefficients is at most \(b3^L\), by expanding \(\sum_j f_u(j/L){L\choose j}z^j(1-z)^{L-j}\). The constant moments coincide; apply (4) at integers \(1,\ldots,L\le\beta/2\). Thus the error between \(\int\min(u,v)d\nu_{N,\beta/2}\) and \(\mathbb E_X\min(u,R_{\beta/2})\) is at most \(C_b(L^{-1/2}+3^L L^2/\beta)\). Taking \(L=\lfloor\log\beta/(3\log3)\rfloor\) for large \(\beta\) bounds it by \(C_b(1+\log\beta)^{-1/2}\). The number of tested clocks divided by \(N\) is uniformly bounded and \(\beta\in[a\theta,b\theta]\); adding the already proved common-time \(Q_N\) bound proves (1).

Spatial convolution by the extra Cauchy width is a positive mass-one averaging operator on the single origin \(X\); the periodic lift lets us use the line kernel without boundary effects. The map \(z\mapsto\min(u,z)\) is concave. Jensen and invariance of \(X\) under translations prove monotonicity of each clipped-density mean; Jensen with \(\mathbb E R_r=1\) gives the upper \(H_N\). This proves (2).

## 2. One-scale characterization of all long-age pair bands

Fix arbitrary \(N_j\to\infty\), \(\theta_j\to\infty\), and deterministic initial matrices. A single nonnegative \(w_*\) bounded below on some neighborhood of \(u=1\) is sufficient. The following are equivalent:
1. \(V_{N_j}(\theta_j;w_*)-H_{N_j}(w_*)\to0\);
2. the **unheated** density satisfies \(\mathbb E|R_{\theta_j/2}(\Xi_{N_j})-1|\to0\);
3. \(V_{N_j}(\theta_j;w)-H_{N_j}(w)\to0\) for every fixed compactly supported Lipschitz band \(w\) on \((0,\infty)\).

For necessity let \(d(u)=\min(u,1)-\mathbb E\min(u,R_{\theta u/2})\ge0\). On a fixed compact interval of positive \(u\) it has Lipschitz constant bounded independently of \(\theta,N\): use Lipschitz continuity of the minimum and the preceding \(L^1\) height estimate. In particular \(d(1)=\tfrac12\mathbb E|R_{\theta/2}-1|\), by \(\mathbb E R_{\theta/2}=1\). The Riemann sum for \(w_* d\) differs from its integral by \(O_{w_*}(1/N)\). If \(w_*\ge c>0\) on \([1-\eta,1+\eta]\), the Lipschitz bound supplies area at least \(c'_{w_*}d(1)^2\) underneath \(w_*d\): \(d(1)\le1\), and an interval on either side of length \(\min(\eta,d(1)/(2\,\mathrm{Lip}_+))\), with \(\mathrm{Lip}_+\ge1\) any such bound, suffices. Thus
\[
 \mathbb E|R_{\theta/2}-1|\le C_{w_*}\bigl(|V_N(\theta;w_*)-H_N(w_*)|
             +(1+\log\theta)^{-1/10}+1/N\bigr)^{1/2}.                       \tag{5}
\]

For sufficiency we prove that small \(L^1\) deviation at one radius gives small deviation at **every comparable radius**, including smaller radii. Let \(r=\theta_j/2\), \(0<a\le u\le b\). Take a real even smooth compactly supported Fourier cutoff \(\chi\) identically one near zero, with Fourier convention \(\widehat c_s(\xi)=e^{-s|\xi|}\). For \(L>1\) define the real signed kernel \(h_{u,L}\) by
\[
 \widehat h_{u,L}(\xi)=e^{(1-u)|\xi|}\chi(\xi/L).
\]
It has integral one and \(L^1\)-norm bounded by \(C_{a,b,L}<\infty\), uniformly in \(u\): the multiplier is compactly supported and continuous, smooth on each side of zero, with uniformly bounded one-sided derivatives through order two for each fixed \(L\). Twice integrating by parts on the two halves gives \(O_{a,b,L}((1+|x|)^{-2})\), including the derivative jump term. Therefore \(c_1*h_{u,L}=c_u*(L\check\chi(L\cdot))\). These kernels tend to \(c_u\) in \(L^1\) uniformly in \(a\le u\le b\), with \(O_{a,b,\chi}(1/L)\) error since \(\|\partial_x c_u\|_1\le C/a\) and \(\check\chi\) has finite absolute first moment. Rescale all widths by \(r\); on the periodic origin take the corresponding line convolution. The mean absolute contribution of the kernel approximation integrated against \(\Xi_N\) is at most its line \(L^1\)-error, again by unit intensity. Since the signed kernel has integral one,
\[
   \sup_{a\le u\le b}\mathbb E|R_{ur}-1|
       \le C_{a,b,\chi}/L+C_{a,b,L}\,\mathbb E|R_r-1|.                     \tag{6}
\]
First \(j\to\infty\), then \(L\to\infty\); no backward positivity of the Poisson semigroup is assumed. The inequality \(|\min(u,x)-\min(u,1)|\le|x-1|\) and (1) give condition 3. Condition 3 implies 1 directly. These are quadratic positive-noise tests, not the complete unheated point-process law.

## 3. Initial density law, commutation bound, and the actual raw W6 deficit

Take a subsequence on which the original common-origin point-process laws converge weakly to a stationary \(\Xi\), possibly multiple, of intensity \(\rho\le1\). Let \(I=\mathbb E[\Xi([0,1))\mid\mathcal I]\) be its translation-invariant-component intensity. The full equation of state yields, for every signed \(w\) as above,
\[
 \lim_{\theta\to\infty}\limsup_{j\to\infty}
 \left|V_{N_j}(\theta;w)-\int w(u)\mathbb E\min(u,I)du\right|=0.           \tag{7}
\]
No existence of \(\lim_j V_{N_j}(\theta;w)\) is required for a fixed finite \(\theta\). Indeed for each fixed \(\theta,u\) the bounded clipped Cauchy observable converges under the rooted weak limit: truncate the kernel on a large compact set; the expected discarded tails are bounded by its \(L^1\) tail times intensity, both before and after the limit. The integrand on the compact cutoff is bounded continuous after clipping. The same Lipschitz estimate in \(u\) justifies the Riemann sum/compact integration at fixed \(\theta\). Finally the weighted ergodic theorem of TRACE2482 §2,(8), applied to the fixed Cauchy shape \(c_1\), gives \(R_r(\Xi)\to I\) in \(L^1\) as \(r\to\infty\), even when \(\rho<1\). Bounded convergence for the clipped means and (1) prove (7). The previous wide-ratio result already established ergodic density extraction from its own bounded wide determinant; the new assertion here identifies the *complete true heat pair response*, including its coherent contribution and the clock-dependent survival shape.

For every joint schedule \(\theta_j\to\infty\) along the same original weak limit, and all nonnegative \(w\),
\[
 \int w(u)\mathbb E\min(u,I)\,du\ \le\ \liminf_j V_{N_j}(\theta_j;w)
       \le\limsup_j V_{N_j}(\theta_j;w)\ \le\int w(u)\min(u,1)\,du .        \tag{8}
\]
For the lower bound fix a common radius \(r_0\). Eventually \(\theta_j u/2\ge r_0\) throughout the band, so Jensen bounds the clipped term from below by \(\mathbb E\min(u,R_{r_0}(\Xi_{N_j}))\). First pass \(j\to\infty\) with the fixed-radius truncation argument, then \(r_0\to\infty\). The upper bound follows from unit finite-\(N\) intensity. Consequently if \(I=1\) a.s. on every original weak local limit, **every** arbitrarily slowly diverging true microscopic age already has full Haar compact-band second response along the whole sequence. No microscopic initial Sine or higher count UI is needed. Tightness used to pass from subsequences holds by the exact first-intensity bound. Without such a hypothesis a broadening joint schedule may average macroscopic mixtures and need not equal (7).

The complete family of (7) determines the law of \(I\): testing all compact bands identifies the continuous function \(m(u)=\mathbb E\min(u,I)\) on \(u>0\); its right derivative is \(\mathbb P(I>u)\) by bounded difference quotients. The atom at zero follows by \(u\downarrow0\). If one test \(w_*\) positive near one saturates (7)'s Haar value then positivity and continuity force \(\mathbb E\min(1,I)=1\); since \(\mathbb E I\le1\), this means \(I=1\) a.s. Conversely \(I=1\) gives equality.

For the literal unheated native \(N=41^n\), \(\tau=10^{-80}\), at fixed microscopic \(\theta\) the true raw W6 unmatched variable-contrast functional \(\mathcal J_N(\theta)\) equals \(V_N(\theta;w)-4+O_\theta(1/N)\) at the canonical \(w(u)=16(1-4|u-3/2|)_+^2\), with support \([5/4,7/4]\) and \(\int w=8/3\). Accordingly, in the *iterated sense of (7)* the exact limiting signed level on each original weak-limit subsequence is
\[
    -\frac43-\frac83(1-\rho)
             -\mathbb E\int_{5/4}^{7/4} w(u)(I-u)_+\,du .                  \tag{9}
\]
This is simply \(\min(u,I)=I-(I-u)_+\); both deficits are nonnegative, finite, and are properties of the actual original weak limit. Canonical saturation at \(-4/3\) is equivalent to \(\rho=1\) and \(I\le5/4\) almost surely; this particular band does **not** by itself imply \(I=1\). Nor does (9) identify which density law the native pin selects. The W6 error in this paragraph is used only for each fixed \(\theta\) then \(N\to\infty\). None of these formulas gives the unheated \(J_2\), the full original Sine law, or a full point process at fixed positive microscopic time.

**Inputs.** TRACE2482 §2 for the weighted mean ergodic theorem/known wide-detector scope; TRACE2502 §2 for exact symmetric determinant/Cauchy representation; TRACE2529 (source 7b527793) for the actual Green split and uniform coherent decay; TRACE2485 §5/TRACE2522 for the native fixed-age raw unmatched identity. No new external scientific contract.
