# A bounded non-Gaussian witness for the original cold canonical packet, and a literal tower veto

Write the actual eigenangles in unit-intensity coordinates, with their multiplicities, and periodize them on the line with period \(N\). The only randomness of a fixed cold matrix below is one uniform origin \(X\) modulo \(N\). Both the point test and the time test therefore refer to the SAME closed spectrum. Put
\[
 A(t)=4(1-4|t-3/2|)_+,\quad w=A^2,\quad
 g(x)=e^{3\pi i x}\operatorname{sinc}^2(x/4),\qquad
 \operatorname{sinc}(x)=\frac{\sin(\pi x)}{\pi x}.
\]
If \(\xi_N\) denotes the periodic process before recentering, define \(Z_N(X)=\int g(x-X)d\xi_N(x)\) and \(H(z)=\min(|z|^4,256)\). Then:

1. Weak local unit-intensity Sine₂ of the cold configurations alone implies convergence in law of \(Z_N\) to \(Z=\int g\,d\xi_{\rm sine}\). Its second moment is \(8/3\), its complex second moment is zero, but its fourth absolute moment is exactly \(3979/315\). In particular
\[
 \limsup_N {\bf E}_X H(Z_N)\le3979/315<13.
\]
The reference law differs from its proper complex Gaussian with the same variance by more than one unit on this very bounded test. No native fourth-moment or canonical-energy convergence is used.

2. At the literal original \(\tau=10^{-80}\), **every** \(N=41^n,\ 1\le n\le32\), instead satisfies \({\bf E}_X H(Z_N)>16\). This is one and the same bounded smooth-packet observable in every dimension (the final bounded scalar truncation is Lipschitz). It is a finite obstruction, not a disproof of the fixed-coupling asymptotic. For the otherwise identical varying-coupling perturbation on the full tower, \(\tau_N=o(N^{-5/3})\) precludes weak Sine₂, without needing pair UI. More intrinsically, sufficiently small \(T W_1(\nu_U,\nu_M)\) compared to the explicit witness margin precludes it; here the angular transport is measured in turns and \(T=5N/41\).

3. More generally, no nonzero complex envelope supported in a positive band \([b,b+\Delta]\), \(b\ge1,\ 0<\Delta\le1/2\), with smooth compact support (or the specific tent above), has a proper Gaussian Sine₂ packet. The fourth cumulant is strictly negative. The obstruction is not obtained by replacing high traces by independent Gaussians.

## 1. Exact packet identity; local convergence without energy assumptions

Use Fourier synthesis \(g(x)=\int A(t)e^{2\pi itx}dt\); convolution of two interval indicators gives the displayed \(g\). If the empirical eigenangles before unfolding are \(\theta_a\) and \(p_m=\sum_a e^{im\theta_a}\), Poisson periodization, also directly verified by taking periodic Fourier coefficients, gives
\[
 Z_N(X)=N^{-1}\sum_m A(m/N)p_m e^{-2\pi i mX/N}.
\]
The finite-frequency identity holds pointwise by absolute, locally uniform convergence of the image series. In particular \({\bf E}_X Z_N={\bf E}_XZ_N^2=0\) and \({\bf E}_X |Z_N|^2=V_N\), exactly the original squared-tent time statistic. These equalities do not infer convergence of that mean from weak convergence of the scalar.

For every fixed derivative order \(j\), \(|g^{(j)}(x)|\le C_j(1+|x|)^{-2}\) (and rapid decay for a smooth compact frequency envelope). The common-origin stationary periodized point process has intensity exactly one, also with coincident points. Campbell's first-moment identity bounds the integral on \(|x|>R\) of the absolute summands by \(O(1/R)\) in mean, uniformly, also for the limiting Sine process. Continuous, compactly supported truncations are continuous functions of the configuration in the vague topology; apply truncation and Markov. This proves weak scalar convergence, and hence convergence of the bounded continuous \(H\). The same proof, with the integrable supremum of derivative translates over a fixed interval, gives joint local \(C^p\) process convergence of \(y\mapsto Z_N(X+y)\) for any fixed \(p\): compact cutoffs have continuous configuration-to-function maps by uniform continuity of the integrand family on compact sets and local mass boundedness on vaguely convergent sequences.

