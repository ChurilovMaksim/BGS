# Intrinsic unstable lengths without amplitude flattening

12 December 2026. Auxiliary proof for the natural polygon cells of TRACE-604 and the [fixed half-density action chart](physical_native_four_switches_intrinsic_cell.md). The main point is that the change of transverse area in (8) of that note is not necessary for an \(o(N)\) bound. A translation identity removes the leading density defect after integration over the base point. The same translation idea gives \(o(1)\) on the earlier flattened cell.

## 1. Two results

Keep the physical map, good sources, once-counting, all four gaps \(\ge20J\), orientation and stable/unstable brackets of the base note. Write \(r=(2\pi N)^{-1/2}\), \(h=r^2\). Use \(R=W^u(a)\cap W^s(b)\) and the true classical oriented area \(j=-\oint_{a\to R\to b\to S\to a}p\,dq\) from its (6). Write \(U(a,R)\) for signed arclength along the unstable arc \(a\to R\) in the oriented adapted unit gauge of the base note. This is simply the signed difference of the dominant unstable eigenbasis coordinates on that small arc, since the oriented unstable unit field has that component identically one. At each encounter impose only
\[
          d r\le |U(a,R)|\le 2d r,\qquad |j|\le \pi h.        \tag{1}
\]
As usual use only the fixed local bracket neighborhood. There is **no** amplitude-dependent chart or density correction in (1). The action is the actual signed classical quadrilateral area, not the affine approximation to it.

**A.** With (1) at both encounters, the ordinary once-counted ordered subtotal satisfies
\[
                     |T|\le C N^{2/5}=o(N).                   \tag{2}
\]
The two leading asymptotic constants for \(T_{\rm abs}\) and \(\operatorname{Re}T_+\) in the base note (3) are unchanged; the half-cell means \(|j|\le\pi h/2\) at both encounters. This is a new domain, not a transfer by comparison of positive masses. A separate refinement below gives \(O((\log N)^6)\) with the critical-regularity estimates.

**B.** On the *previous* flattened cell of the base note, averaging the first scalar jet gives
\[
                         |T|\le C N^{-1/2}.                    \tag{3}
\]
For (3) orient exact rotational ties by the least source **arc midpoint** instead of the least \(p_A\), or discard those ties. The old \(p_A\) tie convention also works by §6. Even (2) needs care not to replace the physically normalized positive weights directly by the classical ones before separating the two encounters. Equations (12)–(20) of the base note, with the local integral estimates below, handle that issue.

## 2. Chart conventions and a two-scale estimate

Use \(\gamma=4/5\). The frames, physical \(\phi\), and product charts are \(C^{1,\gamma}\) by the same graph proof as in the base note; the explicit inequalities are \(B<5.829,\ B^{1+\gamma}<25,\ B^\gamma<5\). Write \(a=\Psi(w)\) in any one fixed \(C^{1,\gamma}\) product chart, \(w=(w_1,w_2)\). Write
\[
 b=\Psi(w+(\xi,\eta)),\quad R=\Psi(w+(\xi,0)),\quad S=\Psi(w+(0,\eta)).
\]
The chart is not varied with the base point in translation arguments. Its area density is \(\rho_*(w)\), and let
\[
 D(w;\xi,\eta)=\log\rho_*(w)+\log\rho_*(w+(\xi,\eta))
                -\log\rho_*(w+(\xi,0))-\log\rho_*(w+(0,\eta)).
\tag{4}
\]
By the base note (7) this is exactly \(D_\phi(a,b)\), independent of the product chart. In a product chart normalized at \(a\) it equals \(\log\rho_a(u,v)\). Here \(u=u_w(\xi)\), \(v=v_w(\eta)\) are the two separated coordinate changes from the fixed chart to the normalized chart at \(a\); for each \(w\) these are uniformly \(C^{1,\gamma}\) with derivatives bounded above and away from zero. The normalizing primitives do not mix the coordinates.

