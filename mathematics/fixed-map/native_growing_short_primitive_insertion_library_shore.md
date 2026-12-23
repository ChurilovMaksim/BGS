# Growing library of actual short primitive loop insertions: deletion of the entire shoreline

**Claim:** BGS-TRACE-1141.

**Literal scope.** Fixed native \(F=C_\tau L,\ \tau=10^{-80}\), zero characteristic, \(N=41^n\), unchanged canonical squared tent \(w\). The selected *target* orbits have least period \(m\asymp N\). They shadow two long tours of one true primitive source followed by an independently chosen genuine short primitive loop, not a fold of repeated target orbits. Both TRACE-765's corrected coefficients and the literal W6 coherent/comb coefficients admit the same shore deletion in the full \(V_N\), with separate scalar-phase arguments. The library grows without bound, has a quantified growing positive weight, and includes every eligible rooted short primitive orbit, not choices based on its action phase.

## 1. Library, local windows, and actual target geometry

Let \(R_N=\lfloor (\log\log N)/10\rfloor\) (natural logarithms). Choose a sufficiently large fixed odd \(r_0\) below; for large N use all odd \(r_0\le r\le R_N\). At every selected odd canonical \(m\), set \(d=(m-r)/2\). The auxiliary loop is **any** \(\eta\) of least period \(r\), with a specified root \(z\), so choices are all primitive points in \(\operatorname{Fix}F^r\). Write \(A_\eta^{\rm wt}=\Lambda_{r,z}^{-1/2}\) (this notation is positive weight, not action). The source is a rooted good primitive \(x\) of period d (the same fixed-tolerance no-self-track of length \(J=\lceil C_J\log N\rceil\) and actual pressure-zero bad mass \(O(N^{-20})\) as in [the audited one-step insertion](native_odd_primitive_one_step_repeat_insertion_sector.md)) in the small fixed cone aperture at z:
\[
 B_z=\{\delta_0/\lambda_z<|u|\le\delta_0,\ |s|\le \zeta |u|\},
 \qquad x=\Psi_z(u,s).
\]
Here \(\lambda_z>5\) is the true one-step unstable multiplier, \(\zeta>0\) is a sufficiently small fixed cone width, and \(\delta_0>0\) is fixed sufficiently small independently of all choices. Use TRACE-599/772's uniformly defined axis-normalized product charts; the same \(C^{1,3/4}\) chart regularity in local variables used in [the audited shore-removal theorem](native_fixed_aperture_primitive_insertion_shore_removal.md) applies uniformly in centers. The actual stability frame is uniformly near the bare one; in particular this aperture's physical displacement is in the broad unstable cone used in TRACE-768 §2 and TRACE-599 §5, with bare unstable projection of magnitude at least \(c\delta_0\).

Define \(Y(x,z)\) to be the exact cyclic shadow of the word consisting of two full copies of the d-rooted source, then the r-rooted loop \(\eta\), rooted at the first copy start. There are just two seam errors, between x and z; bounded periodic shadowing gives error \(O(\delta_0)\), with the usual two-sided decay along the actual reference segments. Constants are uniform in d,r,x,z. The target is primitive, because any proper period \(e\mid m\) has \(e\le m/3\), and its first d clocks force a self-track at shift e on the source for \(d-e\gg J\), impossible by goodness.

