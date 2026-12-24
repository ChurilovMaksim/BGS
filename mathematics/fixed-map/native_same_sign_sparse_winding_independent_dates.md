# Same-sign sparse winding families: analytic independent-date marked transfer

**Claim:** BGS-TRACE-1140.

## Scope and theorem

Fix actual \(F=C_\tau L\), \(\tau=10^{-80}\), zero character on odd \(N=41^n\), and \(m\in[c_0N,C_0N]\) with fixed positive constants. Let \(c_{N,m}(X)\) be the TRACE-765 explicit corrected coefficient \(a_m(X)e(NA_m(X))e^{B_m(X)/N}\), including the exact common unit scalar. Let \(G_m=\operatorname{Fix}L^m\) and \(H\) be the structural conjugacy. For \(a\in G_m\), let \(d_j^0\in[-1/2,1/2)^2\) be the centered lift of \(L^j a\), cyclic in \(j\), and \(n_j=d^0_{j+1}-Ld^0_j\in\mathbb Z^2\) its centered deck digits. These integers lie in a fixed bounded alphabet. Write \(r(a)=\#\{j:n_j\ne0\}\). Then for any set of nonzero winding directions with \(r(a)\le R_N=\lfloor\sqrt N/(\log N)^2\rfloor\) and bounded weights depending only on the directions, the complete **same-sign** synchronized sector
\[
  \sum_a \omega(a)\sum_{x\in G_m}c_{N,m}(Hx)c_{N,m}(H(x+a))
             =O(e^{-c(\log N)^2}).                            \tag{S}
\]
Here and below choice of such a set may depend on \(m,N\); constants depend on the fixed clock band and the weight ceiling. It remains so after imposing genuine distinct primitive geometric orbits, or allowing independently re-rooted target clocks and counting their Boolean union once (for weights on the union independent of source, use each direction/target-rotation weight, or count unweighted once). This gives \(o(1)\) after any polynomial clock/root factors and the canonical normalization. It is not a statement for arbitrary source-dependent sharp selectors. It is not a bound for the identical sector of \(\overline{c_x}c_y\); the pressure-zero \(2N\) harmonic below cancels there. In particular no unweighted fixed-map law follows. All sections have passed independent audit, including the weighted coefficient upgrade and the geometric Gaussian mask.

Earlier [opposite-sign logarithmic blank suppression](physical_logarithmic_blank_winding_suppression_2026-12-04.md) already controls the unmarked signed union with a long blank and the absolute sum over a larger low-digit set. The present theorem is for the same-sign corrected coefficients and actual Gaussian source-dependent marks, with a different doubled-action mechanism; it is not an improvement of that opposite-sign unmarked result.

## 1. Analytic chord on independent date variables and exact orbit label

Write the actual lifted map \(F=L+\mathcal G\), with \(\mathcal G\) periodic and \(O(\tau)\) through fixed derivative orders on a uniform complex strip about the real torus. This follows by the analytic finite-mode real kick flow on a smaller fixed strip; in particular sup and the first two derivatives are \(O(\tau)\), and the numerical safety room in TRACE-765/801 is ample. All vector norms below use a fixed adapted norm with stable and unstable decomposition; constants do not depend on m or the digits. Let \(G_m^{\rm lin}=(D_{j+1}-LD_j)^{-1}\) be the periodic Green operator, not the fixed-point group denoted above by \(G_m\). On a forcing sequence its entries are bounded by \(C e^{-b\,d_m(j,k)}\), where \(d_m\) is circular distance; this follows by summing the stable past and unstable future geometric series over all integer times for the periodically extended forcing. It is bounded uniformly in both \(\ell^\infty\) and \(\ell^1\).

For entirely independent complex date variables \(Z_j\in\mathbb T^2_{\mathbb C}\) in a sufficiently narrow fixed strip, solve
\[
 D_{j+1}-LD_j=n_j+\mathcal G(Z_j+D_j)-\mathcal G(Z_j).
 \tag{2}
\]
The real bare solution is \(d_j^0=G_m^{\rm lin}n\). Let \(A_j=\sum_t e^{-b_1d_m(j,t)}|n_t|\), for fixed \(0<b_1<b\). This has bounded sup and \(\sum_j A_j\le C r\). Kernel convolution with \(G_m^{\rm lin}\) preserves this envelope up to a constant by the triangle inequality and \(b_1<b\). The right correction after applying \(G_m^{\rm lin}\) is Lipschitz \(C\tau<1/2\) in sup, and in the norm \(\sup_j|\Delta_j|/A_j\), on a ball about \(d_j^0\) of pointwise radius \(C\tau A_j\). Indeed \(|\mathcal G(Z_j+D_j)-\mathcal G(Z_j)|\le C\tau|D_j|\) on the strip by straight interpolation, and the same derivative estimate applies to distinct \(D\)'s. The strip stays fixed because \(d_j^0\) is real and the added imaginary part is \(O(\tau)\). The uniformly convergent iteration gives a periodic holomorphic function of all \(Z_j\), with
\[
 |D_j|\le C A_j,\qquad |D_j-d_j^0|\le C\tau A_j.
 \tag{3}
\]
It is real for real dates. \(\mathcal G\)'s periodicity in each \(Z_j\) makes the solution periodic in each variable.

Now take \(Z_j=F^j(Hx)\) as physical torus points with arbitrary real representatives. Equation (2) makes \(Y_j=Z_j+D_j\bmod\mathbb Z^2\) a genuine period-\(m\) \(F\)-orbit, since the drift \(n_j\) is integer and \(F\) is equivariant by \(L\) on integer translates. These points are within \(C\tau\) of \(L^j(x+a)\), by (3) and \(\|H-I\|_\infty=O(\tau)\) for the actual small map. Applying \(H^{-1}\) gives a genuine \(L\)-orbit within its expansivity radius of that reference for all positive and negative integer dates (both are periodic). They are identical: lift their small difference at each date, choose the radius so that no integer correction is possible under one step, and use that a bounded two-sided homogeneous hyperbolic orbit is zero. Thus \(Y_0=H(x+a)\), with the exact source and partner labels, not just nearby shadows. Centered representatives were needed to make the digit library unique and bounded, not to constrain the small nonlinear correction to the same half-open box. A bounded digit word determines \(a\) uniquely by the periodic bare recurrence.

## 2. Exact prequantum phase seam in ordinary line convention

Use \(\sigma(u,v)=u\cdot Jv\) and TRACE-765 line transition
\[
 u(Z+n)=(-1)^{N n_1n_2}e^{-i\pi N\sigma(n,Z)}u(Z),\qquad
 \nabla=d+i\pi N\sigma(Z,dZ).
\]
In this convention straight chord parallel transport from \(Z\) to \(Z+D\) multiplies the fibre by \(e^{-i\pi N\sigma(Z,D)}\). The base-map line lift preserves this transport (with the given physical per-step scalar); comparing its actions on source and partner fibres per date can therefore be done by transporting along the chord and comparing its image curve to the next chord. The common per-step scalar cancels in the ratio.

Put \(D'_j=F(Z_j+D_j)-F(Z_j)=D_{j+1}-n_j\), and \(U_j(s)=F(Z_j+sD_j)-F(Z_j)\) for \(0\le s\le1\). Relative to straight transport from \(FZ_j\) to \(FZ_j+D'_j\), transport along the image of the chord has ratio
\[
 e^{-i\pi N\Gamma_j},\qquad
 \Gamma_j=\int_0^1\sigma(U_j(s),\partial_s U_j(s))\,ds .
\]
This follows by subtracting the straight integral \(\sigma(FZ_j,D'_j)\) from the image-path integral. \(\Gamma_j\) is periodic and analytic in \(Z_j,D_j\), vanishes for the linear map, and \(|\Gamma_j|\le C\tau |D_j|^2\) on the strip by \(U_j(s)=sLD_j+[\mathcal G(Z_j+sD_j)-\mathcal G(Z_j)]\).

For the endpoint change \(D'_j\mapsto D'_j+n_j\), represent the old transport in the new endpoint fibre by the displayed deck transition and divide by transport along the new chord. The ratio is precisely
\[
 (-1)^{N n_{j,1}n_{j,2}}\,
     e^{i\pi N[\,2\sigma(FZ_j,n_j)-\sigma(n_j,D'_j)\,]} .
 \tag{3}
\]
Indeed the three multipliers are the deck factor at \(FZ_j+D'_j\), the old chord, and the inverse of the new chord; antisymmetry of \(\sigma\) gives the formula. Shifting both starts by the source deck leaves the chord comparison covariant. Multiplying the phase ratios over the cyclic dates telescopes the chord transport at each common endpoint, giving the ratio of exact partner/source holonomies, up to simultaneous conjugation of the displayed formulas if the pullback convention for the period action is the inverse line transport convention. In either convention it is the ratio with one fixed sign, not an arbitrary independent action lift. The guiding scalar for the same-sign source square is calibrated by the exact tensor square of the level-\(N\) line.

In (3) separate \(FZ_j=LZ_j+\mathcal G(Z_j)\). After taking out the \(Z\)-independent bare phase (including signs and \(\sigma(n_j,Ld^0_j)\)), the linear factor at a seam is the genuine integer character \(e(\pm N (L^TJn_j)\cdot Z_j)\). The remaining phase is \(e^{i\pi N P(Z)}\), with \(P\) periodic holomorphic in all independent dates, real on the real slice, and \(\|P\|_\infty\le C\tau r\) on a fixed strip. In fact it is the signed sum of \(-\Gamma_j+2\sigma(\mathcal G(Z_j),n_j)-\sigma(n_j,D'_j-Ld^0_j)\). This explicitly shows the difference factor is a function of independent dates with localized coefficients, while the global same-sign term still carries the \(2N\) prequantum action.

## 3. Analytic half-density ratio and feedback on independent dates

Use the exact finite contracting fibre map \(R(Z,\beta)\) and its scalar kick integrals from TRACE-765. In independent dates apply \(R\) to the source input \(Z_j\) and to the partner input \(Z_j+D_j\). Its dependence is periodic analytic in \(Z\); on a fixed smaller strip its domain is a fixed polydisc, the fibre derivative is \(<\rho<1\), and the nonconstant corrections to the bare fibre map are \(O(\tau)\) in fixed derivative norms. In particular \(D_Z R=O(\tau)\), and derivatives of order two are bounded there (many are \(O(\tau)\)). Iterate over the cycle to obtain unique bounded cyclic fibre states \(\beta^X_j,\beta^Y_j\) through a uniform contraction; iteration gives holomorphic periodic dependence on all independent dates. Put \(E_j=\beta^Y_j-\beta^X_j\). From \( |E_{j+1}|\le\rho |E_j|+C\tau|D_j|\), it obeys the same exponential envelope as (3), with a possibly smaller exponent.

At one date the log unstable multiplier is \(\log\lambda\) plus the exact integral of the small polynomial \(2a\) along the kick, with branch determined by the positive bare multiplier; the feedback is the exact scalar \(b\) integral. Their nonconstant parts are \(O(\tau)\) in fixed derivative norms and periodic analytic on a smaller strip. The real orbit values recover \(a_m=\Lambda_m^{-1/2}/(1-\Lambda_m^{-1})\) and \(B_m\) in the corrected formula. The differences of the two log multipliers and the two feedback cycles are thus holomorphic functions of the independent \(Z_j\), bounded by \(C\tau r\), because the point and fibre differences sum to \(O(r)\). The factor
\[
 G(Z)=\exp\!\left[-\frac12(\log\Lambda_Y-\log\Lambda_X)
                                  +(B_Y-B_X)/N\right]
\]
has strip norm at most \(\exp(C\tau r)\). The ratio of \(1-\Lambda^{-1}\) factors has uniform relative error \(O(e^{-c m})\) against one, since each logarithm stays close to \(m\log\lambda\) in its real part. Omitting that ratio costs at most \(C e^{-cm+C\tau r}\) per signed direction: use source mass \(\sum a_m(X)^2=O(1)\). No orbit error dressed by an exponentially large half-density sum is taken.

Combining Sections 2–3, the same-sign rooted per-direction expression is, up to this exponentially small error and one constant unit scalar,
\[
 \sum_X a_m(X)^2\, e(2N A_m(X))e^{2B_m(X)/N}
       \prod_j e(\pm N (L^TJn_j)\!\cdot F^jX)\,
                 G((F^j X)_j)e^{i\pi N P((F^j X)_j)} .
 \tag{4}
\]
This is the actual full inverse-unstable weighted source in TRACE-1132/1133 at level \(2N,\ c=4\), not a change of half-density weights by assumption. In the opposite-sign pair (4) lacks \(e(2N A_m)\).

## 4. Freeze inactive dates with exponentially small aggregate cost

Let \(S\) be the set of nonzero digits. Retain dates \(S_R=\{j:d_m(j,S)\le R\}\) and fix all others at a real source anchor, yielding \(Z'\) from \(Z\). This is only done in \(P,G\); all source moments, exact \(2N\) holonomy and linear seam factors in (4) stay unchanged. Write \(B_j=1_{j\notin S_R}\). Subtracting (2), the new explicit forcing from changing \(Z_j\) is at most \(C\tau B_j A_j\), since each nonlinear chord term is \(O(\tau|D_j|)\), and the forcing due to the difference of chords is \(C\tau|D_j-D'_j|\). The \(\ell^1\) Green bound and smallness absorb the latter. Consequently
\[
 \sum_j |D_j(Z)-D_j(Z')|\le C\tau r e^{-b_2R}.
 \tag{5}
\]
(The primed chord in this display denotes changed data, not the pre-deck step difference of Section 2.) The same argument applies on the full fixed complex strip, since the forcing estimates never differentiate a real orbit with respect to its root. The sum of \(\Gamma_j\) changes by at most \(C\tau [\sum_{j\notin S_R}A_j^2+\sum_j|D_j-D_j'|]\); the explicit seam terms keep their \(Z_j\) and change only through chords. Thus \(P\) changes by \(C r e^{-b_2R}\).

For the fibre, source cyclic states before and after the freeze differ at time \(j\) by at most the cyclic geometric convolution \(C\tau(\rho^{\rm gap}*B)_j\). To compare the **paired** difference \(E_j\), use the first-difference formula for \(R(Z+D,\beta+E)-R(Z,\beta)\); the change in \(E_j\) is multiplied by a contraction \(<\rho'<1\), the chord change has coefficient \(O(\tau)\), and the remaining extra forcing is bounded by
\[
 C\bigl(B_j+(\rho^{\rm gap}*B)_j\bigr)(A'_j+|E'_j|),
\]
where \(A'\) is the same kind of exponentially localized envelope. This follows by applying the uniformly bounded second derivatives to the change of the source variables and using the partner-source differences as the other first-difference factors. To see the contraction coefficient explicitly, in the difference equation compare the two partner \(R\)-values first with only their \(E\)-argument varied; this costs \(\rho|\delta E|\), then compare chord and common-base changes at fixed \(E'\). The cyclic geometric kernel is summable. The product sum of \((\rho^{\rm gap}*B)\) with the seam envelope is \(O(r e^{-b_3R})\) by convolution of separated exponentials (one of the two distances is at least \(R/2\)). Thus \(\sum|\delta E|\le C r e^{-b_3R}\). The same first-difference estimate for the log-multiplier and feedback increment sums gives that their *paired cycle differences* change by \(C r e^{-b_3R}\). This is the requisite localization in independent dates; no assertion that the source phase is itself local.

On real dates the two \(P\)'s are real, so replacing (4)'s residual mark by the frozen version costs, uniformly before the weighted source sum, at most
\[
 C (N+1)r e^{C r} e^{-b_3R}.
 \tag{6}
\]
This uses the phase difference inequality for unit complex exponentials and the log-amplitude bounds above. For each direction choose \(R=\lceil A(r\log(2N)+(\log(2N))^2)\rceil\) with fixed \(A\) sufficiently large. The number of possible digit words of size r is \(\le \binom mr C^r\le\exp(C' r\log(2N))\). Sum (6) level by level: after all offsets it is \(O(e^{-c(\log N)^2})\), with any fixed additional polynomial factors harmless. The number \(s\) of active dates satisfies \(s\le r(2R+1)=O(r^2\log N+r(\log N)^2)\). With the stated \(R_N\), \(s\log N=o(N)\).

## 5. Weighted multidate Fourier norm and pressure-zero contraction

Let the frozen residual mark be \(G(Z')e^{i\pi N P(Z')}\), a function only of its \(2s\) active physical coordinate variables, periodic holomorphic on a fixed strip. \(P\) is real on real variables and uniformly \(O(\tau r)\) on that fixed strip. On a thinner strip \(|\Im Z_j|\le \sigma_N=C_1/\sqrt N\) one has \(|\Im P|\le C\tau r \sigma_N\), *without a factor of \(s\)*: for the vector of imaginary displacements \(Y\) with sup norm at most \(\sigma_N\), consider the one-complex-variable function \(P(X+\zeta Y/\sigma_N)\) in a disk of fixed radius. Cauchy bounds its directional derivative along this fixed normalized vector by \(C\tau r\), and integrate from the real point. Hence the residual thin-strip norm is at most \(\exp(C r\sqrt N)\), including \(G\).

Take the independent-date Fourier series of that residual. For labels \(\mathbf d=(d_j)_{j\in S_R}\), its coefficient is at most
\[
 e^{C r\sqrt N}\exp\left(-2\pi\sigma_N\sum_j|d_j|_1\right)
\]
by contour shift in each variable. The norm of one date's multiplier \(e(d_j\cdot X)\) in the level-\(2N\) real packet lift is \(\le C\exp(C_2|d_j|_1/\sqrt N)\), by exact real packet displacement and the exponentially linear packet weight. Choose fixed \(C_1>C_2/(2\pi)\) with margin. The exact seam characters in (4) shift \(d_j\) by at most \(C N|n_j|\), and thus cost at most \(\exp(C r\sqrt N)\) in the product of those norms. Sum the remaining geometric Fourier weights in each date (two components): \(\sum_{d\in\mathbb Z^2} e^{-c|d|_1/\sqrt N}=O(N)\). The total weighted Fourier \(\ell^1\) cost is therefore at most
\[
 \exp(Cr\sqrt N+C s\log(2N))=\exp(o(N))                     \tag{7}
\]
uniformly for the stated threshold. Any fixed Marked-TRACE-1133 constant per active date is absorbed in this budget. This is why it is essential to retain only \(o(N/\log N)\) independent dates; treating all \(m\) independent variables by the same norm would not work. The series is absolutely convergent in that norm; apply the marked pressure-zero bound termwise, with all times in their actual cyclic places, not after composing the whole mark with a single \(F^j\).

Thus for each frozen direction the signed value of (4) is at most \(C N(.6)^m\exp(o(N))\), exponentially small uniformly in the chosen band. The number of eligible winding directions is \(\exp(o(N))\), hence so is their cost. Combining (6)–(7) gives (S). The phase/feedback argument uses one exact nonzero integer frequency \(2N\); no appeal to dephasing of a zero harmonic or to positivity implying cancellation was made.

For removal of imprimitive shores or same geometric orbits, the established torus coset count is \(O(m\lambda^{m/2})\) per offset; corrections have unit phase and the product stability amplitude is \(O(5^{-m})\). Re-root coincidences with different offsets or target rotations reduce to \((L^j-I)x=a'-L^j a\), \(j\ne0\bmod m\), with same root count per duplicate witness. There are only polynomial clock factors and \(\exp(o(N))\) offsets (even squared), so all those absolute removals remain exponentially small. This does not allow arbitrary root-dependent selectors or prove cancellation on dense winding support.

## 6. Weighted Wiener upgrade to a small multiple of \(\sqrt N\)

The first version uses a real freeze error and gives \(r\le\sqrt N/\log^2N\). There is an exact-factor strengthening. Fix \(C_*\) large enough for the constant per marked gap in TRACE-1133 (one may take \(10^{17}\): on \(|w|=.6\) the scaled bare vacuum plus complementary power bounds of TRACE-765 give resolvent \(<10^{14}\); the \(10^{46}\tau\) perturbation is much smaller than its reciprocal, and the .6 contour then gives \(\|T^j\|\le 10^{15}.6^j\); the trace-norm constant for one designated positive gap is global). Use, on all independent physical date variables, the polynomial/absolute-Fourier algebra
\[
 \|f\|_{\mathcal A_s}
  =\sum_{\mathbf d}|\widehat f(\mathbf d)|\,C_*^{|\{j:d_j\ne0\}|}
                                 e^{s\sum_j|d_j|}.
\]
It is submultiplicative because supports and frequency lengths are subadditive under addition. Real substitution at any subset of input dates is a contraction. Use a fixed sufficiently small \(s_0>0\), later restrict to \(s=C_2/\sqrt N\) large enough for the packet Fourier mode bound.

The contraction for (2) also holds directly in this algebra, treating the bare \(d_j^0\) as constants and using one-date Fourier expansions of \(\mathcal G\). In detail, substituting \(Z_j+d_j^0+E\) into mode \(k\) gives that mode in \(Z_j\), its unit constant phase at the real \(d_j^0\), and \(\exp(2\pi i k\cdot E)\), whose algebra norm is at most \(\exp(2\pi |k|\|E\|_{\mathcal A_{s_0}})\). There is a fixed analytic-strip reserve since \(E=O(\tau A_j)\) in the iterative ball. Bounds for first and second differences follow from the same weighted Fourier sum with one or two additional factors \(|k|\). The one-date Fourier weight \(C_*\) is incurred on the coefficient once, not once per nonlinear power of \(E\). In these estimates the physical map's kick correction has \(\mathcal G\) Fourier norms \(O(10^{15}\tau)\) through the needed two derivatives before multiplying by \(C_*\): one may use a fixed complex strip of size \(10^{-2}\) in the source torus (the linear map raises imaginary coordinates by at most 7), the explicit degree at most ten and \(\sum|\widehat g|<2\), and Cauchy on a smaller fixed strip. Uniform Green constants and the above marked weight are very small compared with \(\tau^{-1}\). Thus the weighted envelope contraction, \(O(\tau A_j)\) correction, and inactive substitution bound (5) all hold in \(\mathcal A_{s_0}\).

For the fibre, expand each actual kick correction \(R-R_{\rm bare}\) and each scalar increment in its one-date Fourier modes and Taylor modes of the fibre polydisc. Use a small algebra ball for each real/imaginary fibre component (the actual periodic states are \(O(\tau)\)). The Taylor radii can be taken from the fixed strip and radius-1.5 closure in TRACE-765; using a radius-\(.1\) component ball against a radius-1 Taylor reserve bounds the \(31\)-component geometric sum and its first two derivatives by an absolute constant. The kick contributions have derivative/correction ceilings \(O(10^{19}\tau)\) before the fixed Fourier reserve and marked weight (enlarging that ceiling for the two derivative orders and coefficient sums still leaves ample room below \(\tau^{-1}/C_*\)). As above there is just one one-date \(C_*\) factor per analytic coefficient, and evaluating derivatives in the Banach algebra does not charge it every time a variable is multiplied. The exact bare fibre action is linear diagonal contracting, so the cyclic fibre solve and the first-difference argument in Section 4 apply in this algebra as well. If the source date is substituted by its real anchor, a change of a one-date analytic forcing costs at most twice its one-date Wiener norm, and its paired source–partner difference contains the corresponding \(O(A_j)\) factor. The same overlap convolution then gives
\[
 \|P-P'\|_{\mathcal A_{s_0}}+\|\log G-\log G'\|_{\mathcal A_{s_0}}
       \le C r e^{-bR}
\]
for the residual mark and its inactive-date substitution. This is a weighted coefficient bound, not a bound for the sum of absolute orbit values at all possible offsets.

Choose \(R=A\log(2N)\) with \(A\) large fixed. Instead of deleting the inactive part, keep it as the **exact** factor
\[
 \exp((\log G-\log G')+i\pi N(P-P')).
\]
Submultiplicativity and the last bound give Wiener norm \(\le \exp(C(N+1)r e^{-bR})=1+o(1)\), even with the support weight \(C_*\). Multiplication by this factor pays every extra marked date it activates; no small pointwise error is multiplied by the number of offsets. The frozen factor still has simultaneous-direction strip norm \(\exp(Cr\sqrt N)\), now involving only \(O(r\log N)\) dates. Its Fourier estimate, including the seam exponentials and support norm, is \(\exp(Cr\sqrt N+Cr\log^2N)\). Selecting a sufficiently small fixed \(c_*>0\) relative to \(c_0\) and this constant shows that the range \(r\le c_*\sqrt N\) has **exponential** signed aggregate \(O(e^{-cN})\): the \(.6^m\) input beats the coefficient cost, and the offset library size is \(\exp(O(r\log N))=e^{o(N)}\). The real line scalar signs and the source holonomy in (4) are unchanged. This independently reviewed strengthening uses the stated weighted Fourier versions of the analytic contraction estimates, not the simpler real-data approximation fallback in Sections 4–5.

## 7. An actual near-diagonal mask reaching one

The baseline sparse theorem also permits the following source-dependent multiplicative mask on the original physical orbit pairs. For each eligible direction prescribe any observed dates, real centers \(c_j\) on the difference torus, and strengths \(0\le \gamma_j\le C N\). Multiply by
\[
 {\cal M}(Z)=\exp\!\left[-\sum_{j\ {\rm observed}}\gamma_j\,
 \left\{\sin^2\!\big(\pi(D_{j,q}-c_{j,q})\big)
        +\sin^2\!\big(\pi(D_{j,p}-c_{j,p})\big)\right\}\right].
\]
The two coordinates here are in the usual physical torus coordinates. Zero centers are a genuine near-diagonal mask on the original closed trajectories, with width down to order \(N^{-1/2}\), and it can attain one. Neither the dynamics nor the orbit phases are changed. This does not claim that \({\cal M}\) is close to a given hard selector.

On the real slice \(|{\cal M}|\le1\). On the thin strip of width \(\sigma=C_1/\sqrt N\), the holomorphic chord estimate (3), reality, and the same one-complex-variable directional Cauchy argument give \(|\Im D_j|\le C\tau A_j \sigma\) (the real bare part has no imaginary derivative). For real-valued centers,
\(\Re\sin^2(\pi(u+iv))\ge-C v^2\) for the stated small strip. Hence the thin-strip norm of the mask is at most \(\exp(C N\sigma^2\sum A_j^2)\le e^{Cr}\), harmless in (7). Replacing inactive variables by their anchor changes the real logarithm of \({\cal M}\) by at most \(C N\sum_j|D_j-D_j'|\le C N r e^{-bR}\), by the uniform sine derivative bound. Since both actual and frozen masks have real norm at most one, the same estimate bounds the difference of the masks. Thus Sections 4–5 work unchanged with this geometric selection. If using the optional exact Wiener upgrade, the logarithm difference has the identical \(\mathcal A_{s_0}\) bound by the Fourier algebra sine power series (the chord's constant part is bounded and its nonconstant norm is small); keep its exponential in the exact inactive factor. This is still only a same-sign sparse-winding result, not a result for dense offsets or the unmarked form factor.
