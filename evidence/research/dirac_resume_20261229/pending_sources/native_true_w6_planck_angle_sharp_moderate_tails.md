# Local and sharp moderate radial laws under a Planck-scale angular test of genuine primitive W6 coefficients

Let N be odd, N<m<2N, and keep the original zero-characteristic operator at the fixed literal coupling. Write P_m for its *genuine* rooted least-m classical orbits, beta_x for the actual W6 root phasor, L_x=log|beta_x| and theta_x=arg(beta_x)/(2 pi) in the circle of length one. Thus z_gamma=m beta_gamma is the phasor on a once-counted geometric primitive. Write Pi(q)=P_F(-q phi/2), phi=log J^u F, Z(q)=sum_(x in P_m) exp(q L_x), and Pr_q for the corresponding positive normalized law. All constants are for the fixed map; in particular a very small positive variance does not imply a numerical onset at modest dimensions. We allow real q in a fixed slightly enlarged compact interval containing [0,2], for example [-1/8,17/8].

**Angular uniformity at central scale.** There is c>0 such that, for *every* nonnegative real trigonometric polynomial G on the circle, of integral 1 and degree at most cN, tilting Pr_q by G(theta) and normalizing gives
$$
\sup_y\left|\Pr_{q,G}\left\{\frac{L-m\Pi'(q)}{\sqrt{m\Pi''(q)}}\le y\right\}
                         -\Phi(y)\right|\le C/\sqrt m .\tag{1}
$$
Uniform over the detector, including moving centers, dimension-dependent coefficients, and Fejer kernels with peak of order N. Pi''(q)>0. This is a relative conditional central limit with a rate, not merely a weak product marginal. There is also exponential total-variation independence if the radial observable is measured with any fixed Schwartz nonnegative density g of integral one whose Fourier transform is supported in a sufficiently small fixed neighborhood of zero in the *unscaled* L variable. More precisely the density sum_x Pr_(q,G)(x) g(y-L_x) differs from its G=1 counterpart by O_g(exp(-c' m)) in L1(dy). The smoothing is only a way of specifying deterministic tests; it is not applied in (1) or the sharp tails below.

**Sharp rare tails.** Take t=t_N nonzero real, |t| -> 0 and |t| sqrt(m) -> infinity, and let
$$
\begin{aligned}
 x_t&=\Pi'(q+t),& v_t&=\Pi''(q+t),&
 H_t&=\{t(L-m x_t)\ge0\},\\
 J_t&=t x_t-\Pi(q+t)+\Pi(q),&
 T_t&=\frac{\exp(-mJ_t)}{|t|\sqrt{2\pi m v_t}},&
 \epsilon_t&=|t|+(mt^2)^{-1}+N^{-1}.
\end{aligned}
$$
Uniformly for all the preceding detectors,
$$
\Pr_{q,G}(H_t)=T_t(1+O(\epsilon_t)).\tag{2}
$$
The same estimate holds for the unnormalized expectation E_q[G(theta) 1_(H_t)]. For every hard arc I, uniformly in its center and length |I|,
$$
\begin{aligned}
 \Pr_q(H_t,\theta\in I)&=T_t[\,|I|+O(\epsilon_t |I|+N^{-1})\,],\\
 {\mathbb E}_q[e^{2\pi i\theta}\mathbf 1_{H_t}\mathbf 1_I(\theta)]
   &=T_t\left[\int_I e^{2\pi i u}du+O(\epsilon_t |I|+N^{-1})\right].
\end{aligned}\tag{3}
$$
Thus every arc much wider than 1/N has the sharp *relative* tail probability, without requiring that its length times the already rare radial probability dominate 1/N. This includes very small probabilities exp(-o(m))/N up to factors tending to infinity. At scales t beyond o(1) the proof does not give the sharp prefactor.

**Signed opposite geometric shores.** At q=1 define, for two separately chosen t_+,t_- in (2) and disjoint arcs I_+,I_-, the sets A_+,A_- of genuine geometric primitives with the indicated actual angle and radial tail. Then
$$
\begin{aligned}
 \sum_{\gamma\in A_+,\eta\in A_-}z_\gamma\overline{z_\eta}
 &= Z(1)^2 T_{t_+}T_{t_-}\,(J_++E_+)(\overline{J_-}+E_-),\\
 J_\pm&=\int_{I_\pm}e^{2\pi i u}\,du,\qquad
 |E_\pm|\le C(\epsilon_{t_\pm}|I_\pm|+N^{-1}).
\end{aligned}\tag{4}
$$
For opposite centers a half-turn apart and widths 1/N << d_+,d_- <= 1/4, the negative real subtotal is therefore asymptotic to
$$
 e^{2m\Pi(1)} T_{t_+} T_{t_-}\,\frac{\sin(\pi d_+)\sin(\pi d_-)}{\pi^2} ,
$$
with each T evaluated at q=1. These are signed sums of the actual fixed map, including all products in the indicated sectors, not independent random phases. The angle cutoff is physical and necessary in this last evaluation. The angular integral of the leading term on the full circle is zero, while its allowed error in unnormalized units dwarfs the missing order-one unfiltered plateau. Nothing here determines V_N, the signed -4/3, a local spectrum, or the highly oscillating radial detector K=N of TRACE2225/2235/2242.

## 1. Native inputs, and the zero angular mode

Use TRACE625 (W1--W6) and TRACE1915 (1)--(5); the earlier weak Haar-angle/Gaussian-log-modulus theorem at squared weights is explicitly credited (physical_primitive_diagonal_phase_modulus_joint_20261208.md). In bare coordinates and on the fixed-root group, let H=log(3+2 sqrt(2)). The exact real-base Wiener extension of L is -m H/2 + A with ||A||_A <= omega m, omega=.00021, for large N. Exact root angles have for each nonzero integer k the cap
$$
\left|\sum_{x\in\mathrm{Fix}} |\beta_x|e^{2\pi i k\theta_x}D(x)\right|
 \le C |k| N e^{C_1|k|}\|D\|_{\mathcal A} .
$$
This is a finite-Wiener restriction including the physical transverse remainder. The true minus classical relation, from TRACE1249 (2) and p_h-p_0=O(N^{-2}), is uniformly
$$
|L-S_m u|\le C/N,\qquad u=-\tfrac12\phi \text{ in periodic sums}.\tag{5}
$$
Write Z_cl(s)=sum_(P_m) exp(s S_m u). On a fixed complex neighborhood of each real q in the stated compact interval, the ordinary mixing Ruelle periodic trace estimate is
$$
 Z_{\rm cl}(q+z)e^{-m\Pi(q)}
      =e^{m[\Pi(q+z)-\Pi(q)]}+O(e^{-\eta m}).\tag{6}
$$
with analytic error and uniform constants by compactness, after decreasing the neighborhoods. For clarity, this uses *leading coefficient one*, not just bounded distortion. Apply the proof of Parry--Pollicott, Asterisque 187--188 (1990), Thm. 5.5(ii), pp.81--84, to the mixing finite Markov coding potential qu-Pi(q) and its complex perturbation zu. See also the representative-cylinder proof in the earlier weak joint theorem section 3, or weighted_periodic_equidistribution.md (3.3). The finite rectangular partition for the underlying linear toral automorphism has boundary in finitely many irrational stable/unstable leaves, each containing at most one rational toral point. Only finitely many physical periodic orbits can thus ever meet it, each with a uniformly bounded coding multiplicity. These weights are negligible at the normalized pressure scale: every classical e^{S_m u} lies between exp[-Hm/2 +/- omega' m] with omega'=.001, by (5) and the displayed Wiener bound. The full fixed count is asymptotic to e^{Hm}, the imprimitive count is <=C m e^{Hm/2}. Hence both imprimitive and boundary weights are exp-small relative to exp(m Pi(q)) throughout this compact interval and a small complex neighborhood of each q (on the boundary finite cycles the same estimate includes any non-period-preserving symbolic fibers). This also verifies native primitive rather than only symbolic (6). Pi''(q) is the thermodynamic variance, positive for all these q: zero would make u cohomologous to a constant by Parry--Pollicott Prop.4.12; different physical fixed-point unstable multipliers (FM006) contradict the necessary periodic equality. At the coding level cohomology would force equal averages also on any periodic lift of each such point (some multiple of its period exists by bounded fiber). Thus v is bounded away from zero on the fixed compact interval, existentially. Equation (5) gives Z(q)=e^{m Pi(q)}(1+O(1/N)) uniformly and a relative O(1/N) pointwise comparison of the normalized true and classical q weights.

For the centered classical S_m u under its classical q-weights, (6) gives the usual O(1/sqrt m) Kolmogorov approximation after division by sqrt(m v_q). Details: the third derivative of Pi is uniformly bounded in a fixed neighborhood. With frequency y in standardized units, for |y| <= a sqrt m, small fixed a, the real part of each centered Taylor exponent along the comparison to -y^2/2 is <=-c y^2, so the characteristic function differs from its normal counterpart by O(m^{-1/2}|y|^3 e^{-c y^2}) plus an exp-small analytic partition error. Near zero that error vanishes after normalization, with derivative exp-small times a polynomial by Cauchy; alternatively truncate the smoothing integral at e^{-cm} and use the bounded variables. The usual Esseen smoothing inequality, cutoff a sqrt m, now gives the rate. Changing the measure using (5) costs O(1/N) in total variation, and changing the standardized observable costs O(1/(N sqrt m)); normal bounded density plus the preceding estimate proves (1) for G=1. No high-frequency nonlattice assumption or asymptotic distinction beyond this order is required.

## 2. Simultaneous fixed radial bandwidth and linear angular bandwidth

For q in the compact set, |b| <= b_0 with b_0>0 sufficiently small fixed, and 0<|k|<=cN, one has
$$
\left|\mathbb E_q e^{2\pi i k\theta+i b L}\right|+
 m^{-1}\left|\mathbb E_q L e^{2\pi i k\theta+i b L}\right|\le C e^{-c' m}.\tag{7}
$$
Indeed in the exact cap use D=exp((q-1+ib)L). Its finite Wiener cost is at most
exp[-(q-1)Hm/2+(|q-1|+|b|)omega m]; the unimodular constant from ib(-Hm/2) is harmless. One extra L costs only O(m) in this algebra. The normalized full-root mass is >=c exp[(1-q/2)Hm-|q|omega m]; removing imprimitive roots in these tests costs <=C m^2 exp[-(H/2-2|q|omega)m]. Thus cN angular harmonics and the factor |k|N exp(C_1 |k|) fit strictly inside the positive exponential margin in the stated band for sufficiently small c. The constants for the zeroth angular mode in section 1 can require a smaller b_0; both margins are fixed.

Since |\hat G(k)|<=1, summing (7) over the <=2cN nonconstant modes gives E_q G(theta)=1+O(exp(-c'm)). The normalized tilted characteristic function of L consequently differs from that under Pr_q by exp-small terms throughout |b|<=b_0, with its first derivative also exp-small after decreasing the exponent. The same holds for the standardized L on |y|<=a sqrt m, reducing a if needed; the fixed affine multiplier for centering adds only a polynomial derivative cost. The difference vanishes at zero and the smoothing integral divided by |y| has exp-small error, while the cutoff costs O(m^{-1/2}); this proves (1). For the TV assertion apply Fourier inversion/Plancherel to the product with the fixed smooth transform of g. Both that product and its derivative have exponentially small L2 norms, hence for its inverse transform d the norms ||d||_2 and ||y d||_2 are exp-small. Cauchy--Schwarz with (1+y^2)^(-1/2) proves the L1 claim, uniform over detectors, without an unproved exponential tail bound on g.

## 3. Tilt, sharp prefactor, and angular unmasking

Changing from q to q+t is an exact measure change because the same *actual* L occurs both in the weights and in the event. In standardized tilted units Y=sgn(t)(L-m x_t)/sqrt(m v_t), U=|t|sqrt(m v_t), the remaining expectation under Pr_(q+t,G) is E[e^{-UY}1_(Y>=0)]. The test has variation at most two, so (1) changes this expectation from its standard-normal value by O(m^{-1/2}), including any atom at 0. For U->infinity the Gaussian integral is (2 pi)^(-1/2) U^(-1)(1+O(U^(-2))): integrate after scaling y by U, using 0<=1-exp[-z^2/(2U^2)]<=z^2/(2U^2). The absolute O(m^{-1/2}) error becomes relative O(|t|) since v_t is bounded. The remaining factor is exactly Z(q+t)/Z(q) exp(-t m x_t) times E_(q+t)G/E_q G, giving exp(-m J_t)(1+O(1/N)); this proves (2) in either direction. One cannot replace Pi by a quadratic rate in the full interval t=o(1).

For explicit arc transfer, normalize E_q[1_(H_t) 1_(theta in du)] by its total mass to get a circle probability nu. The result gives integral G dnu=1+O(epsilon_t) for every nonnegative polynomial of mean one and degree <=cN, uniformly. A degree-J Fejer kernel centered anywhere is >=c_0 J on the central arc of length 1/J, so all such arcs have nu-mass O(1/J), J a fixed small multiple of N. The interval indicator convolved with the normalized square of the Fejer kernel is a nonnegative polynomial of degree <2J<=cN and integral |I|. At distance s to the boundary the direct convolution error is <=C(1+Js)^(-3); each shell has nu-mass O(1/J), even when the interval is shorter than 1/J. Therefore nu(I)=|I|+O(epsilon_t |I|+1/N). The same estimate for every subarc of I and Stieltjes integration by parts on I with the smooth phase e^{2 pi i u} yield the second bound of (3); boundary atoms are O(1/N). Both equations multiply back the unfiltered tail mass T_t(1+O(epsilon_t)). For (4), each qualifying primitive geometric orbit has exactly m qualifying roots with the same beta and L. The ordered signed pair sum is the product of the two rooted amplitudes because the angular shores are disjoint. The earlier normalization for Z(1) then gives the claimed leading constant and sign.

**A second local consequence.** If the true unwrapped L is in any interval [m Pi'(q)+a sqrt(m v_q), m Pi'(q)+a sqrt(m v_q)+D] with a bounded, 1<< D << sqrt m, the probability under every detector in (1) is
$$
 \frac{D}{\sqrt{2\pi m v_q}} e^{-a^2/2}
       \bigl(1+O(1/D+D/\sqrt m)\bigr).
$$
Subtract the two CDFs in (1). The same arc-kernel argument gives this factor times [|I|+O((1/D+D/sqrt m)|I|+1/N)] under a simultaneous sharp angular arc (interpreting the displayed Gaussian leading factor without its own relative error there). In particular opposite signed sectors can be evaluated at joint probabilities on each shore as small as order D/(N sqrt m) times a slowly diverging factor, without relying on pressure only. Fixed-width hard real L intervals, arbitrary radial microscopic wrapping, and the unfiltered scalar do not follow.