## 2. A negative high-band circular fourth cumulant

For a smooth envelope as in assertion 3 or the tent, define \(C_A(h)=\int A(t+h)\overline{A(t)}dt\). For the unit-intensity sine projection process one has
\[
 \operatorname{cum}(Z,\bar Z,Z,\bar Z)
 =\int_{\mathbb R}\big[1-2(1-|h|)_+\big]|C_A(h)|^2\,dh.                 \tag{1}
\]
Here \(Z\) is centered, \({\bf E}Z^2=0\), and \({\bf E}|Z|^2=\int |A|^2\). The kernel factor in (1) is nonpositive on the entire support of \(C_A\) and strictly negative in a neighborhood of zero, where \(C_A(0)>0\). This proves strict negativity. Neither circular symmetry of the packet nor vanishing of every higher cumulant is assumed.

For a proof from first principles use the finite Haar unitary projection onto Fourier sites \(0,\ldots,N-1\) on the circle. The joint exponential transform of finitely many trace observables is the Fredholm determinant of \(1+P(e^f-1)P\) on this subspace (equivalently expand the Weyl density by its two alternants). Its logarithm assigns to each ordered partition into \(l\) nonempty labelled blocks the cyclic projection trace of their Fourier shifts, with coefficient \((-1)^{l-1}/l\); this follows by differentiating the finite log-determinant series at zero in distinct formal variables even for repeated frequencies. Any block consisting of just one shift of size at least \(N\) has zero compressed shift. For frequencies \(a,-b,c,-d\) with \(a,b,c,d\ge N\), a nonzero trace requires \(a+c=b+d\). For this balanced case the one block contributes \(N\); three and four blocks vanish; and the two ordered mixed pairings (with cyclic duplicates cancelled by the factor \(1/2\)) contribute \(-(N-|a-b|)_+-(N-|a-d|)_+\). Equal-sign pairs give zero. The same calculation with two shifts gives covariance \(N\mathbf1_{a=b}\), and covariance without conjugation zero.

Multiply by the four corresponding envelopes and divide by \(N^4\). Group the first term and first pairing by \(a-b=d-c=h\), the second pairing by \(a-d=b-c=h\). Each gives the squared modulus of the same correlation sum. Thus the exact fourth cumulant is
\[
 \frac1N\sum_{h\in\mathbb Z}\left[1-2(1-|h|/N)_+\right]
 \left|\frac1N\sum_b A((b+h)/N)\overline{A(b/N)}\right|^2.
\]
Riemann sums converge to (1). To transfer to true sine moments, the scaled circle projections converge locally to sine (the geometric-series kernel, up to a diagonal gauge). The same truncation as in §1 gives convergence of these packet laws. For moment uniform integrability, the periodic absolute envelope \(G_N(x)=\sum_k |g(x+kN)|\) has bounded supremum and bounded integral on its period, uniformly in \(N\). The normalized Fourier projection DPP has every factorial correlation at most one by the diagonal-one Gram determinant bound. Expanding the eighth power into ordinary set partitions and integrating the correlation of distinct labels proves a uniform eighth-moment bound by products of \(\int G_N^j\). This step applies to Haar only, not to the deterministic native matrices.

For the specified tent, put \(q(z)=(1-|z|)_+\) and \(C=q*q\). For \(z\ge0\), it equals \(2/3-z^2+z^3/2\) up to one and \((2-z)^3/6\) from one to two, then zero; extend evenly. In (1), \(C_A(h)=4C(4h)\). Direct integration of these polynomials gives \(\int C^2=151/315\) and \(\int |z|C^2=103/630\). Therefore the cumulant is \(-4(151/315)+2(103/630)=-167/105\), and \({\bf E}|Z|^4=2(8/3)^2-167/105=3979/315\). For a proper complex Gaussian \(G\) of this variance, \(|G|^2\) is exponential of mean \(8/3\). Integrating its survival function to 16 gives \({\bf E}H(G)=(128/9)(1-7e^{-6})\); hence \({\bf E}H(G)-{\bf E}H(Z)\ge167/105-(896/9)e^{-6}>1\). This final inequality follows already from \(e^6>200\).

