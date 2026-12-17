# Literal rare-clock two- and three-switch sums inside the dark-cycle union

**Registry anchor:** `BGS-TRACE-822`.

Let \(p=41\), \(N=p^{33}\), \(T=5p^{32}\), \(s=N10^{-80}\), \(U=e^{isA}M\), and \(m=kT\). The 287 *individually* internally dark bare Zak cycles from [the exact dark-cycle census](physical_native_41_dark_cycle_rare_compensation.md) have disjoint projections \(D_i\), with \(D=\sum_iD_i\) and normalized rank \(\rho=1431/1681\). They reduce \(M\) and \(D_i A D_i=0\). Define the exact signed coefficients \(Z_j(k)\) by
\[
 \sum_j z^j Z_j(k)=\gamma_N^{-k}\operatorname{tr}_N
 \left(\sum_iD_iUD_i+z\sum_{i\ne l}D_iUD_l\right)^m,\qquad M^T=\gamma_N I.
\]
Every original kick retains all of its internal generator positions and dressings; only the discrete step boundaries must lie in \(D\). The marker counts changes of the bare cycle at these boundaries. Neither the entire physical trace nor other two-energy or switch decompositions are being evaluated.

**Literal conclusions.** At \(k=13\), \(Z_2\) is in the complex disk centered at \(-1.184764307688974874727259\) of radius \(2\cdot10^{-22}\). Its contributions from changes that do or do not preserve the coarse phase class are in disks of the same radius centered at \(+0.092948977560330593592049\) and \(-1.277713285249305468319309\), respectively. At \(k=16\), \(|Z_3|<10^{-16}\) and \(\operatorname{Re}\sum_{j\ge4} Z_j>0.2014\). These are finite signed statements on the chosen union, not the unmarked original trace or any dimension limit.

## 1. Exact two-switch leading coefficient

Put \(Q=N/p\), \(J=T/p=\operatorname{ord}_{Q}(\lambda)\), and \(\mu=m/J=kp\). All literal raw rail coordinates \(u,v\) in the split Weyl basis are units mod \(p\). A Weyl term at a switch must change the cell, so at least one of its split coordinates is a unit mod \(p\), even at higher generator degree. A fixed sequence of net Weyl labels determines a unique cell route from each starting cell, so summing the projectors does not increase its normalized trace above one in modulus. A trace requires its total Weyl label to vanish modulo \(Q\); this follows either from the explicit cell action or from the torsion Fourier expansion of the cell projectors. For a single primitive marked date with all others fixed, this congruence fixes at most one class modulo \(J\), hence at most \(\mu\) dates.

For degree-one switches denote a raw mark by \(w=(l,b)\), its split label by \((u,v)\), and its coefficient by \(c_w\) (Gaussian integer divided by \(4000\)). The return partner \(w'\) must have the same integer norm \(l^2-2b^2\) and \(-u/u'\bmod p\) in the order-five multiplier subgroup. A lag anchor with \(\lambda^a=-u/u'\bmod N\) then exists, and the modulation also cancels at that anchor. Adding \(J\) to \(a\) changes the two residual Weyl coordinates, in units of \(Q\), by \(g=-\kappa u\), \(h=\kappa v\), for \(\kappa=(\lambda^J-1)/Q\) a unit mod \(p\). The Weyl product cocycle in a Zak cell \((x,\ell)\) contributes \(e_p((hu-gv)/2)\), and its scalar action contributes \(e_p(g\ell+hx)\). Hence the lag phase is a character with slope \(\kappa(vx-u\ell+uv)\), vanishing exactly when the first switch preserves \(x\ell\bmod p\). Complete lag cycles give \(\mu\) for the phase-preserving switch and zero otherwise. The missing lag zero subtracts one only for \(w'=-w\).

Let \(\mathcal E\) be the ordered pairs (cell, raw mark) that go between distinct dark cycles. A cyclic word with two switches has two anchored choices, hence factor \(m/2\). The normalized leading sum, relative to the zero-Weyl kick coefficient \(f_0=\operatorname{tr}_N(e^{isA})\), is
\[
 -\frac{ms^2 f_0^{m-2}}{2p^2}
 \sum_{(c,w)\in\mathcal E} c_w
 \left[\mu\,1_{\rm phase\ preserved}\sum_{w'\ {\rm partner}}c_{w'}-c_{-w}\right].
\]
The minus sign is \(i^2\). The exact census has 39074 directed eligible cell-rail pairs and 990 that preserve phase residue. The Gaussian numerator, with denominator \(4000^2\), is \(8396088240\,k-8130090600\). At \(k=13\) its two phase parts are \(-7925304600\) (changing) and \(108944361120\) (preserving). The direct modular lag oracle at \(n=2,\ k=1,2\) independently recovers the predicted exact sums through cyclotomic residue histograms.