We will use
\[
 |D(w;\xi,\eta)|\le C\big(|\eta|\,|\xi|^\gamma+
                                      |\xi|\,|\eta|^\gamma\big).
\tag{5}
\]
For the positive-date part of the four-corner sum (5) in the base note, the two stable sides at date \(i\) have length \(O(|\eta|5^{-i})\) by the symplectic frame, and the unstable sides have length at most \(C|\xi|B^i\). While the latter bound is small, all four corners lie in one uniform product chart; the lengths of its coordinate increments have these same bounds. Integrate the derivative of \(\phi\) pulled back to this chart along one stable side and compare across the unstable increment. The result is \(O(|\eta|5^{-i}(|\xi|B^i)^\gamma)\). If the unstable bound is larger than the fixed chart threshold, use just Lipschitz \(\phi\) on the stable sides; the same displayed estimate still holds after increasing its constant. Sum over \(i\ge0\), using \(B^\gamma/5<1\). The negative dates follow by exchanging the two directions and using \(F^{-1}\). No critical regularity or derivative beyond \(C^{1,\gamma}\) is needed here. In particular (5) is \(O(r^{1+\gamma})\) when both increments are \(O(r)\), including on subrectangles.

## 3. Leading classical integral for the natural cell

Write \(\mathcal A_N\) for the domain (1). In the normalized chart at \(a\), the variable \(U(a,R)\) is a function only of \(a,u\); it is strictly increasing with derivative \(1+O(|u|^\gamma)\). By (6) of the base note, \(|j_v|\asymp |u|\), so on the selected set \(|u|\asymp r,\ |v|=O(r)\). Conversely all \(|j|\le\pi h\) are covered at every allowed \(u\). The same holds for a slight enlargement. Thus the original scaled affine unstable component has absolute value between \(d-o(1)\) and \(2d+o(1)\). This preserves the inclusive switch proof. The scaled walls \(|U|/r=d,2d,\ |j|/h=\pi\) have independent area \(O(\varepsilon r^2)\) in strips of thickness \(\varepsilon\), uniformly in \(a\), by the same one-variable estimates. The functions have polynomial Hölder cost on this region. The sharp-word comparison of the base note therefore applies.

The leading classical signed integral for a single factor is
\[
 I=\int_{\mathcal A_N}e^{-ij/h} e^{-D_\phi(a,b)/2}\,dm_0(a)\,dm_0(b).
\]
In the normalized chart, by (7) of the base note, change \(v\) to \(j\) for fixed \(u\ne0\). The positive measure is
\[
 \frac{\sqrt{\rho_a(u,v)}}{\int_0^1\rho_a(tu,v)\,dt}
              \frac{du\,dj}{|u|}.
\]
All integrals in \(t\) are from 0 to 1 unless indicated otherwise. With \(D_a(u,v)=\log\rho_a(u,v)\), (5) yields
\[
 \frac{\sqrt{\rho_a(u,v)}}{\int\rho_a(tu,v)\,dt}
 =1+\tfrac12 D_a(u,v)-\int D_a(tu,v)\,dt + O(r^{2+2\gamma}).
\tag{6}
\]
The constant integrates to zero exactly because the \(u\)-selection is independent of \(j\) and \(\int_{-\pi h}^{\pi h}e^{-ij/h}dj=0\). In the linear correction only, one may replace \(du\,dj/|u|\) by \(dm_0(b)\), since the ratio differs from one by \(O(r^{1+\gamma})\). This costs \(O(r^{4+2\gamma})\) after integration.