## 3. A literal cold obstruction, persisting through the first thirty-two levels

By the exact native bare decomposition (TRACE1458, recapitulated in matched_wasserstein_critical_prefix_transport.md and native_unpinched_planck_soft_log_full_pair_diffusion.md), the largest bare component is eight copies of the regular \(T=5N/41\) clock up to common rotation. Its density is \(40/41\); the remaining labels have density \(1/41\). Set \(a=N/T=41/5\). Periodization on this largest comb gives
\[
 Z_{\rm top}=\frac8a\sum_{h=11}^{14}A(h/a)e^{-2\pi i h y},
 \qquad y=X/a+\text{constant}\pmod 1.
\]
The four weights in order are \((60,140,108,28)/41\). When the distance of \(y\) from an integer is at most \(1/10\), remove the middle phase at \(12.5\); the remaining terms have real parts at least their weights times \(\cos(3\pi/10)>11/20\) by \(\cos x\ge1-x^2/2\) and \(\pi<22/7\). Their sum, including \(8/a\), exceeds 4. Thus \({\bf E}H(Z_{\rm top})\ge256/5\). No independence of other layers is needed: \({\bf E}|Z_{\rm rest}|\le\|g\|_1/41=4/41\). Since \(H\) is globally 256-Lipschitz, \({\bf E}H(Z_M)\ge256/5-1024/41\).

