# What surviving uncertainty actually buys: genuine signed W6 phase cancellation beyond the complete-displacement counting threshold

Use the original fixed W6 model and notation of TRACE1962 and of the logarithmic equal-clock panel theorem (e035152b). Here all \(r\ge2\) copies have the same clock \(m\) on a compact positive Heisenberg band covered by TRACE1962; we take \(r\) **fixed before** \(N,m\to\infty\). Write \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), \(t=1/2\), \(\pi=\pi_{1/2}\) for the classical absolute-amplitude Gibbs state, \(h=h_S(\pi)\), \(P=P_S(-\phi/2)\) and \(\Delta=h-2P\). Let \(\sigma_r\) be the complete ordered displacement factor of \(\pi^{\otimes r}\), and \(L_r=rh-h(\sigma_r)\). The exact finite root law is \(p=|\beta|/\sum|\beta|\) on \(\Gamma_m\); the exact physical principal and feedback phases and pure distinct restriction are those of TRACE1962 (2).

**Theorem.** If the following single, order-independent residual-entropy threshold holds,
\[
                              L_r>\Delta,                             \tag{1}
\]
then the full conditional genuine joint corrected W6 phases at order \(r\) have exponentially vanishing averaged nonzero Fourier moments, even after observing every exact displacement and conditioning on primitive roots on mutually distinct geometric cycles. Explicitly, writing \(Y_i\) for the roots, \(D=(Y_j-Y_1)_{j\ge2}\), \(\zeta=\beta/|\beta|\), for each fixed nonzero \(\mathbf k\in\mathbb Z^r\),
\[
 E_{B_r}\left|E_{B_r}\left(\prod_i\zeta(Y_i)^{k_i}\mid D\right)\right|\le C_{r,\mathbf k}e^{-c_r m}.            \tag{2}
\]
The result holds for the principal-action charges with arbitrary fixed feedback charges and at exponential harmonic resolution in the principal frequencies (the full-frequency cutoff with feedback grows only linearly in \(m\) as detailed below). In particular the averaged discrepancy on any fixed finite joint phase grid tends to zero; all bounded displacement-dependent scalar multipliers cost no more than their sup norm. There is no pointwise-every-displacement assertion.

In the actual fixed map at \(\tau=10^{-80}\), (1) holds for **every** \(2\le r\le 10^{158}\). This interval contains values for which the old hypothesis \(rP-(r-1)H/2>0\) is provably false, not merely unverified: the old margin is negative throughout \(4\cdot10^{156}\le r\le10^{158}\). The comparison is to the *actual* old pressure, not to an arbitrary coarse bound for it. The conceptual extension is the entropy criterion and its independent, positive physical certificate, not treating the large fixed integer as a growth schedule. There is no contradiction with the reversed conditional phase law with logarithmically growing \(r\) in e035152b. Neither law evaluates the unmasked raw two-root pin.

## 1. Clip the uncharged cost without touching the cancelling Fourier coordinate

Use the full, independent genuine root probabilities first. A full corrected or principal/feedback charged one-root factor can be written \(p(x)\chi_j(x)\) with \(|\chi_j|=1\); choose index 1 with nonzero principal charge, rebasing the full displacement data at that original root via a bijection. The true all-character one-root estimate TRACE625 (W1)–(W2), TRACE1962 (5) gives, with unnormalized Fourier transform,
\[
 \|\widehat {p\chi_1}\|_\infty\le C N |k_1| e^{C|\ell_1|}/Z,\qquad
 Z=\sum_x|\beta(x)|=\exp[(P+o(1))m].
\]
The same estimate holds for \(\ell=\mathbf k\) in the fully corrected case. Do **not** clip or apply an arbitrary projector to this cancelling root: its Fourier estimate is for the true signed coefficient. On every other shore restrict to the individually typical roots with \(p(x)\le e^{-(h-\epsilon)m}\), leaving the true sign or mark on these shores unmodified. By the one-factor equipartition in 62f6057d §1 the removed positive probability is \(O_\epsilon(e^{-c_\epsilon m})\) on each shore. Each remaining factor \(f_j\) has \(\|f_j\|_2^2\le e^{-(h-\epsilon)m}\), by summing \(p\) rather than simply multiplying by the number of roots. This includes other charged shores.

