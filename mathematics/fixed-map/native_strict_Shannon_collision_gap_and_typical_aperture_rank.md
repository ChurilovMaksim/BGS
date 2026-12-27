# Strict Shannon–collision dimension gap and product-marginal typical aperture rank

**Companion to BGS-TRACE-1889.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Separate prospective follow-up to TRACE1889; not part of its frozen proof.** All parameters and phase conventions are those of TRACE1307's literal balanced four-leg additive aperture, with \(\mu=h_*m\), \(H=\log(3+2\sqrt2)\), native \(\psi=-\phi\), \(P_L(\psi)=0\), \(\tau=10^{-80}\). Let \(\sigma=\mu*\mu\), \(s_2=h_\sigma(L)\), and let \(\mathcal P_2=P_G(\Psi)\) be the actual pressure on the compact linear equal-sum graph \(G=\{y_1+y_2=z_1+z_2\}\), \(\Psi=\psi(y_1)+\psi(y_2)+\psi(z_1)+\psi(z_2)\). Here the clock on \(G\) is the common product cat, linearly conjugate to the cat on three free coordinates.

**Theorem.** There is an explicit strict gap
\[
  \mathcal P_2+s_2>10^{-341}.                                              \tag{1}
\]
In particular the Shannon (exact pointwise, measure Hausdorff) dimension \(d_{\rm pt}=2s_2/H\) of the native convolution strictly exceeds its collision exponent \(d_{\rm coll}=-2\mathcal P_2/H\):
\[
        d_{\rm pt}-d_{\rm coll}>10^{-341}.                                 \tag{2}
\]
The two dimensions had been related by a non-strict inequality in TRACE1307. The gap is tiny but genuine; the proof uses the actual native mixed kick phases and exact analytic pressure, not a random-data comparison.

**Actual orthonormal family consequence.** At any already-verified fixed corridor exponent \(0<\alpha<b_\tau\) of TRACE1307 yielding nonlinear-charge aperture radius \(C N^{-\alpha}\) and uniform mass \(1-o(1)\), restrict to orthonormal unit vectors in the true balanced two-copy representation whose one full same-sign two-leg marginals are exactly \(I/N^2\), or uniformly \(o(1)\)-close to it in trace norm. In particular this extra condition holds for normalized vectorizations of genuine unitaries on \(\mathcal H_N^{\otimes2}\). Then every such family obeys the improved rank bound
\[
       \#\text{family}\ \le\ N^{4-\alpha d_{\rm pt}+o(1)} ,                \tag{3}
\]
in contrast to the earlier \(O(N^{4-\alpha d_{\rm coll}})\). Any specified fixed exponent sacrifice \(0<\zeta<d_{\rm pt}-d_{\rm coll}\) gives a strict polynomial improvement. This is not a bound for unrestricted near-mode subspaces (their entire two-leg marginals need not be close to flat), does not enlarge the proven holonomy corridor, and does not by itself cross the cubic exponent at the exactly critical \(\alpha=1/2\).

## 1. Compute an exact observable separating the graph Gibbs equilibrium

Use the forward source orientation \(L=S\) of the [uniform Fourier response](physical_native_all_frequency_uniform_first_response_and_peak_orbit_20261208.md); the inverse physical clock describes the same geometric equilibrium after the source frame change, so the pressure and entropy assertions are unchanged. The ordinary frequency \(a_*=(7,0)\), in this frame, has first coefficient
\[
 z_\tau(a_*)=A\tau+O(\tau^2),\qquad A=\pm\tfrac{441}{10}\tfrac{\pi}{\sqrt2},
         \quad 97<|A|<99 ,
\]
where \(A\) is real since the peak source is the singleton orbit with the real ordinary coefficient \(c_{7,0}=9/20\). Use its literally uniform error \(|z_\tau(a_*)-A\tau|<10^{-129}\) at \(\tau=10^{-80}\).

Put \(f=\cos(2\pi a_*\cdot(y_1+y_2))\) on the graph; it is also the same cosine of the outgoing sum. For four possibly different small real coupling parameters \({\bf t}=(t_1,t_2,t_3,t_4)\), let \(\Gamma_{\bf t}\) be the actual graph Hölder Gibbs equilibrium of \(\sum_i\psi_{t_i}\) and \(g({\bf t})=\int f\,d\Gamma_{\bf t}\). If some coordinates have coupling zero, those potentials are constants \(-H\). Any three coordinate projections of \(G\) identify it with three free tori by a determinant-one signed permutation/last-coordinate substitution, commuting with the common clock. Whenever at most two parameters are active, uniqueness of the Gibbs equilibrium in these free coordinates gives exactly the independent product of the active one-coordinate equilibria and Haar on unused free coordinates. Consequently:

- with zero or one active site, \(g=0\): at least one of the two sites of one shore is free Haar;
- with two active sites in **opposite** shores, use these active sites and the other input site as free coordinates; that other input is Haar, so \(g=0\);
- with two active sites in the **same** shore, \(g({\bf t})=\Re[z_{t_i}(a_*)z_{t_j}(a_*)]\) (use the same-sum expression from their shore).

Thus the exact Taylor coefficients through total order two of \(g\) at zero give on the diagonal \(t_i=\tau\),
\[
    g(\tau,\tau,\tau,\tau)=2A^2\tau^2+O(\tau^3).                            \tag{4}
\]
This treats the source coordinate projections exactly; it does not assert independence at four simultaneous nonzero coupling parameters.

Here are explicit analytic bounds on the already audited graph pressure disk, so the extremely small leading difference in (4) is not merely formal. Define
\[
  \Pi({\bf t},u)=P_G\bigl(\sum_i\psi_{t_i}+u f\bigr)+H .
\]
The source [dimension-six pressure disk](physical_exact_tripling_pressure_sign.md#an-explicit-pressure-disk-in-dimension-six), as used for distinct parameters in TRACE1307 §All-order pressure cancellation, starts from the Haar Parry coding of three free coordinates. For the un-tilted perturbed potential its centered two-sided sup and oscillation constant is \(\le10^{12}\max|t_i|\), with factor \(\theta_0^j=\lambda^{-j/4}\) on agreement at dates \([-j,j]\). For \(f\), one can take the constant \(10^4\): the adapted coding difference of \(y_1+y_2\) is at most \(40\lambda^{-j}\); Euclidean conversion costs a fixed factor \(<3\) in the source eigenbasis, and the cosine Lipschitz bound is \(2\pi\cdot7\). Thus its oscillation is bounded even by \(6000\lambda^{-j}\), or by \(10^4\lambda^{-j/4}\). Its sup norm is one. Take the smaller polydisk \(|t_i|\le R'=10^{-20},\ |u|\le U'=10^{-14}\). The combined oscillation bound is \(\le10^{-8}+10^{-10}\), and the precise one-sided cohomology transform of the cited source multiplies this by at most 100. This is \(<10^{-5}\), the source's certified resolvent contour threshold. The same rank-one pressure logarithm is consequently holomorphic there, with \(|\Pi|<.06\) (the real pressure identification by Haar-factor moment growth remains valid for the additional real continuous Hölder tilt). For real \({\bf t}\), the standard differentiated Hölder pressure identity gives \(g({\bf t})=\partial_u\Pi({\bf t},0)\). Cauchy in \(u\) therefore bounds \(g\) by \(6\cdot10^{12}\) on the coupling polydisk. The order-two expansion (4) and Cauchy on the diagonal disk give at the literal pin
\[
 |g(\tau,\tau,\tau,\tau)-2A^2\tau^2|
     \le 6\cdot10^{12}\frac{(10^{-60})^3}{1-10^{-60}}<7\cdot10^{-168}.
\]
The native sum moment \(\int f\,d\Xi_{2,2}=\Re z_\tau(a_*)^2\) differs from \(A^2\tau^2\) by at most \(2|A|\tau\,10^{-129}+10^{-258}\). Thus the graph Gibbs moment differs from that of the native canonical joining by more than \(9\cdot10^{-157}\):
\[
        g(\tau,\tau,\tau,\tau)-\int f\,d\Xi_{2,2}>9\cdot10^{-157}.          \tag{5}
\]
This is a fixed analytic difference of the actual Gibbs measures; no numerical sampling at tiny coupling is used.

## 2. A certified positive pressure gap

Write \(P(u)=P_G(\Psi+u f)\) at the common literal coupling and \(m_G=P'(0)\). For real \(|u|\le U'/2\), Cauchy on the tilt disk of §1 gives
\[
   P(u)\le P(0)+u m_G+C u^2,\qquad
       C=.12/(U')^2=1.2\cdot10^{27}.
\]
Indeed the Taylor tail is at most \(.06 (|u|/U')^2/(1-|u|/U')\). The canonical joining's entropy is exactly \(4\chi-s_2\) by conditional independence over the sum and entropy addition (separate exact-dimensional proof and TRACE1889). Its potential expectation is \(-4\chi\) since all four marginals are geometric equilibrium and \(P_L(\psi)=0\). Thus its untilted free energy is \(-s_2\). The variational inequality for this one invariant joining gives
\[
 P(u)\ge -s_2+u m_\Xi,\qquad m_\Xi=\int f\,d\Xi_{2,2}.
\]
Take \(u=(m_\Xi-m_G)/(2C)\), in the tilt disk since both moments lie in \([-1,1]\). Comparing with the upper bound yields \(\mathcal P_2+s_2\ge(m_\Xi-m_G)^2/(4C)>10^{-341}\) by (5). This proves (1).

The convolution \(\sigma\) is mixing since it is a factor of the mixing product. As an ergodic hyperbolic linear toral invariant measure it is exact dimensional with pointwise dimension \(2s_2/H\), by the same Ledrappier–Young and Barreira–Pesin–Schmeling primary inputs as the separate dimension theorem (only the two exponents \(\pm H\)). TRACE1307 identifies its collision exponent exactly as \(-2\mathcal P_2/H\). Their difference is \(2(\mathcal P_2+s_2)/H\), and \(H<2\), proving (2).

## 3. Actual typical-sum trimming with true finite coherent weights

The nonlinear total-aperture operator on the actual four-factor state space is the positive product anti-Wick effect of \(d(s(y_{\rm in}),s(y_{\rm out}))\le\epsilon\) in the \(h\) coordinates, where \(y\) stands for the physical mesh endpoints read through \(h\). Its exact finite trace is \(N^4\) times the probability of this event under four independent uniform physical mesh inputs, by the coherent resolution and the factor trace-one rank-one projectors. For a single shore let \(\sigma_N\) be the pushforward of its *product* uniform mesh probability to its nonlinear sum. The exact nearest-cell coupling from TRACE1307 gives a coupling with \(\sigma\) at distance \(\le C N^{-b_\tau}\) using the uniform physical conjugacy Hölder exponent. Thus if \(\epsilon=C_1 N^{-\alpha}\) with \(\alpha<b_\tau\), eventually the error is \(<\epsilon/4\).

Fix any \(\zeta>0\). Define the truly finite good input sums
\[
 E_N=\{t:\sigma_N(B(t,\epsilon))\le \epsilon^{d_{\rm pt}-\zeta}\}.
\]
Then \(\sigma_N(E_N)\to1\). Indeed for a coupled continuous sum \(s\) and discrete sum \(t\), the ball mass is bounded by \(\sigma(B(s,2\epsilon))\). Exact dimensionality shows that for \(\sigma\)-almost every \(s\) this is eventually \(\le(2\epsilon)^{d_{\rm pt}-\zeta/2}\le\epsilon^{d_{\rm pt}-\zeta}\), hence the exceptional probability tends to zero by dominated convergence. This does not claim uniform pointwise rates or infer absolute continuity.

Intersect the finite aperture indicator with the indicator of \(E_N\) on the input sum; let \(A_N^\sharp\) be its positive coherent effect. Its trace is at most
\[
 N^4\int_{E_N}\sigma_N(B(t,\epsilon))\,d\sigma_N(t)
          \le N^4\epsilon^{d_{\rm pt}-\zeta}.
\]
Any vector with input shore density \(I/N^2\), or uniformly \(o(1)\) trace norm discrepancy, has input good-event Husimi probability \(1-o(1)\) because its product coherent marginal is exactly the product mesh law in the flat case and coherent measurement is a trace-norm contraction. Every considered family vector has original aperture mass \(1-o(1)\) by its assumed actual corridor hypothesis. Union bound for the joint positive measurement gives expectation of \(A_N^\sharp\) at least \(1-o(1)\), uniformly over the family. Summing over the orthonormal family and using positivity gives cardinality at most \((1-o(1))^{-1}\operatorname{Tr}A_N^\sharp\). This proves the claimed exponent for every fixed \(\zeta>0\), hence the exponent form (3) by taking each fixed sacrifice arbitrarily small. The bound never substitutes weak one-body uniformity for the full input-product marginal. The strict exponent improvement over the collision estimate uses (2); its scientific value is a new, rigorous thermodynamic discrimination and a true finite rank improvement under verified marginal/corridor conditions, not a full native BGS tensor gap.