For any two empirical spectra on the same \(N\)-circle with normalized angular \(W_1\) measured in turns, resonant multiplicities allowed, match their equally weighted labels by a minimizing permutation. The mean over the origin of the norm of the difference of the packets is at most \(N W_1\|g'\|_1\), by the fundamental theorem of calculus along each shortest arc and integration over a whole period for all image terms. With \(f=\operatorname{sinc}(x/4)\), \(\|f\|_2=2\), \(\|f'\|_2\le(\pi/4)\|f\|_2\) by its frequency support in \([-1/8,1/8]\); differentiating \(e^{3\pi ix} f^2\) gives \(\|g'\|_1\le14\pi\). Consequently with \(\delta=T W_1(\nu_U,\nu_M)\) one has the actual cold lower bound
\[
 {\bf E} H(Z_U)\ge 256/5-1024/41-256(14\pi)(41/5)\delta.             \tag{2}
\]
Use the prior native_missing_literal_complete_raw_prefix_and_true_diffusive_pressure.md §1 (levels 1–24: \(\delta<10^{-20}\), levels 25–29: \(\delta<6\cdot10^{-12}\), levels 30–32 via TRACE997: \(\delta<9.65\cdot10^{-5}\)). In particular \(\delta<1/10000\) throughout. The right side in (2) exceeds 16 even with \(\pi\) replaced by \(22/7\). This compares a bounded nonlinear observable of the single-origin, unrandomized matrix to a genuine sine law, not just its unbounded raw pair energy.

## 4. An elementary one-cut route to the already known varying-coupling window

TRACE1977 and TRACE1992 (native_bare_all_fixed_local_factorial_window.md) already give the stronger full bare process limit, fixed second factorial tests and canonical energy throughout this very window. We claim no new exponent or nonuniversality window here; the new comparison is the specific bounded observable and the explicit literal finite gap. For completeness the elementary one-cut proof also gives \(\delta=o(1)\) for \(\tau_N=o(N^{-5/3})\), beyond the immediate norm bound at \(o(N^{-2})\). This optimization uses the primitive native bare mode budget already established in TRACE980 and the one-gauge argument in §1 of the finite prefix source cited above. For centered \(W=iN\tau_N A_N\), put \(s=N|\tau_N|\). The bare adjoint splits orthogonally into cyclic Fourier modes, \(\|W_j\|_2\le c s/\sqrt T\) for every \(j\), \(\|W\|_2\le cs\), with normalized Schatten norms. A common scalar, if removed, is just one rotation. Given \(1\le L<T/2\), let \(R\) consist of modes at cyclic distance at most \(L\) from 0, \(D=W-R\), and \(J_j=D_j/(1-e^{2\pi ij/T})\) off the cut, zero on it. \(J\) is skew, and \(MJM^*=J-D\). From orthogonality and \(|1-e^{2\pi ij/T}|\ge4|j|/T\) on principal representatives,
\[
 \|R\|_2\le Cs\sqrt{L/T},\qquad \|J\|_2\le Cs\sqrt{T/L}.
\]
Conjugate \(e^W M\) by \(e^{-J}\). Compare \(e^{-J}e^We^{J-D}\) first to \(e^{-J}e^We^Je^{-D}\), then to \(e^We^{-D}\), then to \(e^R\). For skew generators the normalized nuclear Lie-product difference is at most half the trace norm of their commutator (integrate Duhamel twice along unitary paths); the middle conjugation costs at most \(2\|J\|_2\|W\|_2\). Thus the nuclear distance to \(M\), after conjugation, is \(O(\|R\|_2+s\|J\|_2+s^2)\). The unitary geodesic matching inequality in the cited proof, or integration of the skew logarithm on the shortest unitary path and the eigenphase speed bound in trace norm, turns this into
\[
 \delta\le C\big(s\sqrt{TL}+s^2 T^{3/2}/\sqrt L+s^2T\big).
\]
Choose \(L=\max(1,\lceil sT\rceil)\), which lies below \(T/2\) eventually here. Then \(\delta\le C(s\sqrt T+s^{3/2}T+s^2T)=o(1)\) if \(s=o(T^{-2/3})\). By (2) the bounded test stays separated on this entire modified infinite tower. Neither this varying-coupling theorem nor the finite calculation implies an asymptotic contradiction for literal fixed \(10^{-80}\).

## 5. Optional strengthening if BOTH original goals hold

If weak Sine₂ and the actual \(V_N\to8/3\) both hold, the positive weighted diffraction convergence in sharp_open_cold_omnibus_connected_flows_and_interior_band_rigidity.md applies: for \(\Gamma_N=N^{-2}\sum_m |p_m|^2\delta_{m/N}\) on positive frequencies, \(w\Gamma_N\Rightarrow w(t)dt\). For a fixed smooth multiplier \(B\), take the envelope \(AB\). Its inverse transform and all its derivatives still decay quadratically by piecewise integration by parts. On any nonempty bounded interval \(I\) its shifted packet field converges weakly in \(C^p(I)\) as in §1, and in every integer \(H^j(I)\) by the continuous inclusion from \(C^j(\overline I)\). By Parseval in the uniform origin the expected squared \(H^j\) norm is exactly
\[
 |I|\int |B(t)|^2\sum_{a=0}^j(2\pi t)^{2a}w(t)d\Gamma_N(t).
\]
This converges to the same norm moment of the sine field by §2's two-point calculation. Weak convergence plus second norm moment convergence gives Wasserstein-2 convergence in the separable Hilbert space (by truncation of the squared norm and a Skorokhod coupling); the result also holds for a finite joint vector of multipliers, by sums of their norm squares. Nothing here predicts convergence of the untruncated native fourth moment, nor determines whether either original goal holds.

**Prior scope.** Circular determinantal cumulant expansions and non-Gaussian linear statistics are classical; no priority for those general facts is asserted. The distinction here is the signed exact high-band kernel, the explicit project-specific packet law constraint and uniformly bounded literal test, and the native arithmetic transport application, not a solution of fixed-coupling BGS.
