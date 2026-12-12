# Maximal padded runs: a nearly three-quarter exponent obstruction from the binary array alone

**BGS-TRACE-630**. Independently reviewed analytic source.

12 December 2026. **Independent working proof for audit**, sharpening the indicator estimate O1–O6 in [physical_native_dense_phase_incidence_only_obstruction.md](physical_native_dense_phase_incidence_only_obstruction.md). This fairly large signed subtotal concerns the original physical operator, at zero twist and fixed literal coupling. The test sees the full labelled binary threshold matrix but **neither** root. The total coherent sum and Sine₂ remain open. No signed lower bound follows for an arbitrary enlargement.

Use O's physical conventions and references A = **physical_native_four_switches_intrinsic_cell.md**, M = **physical_native_many_separated_transpositions.md**. Use **physical_native_two_short_links_absolute_bound.md** §3 for the relative cyclic estimate, **physical_dense_guarded_core_20261202.md** for uniform finite-h regularity, and **displacement_density_trace_bound.md** §1 (1) for the short-lag area bound. The hard observation here is different from the prior half-density or half-turn cells.

## 1. Statement

Choose \(b=5,\ B=5.829\), or the sharper \(b=\lambda-10^{-70},\ B=\lambda+10^{-70}\) of O. Put
\[
 \kappa=\frac{\log B}{\log b},\qquad a=\frac1{4+2\kappa},\qquad
 \eta=\frac1{2-4a}=\frac1{1+2\kappa a}=\frac{2+\kappa}{2+2\kappa}.
\]
Thus \(\eta=0.73862732\ldots\) with the coarse constants and \(\eta>3/4-10^{-68}\) with the sharp ones. Use odd N, \(m\asymp N,\ \delta=R/\sqrt N,\ R>0\) fixed. For some \(c_R>0\), there is an indicator \(T(E)\) supported on matrices admitting a perfect matching with
\[
 \boxed{
 \left|\sum_{x,y}\overline{\beta(x)}\beta(y)\, T(E)\right|
     \ \ge\ \exp(c_R m^\eta).
 }
 \tag{X1}
\]
The same indicator works on restricting to distinct primitive orbits. At the more general radius \(\delta=m^{-1/2+o(1)}\), for each \(0<\eta'<\eta\) the lower bound is \(\exp(c_{\eta'}m^{\eta'}\log m)\) with the corresponding indicator. Section 7 proves positivity of the real part without a common phase rotation.

Instead of forcing all accepted contributions into a fixed angle sector as in O, we retain a complex one-pair mean and bound its modulus below by \(1-O(s^{-4a})\) times the one-pair absolute mean. The power s of this ratio determines the accuracy budget, hence the clock separation. A single extra zero after each run rules out duplicate slides **without a grid**.

## 2. Scales and mask

Take s the even integer just below \(c_0m^\eta\) with \(c_0>0\) sufficiently small; for the general radius take \(s\asymp m^{\eta'}\) even. Put
\[
 H=2+\left\lceil
 \frac{a\log s+\log\max(1,\sqrt N\delta)}{\log b}\right\rceil,\quad
 \gamma=\delta b^{-H},\quad
 W=s^{1-4a}+\log m,\quad J=\lceil A_0 W\rceil,\quad L=100J.
 \tag{X2}
\]
In particular \(H=O(\log m)\), \(N\gamma^2\le s^{-2a}\), \(B^{H+1}\gamma=o(1)\), and \(s\gamma=o(W)\) since \(s^{3a}/\sqrt N=o(1)\). Also \(sW=o(m)\) for \(\eta'<\eta\), and at the endpoint \(sW/m\le c_0^{2-4a}+o(1)\). We first choose \(A_0\) large to obtain the desired exponential error, then \(c_0\) small so \(2sL\le m/2\). The constants in the error exponents below are independent of \(c_0\).

Choose **any** \(2s\) cyclic cuts \(a_i\) in the source with successive gaps \(l_i\ge L\), labeled in increasing order. As in O use any fixed-point-free involution π with \(\pi(i+1)\) a single-cycle successor, and any target start \(b_0\), so \(b_{\pi(i+1)}=b_i+l_i\bmod m\). Require
\[
 E_{a_i+t,\,b_i+t}=1\ \ (-H\le t\le l_i+H),\qquad
 E_{a_i+l_i+H+1,\,b_i+l_i+H+1}=0
 \quad\text{for every } i .
 \tag{X3}
\]
Set \(T(E)=1\) if at least one such description exists. The half-open unpadded arcs give a perfect matching.

As in O (O3), the true aligned arcs on X3 have both endpoint errors ≤γ, hence all paired cut gaps are ≤\(2\gamma\). The rearranged source has a unique nearby periodic shadow by A §5, M §2; every accepted target for the given schedule must equal this shadow by expansivity. For a good source (no two distinct offsets remaining within the fixed small cone tolerance for J consecutive dates) descriptions are unique. As in O §4, comparing the target clock forces corresponding joins within J and identical incoming offsets on their common long interiors, since both predictions track the same target. If one join is earlier by even one date, its zero at \(H+1\) past this join lies on the required continuation of the **same incoming offset** of the later description (the previous join is at least \(L-J\) behind). Contradiction. Thus the joins agree exactly; offsets then give all source cuts, π and \(b_0\). No source grid is used.

## 3. Exact limiting local test at a single transposition

Let A's oriented local product chart be \(\Psi_u(\xi,\upsilon)\), based at a source cut u. For the other source cut \(v=\Psi_u(\xi,\upsilon)\), put
\[
 R_1=\Psi_u(\xi,0)=W^u(u)\cap W^s(v),\qquad
 R_2=\Psi_u(0,\upsilon)=W^u(v)\cap W^s(u).
\]
Here \(W^{u,s}\) denote local leaves; subscripts 1,2 do not index dates. On the auxiliary local domain \(d(u,v)\le3\gamma\) define the following tests for each triple
\((u_*,v_*,R_*)=(u,v,R_1),(v,u,R_2)\):
\[
 d(F^H u_*,F^H R_*)\le\delta,\qquad
 d(F^{H+1}u_*,F^{H+1}R_*)>\delta,\qquad
 d(F^{-H}v_*,F^{-H}R_*)\le\delta.
 \tag{X4}
\]
Call their intersection with \(d(u,v)\le3\gamma\) the cell D. The two positive-time comparisons are on an unstable arc, the negative-time comparison on a stable arc. These are local chart tests, not extra data in X3.

**Size and wall bounds under independent area.** There is a uniform lower bound
\[
   (\mathrm{area}\otimes\mathrm{area})(D)\ge c\,\delta^2 B^{-2H}.
 \tag{X5}
\]
To verify it, let \(\Lambda_H(u)=\exp S_H^+\phi(u)\in[b^H,B^H]\). Choose
\[
 .35\delta/\Lambda_H(u)<\xi<.42\delta/\Lambda_H(u),\qquad
 |\upsilon|<c_1\delta B^{-H}
\]
with \(c_1\) fixed sufficiently small. Since the unstable chart column at the origin has norm 1 and the stable column is uniformly bounded, \(d(u,v)<\gamma\). The two stable comparisons are then \(<\delta/2\) by the Lipschitz bound and \(c_1\). On both unstable sides the chart derivatives have dominant component \(1+o(1)\), uniformly by A §2. The expansion over H steps from every point of these sides is \((1+o(1))\Lambda_H(u)\): all initial positions are \(O(\gamma)\) from u and \(\sum_{j<H}B^j\gamma=o(1)\), so use Lipschitz φ. Each short image follows a positive dominant unstable component, and its diameter is bounded by \(O(B^{H+1}\gamma)=o(1)\); the adapted endpoint distance is the integral of the dominant component, with no wrap. Both positive distances at H are therefore between \(\delta/3\) and \(\delta/2\) for large m. At H+1 they exceed δ by cone expansion. The bounded positive chart Jacobian gives X5 with a fixed factor of slack in all tests.

For any small width \(\epsilon=o(\min(\delta,\gamma))\), the union of the walls of X4 enlarged by ε in test value within \(d(u,v)\le4\gamma\), together with the shell \(|d(u,v)-3\gamma|\le\epsilon\), has product area \(O(\epsilon)\). Indeed for fixed u and \(\upsilon\), each forward distance is the absolute dominant component along a positively oriented unstable arc from coordinate 0 to \(\xi\), at the appropriate fixed \(\upsilon\) or zero. It has absolute derivative in \(\xi\) at least \(c b^H\) on either side of zero. For the backward distances fix \(\xi\) and vary \(\upsilon\); the stable dominant component obeys the same bound under inverse iteration. Throughout the corresponding short rectangles all images up to \(H+1\) stay in small lifts by \(B^{H+1}\gamma=o(1)\). Use bounded area Jacobians and integrate the resulting interval lengths. The ordinary distance shell is bounded by the fixed perimeter argument. No distributional regularity of quantum-weighted marks is used for these area estimates.

## 4. Local comparison at exponential precision

Write \(h=(2\pi N)^{-1}\), \(p_h=-\log\lambda+2\log|\gamma_h|\) in A's scalar notation (unrelated to the length γ here), \(f_h=p_h-p_0\), \(\theta_h=\arg(\gamma_h/\gamma_0)\), and \(\nu_h\) the projection of the stationary Gibbs probability for \(p_h\). As in A §§4–6 these three observables have uniform physical half-Hölder bounds, \(f_h=O(N^{-2}),\ \theta_h=O(N^{-1})\) in sup, and \(P_h=P(p_h)=O(N^{-2})\). The projected law \(\nu_0\) is area. **Retain \(p_h\) exactly on the whole period**, not just up to a polynomial error in the positive weight.

Use the actual paired kernel of A (14),
\[
 K_N(u,v)=
 \exp(-2\pi iN j_u-\tfrac12D_\phi(u,v)
                    +\tfrac12 D_{f_h}(u,v)+iD_{\theta_h}(u,v)),
 \tag{X6}
\]
with \(j_u\) the signed quadrilateral area and \(D\) with an observable subscript the paired bi-infinite sums of A (5). Both jumps are present; exchange of the two arguments merely starts the oriented quadrilateral two vertices later. On \(d(u,v)\le4\gamma\),
\[
 |\log |K_N||\le C(\gamma+N^{-2}\log m),\qquad
 |\arg K_N|\le C(N\gamma^2+N^{-1}\log m)\le C' s^{-2a}.
 \tag{X7}
\]
Use the area bound on the short quadrilateral, geometric tails and Lipschitz φ to estimate \(D_\phi\), and charge the first \(O(\log m)\) terms of the other sums to their sup bounds and the remaining tails to the half-Hölder bounds. In particular every product of s moduli lies between \(e^{-o(W)}\) and \(e^{o(W)}\).

For any fixed schedule with all cut gaps ≤\(3\gamma\) and with y its true shadow, the following comparisons hold with errors \(O(e^{-cJ})\) for a fixed \(c>0\):
* The aligned shadow endpoints at dates \(-H,H,H+1\) around each join agree to that precision with the isolated bracket evolved by those offsets. Thus X3 equals the product of X4 decisions except on the indicated enlarged walls. For the equivalence of **all** padded hits to the two endpoint hits, first note that the true tracking on the unpadded arc is \(O(\gamma)\), and on the two pads \(O(B^H\gamma)=o(1)\), by the shadow bound and propagation from either endpoint. At that fixed small tolerance the cone estimate on the whole padded arc controls all distances by the two endpoint distances. Conversely every X3 pair automatically lies within the cut gap restriction by O3.
* One has
\[
 \overline{\beta(x)}\beta(y)=
   e^{S_m p_h(x)}
      \left(\prod_{\{i,\pi(i)\}} K_N(x_{a_i},x_{a_{\pi(i)}})
                         +O(e^{-cJ})\right).
 \tag{X8}
\]
Here and below the product is over the s unordered transpositions. This comparison uses the proof of A §5 and M §3, not their displayed cell integrals. Around each join take a collar of length \(2J\) on either side. The genuine finite shadow and isolated jump shadow stay close to the same strings there, so throughout the inner J collar their difference is \(O(5^{-J})\). On unmarked central portions of arcs use the geometric tails of O3 with an initial constant times γ. The errors in the exponent are \(O((m+sJ)5^{-J/2})\) for scalar sums and \(O(N(m+sJ)5^{-J})\) for the area ribbons, as in A §5; direct chords cancel in opposite orientations as in O4. The closed \(p_0\) difference is the negative of the closed φ difference, and the true transverse remainder is relatively \(O(e^{-c'm})\). X7 absorbs the product moduli. These estimates give X8 after reducing c. There is no assumption of a uniform signed estimate for products of approximations to \(p_h\).

## 5. Relative transfer and conditional exclusions

Put \(p_D=(\nu_h\otimes\nu_h)(D)\) and
\[
 I_N=\int_D K_N(u,v)\,d\nu_h(u)d\nu_h(v).
\]
We have \(p_D\ge c\delta^2 B^{-2H}\ge m^{-2}\) eventually, and
\[
 |I_N|^s\ge p_D^s\exp[-C_2 W].
 \tag{X9}
\]
Indeed the probability lower bound follows from X5 by the positive word comparison below. For the second estimate, integrate the real part **before** taking the s-th power: X7 gives
\[
 \operatorname{Re} I_N\ \ge\
 p_D e^{-C(\gamma+N^{-2}\log m)}(1-C' s^{-4a})
\]
for large m. This proves X9 with \(C_2\) independent of the separation parameters. The argument of \(I_N^s\) need not be near zero, but is common to all schedules.

Here are the precision details. In what follows c may decrease to a smaller fixed positive constant finitely often. The factors polynomial in m and \(e^{o(W)}\) are absorbed by \(e^{-cJ}\) after decreasing c and taking \(A_0\) large.

1. On a centered radius-J cylinder the physical point varies by \(O(5^{-J})\). The distance tests through \(H+1\) therefore oscillate by \(O(e^{-cJ})\) on a pair of cylinders by A §2's joint Hölder regularity of brackets and the polynomial \(B^{H+1}\) cost. The area function is jointly Hölder there at a fixed exponent: in a finite fixed local product atlas the brackets just take the crossed coordinates and the oriented area is a rectangular integral of the bounded density. For X6 truncate the two-sided sums at \(\lfloor \epsilon_0 J\rfloor\) for a sufficiently small fixed \(\epsilon_0>0\). The tails decay geometrically, and \(B^{\epsilon_0 J}\) is absorbed by the available exponential cylinder precision in the finite terms. Thus the kernel also oscillates by \(O(e^{-cJ})\). These arguments concern small gaps only; use the \(3\gamma\) distance wall to separate all other cylinders.
2. On any such word the stationary h-law and the stationary zero-law have mass ratio \(\exp O(J/N^2+e^{-cJ})\). For detail take an auxiliary **symbolic** period \(m'=2J+1+\lceil C_3 J\rceil\) with a free gap proportional to J; at both h and zero use the one-block relative cyclic estimate with this gap. On those periodic words the normalized-weight ratio is \(e^{S_{m'}f_h-m'P_h}\), by the exact closed \(p_0\) identity, so positivity proves the ratio by summation, just as in A §6 (17). The same ratio applies to bounded multiples of J in place of J. Only bounded factors for these comparisons are needed. Consequently X5 with its slack gives the lower bound on \(p_D\), and the union of pair-cylinder atoms meeting the enlarged boundary layers has independent h-law mass \(O(e^{-cJ})\) by §3. These positive comparisons do **not** substitute area into the signed product.
3. For each transposition take outer pair-word events allowing all wall ambiguities, and inner events excluding them. With respect to independent cut words of the h-law they have probabilities \(p_D+O(e^{-cJ})\); they bound the exact schedule decisions for the shadow by §4. A source satisfying all inner events has the required shadow, since each inner event includes the small gap condition. For all \(2s\) words on the actual period the cyclic observation estimate of M §3 has pointwise relative error \(\exp O(\theta^{g/2}+2s q_0^{g/2})=1+O(e^{-cJ})\), for the common free gap \(g\ge L-2J-1\); \(0<\theta,q_0<1\) are uniform at small h. The potential is \(p_h-P_h\), normalized on the mixing code. The actual geometric/symbolic boundary cost is \(O(e^{-c'm})\) since \(p_h=p_0+O(N^{-2})\) on the true period, with \(p_0\) having the area-law closed sums. In all applications this is negligible even against \(p_D^s e^{-cJ}\), since \(s\log m=o(m)\) and \(J=o(m)\).
4. Combining these estimates with X8 gives, **for a single schedule**, the complex sum over all actual accepted pairs
\[
 e^{mP_h}\left[I_N^s+O(p_D^s e^{-cJ})\right].
 \tag{X10}
\]
To see the error scale explicitly: the positive mass of all outer tuples is at most \((p_D+Ce^{-cJ})^s\) up to the relative cyclic factor and negligible boundary term. The subset in any ambiguous wall costs at most \(C s e^{-cJ}(p_D+Ce^{-cJ})^{s-1}\) with the same factors. The pointwise kernel-product replacement error on the other tuples is \(O(s e^{-cJ}e^{o(W)})\), and the signed atomwise transfer costs \(O(e^{-cJ}e^{o(W)})\) times the outer mass. Conversely independent signed tuples have exactly the integral \(I_N^s\) before the same approximations. The inverse factor \(1/p_D\le m^2\) in the wall estimate is harmless; no factor \(p_D^{-s}\) occurs except against the exponentially small boundary correction. Each pair uses the same kernel and cell, regardless of the arrangement of the cuts.
5. For a fixed schedule the absolute accepted mass on bad sources is \(O(p_D^s e^{-cJ})\). Use O §3's relative exclusion with the present outer word events: two offsets violating goodness force distinct midpoint positions within \(C5^{-J/2}\). Merge their radius-J intervals if they overlap or the smaller free gap is less than J. The merged interval has length ≤\(6J+3\), with stationary h-probability \(O(5^{-J})\) for the enlarged displacement event by step 2 and the uniform area displacement theorem. For two separated intervals the independent h-word probability has the same bound by area and step 2. Delete each cut pair with either word overlapping or within fewer than J free symbols of those one or two new intervals: at most two pairs are deleted because \(L=100J\). The remaining cyclic blocks have minimum free gap J. The upper cost summed over all offsets is thus
\[
 O\left(e^{o(W)} m^2 5^{-J}(p_D+Ce^{-cJ})^{s-2}\right)
                 +O(m^2 e^{-c'm})
   =O(p_D^s e^{-cJ}),
\]
by X7 and X8, using \(e^{mP_h}=1+O(N^{-1})\) only as a **positive bound**. Good sources are primitive and cannot give a target rotation, by adjacent distinct offsets. Imprimitive targets cost \(O(e^{-c'm})\) as in O §3 by injectivity for a fixed schedule and the uniform bound \(e^{S_m p_h}\lesssim 5^{-m}\). Thus the absolute cost of exclusions fits the signed error budget. This uses a relative bad-source estimate even though the required transfer is no longer merely polynomial.

## 6. Common phase and schedule growth

Choose \(A_0\) sufficiently large that \(e^{-cJ}=o(e^{-C_2 W})\) in all final estimates. Each schedule on good sources and primitive targets has the same principal value \(e^{mP_h} I_N^s\), up to a relative \(o(1)\) complex error, uniformly by X9–X10. Uniqueness in §2 therefore gives the same relative comparison after summing and imposing the Boolean union. Returning all additional selected pairs, or just those still on distinct primitive orbits, costs at most the sum of the preceding absolute exclusion bounds, hence also relative \(o(1)\). This last step does not depend on signs of bad pairs.

By M §§4–5 the number of schedules is
\[
 m\,\frac{m}{2s}\binom{m-2sL+2s-1}{2s-1}\frac{(2s)!}{2^s(s+1)!}.
\]
Indeed count by first marking one source cut and composing m into \(2s\) gaps ≥L, divide by the number of possible marked cuts, use sorted labels, then take all connected pairings and m independent target origins. As \(2sL\le m/2\), the count is at least \(m(c m^2/s)^s\), absorbing polynomial factors in a fixed exponential constant. Multiply by X9. Since \(W=o(s)\) and \(p_D\ge c_R m^{-1}s^{-2\kappa a}\) at fixed R, the modulus of the Boolean subtotal is at least
\[
 m\left[\frac{c'_R m}{s^{1+2\kappa a}}\right]^s .
\]
Choose \(c_0\) small so that the bracket is at least 2. The same calculation for a general radius replaces \(c'_R\) by \(m^{o(1)}\); the bracket is then \(m^{1-\eta'/\eta+o(1)}\). This proves X1 with the stated scope. The estimate does not control any cancellation between different binary patterns outside the mask, and is subexponential in m, unlike the conditional lower bound of XIV2 involving the full other root.


## 7. A positive-real strengthening by inverse schedules

The common principal argument in §6 can in fact be removed by a two-pair symmetry (independent observation of the short-loop reviewer). At each m **keep** the same \(H,J,L\), cell, kernel, h-law and \(I_N\) just used for the growing s. Apply the single-schedule comparison X10 instead to four cuts with two transpositions and gaps ≥L, which exist because \(L=o(m)\). In this use of X10 only the number of local factors is changed to two. The error remains \(O(p_D^2 e^{-cJ})\): the collars, wall widths and cylinder precision are unchanged, the lower bound \(p_D\ge m^{-2}\) still holds, and all product error budgets only decrease. Use all accepted endpoints before the good-source exclusions.

Interchange the two roots and transpose the comparison array. On the common arc labels, the new source successor is \(\pi c\) and the desired target successor is c, so the new pairing is again π, since \(\pi(\pi c)=c\). Relabel the source cuts in increasing order and use the corresponding origin of arc 0. Each X3 bit is exactly transposed, including the terminal zero, and this prescription is bijective. Therefore the inverse-schedule sum is the complex conjugate of the original sum, while both equal
\[
 e^{mP_h}\left(I_N^2+O(p_D^2 e^{-cJ})\right).
\]
It follows that \(|\operatorname{Im} I_N^2|\le C p_D^2 e^{-cJ}\). By X9's one-pair bound \(\operatorname{Re} I_N\ge p_D/2\), so \(\arg I_N=O(e^{-cJ})\). Thus \(s\arg I_N=o(1)\). Equations X9–X10 and §6 now prove X1 with the **real part** in place of the modulus, including for the distinct primitive restriction. This comparison does not imply exact reality of the finite-h one-pair integral.