Let \(T(d)=\sum_x(p\chi_1)(x)\prod_{j\ge2}f_j(x+d_j)\). The elementary finite Fourier factorization and Parseval of TRACE1962 (6)–(7) give
\[
 \|T\|_2\le C N |k_1|e^{C|\ell_1|} Z^{-1}e^{-(r-1)(h-\epsilon)m/2}.
\]
By the *factor* equipartition of 62f6057d applied to the fixed product, all but exponentially small actual positive displacement mass is carried by a set of size \(\le e^{(h(\sigma_r)+\epsilon)m}\). This uses the genuine distribution of \(D\), not product Haar. Restrict \(\|T\|_1\) to that set by Cauchy–Schwarz. Restoring all omitted terms, on missing root or displacement sets, costs at most their true positive probability. Demanding \(B_r\) changes every modulus-one test by at most \(O_r(m e^{-c_0m})\) since \(r\) is fixed, uniformly over even data-dependent multipliers. Consequently the normalized absolute signed sum is at most
\[
 C_{r,\epsilon}e^{-c_{r,\epsilon}m}
 + C N |k_1| e^{C|\ell_1|}
 \exp\left[-\tfrac12\{L_r-\Delta-r\epsilon-o(1)\}m\right].           \tag{3}
\]
Every mismatch, including coarse label selection and truncating *other* signed roots, incurred its error before any claim of normalized concentration in a fiber. Positive \(\epsilon<(L_r-\Delta)/(2r)\) proves (2). For arbitrary fixed feedback the principal charges can have one nonzero entry of magnitude up to \(e^{\gamma_r m}\) with sufficiently small \(\gamma_r>0\), all other principal charges arbitrary; for true full phases require one nonzero \(|k_1|\le c'_r m\) sufficiently small. The common exponential bound is uniform across these harmonics by (3). For any fixed finite equal-angle grid, approximate its box functions from above and below by continuous trigonometric polynomial cutoffs of arbitrarily small Haar integral error. Integrating their finitely many Fourier deviations gives averaged convergence; box origins fixed or common deterministic rotations. This does not claim uniformity in \(r\).

## 2. A binary pulse-information lower bound with quadratic, not linear, physical noise scale

Let \(v_i=S^i w_m\), \(w_m=(S^m-I)^{-1}e_1\bmod1\), \(0\le i<L=\lfloor m/2\rfloor\). The \(2^L\) subset sums are all distinct for sufficiently large \(m\) by e035152b §2. Let \(J_i\) be independent fair bits independent of all \(Y_j\). Put \(V=\sum_i J_i v_i\), \(Z_j=Y_j+V\). Revealing \(Z\) reveals \(D\). Given \(Z\), knowledge of \(Y_1\) and knowledge of the bit vector \(J\) are equivalent by \(V=Z_1-Y_1\) and injectivity. Therefore
\[
 H(Y_1\mid D)\ge H(Y_1\mid Z)=H(J\mid Z)
 \ge \sum_i H(J_i\mid Z,J_{-i}).                                    \tag{4}
\]
The last inequality is the conditional-entropy chain rule and *additional* conditioning. Given all the other bits, subtract their known common translation from \(Z\). The remaining experiment is exactly a binary equal-prior decision between \(p^{\otimes r}\) and \((T_{v_i}p)^{\otimes r}\). Its affinity is \(A_m(v_i)^r\) for \(A_m(v)=\sum_x\sqrt{p(x)p(x-v)}\). For two laws of affinity \(a\), total variation is at most \(\sqrt{1-a^2}\) by factoring the density difference and Cauchy. Their equal-prior error is therefore at least \(a^2/4\). For a binary posterior \(u\) its entropy is \(\ge2\log2\,\min(u,1-u)\) by concavity on the two halves. These exact finite bounds prove
\[
 H(Y_1\mid D)\ge\tfrac{\log2}{2}\sum_{i<L} A_m(v_i)^{2r}.             \tag{5}
\]
No assumption on independence between different physical dates or their shift likelihoods was made.

For fixed \(r\), \(A_m(v_i)\to A_t\) uniformly over \(i\) where, for the actual fundamental homoclinic shift \(\xi=P_u e_1\bmod1\),
\[
 A_t=\int e^{tG_\tau/2}\,d\pi_t,\qquad
 G_\tau(x)=\sum_{j\in\mathbb Z}[-\phi_\tau(S^j(x-\xi))+\phi_\tau(S^j x)],\qquad
 \int e^{tG_\tau}\,d\pi_t=1.                                        \tag{6}
\]
Indeed the pointwise physical-vs-classical ratio from TRACE651/1249/e035152b (5) changes every finite affinity by \(1+o(1)\), regardless of the shift. The classical affinities of all \(S^i w_m\) agree by exact cyclic invariance. The finite-\(m\) translated likelihood is the exponential of the corresponding *cyclic* potential difference. On the centered interval of \(m\) dates the torus distance between \(S^j w_m\) and \(S^j\xi\) is \(O(\lambda^{-m+|j|})\) from the two eigenspace geometric sums in e035152b §2 (in particular \(-P_s e_1=\xi\bmod1\)). The tails of \(S^j\xi\) admit representatives of norm \(O(\lambda^{-|j|})\). Hölder continuity then gives uniform convergence of the centered cyclic log likelihood to \(t G_\tau\) on \(\Gamma_m\); ordinary periodic Gibbs convergence and normalization give (6). The inverse-iterate convention has identical bilateral sum. One may equivalently use the exact finite-translation proof of the earlier all-frequency first-response note. Taking the fixed-\(r\) entropy limit of e035152b therefore yields
\[
                         L_r\ge (\log2/4) A_t^{2r}.                    \tag{7}
\]
This bound is on the actual *average* remaining information per period, not on its minimum over fibers. The deterministically uniform pointwise pulse bound in e035152b has a different, generally weaker, dependence on small coupling.

## 3. Effective physical input: the single-pulse loss and actual old pressure

Here and throughout the numerical estimates \(t=1/2\). In the authentic source [all-frequency physical first response](physical_native_all_frequency_uniform_first_response_and_peak_orbit_20261208.md), \(B(x)=\partial_\tau G_\tau(x)|_0\) is real with \(\|B\|_A<130000\), and \(\|G_\tau\|_\infty\le3\cdot10^{11}|\tau|\) on the coupling disk of radius \(10^{-19}\). Its Fourier coefficients obey
\[
 \widehat B(-k)=-(e^{2\pi i k\cdot\xi}-1)\sum_i\widehat b(-(S^{\mathsf T})^i k),\qquad b=\partial_\tau\phi_\tau|_0.
\]
Only thirty nonzero two-sided frequency orbits have a nontrivial orbit sum; each contains an ordinary Fourier support representative of Euclidean norm \(<10\). The sum of the squared moduli of these thirty orbit sums, without an extra multiplicity, is the exact Green–Kubo value
\[
 V_0=(62677248488/16000000)\pi^2/2<19332
\]
(the zero frequency is absent). On any one such orbit, the sum of the squared homoclinic phase differences over its iterates is at most
\[
 \sum_{j\in\mathbb Z}\min(4,(40\pi)^2\lambda^{-2|j|})
 \le20+\frac{2(40\pi)^2\lambda^{-6}}{1-\lambda^{-2}}<21.            \tag{8}
\]
Indeed \(\|S^j \xi\bmod1\|_2\le2\lambda^{-|j|}\) on a suitable lift. Thus \(\int B^2\,du\le21 V_0\) for structural Haar \(u\). This orbitwise \(\ell^2\) estimate is substantially better here than the square of the existing Wiener norm.

By the temperature-uniform Fourier bootstrap (de8587d9 §4), \(\sup_{k\ne0}|\widehat\pi_t(k)|\le5.34\cdot10^{11}|\tau|\). Hence
\(\int B^2\,d\pi_t\le21 V_0+130000^2(5.34\cdot10^{11})|\tau|\). At the physical pin Cauchy on the same coupling disk bounds \(e^{tG_\tau/2}-1-(t/2)\tau B\) in uniform norm by \(5\cdot10^{30}\tau^2\); indeed \(|e^{tG_z/2}-1|\le4\cdot10^{11}\cdot10^{-19}\) on its boundary. Equation (6) gives an important exact square, \(1-A_t=\frac12\int(e^{tG_\tau/2}-1)^2\,d\pi_t\). Taking the square with the above error and \(\|B\|_\infty\le130000\) gives
\[
                        0\le1-A_{1/2}<13000\,\tau^2.                 \tag{9}
\]
This uses the zero-mass cancellation of the first likelihood derivative: a uniform \(O(\tau)\) affinity loss by itself would be inadequate.

It remains to identify the actual old threshold rather than a rough surrogate. For each fixed coupling parameter \(z\) near zero let \(P_z=P_S(-\phi_z/2)\). In the physical [tripling pressure proof](physical_exact_tripling_pressure_sign.md), the actual centered Hölder potential \(H-\phi_z\) is holomorphic on \(|z|\le10^{-19}\) and its centered symbolic variation and sup constants are \(\le10^{12}|z|\). On \(|z|\le10^{-20}\) one half the potential fits its future-cohomology cost \(100\) and its \(10^{-5}\) Riesz disk, using one of its three factors with the other two inactive. The normalized pressure difference \(P_z-H/2\) is thus holomorphic and bounded by \(.06\) there; subtracting the constant does not affect its derivatives. Let \(u\) denote Haar and \(b=\partial_z\phi_z|_0\). Twice differentiating the physical identity \(P_S(-\phi_z)=0\) yields \(\int b\,du=0\) and \(\int \partial_z^2\phi_z|_0\,du=V_0\). The usual second derivative of Hölder pressure is its zero-frequency dynamical variance, the same directly checked physical jet used in that source and in *physical_primitive_diagonal_phase_modulus_joint_20261208.md* §5. Thus \(P'_0=0\) and \(P''_0=(1/4-1/2)V_0=-V_0/4\). Cauchy's Taylor remainder gives
\[
 \left|(H-2P_\tau)-V_0\tau^2/4\right|
 \le\frac{.12(|\tau|/10^{-20})^3}{1-|\tau|/10^{-20}}.
\]
At the literal \(\tau=10^{-80}\) this proves
\[
               4800\,\tau^2<H-2P<5000\,\tau^2,\qquad \Delta\le H-2P,                \tag{10}
\]
using just \(h\le H\) in the second inequality. Numerically \(r\ge4\cdot10^{156}\) gives \(r(H-2P)\ge1.92>H\) and consequently the TRACE1962 sufficient margin is genuinely negative. Conversely for \(r\le10^{158}\), (7),(9) and \(\log(1-x)\ge-x/(1-x)\) give \(L_r\ge(\log2/4)e^{-261}>5000\cdot10^{-160}\ge\Delta\). This is (1) for the asserted new range.

With the same small-coupling analytic inputs, the sufficient range in this argument is of order \(|\tau|^{-2}\log(1/|\tau|)\) as the pin tends to zero *after applying each fixed-pin theorem*, rather than the old order \(|\tau|^{-2}\). The explicit native conclusion above is at the one stated physical pin and on the indicated true clock band; no dimension-uniform weak-dependent pin threshold, sharp fixed-\(r\) transition, or success of (1) for arbitrarily large \(r\) at fixed \(\tau\) is asserted.

**Dependencies and nonduplication.** FM001/FM006, TRACE625, TRACE651, TRACE1249, TRACE1910, TRACE1921 and the physical homoclinic first-response and pressure sources above; TRACE1962 (5)–(9) for the charged cap and Fourier factorization, TRACE1969 for a *different* fixed-library affinity floor; 62f6057d factor equipartition, e035152b binary subset injection and fixed-\(r\) factor entropy, de8587d9 §4 temperature bootstrap. Prior raw Parseval and the original \(\kappa_r\)-based fixed-order conditional phase law are not here claimed as new. What changes is the conditional entropy criterion, the binary replenishment bound with a quadratic physical loss, and the certified enlargement of signed cancellation on the full equal-clock displaced data. There is no assumption of independent phases at different roots or of observing an unconstrained substitute phase.