## 2. Two-switch error with all dressings

Put \(x=|s|\cdot593/500\), \(b=x^2/(2(1-x))\), \(c=x^3/(6(1-x))\). Each dwell has no degree-one contribution and the \(\ell^1\) mass of its degree-at-least-two noncentral terms is at most \(b\); the degree-at-least-three bound is \(c\). The absolute nonzero higher-degree terms at a switch cost at most \(b\); \(|f_0|\le1\). In the combined word estimates, unrestricted other dressed dwells cost at most \(E=\exp(mb)\).

For two leading switch rails, fixing the other word positions gives a closure target \(W=(X,Y)\bmod Q\). Eliminating the second multiplier using the first coordinate imposes a quadratic in \(z=\lambda^t\) with endpoint coefficients proportional to \(Y,X\), and determines the second multiplier if the first is known. When \(g=\min(v_p(X),v_p(Y))<32\), divide by \(p^g\) when the middle coefficient allows it, and reverse \(z\) if needed. A unit-led quadratic modulo \(p^{32-g}\) has at most \(2p^{\lfloor(32-g)/2\rfloor}\) roots; with lifts there are at most \(2p^{\lfloor(32+g)/2\rfloor}\). If a distinguished noncentral quadratic dwell is varied, its net label is primitive because the small raw support of \(A^2\) has no nonzero \(p\)-multiple. Thus \(W=0\bmod p^g\) fixes its date modulo \(5p^{g-1}\) for \(g\ge1\). At \(g=32\) the first multiplier may be arbitrary. The relative count improvement is bounded by
\[
 G=\frac{2p^{16}}J+
 \sum_{g=1}^{31}\frac{2p^{\lfloor(32+g)/2\rfloor}}{J\,5p^{g-1}}+\frac1J.
\]
Consequently the exact dressed remainder is at most
\[
 E\left[m\mu(2xb+b^2)+m^2\mu x^2\bigl(c+(x^2/2)G\bigr)\right].
\]
The terms designate a high-degree switch, a higher-degree dwell, or a distinguished quadratic noncentral dwell. Choosing a distinguished term may overcount, which is allowed in the absolute bound. Projector and phase masks can only reduce the per-word modulus bound. The replacement of \(f_0^{m-2}\) with \(\exp(-(m-2)s^2a_2/2)\), \(a_2=66033/160000\), costs at most the absolute leading prefactor times \([mx^3/6+m(s^2a_2/2)^2/(1-s^2a_2/2)]\). The disk claims are exact rational exponential enclosures.

## 3. Three switches: tangent cancellation and dressed error

For three degree-one switches, cyclically anchor one date. Closure fixes the last multiplier once the middle one solves a quadratic with discriminant \((\nu_1+\nu_2-\nu_3)^2-4\nu_1\nu_2\), where \(\nu_i\) is the corresponding raw norm up to a common unit. The nonzero discriminants have valuations at most one. All exact tangencies are vertical marks and the odd-order multiplier subgroup allows only \(b_1+b_2+b_3=0\). There are 90 such compatible ordered triples on the raw list.

In a compatible tangent triple the middle and last lags are \(5p^{15}j_2,5p^{15}j_3\) and \(b_2 j_2+b_3 j_3\equiv0\bmod p^{16}\). Set \(P=p^{16}\) and write \(j_2=A+P g_2,\ j_3=B+P g_3\). On slices with \(b_2 A+b_3 B=P t\), fixed \(g_2,g_3,A\bmod p\), admissible \(A\)'s form an interval progression of step \(p|b_3|/\gcd(|b_2|,|b_3|)\). The projector phases depend only on slice data. Indeed
\(\lambda^{5p^{15}j}\equiv1+p^{16}\eta j+p^{32}(\eta j)^2/2\bmod N\), with \(\eta=p^{-1}\log(\lambda^5)\); after product closure each residual displacement is fixed on the slice. The leading ordered Weyl area reduces, up to a constant on the slice, to \(-p^{16}u_0v_0\eta b_1b_2 A\), for the unit vertical split \((u_0,v_0)\). Hence one bounds a geometric progression, not \(p^{16}\) terms by modulus. The exact minimum centered slope numerator after the step is \(4970150325778960763261792\bmod p^{16}\) in absolute least residue, giving a uniform geometric bound \(p^{16}/(2\cdot4970150325778960763261792)\). The count of slices is at most \(19p\mu^2\). Together with \(m/3\) anchoring this gives absolute undressed cubic \(<1.802\cdot10^{-18}\) at \(k=16\), including the simple roots.

