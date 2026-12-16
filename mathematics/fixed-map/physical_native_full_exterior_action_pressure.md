# Classical action angles and absolute pressure in the full geometric exterior

**Claim:** BGS-TRACE-802. **Date:** 16 December 2026.

## Scope and main statements

Use the original zero-character fixed-strength \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), and odd \(N\). Write \(F=HLH^{-1}\), \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), and \(G_m=\operatorname{Fix}(L^m)\). The geometric root coefficient \(\beta_{N,m}(x)\), \(x\in G_m\), is the exact coefficient of the unmodified trace, not the coefficient of a quantum position-history filter. All statements below are uniform in the canonical band \(5N/4\le m\le7N/4\); the proofs also apply on fixed compact subbands of \(N<m<2N\).

Let \(b_x=|\beta_{N,m}(x)|\), \(Z=Z_{N,m}=\sum_{G_m} b_x\), \(\rho=N/Z\), and \(\nu_{N,m}(x)=b_x/Z\). Write \(\theta_x=2\pi N\mathscr A_m(x)\pmod{2\pi}\) for the **classical** winding-corrected action angle specified below. In general \(\theta_x\) is not \(\arg\beta_{N,m}(x)\). Let \(p(t)=P_L(-t\phi)\), where \(\phi\) is the pulled-back physical unstable log multiplier; put \(P=p(1/2)>0\).

The geometric exterior used here deletes equal-cyclic-native-word pairs (including rotations), the full displacement saturation of almost equal native position codes in TRACE-800, and, optionally, all pairs with an imprimitive shore. The same conclusions hold if one deletes only the smaller saturated one-pulse family of TRACE-801 (together with its transpose) instead of the full TRACE-800 family. All are Boolean exclusions. On the exterior use the **positive** pair weights \(b_x b_y\) and divide by their total. Then:

1. Under the single-root law \(\nu_{N,m}\), the discrepancy of classical angles on intervals is \(O(\rho^{1/2})\). Under the exterior pair law the discrepancy of \(\theta_y-\theta_x\) on intervals is \(O(\rho^{2/3})\). Both are exponentially small in \(m\). The exponent here uses the exact logarithmic amplitude factor of TRACE-625, but the prior TRACE-625 \(O(1/N)\) discrepancy concerns the **actual coefficient phase**, not this classical angle.
2. On the exterior, selecting the positive or negative halfcircle of the **classical** difference angle gives an actual signed coefficient sum (real under transposition) whose ratio to \(Z^2\) is
\[
  \pm\frac1\pi\,\left|\mathbb E_{\nu_{N,m}} e^{i\delta_x}\right|^2
       +O(\rho^{2/3}),                                                        \tag{1}
\]
where \(\delta_x\) is the exact residual phase in (2) below and \(\bigl|\mathbb E e^{i\delta_x}\bigr|\longrightarrow1\). This is not a classification by the sign of a measured quantum coefficient. For the purely classical payoff \(\cos_+(\theta_y-\theta_x)\), the ratio to \(Z^2\) is \(1/\pi+O(\rho)\); for the corresponding negative part it is \(-1/\pi+O(\rho)\).
3. For the canonical squared tent \(w(t)=16(1-4|t-\tfrac32|)_+^2\) let \(\mathcal A_N\) denote the exterior absolute mass with the original \(N^{-2}\) normalization and weight \(w(m/N)\). Then
\[
 \mathcal A_N=(256+o(1))N^{-4}e^{(7/2)PN}
          \sum_{j=0}^{\infty}(u_N+j)^2e^{-2P(u_N+j)},\qquad
 u_N=\{7N/4\}\in\{1/4,3/4\}.                                                  \tag{2a}
\]
The two classically selected halfcircles contribute respectively \(+(1/\pi+o(1))\mathcal A_N\) and \(-(1/\pi+o(1))\mathcal A_N\) to the **actual signed** canonical sum. The entire signed exterior is only controlled here by the older scalar bound and the stated deletions; none of these enormous signed parts determines an order-one net.

## 1. The exact frequency transport and its prior boundary

