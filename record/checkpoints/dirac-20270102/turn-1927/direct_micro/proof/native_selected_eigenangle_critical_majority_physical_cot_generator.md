# Genuine selected-eigenangle-centered physical majority generator at the original critical resonance width

**The actual probe is now independent of the observation angle.** Use the literal
native fixed map and hard generic aperture \(P\) of Grothendieck 3c474cef,
\(a=\operatorname{rank}(P)/N\) the inverse-iterated-log area. Fix any nonnegative
smooth compact angular profile \(g\) with \(c_g=(2\pi)^{-1}\int g>0\). Let \(J\)
be a uniformly selected original eigenbasis label, \(\theta_J\) its eigenangle.
Define
\[
  B_{\theta_J}=P E_{\theta_J,g}^{(a)} P,\qquad
  h^0_J=B_{\theta_J}^{1/2}\Gamma/\|B_{\theta_J}^{1/2}\Gamma\|,\qquad
  h_J=\operatorname{norm}\!\big(\operatorname{proj}_{P\mathcal H\cap
                    e_J^\perp}h^0_J\big),\quad v_J=\sqrt{1-a}\,e_J+\sqrt a\,h_J .
\]
Here \(\Gamma\) is a standard proper complex Gaussian independent of \(J\);
choose arbitrary unit vectors in the indicated spaces on zero-norm events by
a fixed rule independent of the common uniform observation angle \(\Theta\).
The auxiliary probe is not part of the unperturbed spectrum. The critical
spectral window has width exactly \(a\); it is centered at the *selected
physical eigenangle*, not at the observation angle plus \(\pi\).
For every fixed aligned positive microscopic determinant ratio product of
77f805ca, with its precise uniform cot generator \(J_N(F;U_N)\),
\[
 \boxed{
 \frac1a\,\mathbb E\big[
 F_N((I-2v_Jv_J^*)U_N,\Theta)-
 F_N((I-2e_Je_J^*)U_N,\Theta)\big]
        =\frac{J_N(F;U_N)}{\pi}+o(1).}                             \tag{1}
\]
This removes the moving-selected-center dependence and critical-width loss
in the actual rank-one majority reflection. No stationarity/invariance of the
reflected spectra, vanishing of the right-hand side, or unheated Sine limit
is asserted.

## 1. Quantitative separated-center input, with all powers traced

