# Genuine hard selected-level critical spectral population: uniform bounded-variation majority generator

**Sharp native spectral projector, not just a smooth opposite sensor.** Keep
the literal fixed map, actual hard physical aperture \(P\), \(a=\operatorname{rank}
(P)/N\), common origin \(\Theta\), and selected uniform native eigenlabel \(J\).
Fix constants \(C<\infty,\ c>0\). At each level one may choose a deterministic
nonnegative, compactly supported **pointwise bounded-variation**
profile \(g_N\), with support in \([-C,C]\), \(\|g_N\|_\infty+
\operatorname{Var}g_N\le C\), and \(\int g_N\ge c\). Profiles may vary
arbitrarily with \(N\) in this class; they are fixed before the choice
of \(J,\Theta,\Gamma\). Use their prescribed point values, including at jumps.
Form the *true* spectral population
\[
 B_J=P\,g_N((\arg U-\theta_J)/a)\,P
\]
with periodic convention, normalized proper covariance Gaussian, and its
normalized orthogonal component \(h_J\) in \(P\mathcal H\cap e_J^\perp\),
as in 79a49d81. Then for \(v_J=\sqrt{1-a}e_J+\sqrt a\,h_J\), the same
full positive-ratio generator identity holds uniformly over that class:
\[
 a^{-1}\mathbb E[F_N((I-2v_Jv_J^*)U,\Theta)
  -F_N((I-2e_Je_J^*)U,\Theta)]=J_N(F;U)/\pi+o(1).                  \tag{1}
\]
In particular \(g_N=1_{[b_1,b_2]}\) gives the **exact hard spectral
projection** onto the original modes within that one-sided or two-sided
selected-eigenangle strip at width \(a\); open/closed endpoint conventions
are allowed. Its composition with the genuine hard physical aperture
need not commute. An \(L^1\)-small smooth approximation with \(N\) fixed
after the limit would not suffice for this rare \(o(a)\) comparison.

## 1. Thin mollification preserves the signed critical transport rates

Take \(\epsilon=a^{10}\), a nonnegative \(C^\infty\) probability
mollifier \(\varphi\) supported in \([-1,1]\), and
\(\tilde g=g_N*\varphi_\epsilon\). Its support, nonnegative sup,
variation and lower area satisfy the same uniform bounds up to constants;
\(\|g_N-\tilde g\|_1=O(\epsilon)\) by the translation estimate for BV,
and \(\operatorname{Var}|g_N-\tilde g|\le2C\). The smooth derivative
is \(O(\epsilon^{-1})\) in sup. All rate-sensitive consequences of
332595c72b7836fc07c4f4bd04871049e9dafe35c6927886569e384c4bcf7698
used in 79a49d81 apply to this *moving* smooth profile. We verify the
places where its derivative growth or nonsummable raw BV Fourier transform
might otherwise invalidate that assertion.