**Injectivity at fixed r.** For output Y with chosen clocks \(0,\ldots,m-1\), on \([0,d-1]\) it has \(O(\delta_0)\) self-tracking at shift d. In \([d+r,2d-1]\) that same comparison would instead pair source dates differing by r modulo d, impossible on a connected run of ≥J by source goodness. The two remaining strips outside the first good interval have total length \(2r\). Therefore if another representation is rooted at date v of the same Y, its own d-self-track interval must differ from \([0,d-1]\) in \(O(J+r)\) dates (the wrong interval has at most two connected overlap pieces). As both intervals have length d less than \(m/2\), the start difference has a representative \(|v|=O(J+r)\). Compare their d complete first-copy clocks (the new copy fits inside the old two-copy part for \(v\ge0\), since \(|v|\ll d\)); for \(v\ge0\), expansivity forces \(x'=F^v x\). Negative v is reduced by swapping the descriptions.

If \(v>0\), at the first \(\min(v,r)\) old loop dates starting at \(2d\), the old \(\eta\) and the new continuation of \(\gamma\) track one another within \(C\delta_0\). Their initial difference lies in the broad unstable cone with projection \(\ge c\delta_0\). It expands by at least 5 at each step as long as those exact two source tracks stay close (the local lift does not wrap and the cone persists). Thus \(\min(v,r)\le C_*\) for a fixed geometric constant. Choose \(r_0>C_*\), so \(v<r\). At the common \(r-v\) loop dates \(\eta_t,\eta'_{t-v}\) are close; on the missing part \(0\le t<v\), old \(\eta_t\) tracks \(x_t\) at date \(2d+t\), while new \(\eta'_{r-v+t}\) tracks that same \(x_t\) at date \(m+t\) (indices cyclic). Therefore the two true period-r loop tracks agree within the expansivity threshold for a whole period, yielding \(z'=F^v z\). At each date \(0\le t\le v\), the two true points \(F^t x,F^t z\) are close (including the endpoint by the second aperture). Uniform axis covariance between their charts multiplies the unstable label by \(\lambda_{F^t z}>5\) at every step, and the original last-exit lower bound gives \(|u_1|>\delta_0\) already at the first step. It cannot satisfy the new upper aperture bound at v. Thus \(v=0\), and expansivity on the full copied source and full auxiliary loop gives \(x'=x,z'=z\). This handles the rooted loop ambiguity, including all cyclic roots of the same \(\eta\).

**Disjointness between durations.** If the same geometric Y belonged also to a different r', the other prescribed \(d'=(m-r')/2\) shift would track on d' consecutive dates. In the first reference, exclude dates whose point or its shifted point is in the r-loop part (at most \(2r\) dates). Split also at the circular wrap of the shifted index. A bounded number of pieces remain, and one contains a run \(\gg J\); on each piece the two old source forecasts differ by the fixed offset \(d'\) or \(d'-m\equiv d'-r\bmod d\). Both offsets are nonzero mod d: \(d'=d+(r-r')/2\ne d\) and \(d'-r=d-(r+r')/2\) lies strictly between 0 and d. This contradicts goodness. Consequently every accepted label \((r,z,x)\) gives a different geometric target; adding all m root rotations gives exact multiplicity m.

## 2. Uniform native local action and half-density for the variable loop

In the z-chart \(x=\Psi_z(u,s)\), the isolated true splice past unstable to x and future stable to x after the r-loop has initial point
\[
 y_*=\Psi_z(u/\Lambda_\eta,s),\qquad F^r y_*=\Psi_z(u,s/\Lambda_\eta),
 \qquad \Lambda_\eta=\Lambda_{r,z}.
\]
Indeed along the actual loop the normalized separated chart maps multiply the unstable variable by the partial expanding multiplier and the stable variable by its reciprocal. At all loop dates these two labels stay in the original small chart size: unstable grows toward \(|u|\), stable shrinks from \(|s|\). This proves the branch identity without treating \(F^r\) as linear on a full fixed neighborhood. The two-sided isolated shadow decays away from this loop, and within it the tracking errors against \(\eta_j\) decay from its two ends. On the interval comprising the loop and the adjacent d clocks of each \(\gamma\)-side, the actual finite shadow and this isolated true trajectory are uniformly close; the two-ended cone estimate makes their difference exponential in d across the loop plus shorter collars. Remaining tails have exponentially small connector errors. All the previous ribbon estimates apply uniformly, since r≤R_N≪d.

Specifically, calibrate the actual prequantum lift once as in TRACE-765 / TRACE-768. In the cyclic reference the two short direct seams x↔z are inverse, so the reference holonomy is exactly the square of the d-source holonomy times the genuine r-loop holonomy. In the isolated shadow, use unstable/stable leaf connectors on the long pasted source arcs. Through the loop use the chosen connector from z to \(y_*\) (first horizontal from z to \(u/\Lambda_\eta\), then vertical to s) transported by the actual successive F maps. Inner graph-step ribbons vanish with this connector choice. The only leftover closed loop at z reduces to the rectangle with u between \(u/\Lambda_\eta\) and u and s between 0 and s. Changing connectors telescopes since the lift preserves the connection; the infinite ends decay. The finite shadow differs by exponential total ribbon area, also after multiplying by N. Thus
\[
 A_{m,Y}=2A_{d,x}+A_{r,z}+\Delta_\eta(x)+O(m5^{-cd})\pmod1,
 \qquad
 \Delta_\eta(x)=\pm\int_{u/\Lambda_\eta}^{u}\int_0^s q_z(v,t)\,dt\,dv.
\tag{A}
\]
The sign is the fixed physical connection orientation. This is a true unbalanced long source action \(2A_{d,x}\), not a balanced relinking of all dates of one primitive target.

Likewise telescope the unstable coefficient \(A_a(w)\) of the physical normalized chart tangent \(\partial_u\Psi_a(w)=A_a(w)e_w^u\) along the two infinite source tails and now along all r loop steps. As in the audited fixed-p stability lemma, the relative product over the loop is \(A_z(F^r y_*)/A_z(y_*)\); each intermediate \(A_{F^j z}\) cancels consecutively by exact axis covariance. The tails give \(A_x(y_*)/A_x(F^r y_*)\). Consequently the exact local amplitude ratio is
\[
 \frac{\Lambda_Y}{\Lambda_x^2\Lambda_\eta}
     =\frac{q_z(u,s)}{q_z(u/\Lambda_\eta,s)}(1+O(e^{-c d})),\qquad
 G_\eta(x)=\sqrt{\frac{q_z(u/\Lambda_\eta,s)}{q_z(u,s)}} .
\tag{B}
\]
Use the separated chart transition \(f(u),g(s)\) from z to x and
\(f'(v)g'(s)=q_z(v,s)\) along the normalized \(x\)-axis to obtain the displayed ratio, exactly as there. The finite multiplier comparison uses Hölder tail summation and the exponential finite/isolated comparison. The scaled map \(u\mapsto u/\Lambda_\eta\) is a contraction, so \(G_\eta\) has uniform \(C^{3/4}\) norm and is bounded above/below independently of r,z. Likewise (A) has uniform \(C^{1,3/4}\) norm in each physical local chart. No lower bound on the derivative of the shrunken argument is needed.

Thus the target half density is
\(A_\eta^{\rm wt}\rho_d(x)G_\eta(x)\)
up to a relative exponential error classically. The corrected feedback sums to \(2B_{d,x}+B_{r,z}+O(1)\) by the same Hölder tracking over the source and loop; the O(1) bound is **uniform in r**, since the loop's tracking errors form two geometric tails even if r grows. In the literal W6 case the separate first jet gives total extra angle \(h(2S_d b_1(x)+S_r b_1(z))+O(1/N)\) with the same uniform tail summation, and its actual modulus differs by relative \(O(1/N)\). The auxiliary action \(A_{r,z}\) and its scalar correction are common unit phases for each fixed \((r,z)\).

## 3. Uniform signed estimate per loop, then pressure-weighted library sum

Condition on the actual \((r,z)\). The selected scalar over its good source roots equals a common unit phase times \(A_\eta^{\rm wt}\) times
\[
 \sum_{F^d x=x}\rho_d(x)1_{B_z}(x)G_\eta(x)
          e(2NA_{d,x}) e(N\Delta_\eta(x))
\]
with corrected source feedback \(e^{2B_{d,x}/N}\) retained, or with the separately treated exact physical first jet as below, up to \(O(A_\eta^{\rm wt}/N)\). Excluding bad roots contributes \(O(A_\eta^{\rm wt}N^{-20})\). The same cutoffs and proof as the audited shore removal work **uniformly** in this test library:
- boundary consists of fixed-chart linear sides and has a uniform tubular-area bound, so the hard aperture L1 Jackson error is \(O(N^{-5/4})\) under actual weighted periodic equidistribution;
- \(G_\eta\) cutoff at \(N^{29/20}\) has \(O(N^{-87/80})\) error;
- \(\Delta_\eta\) cutoff at \(N^{13/10}\) gives phase error \(O(N^{-51/40})\), and exponentiation on the resulting bounded thin complex strip followed by truncation at \(N^{27/20}\) has superpolynomial accuracy;
- a single combined Fourier marker costs only \(\exp(O(N^{19/20}))\) in the actual auxiliary \(2N\) packet transfer; its degree is \(o(N^{3/2})\) and sup norm uniformly bounded. The pressure-zero signed trace \(.6^d\), with \(d\asymp N\), beats this. In the corrected case use exact scalar coefficient \(c=4\).

For literal W6 use \(h=1/(2\pi N)\); remove the common \(h(2d\bar b_1+S_r b_1(z))\), leaving the source factor \(e^{2ih S_d(b_1-\bar b_1)}\). Its quadratic Taylor remainder contributes \(O(1/N)\) by the unconditional actual pressure-zero \(O(d)\) centered periodic variance. The linear term is a second analytic marked insertion at a freely chosen date, with the \(C^{99/100}\) observable approximated at degree \(N^{11/10}\) to \(O(N^{-1089/1000})\); \(hd=O(1)\). Use \(c=0\) in this case. All residual errors carry the stated factor \(A_\eta^{\rm wt}\), not an unweighted count of loops. In particular for each loop the signed scalar is \(O(A_\eta^{\rm wt}/N)\), and its positive scalar sum is
\[
 A_\eta^{\rm wt}\left[\int_{B_z}G_\eta(x)\,dx+o(1)\right]
\]
with uniform relative \(o(1)\), by positive weighted period comparison and the uniform fixed aperture volume and amplitude bounds. Exact and corrected phase multipliers have never been identified with each other.

Put \(W_R=\sum_{r_0\le r\le R_N,\ r\ {\rm odd}}\sum_{\operatorname{least}(z)=r} A_\eta^{\rm wt}\). This is a rooted loop sum. Since there are \(\lambda^r+\lambda^{-r}-2\) fixed roots at period r, at least \(c\lambda^r\) primitive ones for all large r (proper divisors are bounded by \(Cr\lambda^{r/2}\)), and \(5^r\le\Lambda_\eta\le6^r\), one has
\[
 c(\lambda/\sqrt6)^{R_N-2}\le W_R
       \le C(\lambda/\sqrt5)^{R_N}\le C 3^{R_N}.
\]
Thus \(W_R\to\infty\), indeed between positive powers of \(\log N\) up to constants, but \(W_R/\sqrt{\log N}\to0\) by the chosen coefficient \(1/10\). This weighted summation, rather than a blanket count of an exponentially many parameter approximation errors, is the operative scale.

## 4. Remove all full-band interactions of this growing native shore

The total selected scalar over distinct geometric target orbits at each selected m is \(O(W_R/N)\). Define \(q_m^{\rm sel}\) by including all m root copies and dividing by N; then \(|q_m^{\rm sel}|=O(W_R/N)\). Its weighted squared energy is \(O(W_R^2/N)\). Since the full actual \(V_N=O(N/\log N)\), deletion of the whole shoreline, including every cross term with all unselected root orbits and same-orbit phases, changes the complete canonical energy by
\[
 O\!\left(W_R/\sqrt{\log N}+W_R^2/N\right)=o(1).
\]
This holds for the exact physical trace with its existing exponentially small coherent/comb remainder, as well as directly for the corrected trace comparison. Yet the same selected different-geometric-target pair subtotal with unsigned coefficients is of order \(N W_R^2\): the positive scalar at each selected odd clock is comparable to \(W_R\), same-target squared terms are exponentially small (each source \(d\)-orbit inverse unstable weight is \(\le5^{-d}\)), and each ordered target pair has all \(m^2\) independent roots. Thus the library grows in actual weighted significance and is not only a list of exponentially light fixed-point pauses. The generic complementary distinct-primitive sector remains unestimated.


### 5. Corrected logarithmic library: exact feedback retained

**Scope.** Literal fixed map \(F=C_\tau L,\ \tau=10^{-80}\), zero characteristic, \(N=41^n\), unchanged canonical squared-tent \(w\). Use TRACE-765's actual corrected coefficients, not a phase-averaged or changed-coupling model. This extends the independently audited short-loop insertion theorem to every odd \(r_0\le r\le R_N=\lfloor(\log N)/16\rfloor\) with all primitive rooted auxiliary loops. Deleting the selected corrected geometric target orbits and all their interference with the remaining corrected orbits changes the original physical \(V_N\) by additive \(o(1)\). No assertion of a termwise literal W6 log-library deletion is made; the last passage to physical \(V_N\) uses the complete TRACE-765 energy comparison.

### 1. Exact feedback as a Hölder base function

In TRACE-765 §§C,G let \(\mathcal R_x\) be the actual N-independent one-step fibre map over \(F\), on the fixed small real fibre polydisc, and \(b_{\rm step}(x,\xi)\) the smooth step integral of its scalar-feedback rate starting from \(\xi\). The fibre maps preserve the radius-one polydisc with derivative norm \(<.2\). The compact-base dependence of both maps is uniformly Lipschitz there. In the adapted torus metric \(F,F^{-1}\) are 6-Lipschitz (bare norm \(3+\sqrt8<6\) and its fixed kick is sufficiently small).

The graph transform
\[
 (\mathcal G\zeta)(x)=\mathcal R_{F^{-1}x} \big(\zeta(F^{-1}x)\big)
\]
is an \(\ell^\infty\) contraction. For \(\alpha=3/4\) its Hölder seminorm bound is
\[
 [\mathcal G\zeta]_\alpha\le C+.2\,6^\alpha[\zeta]_\alpha.
\]
Thus backward graph iteration from the zero fibre converges uniformly to an invariant section \(\xi_\infty\) with uniform \(C^\alpha\) norm. Define \(b_\infty(x)=b_{\rm step}(x,\xi_\infty(x))\); it is \(C^\alpha\). For any periodic point the graph fibre is the unique cyclic fibre, by contraction. Consequently the corrected \(B_{k,a}\) is *exactly* \(S_k b_\infty(a)\), with no asymptotic replacement of its phase. The invariant real slice of TRACE-765 is preserved in the iteration, so \(b_\infty\) is purely imaginary.

### 2. Localized isolated feedback defect

For every odd selected \(m\) in the canonical band, \(d=(m-r)/2\) and \(d\asymp N\). Use the audited loglog-library source aperture and good source set, the actual short rooted primitive orbit \(\eta\) with root \(z\), and the true primitive target \(Y\) shadowing \(\gamma\gamma\eta\). All geometric estimates of that theorem are uniform also for \(r\le(\log N)/16\): the within-duration argument only uses \(J+r\ll d\), the cross-duration argument \(r,r'\ll d\), and the uniform two-ended shadow estimates compare the two source segments of length \(d\). In particular \(m\) exact roots per selected target, no overlaps across rooted labels or durations, and the same exact isolated chart/splice apply. Write \(x=\Psi_z(u,s)\) and \(y_*=\Psi_z(u/\Lambda_\eta,s)\), so \(F^r y_*=\Psi_z(u,s/\Lambda_\eta)\). These maps are defined on one slightly enlarged local aperture, not just on discrete periodic points.

After indexing the start of the short loop at \(0\), define the purely imaginary defect
\[
\begin{split}
 D_\eta(x)={}&\sum_{j\ge1}\big[b_\infty(F^{-j}y_*)-b_\infty(F^{-j}x)\big] \\
 &+\sum_{j=0}^{r-1}\big[b_\infty(F^jy_*)-b_\infty(F^jz)\big]\\
 &+\sum_{j\ge0}\big[b_\infty(F^{r+j}y_*)-b_\infty(F^jx)\big] .
\end{split}
\tag{1}
\]
The two-tail sup norms are \(\le C5^{-3j/4}\) because the pairs lie on the exact local unstable/stable leaf, respectively; the \(C^{3/4}\) norms are \(\le C6^{3j/4}\) by the global Lipschitz bound and uniformly Lipschitz starting maps. Interpolating a difference between the sup and \(C^{3/4}\) estimates gives its \(C^{1/4}\) norm \(\le C(6^{1/4}/5^{1/2})^j\): use \(|f(a)-f(b)|\le \min(2\|f\|_\infty,[f]_{3/4}|a-b|^{3/4})\). For the middle terms the exact normalized coordinate formula is
\[
 F^jy_*=\Psi_{F^jz}\left(\frac{\Lambda_{j,z}}{\Lambda_\eta}u,\;\Lambda_{j,z}^{-1}s\right).
\]
Its Lipschitz norm as a function of \(x\) is uniformly bounded, because both scalar factors are at most \(1\), and all chart bounds are uniform. Its distance to \(F^jz\) is \(\le C(5^{-(r-j)}+5^{-j})\). The same interpolation with the bounded \(C^{3/4}\) norm now gives summable \(\le C(5^{-(r-j)/2}+5^{-j/2})\). Hence
\[
 \sup_{r,z}\|D_\eta\|_{C^{1/4}}\le C .
\tag{2}
\]
Neither the number of loops nor the smallest unstable coordinate \(u/\Lambda_\eta\) enlarges this norm.

For a periodic target parameterize its two reference source pieces as times \(-d,\ldots,-1\) and \(r,\ldots,r+d-1\) around the loop. The cyclic seam between their far ends has zero reference mismatch (they are the same source). On the central time interval \([-\lfloor d/2\rfloor,r+\lfloor d/2\rfloor]\), the actual target and the isolated splice are exponentially close in d by the two-ended cone estimate on \([-d,r+d]\). On the two outer half-source collars both separately track the reference source exponentially well, since these collars have distance \(\ge d/2-O(1)\) from any nonzero seam. The \(C^{3/4}\) bound on \(b_\infty\), plus the two exponentially summable tails in (1), therefore gives
\[
 B_{m,Y}=2B_{d,x}+B_{r,z}+D_\eta(x)+O(e^{-c d}).
\tag{3}
\]
An intermediate prefactor \(m=O(d)\) is absorbed by reducing \(c>0\). The conclusion uses the exact base observable for the actual cyclic fibre. Applying only smoothness of the extended observable without controlling the effective invariant section would not justify (3).

### 3. Uniform improved signed estimate and full-energy deletion

Keep \(e^{D_\eta/N}\) as a multiplier, instead of paying a discarded \(O(1/N)\) error. From (2), its difference from \(1\) has globalizable \(C^{1/4}\) norm \(O(N^{-1})\): multiply the local difference by a smooth cutoff equal to one on the fixed aperture and add back \(1\). Uniform chart and cutoff radii suffice. Jackson degree \(O(N)\) gives uniform error \(O(N^{-5/4})\) and a bounded sup norm. Multiply its polynomial with the already audited aperture, amplitude and principal-action multipliers. Their errors are respectively the weighted \(L^1\) bound \(O(N^{-5/4})\), the amplitude \(O(N^{-87/80})\), and the phase \(O(N^{-51/40})\) plus the superpolynomial exponentiation tail. These are all uniform in the loop. All multipliers have uniformly bounded sup norm, hence telescoping the products preserves these errors, including the weighted \(L^1\) error times other bounded functions. The combined degree remains \(O(N^{29/20})\) and thus the auxiliary \(2N\) packet cost is \(\exp(O(N^{19/20}))\). The pressure-zero \(.6^d\) marked trace annihilates it. The exact coefficient is \(c=4\) at level \(2N\) because the source factor is \(e(2N A_{d,x})e^{2B_{d,x}/N}\). Its damped two-power geometric weight differs from \(\rho_d(x)=\Lambda_{d,x}^{-1}\) by exponentially small relative error. Equation (3) and the existing uniform geometric expansions contribute only exponential errors. Excluding bad roots contributes \(O(N^{-20})\), with the same per-loop positive prefactor.

Thus the sum over selected geometric targets for one rooted \((r,z)\) has signed bound
\[
 C\,\Lambda_\eta^{-1/2} N^{-87/80}.
\tag{4}
\]
This bound is for the corrected coefficient with the same metaplectic scalar calibrated at N, since all target-vs-source calibration factors common to the clock or loop are unit scalars; use of level \(2N\) to evaluate the doubled source action is up to its common scalar. The unweighted error is never multiplied by the number of loops.

With \(W_R\) the rooted short-loop weight from the preceding theorem, the same classical counts give
\[
 c_0\left(\frac{3+\sqrt8}{\sqrt6}\right)^{R_N-2}\le
 W_R\le C_0 3^{R_N}\le C_0 N^{(\log3)/16}.
\]
Thus the weight now grows polynomially in \(N\) (between two explicitly positive exponents), while \((\log3)/16<7/80\). The selected scalar over geometric targets at each m is \(O(W_R N^{-87/80})\); inclusion of all \(m\) roots and division by N has factor \(m/N=O(1)\). With the fixed canonical weights its energy is \(O(W_R^2 N^{-1-7/40})\). The full corrected energy is \(O(N/\log N)\) by TRACE-765 and the actual positive cap. Cauchy therefore bounds every interaction between selected and unselected corrected roots in total by
\[
 O\left(W_R N^{-7/80}/\sqrt{\log N}
           +W_R^2 N^{-1-7/40}\right)=o(1).
\]
In turn the corrected-to-literal *complete* normalized weighted trace difference is \(O(N^{-1/2})\) in \(\ell^2\), so its effect on complete energy is \(O((\log N)^{-1/2})\). It follows that the corrected energy with the entire selected shore removed equals the original physical \(V_N+o(1)\). The positive unsigned same-shore different-target subtotal is still \(\asymp N W_R^2\) by the uniform aperture and amplitude lower bound; same-target squared masses are negligible by their exponentially small \(\rho_d\). This removes a larger true subset of primitive target orbits, not the generic complement. There is no claim of a termwise literal W6 equality on this logarithmic library, nor of solving the complete fixed-time limit.