Return to a fixed chart and substitute \(t=u_w(t'\xi)/u_w(\xi)\) in the remaining average. Then \(dt/dt'=1+O(r^\gamma)\), uniformly even for negative increments, by \(C^{1,\gamma}\) and the nonzero derivative. By (5) the substitution changes the integrand by at most \(O(r^{1+2\gamma})\) if we replace the new Jacobian by one. This substitution avoids any need to differentiate \(D\) or estimate its changes under a nonlinear shift of a tiny argument. Consequently it remains to bound the integral of
\[
 E(w;\xi,\eta)=\tfrac12D(w;\xi,\eta)-\int_0^1D(w;t\xi,\eta)\,dt.
\tag{7}
\]
The error so far is \(O(r^{3+2\gamma})\), including the localized volume \(O(r^2)\).

## 4. A translation gain for the mixed difference

The precise identity is
\[
 E(w;\xi,\eta)=\int_0^{1/2}
 \left[D(w+((1-t)\xi,0);t\xi,\eta)-D(w;t\xi,\eta)\right]dt .
\tag{8}
\]
Indeed the rectangle of width \(\xi\) splits at \((1-t)\xi\). The two half-interval integrals of \(D(w;t\xi,\eta)\) and \(D(w;(1-t)\xi,\eta)\) together give its full integral. The formula is exact for any function in (4).

Take a smooth partition of unity in \(a\) supported strictly inside the fixed product patches, with cutoff \(\chi\) on one patch. Put
\[
 W(w;\xi,\eta)=
 \chi(\Psi(w))\rho_*(w)\rho_*(w+(\xi,\eta))
 e^{-ij(w;\xi,\eta)/h}1_{\mathcal A_N}.
\]
Extend by zero off the patch; a fixed collar contains all translates under consideration. For \(s=((1-t)\xi,0)\), uniformly for \(0\le t\le1/2\),
\[
 \int |W(w-s;\xi,\eta)-W(w;\xi,\eta)|\,dw\,d\xi\,d\eta
                  \le C r^{2+\gamma}.                         \tag{9}
\]
To see this, on the union of supports \(|\xi|,|\eta|\le C r\). The smooth cutoff and the two densities change by \(O(r^\gamma)\). At fixed offsets the action is the integral of \(\rho_*\) on the corresponding rectangle, hence \(j/h\) changes by \(O(|\xi\eta|r^\gamma/h)=O(r^\gamma)\). The length \(U\) is the integral of the \(C^\gamma\) unstable tangent scale along the fixed horizontal coordinate interval, so \(U/r\) changes by \(O(r^\gamma)\). If the cell indicators disagree, one is in an \(O(r^\gamma)\) scaled strip, of volume \(O(r^{2+\gamma})\) by §3. These estimates also prove (9) with any horizontal or vertical translation of length \(O(r)\) depending only on \(\xi,\eta\).

For each fixed \(\xi,\eta,t\), translate the base variable \(w\) in the first term of (8). This moves the difference onto \(W\). The remaining mixed difference is \(O(r^{1+\gamma})\) on the relevant support by (5); multiply by (9) and integrate in \(t\). This proves
\[
                           |I|\le C r^{3+2\gamma}.             \tag{10}
\]
The estimate is after integration in \(a\); it is not asserted at fixed \(a\). This is why the independent Gibbs-to-area transfer for each encounter must precede the translation argument.

For the full local kernel, (13) of the base note at exponent \(\sigma\ge\gamma\) costs \(O(r^{4+\sigma}+r^6\log N)\) on a set of area \(O(r^2)\). The Gibbs replacement (18) costs \(O(r^6\log N)\) absolutely. Both are smaller than (10). The two-factor estimate (19) therefore gives \(O(r^{6+4\gamma})\) per generic schedule. Multiplying by \(O(m^5)\) yields \(O(N^{2-2\gamma})=O(N^{2/5})\), as claimed. For the absolute mass and for \(|j|\le \pi h/2\), the constant in (6) yields the same single leading integrals as (11) of the base note: each branch has \(\int du/|u|=\log2+o(1)\) by the arclength comparison. All other terms are lower order. Rotational ties are covered below.

## 5. Averaging the first jet for both cells

For the flattened cell of the base note, keep its exact zero (11). The correction satisfies
\[
 \exp(\tfrac12 D_{f_h}+iD_{\theta_h})
        =1+i h D_{b_1}+O(h^2\log N)
\]
uniformly, by (13) and its proof. For the weight in §4 add the factor \(e^{-D_\phi/2}\) and use the flattened mask. Its analogue of (9) remains valid. Indeed the extra factor is uniformly \(C^\gamma\) on the fixed patch by (4). In the normalized chart (9) of the base note gives \(U'=u+O(r^{1+\gamma})\) with \(\gamma=4/5\) by the same proof at this exponent. In the fixed chart, \(u=A(w)\xi+O(r^{1+\gamma})\), where \(A(w)\) is the horizontal derivative relative to the oriented unit frame and is \(C^\gamma\). Thus the scaled first wall changes by \(O(r^\gamma)\), and the action wall is treated exactly as before. If one translated point belongs to the cell, the other remains inside the enlarged chart wedge for all sufficiently large \(N\) by the strict margins of the base note and the coordinate comparison. The scaled strip-volume estimate follows from its (10).

Use the four-corner representation (5) of the base note with \(f=b_1\) at exponent \(\sigma=4/5\), which is weaker than the proved \(99/100\). At nonnegative date \(i\) its summand is
\[
 B_i(w+(\xi,0),\eta)-B_i(w,\eta),\qquad
 B_i(w,\eta)=b_1(F^i\Psi(w))-b_1(F^i\Psi(w+(0,\eta))).
\]
We have \(\|B_i\|\le C(r5^{-i})^\sigma\) over the relevant support. Translate \(w\) horizontally as in §4 and apply (9); for negative dates interchange the two axes. The geometric series gives a bound \(O(r^{2+\gamma+\sigma})\) on the integral of \(D_{b_1}\) against the full classical weight. After multiplication by \(h\) and including the Gibbs and Taylor errors, the single integral is
\[
 O(r^{4+\gamma+\sigma}+r^6\log N)=O(r^{28/5}).
\]
The generic subtotal is thus \(O(N^{1-\gamma-\sigma})=O(N^{-3/5})\). This averaged-jet argument works on (1) too, although there (10) is the larger error.

## 6. Rotational ties

For either cell, the regular twofold ties of the base note have only \(O(m^3)\) schedules with rotations, and the extra comparison depends only on the first pair. Bound its integral by \(O(r^2)\) in absolute value, and use (10) or §5's bound on the other. The total is \(O(N^{1/2-\gamma})\) for the natural cell, \(O(N^{-(\gamma+\sigma)/2})\) for the flattened one. The fourfold tied composition has only \(O(m^2)\) schedules with rotations. Its absolute bound \(O(1)\) suffices for (2).

To retain the original \(p_A\) tie rule also in (3), write the independent positions as \(a=p_A,\ b=p_C,\ c=p_B,\ d'=p_D\) in that composition. The condition \(a< b,c,d'\) differs from \(a<b,\ a<c\) only if the first coordinates of \(c,d'\) straddle the torus seam or the first coordinates of \(a,c\) differ by \(O(r)\). Indeed \(d'\) is within \(O(r)\) of \(c\), and equality can be included in the discarded event. Under four independent areas and the two localized cells, these two events together cost \(O(r^5)\): at fixed \(a,c\) the two displacement cells cost \(O(r^4)\), and the seam or comparison strip has base measure \(O(r)\). The positive sharp-word transfer works for these strips, enlarging them by a negligible polynomial amount. Direct four-word comparison against area for the main term costs \(O(r^8\log N)\); at these \(O(m^2)\) schedules that is sufficient. The simplified condition is independent of \(d'\) at fixed \(a,b,c\). Integrating the second classical factor over \(d'\) gives zero exactly at each \(c\) by the flattened identity (11). The quantum corrections are smaller than the discarded-strip bound by (13). Thus the fourfold contribution is \(O(m^2 r^5)=O(N^{-1/2})\), proving (3).

Alternatively, among the tied length rotations choose the one whose arc \(W\) has lexicographically least **midpoint** \(p_{A+\lfloor k/2\rfloor}\) in \([0,1)^2\) among those rotations. The midpoint positions and the four cuts are all separated by at least \(10J-1\). The same cyclic atom estimate therefore separates the extra bounded comparison from both local factors, with any fixed polynomial precision; the seam and equality strips are controlled by area as in §8 of the base note. The finite number of extra words changes no accuracy exponent. This gives the full \(O(N^{-3/5})\) flattened estimate including the ties under the midpoint convention. The tie convention is part of the chosen domain; changing it is not a proof about arbitrary selections.

## 7. Optional logarithmic refinement for the natural cell

With the critical line-field estimate in §1 of “Four separated switches: near-linear link range by local parity and true Gibbs correction”, the same method gives
\[
                        |T|\le C(\log N)^6                  \tag{11}
\]
on (1), without changing the domain. For clarity, write \(\Omega(t)=t\log(e/t)\). The additional inputs are \(C^{1,\Omega}\) product charts and \(\phi\), and the uniform bound
\[
           |D(w;\xi,\eta)|\le C r^2\log^2(e/r)
                 \quad (|\xi|,|\eta|\le C_0 r) .
\tag{12}
\]
Here is a recap of the critical steps. For the slope iterates the second derivative recurrence has principal coefficient consisting of the reciprocal squared unstable denominator times two copies of \(DF^{-1}\); all other terms have a bounded sup norm by the already uniform first derivatives. On \(j\) consecutive dates the product of the denominators is exactly the unstable component of the \(j\)-step derivative of a vector in the narrow cone with unit unstable coordinate. Its modulus is bounded below by \(c r_j\) by invariant splitting, and \(\|DF^{-j}\|\le C r_j\) from the same starting point by area preservation. Thus the iterated principal factor is bounded **independently** of \(j\). The second derivatives of the \(n\)-step slope iterates cost \(O(n)\). Their exponentially convergent \(C^1\) tails give the modulus \(\Omega\) by truncating at \(n\asymp\log(e/t)\). The inverse slope transform is identical in form, and the flow-chart variational equation preserves this modulus.

For (12), stop forward at the first \(i_*\) with \(r r_{i_*}(a)\ge c_0\) for sufficiently small \(c_0>0\). Up to that date the entire initial rectangle has unstable side length \(O(r r_i(a))\), stable side length \(O(r/r_i(a))\). Indeed, up to a putative first exit of any point of a ball of radius \(C r\) about \(a\), (16) of the base note gives bounded distortion of \(S_i\phi\) for every point of the ball. At the exit step the sum uses only the preceding dates. The estimate \(\|DF^i(z)\|\le C e^{S_i\phi(z)}\) on the initial connecting segments then gives displacement at most \(C r r_i(a)\le C B c_0\), contradicting exit for small \(c_0\). Integrate the invariant derivatives along the initial sides to get the bounds stated above. Comparing the derivative on the shorter side across the longer one costs at most \(C(r/r_i(a))\,\Omega(C r r_i(a))\le C r^2\log(e/r)\) per date. At the stopping date the stable lengths are \(O(r^2)\); all later stable lengths form a geometric tail. The backward iterates exchange the two roles. Summing \(O(\log(e/r))\) central dates proves (12), also for subrectangles.

In §§3–4 replace \(O(r^\gamma)\) in the reparametrization and translation estimates by \(O(\Omega(r))\), and \(O(r^{1+\gamma})\) in the bound on \(D\) by (12). The error from the quadratic density remainder is \(O(r^6\log^4(e/r))\). The linear term and the reparametrization error are \(O(r^5\log^3(e/r))\) by the same translation identity. §5's averaged quantum correction, using only \(\sigma=4/5\) and \(\gamma=4/5\) there, is smaller. Therefore the single local signed bound is \(O(r^5\log^3(e/r))\) and the two independent factors cost \(O(r^{10}\log^6(e/r))\) per generic schedule. This proves (11) upon summation; the twofold and fourfold tie estimates above suffice. The elementary estimate (2) does not require the critical derivative argument.

## 8. Exact scope

The natural cell in (1) uses the **true** signed symplectic area. In particular it does not replace the affine wall \(|XY|\le\pi h\) by a perturbation and bound the induced signed error by positivity. The use of a whole period in the actual area, the stable/unstable length wall independent of \(j\) at fixed \(a,u\), and averaging over the two independent base positions are all essential. The choice of \([d,2d]\) gives once-counting, not a proof of coverage of all close encounters. No theorem about the remaining pair sum is implied.