For a dressed cube with all switches degree one and a distinguished quadratic noncentral dwell, fix all other dates. For two of the leading switches the target is \(W=R+S^t c_0\), with \(t\) the third switch and both coordinates of \(c_0\) units. The word \(R=R_0+S^u d_0\) includes the distinguished primitive quadratic dwell. If \(g=\min(v_p W_1,v_p W_2)\ge2\) and the quadratic is soluble, the two raw norms must be exactly equal since their difference is smaller than \(p^2\). The discriminant then factors as \((W_1 W_2)(W_1 W_2-4\nu_1)\). The lifted root bound is at most \(2p^{(\min(v_pW_1,32)+\min(v_pW_2,32))/2}\), including the zero target. The two individual tails from varying \(t\) are at most \(1/(5p^{r-1})\) for valuation at least \(r\); Cauchy--Schwarz bounds the averaged root count by \(2[1+32(p-1)/5]\).

For \(g\le1\), the lifted quadratic root bound is \(2\sqrt p\,p^{\min(v_p\Delta,32)/2}\). Conditional on \(u\) and \(\kappa=\min(v_pR_1,v_pR_2,32)\), the norm \(W_1W_2\) is a Laurent quadratic in the unit multiplier, with coefficient content \(\kappa\) outside its constant. For \(r>\kappa\), the condition \(v_p\Delta\ge r\) permits at most two norm residues (both switch norms are units), each yielding at most \(2p^{\lfloor(r-\kappa)/2\rfloor}\) roots after dividing out the content. The conditional tail is at most \((4p/5)p^{-(r-\kappa)/2}\). This yields conditional expectation at most \((1+32\cdot4p/5)p^{\kappa/2}\). Averaging over the distinguished primitive \(u\)-date gives \(E_u p^{\kappa/2}\le1+\sqrt p/5\). The combined averaged quadratic count is therefore less than \(50000\).

The remaining dressed classes use the two-switch \(G\) bound with the third switch date varied, or the one-primitive-switch closure for at least two high-degree switches. Explicitly, the complete cubic dressing bound is
\[
 E\left[m^2\mu^2 x^5(50000)/2+m^3\mu G x^3c
       +3m^2\mu G x^2b+m^2\mu(3xb^2+b^3)\right].
\]
In order, these cover all degree-one switches with a distinguished quadratic dwell, all degree-one switches with a higher dwell, exactly one high-degree switch, and at least two high-degree switches. This is less than \(6.484\cdot10^{-17}\) at \(k=16\); the independently bounded undressed term brings the total below \(10^{-16}\).

## 4. Forced higher-switch compensation (finite only)

At \(k=16\), the exact two-switch center is approximately \(-1.75917355\) within \(3.7\cdot10^{-22}\), and \(Z_0\) is approximately \(0.70648965\) by the [zero-switch attenuation estimate](physical_native_41_dark_cycle_rare_compensation.md). A cyclic word cannot have exactly one switch. Since \(DUD\) is a contraction on a subspace of rank \(\rho N\),
\[
 \operatorname{Re}\sum_{j\ge4}Z_j(16) \ \ge\ -\rho-\operatorname{Re}(Z_0+Z_2+Z_3)>0.2014 .
\]
This is a signed sum of **all** higher-order coefficients in the chosen union, not a claim about a fixed order, other cycles, or the full canonical form factor.

Exact replays: [leading](../../computations/verification/replay_native_41_dark_two_switch_leading.py), [two switches](../../computations/verification/replay_native_41_dark_two_switch_certified.py), [phase split](../../computations/verification/replay_native_41_dark_two_switch_phase_split.py), [undressed cubic](../../computations/verification/replay_native_41_dark_three_switch_undressed.py), and [closed higher-order guard](../../computations/verification/replay_native_41_dark_three_switch_certified.py).