Use exact extended rare-strip source
332595c72b7836fc07c4f4bd04871049e9dafe35c6927886569e384c4bcf7698 and
its prior native short-calculus, recurrence, relative-QE and discrepancy
inputs. Write \(F_w(\vartheta)=\sum_j|\langle e_j,w\rangle|^2
\cot((\vartheta-\theta_j)/2)\) for any unit vector. For
\(0<c<1\) fixed, \(c\le|\omega|_{\mathbb T}\le\pi\), and
\(|u|\le X=(\log N)^{1/16}\), there is \(\gamma=\gamma(c)>0\) such that,
in the **one** coupling from that proof,
\[
 \mathbb E\min\{a^{-1},
  |F_{h^0_{\Theta+\omega}}(\Theta+u/N)-F_{h_*}(\Theta+u/N)|\}
       \le C_c a^\gamma .                                           \tag{2}
\]
The root-centered Gaussian here has covariance \(B_{\Theta+\omega}\) before
normalization, and conditional on \((\Theta,\omega)\) the reference \(h_*\)
is full Haar. This quantitative consequence, not mere \(o(1)\), matters.
To verify it from that exact proof, take fixed \(R_0=a^{-B}\), \(B>2\),
\(\delta=a^J,\ J>2\), and \(\epsilon=a^{K'},\ K'>J+2\).
The rectangular local HS bound for all bins has a fixed positive-power
gain \(a^{2\eta'}\); the common square-root coupling on the larger
\(M_*\) of radius \((\log N)^2\) costs \(C a^{\eta'}\log(R_0/\delta)\)
in summing absolute local real-cot errors. Centered tails are
\(O(R_0^{-1/2}+N^{-1/4}/a)\). Bad poles cost \(O(\delta/a)\);
the imaginary smoothing tail \(O(\epsilon/\delta+\epsilon/N)\).
The signed Fourier defect and weak Hilbert bound give smoothed clipped
mean error \(O(a^{\eta_2}(1+\log(1/a)))\), \(\eta_2>0\).
The true and reference norm failures beat arbitrarily high fixed powers,
and on their good events the only further clipped cost is
\(O(a^M(1+\log(1/a)))\) for a fixed \(M>2\), by the reference
Cauchy tail. Taking \(\gamma\) strictly below the minimum of these
positive exponents absorbs all logarithms and the harmless factor
\(\pi\) converting the unfolded cot convention. All bounds are
uniform over the stated separated centers and the individual moving
offsets. The coupling uses the exact measurable square root on \(M_*\)
and finite-dimensional Gaussian disintegration. It can therefore be
chosen measurably in \(\Theta,\omega\), by that same prescription at
nonseparated \(\omega\) as well (there no error estimate is claimed).
There is no supremum across real poles.

## 2. Uniformize the selected label *without* making the rare threshold independent of its probe

Let \(\alpha\) be an independent absolutely uniform angle. Match its uniform
quantile to the ordered labeled eigenangles, assign ties in a fixed order.
The matched \(J=J(\alpha)\) is exactly uniform and
\(|\theta_J-\alpha|_{\mathbb T}\le C D_N+C/N\), where the actual
interval discrepancy \(D_N=O(1/\log N)\) by TRACE113. This follows by the
CDF bound on a circle cut at a fixed origin: the \(j\)-th ordered point is
within \(O(D_N+1/N)\) of the \(j/N\) quantile in angular units, including
the case of ties. Do **not** make \(J\) independent of \(\alpha\).
Hereafter \(\Theta\) is uniform independent of \((\alpha,J)\).

There is a coupling of \(h^0_J\) and \(h^0_\alpha\) for which
\[
   \mathbb E\|h^0_J-h^0_\alpha\|=o(a^K)\quad\text{for every fixed }K .
                                                                    \tag{3}
\]
Indeed realize the unnormalized vectors as
\(\xi_\zeta=P(E_{\zeta,g}^{(a)})^{1/2}\Gamma\) using **one** full
Gaussian. These have the correct individual covariance \(B_\zeta\)
(and hence the same proper complex Gaussian law as \(B_\zeta^{1/2}\Gamma\));
do not claim equality of these two square roots as operators.
For any nonnegative \(g\), \(|\sqrt{x}-\sqrt{y}|^2\le |x-y|\), so the
squared difference of the two spectral profile square roots in operator
norm is \(O((D_N+1/N)/a)\) by the Lipschitz bound on the periodic smooth
profile. The expected squared Euclidean difference of the *projected*
Gaussians, conditional on \(\alpha,J\), is at most \(\operatorname{rank}(P)\)
times this quantity, namely \(O(N(D_N+1/N))\). Normalize by
\(L_N=Na^2c_g\). For uniform \(\alpha\), turn-1627 §1 quantitative
relative QE and cc3466d5 §2 give both \(\mathbb E|\operatorname{Tr}
B_\alpha/L_N-1|\) and \(\mathbb E|\|\xi_\alpha\|^2/L_N-1|\) smaller
than every fixed power of \(a\). More explicitly the two variance-scale
errors from QE are \(O(\sqrt{(\log N)^{-10}/a}+
\sqrt{(1+\log\log N)/(a\log N)})\); add \(O(D_N/a)\) for macro
discrepancy and \(O(L_N^{-1/2})\) for the Gaussian norm. In particular
\(\|\xi_\alpha\|\ge\sqrt{L_N/2}\) off an event with probability \(o(a^K)\).
On this event the distance of normalized vectors is bounded by
\(2\|\xi_J-\xi_\alpha\|/\|\xi_\alpha\|\), even if \(\xi_J=0\) and a
fallback is used. On its complement use the bound 2. The resulting
\(O(\sqrt{D_N+1/N}/a)+o(a^K)\) beats every fixed power, proving (3).
The same estimates transfer the good norm lower bound
\(\|\xi_J\|\ge\sqrt{L_N/8}\) outside another superpolynomial-in-\(a\)
bad event.

The actual physical projection removal also costs \(o(a^K)\) in mean
norm for every fixed \(K\). For \(Pe_J\ne0\) set
\(q_J=Pe_J/\|Pe_J\|\), a genuine unit vector in \(P\mathcal H\).
Removal of \(q_J\) rather than the coordinate \(e_J\) stays in the
physical aperture and kills the \(e_J\) coordinate. On the good
\(\xi_J\)-norm event, \(\mathbb E|\langle q_J,h^0_J\rangle|^2\)
with its good-event indicator is at most \(8\|g\|_\infty/L_N\), since
\(\operatorname{Var}_\Gamma\langle q_J,\xi_J\rangle
=\langle q_J,B_{\theta_J}q_J\rangle\le\|g\|_\infty\)
conditional on \(\alpha,J\). The squared distance to the normalized
orthogonal component is \(2-2\sqrt{1-|\langle q_J,h^0_J\rangle|^2}
\le 2|\langle q_J,h^0_J\rangle|^2\) off zero, and bounded by 4 at
zero. If \(Pe_J=0\), no projection is needed. This uses no lower
bound on \(\|Pe_J\|\), and yields
\(\mathbb E\|h_J-h^0_\alpha\|=o(a^K)\) for every fixed \(K\).

At this point both compared physical vectors, including their coupling,
are independent of \(\Theta\) conditional on \(\alpha,J,\Gamma\).
For two unit vectors the \(\ell^1\) difference of their spectral
weight arrays is at most twice their Euclidean distance. For a signed
array, decompose into two nonnegative arrays; conditional on its
weights, a positive cot sum at a uniform root is exactly scaled Cauchy
(the disc Cayley/mean-value identity in 77f805ca). Therefore, at
\(\vartheta=\Theta+u/N\) for *each* deterministic moving \(u\),
\[
  \mathbb P\big(|F_{h_J}(\vartheta)-F_{h^0_\alpha}(\vartheta)|>a^2\big)
       \le C a^{-2}\mathbb E\|h_J-h^0_\alpha\|=o(a^K)                 \tag{4}
\]
for every fixed \(K\). The root independence in this step would be false
for the original root-centered construction at fixed relative \(\omega\).

## 3. Integrating a *dependent* threshold over all resonance offsets

Put \(\omega=\alpha-\Theta\) modulo \(2\pi\). It is uniform and independent
of \(\Theta\). Conditional on \((\Theta,\omega)\), couple the actual
\(h^0_\alpha\) and full Haar \(h_*\) as in (2). Extend this coupling to
\(\Gamma,h_J\) via the conditional law of the above construction given
\((\Theta,\alpha,h^0_\alpha)\). All original marginals, in particular the
joint independence from \(\Theta\) of \((\alpha,J,h_J,h^0_\alpha)\), are
preserved. The reference marginal conditional on \(\Theta,\omega\) is
**the same** full Haar law. Thus \((\Theta,h_*)\) is independent of
\(\omega\), and conditional on each \(\omega\) the reference cot at
\(\vartheta\) is exactly standard Cauchy. The coupling error and the actual
\(h^0_\alpha\) field need **not** be independent of \(\omega\).

The exact selected-majority reflection endpoint sign compares \(F_{h_J}
(\vartheta)\) with \(-s\cot((\vartheta-\theta_J)/2)\), \(s=(1-a)/a\).
The cross terms vanish because \(h_J\perp e_J\). Unless
\(|\Theta-\alpha|_{\mathbb T}\le 2a^2\) (probability \(O(a^2)=o(a)\)),
replacing the selected threshold by
\[
            b(\omega)= -s\cot((\Theta-\alpha)/2)=s\cot(\omega/2)
\]
costs \(O((D_N+X/N+1/N)/a^5)=o(a^K)\) for each fixed \(K\).
Both arguments and the joining segment stay off poles on this event;
the estimate is from the cot derivative. We must compare signs relative
to this threshold. A claim of independent rare-level averaging of the
coupling error at this point would be invalid.

First fix \(c>0\) as in (2), and consider \(|\omega|_{\mathbb T}\ge c\).
Then \(|b|\le C_c/a\). Choose \(\varepsilon=a^\zeta\) with
\(0<\zeta<\min(\gamma/2,1)\). For sufficiently large \(N\),
\(\varepsilon(1+|b|)<a^{-1}\), uniformly here. By the *conditional*
Markov bound from (2) for this threshold,
\[
 \mathbb P\!\left(|F_{h^0_\alpha}-F_{h_*}|>
   \varepsilon(1+|b|)\mid\omega\right)
 \le C_c\,\frac{a^\gamma}{\varepsilon(1+|b|)} .
\]
The word conditional here means that (2) was proved with this \(\omega\)
**fixed** and with the original root still uniform. This is not a bound
conditional on \(\Theta\) or on \(J\). By the conditional standard Cauchy
law of the reference,
\[
 \mathbb P\big(|F_{h_*}-b|\le 3\varepsilon(1+|b|)\mid\omega\big)
                 \le C\,\frac{\varepsilon}{1+|b|}.
\]
Indeed the Cauchy density on this interval is \(O((1+b^2)^{-1})\) for
small fixed upper bound on \(\varepsilon\), also for \(|b|\le2\). The
\(a^2\) error of (4) and the threshold shift fit into the margin.
Since \(b=s\cot(\omega/2)\) has Cauchy density
\(s/(\pi(s^2+y^2))\) under uniform \(\omega\),
\[
 \mathbb E(1+|b|)^{-1}\le C\,s^{-1}(1+\log s)
                       =O(a(1+\log(1/a))).
\]
Split its integral at \(s\) to check this directly. Thus the integrated
endpoint sign disagreement on \(|\omega|\ge c\) is \(o_c(a)\).
The explicit \(1/(1+|b|)\) in *both* terms is essential; a mere unweighted
uniform-in-threshold \(o(1)\) bound would give the wrong scale.

On \(|\omega|<c\), outside the previously discarded pole event,
\(|b(\omega)|\ge c_0/(ac)\) for an absolute \(c_0>0\). A further sign
disagreement requires that at least one of \(|F_{h^0_\alpha}|\) and
\(|F_{h_*}|\) exceed \(c_0/(2ac)\), apart from errors (4). Both fields
are **unconditionally** standard Cauchy at this moving endpoint:
the former because, conditional on the absolute \(\alpha\) and the physical
vector, \(\Theta\) is uniform; the latter by its independent full Haar
marginal. No Cauchy law for \(h^0_\alpha\) conditional on the *relative*
\(\omega\) is being asserted. Even discarding the restriction to this
small angular region, the two tail probabilities are \(O(ac)\). Hence
the uniform endpoint error has limsup after division by \(a\) at most
\(C c\) for every fixed \(c\); sending \(c\downarrow0\) proves \(o(a)\)
on the entire angular circle. This handles both the critical opposite
region and labels arbitrarily close to the observation angle.

## 4. One comparison phase for the whole aligned positive test

The same \(b(\omega)\) is used at every endpoint; the coupling is one
coupling, not a resampling at each test point. It is independent of
\((\Theta,h_*)\), and \(\cot(\psi/2)=b(\omega)\) gives the exact
Poisson phase law \(P_{1-2a}(\psi)\,d\psi/(2\pi)\).
The exact interlacing counts for selected \(\pi\)-reflection and the
reference \(e^{i\psi h_*h_*^*}\) reflection are governed by these
respective secular sign indicators, up to a constant irrelevant when
integrating by parts on the circle. As in 77f805ca §3 use the aligned
ratio's log-profile derivative of bounded \(L^1\) norm and
\(O(X^{-2})=o(a)\) tails. The exponential \(e^{-s}\) on \(s\ge0\)
is 1-Lipschitz. Thus the two reflected positive ratio expectations
differ by \(o(a)\). The diagonal \(e_J\) flip changes the original
ratio expectation by \(O(1/N)=o(a)\), since the unchanged root is
uniform independent of \(J\). The exact uniform Poisson-mixture to cot
generator identity of 77f805ca §4 gives (1), including its normalization
and escaped-gauge allowance.

**Boundary.** Fixed compact \(g\ge0\) smooth and \(c_g>0\); no smooth
choice of \(\sqrt g\) required. The actual probe ultimately uses only
the original fixed matrix, uniformly selected native label and one
rank-one auxiliary direction centered at that label: the extra uniform
\(\alpha\) is solely a quantitative proof coupling. The theorem is
stronger than the root-centered critical generator and the earlier
selected-label broader-width \(a^\gamma\) construction. It has not
shown that this auxiliary physical perturbation preserves the original
weak law; that native invariance or an alternative direct signed
estimate remains missing.