We use [TRACE-625, equations (W5)–(W6)](physical_native_exact_wiener_sector_harmonics.md#4-absorbing-the-transverse-trace-without-an-additive-error). To avoid confusing its logarithmic amplitude with the geometric action, denote the former by \(B_{K,m}\). For every integer \(K\ge N\), the exact plane sector coefficient obeys, on \(G_m\),
\[
 b_{K,m}(x)=c_{K,m}\lambda^{-m/2}
          e(K\mathscr A_m(x))\,\exp B_{K,m}(x),\qquad |c_{K,m}|=1,\quad
 \|B_{K,m}-S_m a_0\|_{\mathcal W}\le C(m/K+.22^m),                                \tag{2}
\]
where \(e(z)=e^{2\pi iz}\), \(a_0\) is real, \(\lambda=3+2\sqrt2\), and \(\mathcal W\) is the ordinary bare Fourier Wiener algebra. Restriction to \(G_m\) cannot increase its norm, and every bare Fourier mode becomes a finite-group character. The exact transverse trace is inside \(B_{K,m}\), not discarded; in particular this is a norm bound on an exact multiplier with no additive remainder. At the physical odd \(N\), \(b_{N,m}\) and \(\beta_{N,m}\) agree up to a common unit scalar. Thus \(b_x=\lambda^{-m/2}\exp(\Re B_{N,m}(x))\), and the actual phase, apart from a common scalar, is \(\theta_x+\delta_x\) with \(\delta_x=\Im B_{N,m}(x)\).

The [exact all-character comb cap, equation (2)](physical_primitive_diagonal_phase_modulus_joint_20261208.md#1-exact-sector-inputs-and-replication-in-integer-dimension) states
\[
 \sup_{\chi\in\widehat G_m}\left|\sum_{x\in G_m}\chi(x)b_{K,m}(x)\right|\le K
 \quad\text{for every positive integer }K.                                     \tag{3}
\]
In particular even \(K=|k|N\) is permitted here. The exact auxiliary object at such \(K\) is the plane comb return on its \(K\)-dimensional moving fibre. Integer-\(K\) lattice operators form an honest abelian representation; their metaplectic covariance uses \(L\equiv I\bmod2\). Periodization identifies each character trace with that of a unitary return on the fibre. This is not an even-dimensional identification with the original finite midpoint convention; only the anchor \(K=N\) uses that identification and is odd.

For \(k\ne0\) and fixed real \(\ell\), compare the numerator for
\[
 R_{\ell,m}(k)=\mathbb E_{\nu_{N,m}}\exp(i k\theta_x+i\ell\delta_x)
\]
to \(b_{|k|N,m}\) if \(k>0\), and to its conjugate if \(k<0\). For \(k>0\) the multiplier, apart from a common unit scalar, is exactly
\[
 \exp\bigl(\Re B_{N,m}+i\ell\Im B_{N,m}-B_{kN,m}\bigr).                           \tag{4}
\]
For \(k<0\) replace the last logarithm by \(\overline{B_{|k|N,m}}\). The real reference \(S_m a_0\) cancels, including for negative \(k\). Thus (2), the algebra exponential bound, and \(m/N=O(1)\) give a Wiener norm \(O_\ell(1)\), **independent of \(k\)**. From (3),
\[
 |R_{\ell,m}(k)|\le C_\ell\, |k|\rho,\qquad k\ne0.                              \tag{5}
\]
More generally, insertion of a fixed bare Wiener function multiplies the right side by its Wiener norm. For the true quantum phase harmonic one instead has \(\ell=k\). The bound then becomes the exact prior \(|k|\rho \exp(C|k|)\) in [TRACE-625 W1–W2](physical_native_exact_wiener_sector_harmonics.md), which yields prior W7. It is precisely fixing \(\ell\), rather than making it grow with \(k\), that permits the exponentially high bandwidth in (5).

## 2. Angular discrepancy and classically selected signed coefficients

For a probability on the circle with \(|\widehat\mu(k)|\le C |k|\rho\), take a Fejér kernel of degree \(K\) with \(K\asymp\rho^{-1/2}\). The sum of the nonconstant coefficient bounds up to \(K\) is \(O(1)\), so positivity gives \(O(1/K)\) probability in each arc of length \(1/K\). The normalized square of this kernel is a Jackson kernel \(J_K\) of degree less than \(2K\), with tail
\(J_K(t)\le CK(1+K\|t\|)^{-4}\), where \(t\) is measured in turns. Replacing an arc indicator by its convolution with \(J_K\) therefore costs \(O(1/K)\) in expectation: divide into strips of width \(1/K\) about its two endpoints and sum the tail. The convolution's indicator Fourier coefficients are \(O(1/|k|)\) for \(k\ne0\), so its nonconstant integrated part is \(O(K\rho)\). Together these costs give \(O(\rho^{1/2})\). This is the Jackson argument of [TRACE-625, §5](physical_native_exact_wiener_sector_harmonics.md#5-unconditional-sharp-scale-angular-accuracy-for-the-absolute-root-law), with a different bandwidth enabled by (5).

In the independent absolute two-root law the nonconstant Fourier coefficients of \(\theta_y-\theta_x\) are
\(\lvert R_{0,m}(k)\rvert^2\le Ck^2\rho^2\). Now choose \(K\asymp\rho^{-2/3}\); the Fejér sum is \(O(K^3\rho^2)=O(1)\) and the convolution error is \(O(K^2\rho^2)\). The discrepancy is therefore \(O(\rho^{2/3})\). The same proof gives the marked discrepancy against a fixed bare two-root Wiener function \(D(x,y)\): tensoring (4) and (3) bounds the nonconstant mixed moments by \(C k^2\rho^2\|D\|_{\mathcal W}\); endpoint replacement costs at most \(\|D\|_\infty O(1/K)\). Compare against the unmarked absolute-law mean of \(D\) times the Haar length.

Let \(I_+=\{t:\cos t>0\}\) and \(I_-=\{t:\cos t<0\}\). Write \(\Theta=\theta_y-\theta_x\), \(\Delta_\delta=\delta_y-\delta_x\). For the complex payout \(1_{I_\pm}(\Theta)e^{i(\Theta+\Delta_\delta)}\), replace the arc indicator by \(1_{I_\pm}*J_K\) as above, with error \(O(1/K)\) since the other factor has unit modulus. In the convolution expansion the mode \(j=-1\) is exceptional: multiplying by \(e^{i\Theta}\) leaves the pure subprincipal mode, whose expectation is \(|R_{1,m}(0)|^2\). Its coefficient tends to \(\pm1/\pi\); in fact multiplication by the fixed-\(j\) Jackson Fourier coefficient changes it by \(O(1/K)\), using the \(O(1/K)\) first absolute moment of the kernel. All other terms have expectation \(\lvert R_{1,m}(j+1)\rvert^2\le C(j+1)^2\rho^2\) by (5), and their sum with the arc Fourier factors costs \(O(K^2\rho^2)\). This proves (1) on the full product law.

The ordinary fixed-\(h\) geometric expansion, [equation (3) of the primitive diagonal phase/modulus source](physical_primitive_diagonal_phase_modulus_joint_20261208.md#1-exact-sector-inputs-and-replication-in-integer-dimension), gives
\[
 \delta_x=h_N S_m b(x)+O(N^{-1}),\qquad h_N=(2\pi N)^{-1},
\]
with a fixed real continuous function \(b\). The half-pressure periodic Gibbs laws obey the weak law for \(S_m b/m\): approximate \(b\) uniformly by Hölder functions and use the analytic periodic pressure estimates for a fixed Hölder perturbation of \(-\phi/2\). In detail, centering a Hölder approximant by its equilibrium mean, pressure differentiability and the exponential moment bound give concentration for each fixed deviation by Chernoff, and uniform approximation controls the deviation of \(b\). The true law \(\nu_{N,m}\) differs by \(O(N^{-1})\) in total variation from the normalized weights \(e^{-S_m\phi/2}\), by the same coefficient formula. Since \(m/N\) is bounded, \(\delta_x-h_Nm\int b\,d\mu_{1/2}\to0\) in probability, uniformly on the band. Hence \(|R_{1,m}(0)|\to1\).

There is also a first correction to this subprincipal factor. The coefficient \(b\) is the periodic first amplitude-phase jet \(b_1\) of [TRACE-599, §4](physical_native_four_switches_intrinsic_cell.md), which has positive Hölder regularity after pulling back by \(H\). Set
\[
 \sigma_b^2=\left.\frac{d^2}{dz^2}P_L(-\phi/2+z b)\right|_{z=0}.
\]
The normalized weighted periodic partition function at this Hölder perturbation has an exponentially accurate analytic pressure expansion. Its second and fourth moment consequences are \(\operatorname{Var}(S_m b)=m\sigma_b^2+O(1)\) and fourth centered moment \(O(m^2)\) under the uncorrected half-pressure weights. The \(1+O(N^{-1})\) relative correction to those weights changes the variance by only \(O(m/N)\): center the observable at its uncorrected mean before comparing the two probabilities, and use Cauchy–Schwarz for the shift of the mean. For two independent roots, the squared subprincipal difference therefore has mean \(2h_N^2m\sigma_b^2+O(N^{-3/2})\), with fourth moment \(O(N^{-2})\). Here the \(O(N^{-1})\) uniform phase remainder in \(\delta_x\) makes only an \(O(N^{-3/2})\) cross error with the fluctuations. Expanding the cosine of that difference gives
\[
 |R_{1,m}(0)|^2
   =1-\frac{m\sigma_b^2}{4\pi^2 N^2}+O(N^{-3/2}).
\]
No claim that \(\sigma_b^2\) is strictly positive is needed. This common correction affects both halfcircle payouts, not their signed net.


For the purely classical positive-part payout the angle function \(\cos_+\) is continuous and piecewise smooth with Fourier coefficients \(O(k^{-2})\). Its Haar mean is \(1/\pi\). Summing \(k^{-2}\min(1,Ck^2\rho^2)\) over nonzero \(k\) costs \(O(\rho)\); the signed negative part is identical with the opposite mean. This gives a stronger error than bracketing the discontinuous arc times the actual quantum phase. No such improved error is claimed for a discontinuous base-root-dependent selection.

## 3. Exterior deletions and the canonical prefactor

All omitted sets are estimated in **absolute** mass before applying the angular conclusions. The [same-cyclic-code geometric result, TRACE-799](physical_native_exact_seven_code_subtotal.md) gives equal-code absolute mass \(O(m)\): same-cycle roots give \(m(1+o(1))\) and distinct cycles are exponentially small by the exact affinity bound. For the [one-pulse few-symbol result](physical_native_one_pulse_sharp_discrepancies.md), at each clock the saturated displacement graph and its transpose have at most \(2m^2\) displacement-and-root-offset witnesses over each base root. For each fixed witness its full absolute sum over roots is \(O(1)\) by Cauchy–Schwarz and \(\sum|\beta|^2=O(1)\) (exact cyclic equality makes rotation costs harmless). This gives an \(O(m^2)\) bound regardless of the sharp cutoff. More generally the full [almost-code displacement saturation, TRACE-800](physical_native_near_code_saturation.md) uses \(e^{o(m)}\) displacement directions, each of absolute mass \(O(1)\) before the at most \(m\) choices of cyclic alignment, by the same Cauchy–Schwarz argument. Its entire deleted absolute mass is therefore \(e^{o(m)}\). The angular conclusions hold after either deletion.

The optional imprimitive removal needs a different estimate: its absolute pair mass can be larger than polynomial, but small enough here. The root absolute sum of proper periods \(q\le m/3\) is exponentially small, by \(O(m\lambda^{m/3})\) roots and \(O(5^{-m/2})\) for each. The double repeats have absolute sum \(O(1)\), because the square root of the weight at period \(m=2q\) is the diagonal weight at period \(q\), whose total is bounded. See [the unmarked root accounting in TRACE-768 §5](physical_native_negative_ap_relinked_primitive_family.md#5-accounting-consequence-using-the-prior-unmarked-diagonal). Pairing those \(O(1)\) weights with all roots costs \(O(Z)\). Thus the relative difference between the exterior and full positive product laws is \(O(Z^{-1}+e^{o(m)}/Z^2)\), smaller than \(\rho\) and \(\rho^{2/3}\). All normalized interval and payout estimates survive the deletions. The exterior is symmetric under exchange of shores: TRACE-800 uses a symmetric direction set and any cyclic alignment, and if using just the pulse deletion the transpose is included. Both halfcircle selectors are symmetric under negating the action difference, so their actual signed sums are real. Exact cyclic equality of the winding-corrected action, not an arbitrary geometric translation, is used for any independent re-rooting in the removed families.

The Gibbs pressure sum for the absolute root weight gives, uniformly on the band,
\[
 Z=e^{Pm}\bigl(1+O(N^{-1})+O(e^{-c m})\bigr).
\]
For clarity, the normalized periodic pressure argument in [primitive diagonal phase/modulus §3](physical_primitive_diagonal_phase_modulus_joint_20261208.md#3-the-gaussian-marginal-under-true-periodic-diagonal-weights) applies at \(t_0=1/2\) by subtracting \(p(t_0)\) from the potential before using the same normalized Ruelle–Perron–Frobenius spectral gap. Passing from the mixing symbolic period sum to the geometric sum costs only exponentially small weighted boundary roots: for a bare Markov partition only finitely many periodic rational points lie on its stable/unstable boundary leaves. The Gaussian formula supplies the \(O(N^{-1})\) relative magnitude correction. Finally \(P>0\), for instance by the pressure variational principle and the actual small perturbation of the cat log multiplier in the [physical pressure estimates](physical_exact_tripling_pressure_sign.md).

At the right endpoint set \(m=\lfloor7N/4\rfloor-j\), \(j\ge0\), and \(u_N=\{7N/4\}\). For every fixed \(j\), eventually \(w(m/N)=256(u_N+j)^2/N^2\), exactly. The inequality \(w(t)\le256(7/4-t)^2\) on the whole band gives a uniform summable majorant \((u_N+j)^2 e^{-2P(u_N+j)}\) after factoring \(N^{-4}e^{(7/2)PN}\). Dominated convergence on each odd residue class gives (2a), with \(u_N=3/4\) for \(N\equiv1\bmod4\) and \(u_N=1/4\) for \(N\equiv3\bmod4\). The uniform \(|R_{1,m}(0)|\to1\) and the bounded stripe errors from §2 yield the two actual signed halfcircle asymptotics at exactly this prefactor. No continuum integral over the final \(O(1)\) clocks may replace the residue-dependent sum, since the exponential pressure confines the absolute mass to that range.

In particular the absolute-weighted mean of \(m\) in the canonical sum is \(7N/4+O(1)\). Together with the subprincipal correction in §2 this gives, denoting the two actual canonical signed subtotals by \(\mathcal S_{N,\pm}\),
\[
 \frac{\mathcal S_{N,\pm}}{\mathcal A_N}
   =\pm\frac1\pi\left(1-\frac{7\sigma_b^2}{16\pi^2 N}\right)
          +O(N^{-3/2}).
\]
The exponentially small angular and deletion errors are absorbed at this relative scale.


## 4. Optional joint half-tilt logarithmic modulus law

Let \(\chi_{1/2}=-p'(1/2)\). Under \(\nu_{N,m}\) the variable
\[
 X_{N,m}=\frac{\log|\beta_{N,m}|+m\chi_{1/2}/2}{\sqrt m}
\]
converges to \(\mathcal N(0,p''(1/2)/4)\), allowing the usual zero-variance interpretation. Indeed replace its logarithm by \(-S_m\phi/2\) at uniform \(O(N^{-1})\) cost. The characteristic function of the resulting variable is given by the periodic pressure quotient at \(1/2+i\xi/(2\sqrt m)\) with the centering factor; the same normalized periodic pressure argument removes the exponentially small errors. Pressure Taylor expansion gives the stated variance. For joint tests multiply \(\exp(ik\theta_x+i\ell\delta_x)\) by the centered log-modulus Fourier mark. By [the zero-Planck Wiener input, equation (5)](physical_primitive_diagonal_phase_modulus_joint_20261208.md#2-a-small-wiener-norm-only-at-zero-planck-parameter), \(\phi=\log\lambda-2v\) with \(v\) in the bare Wiener algebra. Thus a fixed-\(\xi\) mark \(\exp[-i\xi S_m\phi/(2\sqrt m)]\) has Wiener norm at most \(\exp(C_\xi\sqrt m)\) by norm convolution and isometric pullback by \(L\), which is beaten by \(Z\) in (5). For nonzero fixed classical harmonics the joint Fourier modes tend to zero; for the true coefficient angle use the prior W2 with fixed \(k\). The Gaussian marginal and these mixed Fourier limits give Haar angle independent of the Gaussian log modulus. This is the **half-pressure** tilt, not the squared-modulus tilt in the primitive diagonal theorem.

## Boundary of the result

The signed full trace is the first true angular harmonic on a scale far smaller than the absolute pressure mass. The two exterior halfcircle terms above have order \(N^{-4}e^{(7/2)PN}\) and cancel at leading order. For the specified exterior, the normalized **net** is still \(O(N)\) by the crude \(|\operatorname{Tr}U_N^m|\le N\) bound and the stated deletions (the optional imprimitive trace amplitude is \(O(1)\) per clock). For clarity, if the imprimitive deletion overlaps a saturated displacement family, each displacement and offset leaves at most the number of imprimitive roots on the selected shore. This is at most a polynomial times \(\lambda^{m/2}\), and the uniform pair coefficient is \(O(5^{-m})\). The subexponential direction count therefore makes this intersection negligible. The intersection with the same-code deletion is bounded by that deletion's absolute \(O(m)\) mass per clock. The signed net divided by \(\mathcal A_N\) is at most \(O(N^5e^{-(7/2)PN})\), already a consequence of this crude information; neither the angular bound nor the exact pressure prefactor improves it. In particular there is no estimate of the order-one unselected scalar, no value for \(-4/3\), and no conclusion about the full canonical limit \(8/3\). All frequency transport and pressure statements concern exact geometric sector amplitudes and do not identify their sharp masks with quantum coordinate paths. Finite controls for TRACE-625 test its algebraic multiplier and angular approximation interfaces; the present pressure prefactor reduces to the positive periodic pressure limit and the displayed geometric series, not a numerical fit. The [exact endpoint replay](../../computations/verification/replay_native_near_code_and_pulse.py) checks the finite geometric-series identity and the right-edge squared-tent weights on both odd residue classes.