Use its critical spectral Fourier coefficients
\(\beta_d=(a/(2\pi))\widehat{\tilde g}(ad)\). Uniformly in the allowed
profiles, for every fixed \(m\),
\[
 |\widehat{\tilde g}(u)|\le C_m(1+|u|)^{-1}(1+\epsilon |u|)^{-m},
 \quad \|\beta\|_\infty\le C a,\quad
 \sum_d|\beta_d|\le C(1+\log(1/\epsilon)).                          \tag{2}
\]
Indeed compactly supported BV gives \(|\hat g_N(u)|+
|(\hat g_N)'(u)|\le C/(1+|u|)\), the derivative being the transform
of \(-ixg_N\), another uniformly BV compact profile. Multiply by
the Schwartz \(\hat\varphi(\epsilon u)\). Differentiating this product
also yields \(\int|(\widehat{\tilde g})'(u)|du\le C(1+\log(1/\epsilon))\).
For \(D=\lceil a^{-A}\rceil,\ A>11\), every fixed polynomially weighted
\(\ell^1\) tail beyond \(D\) is \(O(a^M)\) for arbitrarily designated
\(M\), increasing the fixed Schwartz order since \(a\epsilon D\to\infty\)
as a power of \(a^{-1}\). The finite first and higher coefficient moments
cost at most fixed inverse powers of \(a\).

* The turn-1854 Wick auxiliary identity for
  \(D_{\rm op}=P(E_{\Theta+\omega,\tilde g}^{(a)}-a c_{\tilde g}I)P\)
  contains exactly two mesoscopic coefficient factors. The extra total
  variation cost from (2) is at worst \(O((1+\log(1/a))^2)\).
  The remainder of the proof uses the scalar angular frequencies only;
  the classical shrinking physical aperture and physical Green–Kubo
  inputs are unchanged. In the exceptional \(|j|\le 2D+L\) block use
  \(\sum_e|\beta_e|R_C(e)\le
  O(a^2(1+\log(1/a)))+O(a^{2+\eta})\) on nonzero retained \(e\),
  by the finite physical covariance estimate
  \(\sum_{1\le |e|\le D}|R_C(e)-a^2|\le C a^{1+\eta}\).
  The total exceptional cost is \(O(a^K(D+L)a^2
  (1+\log(1/a))^2)\); choose the auxiliary exponent
  \(K>A+2+2\eta_0+1\), with \(0<\eta_0<\min(1,\eta)\).
  The complete separated signed factor per pair is
  \(\sum_{d\ne0}\beta_d e^{-i\omega d}R_C(d)
   =O(a^{2+\eta_0})\), since the full transform at the separated angle
  is zero, \(\beta_0=O(a)\), and \(\sup|\beta|\le Ca\).
  The truncation, hard-to-soft margin, microscopic coefficient freezing,
  short Egorov and cylinder errors in this finite fourfold word can each
  beat all extra fixed inverse powers and logarithms. Geometric mixing is
  used only on the physical short symbols, never on a derivative of
  \(g_N\). This proves the rectangular small-bin/large-window covariance
  estimate and the growing square-window estimate through \(N^{3/4}\)
  with a strict positive-power gain after dividing by \(a^4\).
* Angular first intensity, uniform macro discrepancy times bounded
  variation, \(\|B\|_{\rm op}\le C\), and conditional Gaussian
  variances are unchanged; \(\int\tilde g=\int g_N\ge c\) prevents a
  disappearing denominator. In the nonpositive Fourier defect for the
  full mean real cot, the \(d\ge q\ge1\) sum weighted by \(d|\beta_d|\)
  costs at most a fixed inverse power of \(a\); actual short nonzero-net
  trace suppression and the thin hard-to-soft margin beat every such
  power. The one-sided zero-net baseline is at most \(C_{\rm sep}
  (|\beta_1|+\sum_d|\beta_{d+1}-\beta_d|)
   =O_{\rm sep}(a(1+\log(1/a)))\) by discrete Abel summation and the
  derivative integral above. The finite covariance part still gains
  \(a^{\eta}\) after normalization. Thus the sign defect retains some
  strict positive exponent. There is no claim of an absolutely summable
  Fourier series for the *unmollified* hard projector.
* All remaining small-bin coupling, exterior centered second moment,
  pole truncation, Hilbert weak type, and conditional Cauchy integration
  use these estimates, not higher smooth derivatives of the opposite
  spectral profile. The absolute-centering label quantile coupling
  costs \(O((D_N+1/N)/(a\epsilon))\) in squared pointwise profile-root
  difference, using \(|\sqrt x-\sqrt y|^2\le |x-y|\). Since
  \(\epsilon=a^{10}\) and \(D_N=O(1/\log N)\), the normalized
  displacement still beats every fixed power of \(a\). This verifies
  the required polynomial clipped rate (2) of 79a49d81 uniformly,
  over a fixed separated compact, rather than invoking an unjustified
  uniformity of a fixed-\(g\) theorem. In particular (1) is valid for
  \(\tilde g\).

## 2. Passing to the genuine hard population at the selected label

Use the *same* underlying standard proper Gaussian \(\Gamma\) for the two
physical vectors \(\xi_g=P E_{\theta_J,g_N}^{1/2}\Gamma\),
\(\xi_s=P E_{\theta_J,\tilde g}^{1/2}\Gamma\); they have the respective
correct covariances. Write \(p_k=\langle e_k,P e_k\rangle\), \(\sum_k p_k=Na\).
Since \(J\) is uniform and the original angular interval discrepancy is
\(D_N\), bounded-variation integration on the circle, applied for each
\(k\) to \(f_k(\theta)=|(g_N-\tilde g)((\theta_k-\theta)/a)|\), yields
\[
 \mathbb E_{J,\Gamma}\|\xi_g-\xi_s\|^2
  \le \sum_k p_k\,\mathbb E_J f_k(\theta_J)
  \le CNa(a\epsilon+D_N).                                         \tag{3}
\]
The mean integral of \(f_k\) is \(O(a\epsilon)\), its circular pointwise
variation is \(O(1)\). Explicitly interval discrepancy controls every
positive level-interval in the Jordan decomposition of a bounded-variation
function; isolated modified endpoint values have a total sum of absolute
spikes bounded by its total pointwise variation, and each empirical atom
has mass \(O(D_N+1/N)\). Thus taking the actual profile value at coincident
eigenangles/interval boundaries is legitimate. In particular for an actual
hard interval this is simply the angular count in the two boundary strips,
with arbitrary endpoints.

Let \(\Pi_J\) be the orthogonal projection onto \(P\mathcal H\cap e_J^\perp\).
On events where \(\|\xi_s\|\ge\sqrt{L_N/8}\) and
\(|\langle q_J,h_J^{0,s}\rangle|\le1/2\) if \(Pe_J\ne0\), its projected
norm \(\|\Pi_J\xi_s\|\ge c'\sqrt{L_N}\), \(L_N=Na^2c_{\tilde g}\).
The complement has probability smaller than every fixed power of \(a\)
by the selected-center smooth-profile proof just verified. Projection is
contractive. Comparing the normalized *already projected* vectors via
(3), with fallback at zero, gives
\[
  \mathbb E\|h_J^g-h_J^s\|
  \le C\sqrt{\epsilon+D_N/a}+o(a^K)=O(a^5)+o(a^K)                 \tag{4}
\]
for arbitrary fixed \(K\). This avoids requiring a superpolynomial bad
probability for a sharp switch itself. All these physical marginal vectors
and their joint comparison are independent of \(\Theta\) conditional on
\(J,\Gamma\). Hence their real cot field difference exceeds \(a^2\)
with probability \(O(a^3)=o(a)\) at each individual moving offset by
the total-variation weighted-Cauchy bound. Join the smooth transport to
the same physical marginal as in 79a49d81. In that proof's endpoint
comparison just enlarge the good-error margin by another \(a^2\);
its relative Cauchy density estimate, near-angular unconditional Cauchy
bound, and \(o(a)\) uniform integrated endpoint error are unchanged.
The majority interlacing / Poisson-phase identity now proves (1) for
the unsmoothed actual \(g_N\).

This result permits genuine spectral hard edges or uniformly BV fluctuating
profiles at the original resolution, coupled to the native hard physical
aperture, with the selected eigenangle rather than the observing root specifying
the experiment. It does not permit a vanishing-mass strip, unbounded BV budget
or adaptation to the random \(J,\Theta\). The required signed native invariance
and the raw weak Sine law remain unproved.
