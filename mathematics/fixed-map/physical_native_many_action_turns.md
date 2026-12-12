# Fixed intrinsic action cells with many complete turns

12 December 2026. Auxiliary analysis for TRACE-603. Read together with [the fixed intrinsic action chart](physical_native_four_switches_intrinsic_cell.md) (the baseline), [the two-graph theorem](physical_native_intrinsic_cell_two_graphs.md) (two-graph proof) and [its lexicographic addendum](physical_native_intrinsic_cell_two_graphs.md#addendum-sharp-decay-without-changing-the-lexicographic-orientation) (lex addendum). This is only the selected two-interleaved-swap family with four long links. No many-permutation result is used. It is an estimate on the actual pinned map and unmodified orbit coefficients; it does not bound the complementary cells or prove a spectral law.

## 1. Selection and conclusions

Keep \(\sigma=99/100\), \(h=1/(2\pi N)\), the odd physical dimensions, fixed \(\tau=10^{-80}\), band \(a_* N\le m\le b_* N\), good sources, links of length at least \(20J\), \(J=\lceil C_*\log N\rceil\), exact target and \(m^2\) ordinary rooted weights of the baseline. Constants depend on the fixed band, \(d>0\), and fixed polynomial partition complexity below. The same intrinsic half-density chart is fixed once and for all, independently of \(N,m,M\). Only the scale of the selected hard cell changes. Take any integer
\[
  1\le M=M_N\le N^{49/50},\qquad \Delta=(M h)^{1/2},\qquad
  (x,y)=(U',V')/\Delta,\qquad w=xy=j/\Delta^2 .
\]
Use \(d\le |x|\le2d,\ |w|\le\pi\) at both encounters. The scaled action is \(2\pi N j=Mw\). Partition the interval in \(w\) into the \(M\) full turns
\[
 I_i=[-\pi+2\pi i/M,-\pi+2\pi(i+1)/M),\qquad 0\le i<M,
\]
including the final right endpoint in the last bin. A full-turn label is geometric, not selected from a measured quantum phase.

For either the original lexicographic pre-cell tie rule or §6 of the two-graph proof's geometric sign rule, the unbinned family satisfies
\[
 \boxed{
 |T^{(M)}|\le C N^{-49/50}M^2,\qquad
 T_{\rm abs}^{(M)}\sim\frac{(\log2)^2}{6}\frac{m^5M^2}{N^2},\qquad
 \Re T_{\rm central}^{(M)}\sim\frac{(\log2)^2}{6\pi^2}\frac{m^5}{N^2}.}
\tag{1}
\]
Here the central test uses \(|w|\le\pi/(2M)\) at both encounters, with the **same enlarged radial annulus**. Discarding all rotationally tied length words also gives (1). The bound is \(o(1)\) if \(M=o(N^{49/100})\), and \(o(N)\) for every \(M\) allowed above, even \(M=\lfloor N^{49/50}\rfloor\) where the physical displacement is of order \(N^{-1/100}\). No conclusion follows for arbitrarily translated incomplete terminal turns by simply adjoining them.

There is a stronger statement than the absolute value of a single signed subtotal. For each rooted schedule (including the lengths), take disjoint bins at each encounter independently, refining the turn label by the first endpoint \(a\in[0,1)^2\) in ordinary torus-coordinate rectangles, and by radial \(x\) intervals on either sign branch. Use any grid with at most \(N^B\) boundary faces for fixed \(B\), taking \(C_*\) sufficiently large depending on \(B\). One may coarsen or union these bins freely. Different schedules may use different grids. All cuts other than the turn label must be independent of \(w\) **inside that turn**, and the label must not use the other endpoint of the same encounter except through \(x,w\). A joint grid of the two independent labels may of course be coarsened arbitrarily. Define \(\mathcal V\) by first summing the complex weighted orbit pairs in each such joint bin at a fixed rooted schedule, then summing absolute values over bins and schedules. This is not a sum of the absolute values of individual orbit contributions.

* With geometric sign orientation or ties omitted, \(\mathcal V\le C N^{-49/50}M^2\). The same holds for the original lexicographic rule when \(4\nmid m\).
* With the original lexicographic rule and any \(m\), \(\mathcal V\le C(N^{-49/50}M^2+\Delta)\). For the single all-equal word, coarsening its bins to unordered pairs of turn labels, with no individual radial or base refinement there, removes the extra \(\Delta\). This proves the unbinned claim (1) with the original rule. All other lengths may still keep the full ordered labels and refinements.

This distinction is only about one exceptional length word. An arbitrary bounded multiplier constant on the indicated bins is controlled by the same variation bound times its sup norm. There is no assertion of cancellation if cuts track the action **inside** a turn.

## 2. Uniformity of the geometric and pressure inputs

The baseline's small displacement arguments work unchanged with \(\Delta\) in place of \(r_N\) there, **not** changing \(h\) in the physical Gaussian potential. Indeed \(\Delta\to0\) uniformly at least as fast as \(C N^{-1/100}\), and \(\Delta^{-1}=O(N^{1/2})\). The original wedge ceiling \(C>16\pi/d^2\) still covers the enlarged hard mask with fixed margins. Reversal changes the scaled affine unstable component by \(O(\Delta)\) after sign change; its magnitude is \(d-o(1)\) to \(2d+o(1)\). The inclusive slide inequality is now \(|H_{i+1}|\ge5|H_i|-O(\Delta)\); its first step forbids a slide as before. Good roots, shadow uniqueness, separation, distinctness, primitive exclusions, and counting are unchanged. In particular there are \(m^2[\tfrac14\binom{m-80J+3}{3}+O(m)]\sim m^5/24\) ordinary untied placements, \(O(m^3)\) twofold placements and \(O(m^2)\) fourfold ones, the source root sum already taken at fixed placement.

With \(P=(a,f)\) and area \(m_0\), the classical phase times half-density kernel \(L_i\) is the exponential of \(-D_\phi(P)/2-2\pi iN j_a(P)\) restricted to the radial annulus and \(w\in I_i\). Equations (7), (10) of the baseline give the exact positive measure \(\Delta^2\,d\log |x|\,dw\) on each sign at fixed \(a\). Hence for **each** fixed \(a,x\),
\[
 \int_{I_i} e^{-iMw}dw=0,\qquad
 \int |L_i(a,f)|\,dm_0(f)=2\log 2/N
\tag{2}
\]
where the second integral takes the entire radial annulus and both signs. The union of turns has absolute mass \(2M\log2/N\) per fixed base. The central half-turn has signed integral \(2\log2/(\pi N)\) per fixed base, from \(\int_{-\pi/(2M)}^{\pi/(2M)}e^{-iMw}dw=2/M\). The chart flattening and the quantum phase signs are unchanged.

The actual local kernel on a bin is \(L_i\) restricted as indicated and multiplied by
\[
 Q_h(P)=\exp\{\tfrac12D_{p_h-p_0}(P)+iD_{\theta_h}(P)\}.
\]
The graph proof gives
\[
 D_{p_h-p_0}=O(N^{-2}\log N),\qquad
 D_{\theta_h}=hD_{b_1}+O(N^{-2}\log N),\qquad
 |D_{b_1}|=O(\Delta^{2\sigma}).
\tag{3}
\]
The near dates and \(40\log N\) tails give these remainders for all \(\Delta\) in the stated range since only boundedness of the initial distances is needed in the tails. A size-only estimate in (3) would lose \(M^\sigma\) in each local factor. The next steps avoid this.

## 3. Additive thin-rectangle estimate

Work within any one sufficiently small normalized product patch, not necessarily based at a corner of the following rectangle. For a rectangle with arbitrary coordinate sides \(U,V\), apply the four-corner alternating sum at each time and define the full bilateral difference \(D_{b_1}[\mathrm{rect}]\) by summing those differences. Uniformly,
\[
   |D_{b_1}[\mathrm{rect}]|\le C |UV|^\sigma .
\tag{4}
\]
In particular this expression is additive under horizontal or vertical cuts, using consistent orientation for each subrectangle. This is an algebraic identity at each date, and absolute convergence allows summation.

Here are the changes to §4 of the two-graph proof. On the negative half-line take \(L_V=\lfloor\log(c/|V|)/\log B_0\rfloor\), \(B_0=5.829\), with the original rectangle sufficiently small and \(c>0\) a uniform small constant. Until this time the diameter is bounded by \(C(|U|\rho_*^{-t}+|V|B_0^t)\), by following one horizontal and one vertical side to any point, where \(\rho_*=5.828\). Thus the whole image lies in a uniform product patch; the length comparison is independent of aspect ratio. The right-graph mixed derivative estimate and \(B_0^\sigma<\rho_*\) give a sum \(O(|U||V|^\sigma)\). The later horizontal arcs alone give \(O(|U|\rho_*^{-L_V})=O(|U||V|^\sigma)\). Use \(L_U\) with \(U,V\) exchanged on the positive half-line and the stable derivative of the left graph, giving \(O(|V||U|^\sigma)\). A degenerate side gives zero exactly.

For the central pairing \(c_*\), let \(\mathcal W\) be the stacked vector of jet data at the four corners. Horizontal increments are \(O(|U|^\sigma)\), vertical ones \(O(|V|^\sigma)\), and its mixed difference is \(O(|U||V|^\sigma+|V||U|^\sigma)\) by the two preferred derivatives. For a smooth function \(G\) of these jets, write a horizontal difference as the integral of \(DG\) on the straight segment in jet space times the horizontal increment. Subtract the analogous formula for the opposite side. The two segments differ pointwise by \(O(|V|^\sigma)\), since their corresponding endpoints do; hence the difference is bounded by the mixed jet increment times \(\|DG\|_\infty\) plus \(C\|D^2G\|_\infty |U|^\sigma |V|^\sigma\). These derivatives are uniformly bounded on the required segments for small rectangles by compactness and the nonvanishing pairing denominator. Apply to \(c_*\). Together with the exact two-graph telescoping identity, **including** the central endpoint, this proves (4). A quadratic Taylor bound in the larger diameter alone would not suffice.

## 4. Inverse chart within one full turn

Fix \(a,x\), and two \(w,w'\) in the same closed turn. Write \(j=\Delta^2 w,\ j'=\Delta^2 w'\); thus \(|j-j'|\le 2\pi\Delta^2/M\). The corresponding unflattened coordinates are \(u=\varepsilon r,v\) and \(u'=\varepsilon r',v'\), with \(r,r'\asymp\Delta\), \(|v|+|v'|=O(\Delta)\). All intermediate radii and actions lie in the same enlarged wedge, by the original strict margin and \(r/\Delta=|x|+o(1)\) uniformly. At a common radius \(s\ge\min(r,r')\), monotonicity of \(j_v\) in the sense \(|j_v|\ge s/2\) gives
\[
 |V_a(\varepsilon s,j)-V_a(\varepsilon s,j')|\le 2|j-j'|/s.
\]
The \(\sigma\)-Hölder regularity of \(\rho\) in \(v\) and the uniform denominator lower bound then give
\[
 |G_a(\varepsilon,s,j)-G_a(\varepsilon,s,j')|
       \le C |j-j'|^\sigma s^{-1-\sigma}.
\]
Integrating from a common radius to \(r_0\) in (8) of the baseline, the change in \(\log Z\) at fixed radius is \(O(|j-j'|^\sigma\Delta^{-\sigma})\). The radial derivative of \(\log Z\) at fixed action is \(\sqrt\rho/|j_v|\ge c/\Delta\) on the short segment between the radii. Since \(Z=\Delta|x|\) is fixed, this implies
\[
 |u-u'|\le C\Delta^{1+\sigma} M^{-\sigma}\le C\Delta/M.
\tag{5}
\]
The last comparison uses \(\Delta^\sigma M^{1-\sigma}\le C N^{-\sigma/2}M^{1-\sigma/2}\le C N^{-1/10000}\) under the stated range. Finally \(|j_u|=O(\Delta)\) between the two nearby radii and \(|j_v|\gtrsim\Delta\) give \(|v-v'|\le C(\Delta/M+|u-u'|)\le C\Delta/M\). This also gives \(\operatorname{dist}(f(w),f(w'))\le C\Delta/M\) on the physical torus. No transverse derivative of the density is assumed.

Subtract the two rectangles from their common base. Their difference splits as two oriented strips having side lengths at most \(C\Delta\) and \(C\Delta/M\), also when \(v,v'\) have opposite signs. By (4),
\[
 \operatorname{osc}_{w\in I_i} D_{b_1}(a,f(x,w))
       \le C(\Delta^2/M)^\sigma=C h^\sigma .
\tag{6}
\]
Equations (3), (6) imply \(\operatorname{osc}_{I_i}Q_h\le C(N^{-1-\sigma}+N^{-2}\log N)=O(N^{-1-\sigma})\) at each fixed \(a,x\). This oscillation, not the larger sup size of \(Q_h-1\), is what enters the signed bound.

## 5. Pressure, partitions and the signed local norm

Take \(D>10\) fixed, for example \(D=14\). A partition bin will be indexed by \(\alpha\), including its turn. For the area integral on this bin, subtract the value of \(Q_h\) at the left endpoint of the turn, **for each** \(a,x\). Its contribution is zero by (2). The absolute error is bounded on the bin by \(C N^{-1-\sigma}\) times its classical positive mass. These masses sum to \(2M\log2/N\). For the product physical equilibrium law \(\nu_h^{\otimes2}\), this proves
\[
 \sum_\alpha\left|\int 1_\alpha L Q_h\,d\nu_h^{\otimes2}\right|
 \le C\,\frac{M}{N}\big(N^{-1-\sigma}+N^{-2}\log N\big)+O(N^{-D})
 \le C M N^{-2-\sigma}.
\tag{7}
\]
Here \(L\) denotes the classical kernel on the full union. The \(N^{-2}\log N\) inside the bracket is relative to the **positive** mass, not to the signed result.

For precision, here is the justification for simultaneous transfer in (7). The auxiliary symbolic period \(u+\lceil C''\log N\rceil\) of the baseline still proves \(\mu_h[c]/\mu_0[c]=1+O(N^{-2}\log N)\) for every atom of length \(u\le C'\log N\), with \(C',C''\) fixed after the required accuracy and partition complexity. Evaluate the truncated kernel and label of a two-word product at a common representative. Its label vector is supported in at most one bin. Away from the boundary, the \(\ell^1\) difference between the exact and approximate vector is bounded by the scalar oscillation, and on the boundary by a fixed constant. Uniform polynomial Hölder bounds still hold on a fixed enlarged mask since \(\Delta^{-1}\lesssim N^{1/2}\), \(h^{-1}=O(N)\), and logarithmic action and scalar collars have polynomial stretching. Take the coding accuracy \(N^{-P}\) with \(P\) larger than \(D+B+5\) and the additional fixed powers in the coordinate oscillations, increasing all logarithmic constants as needed. The union of scaled annulus, turn and radial grid strips costs \(O((1+M+N^B) N^{-P}\Delta^2)\) under area by the chart formula. A base-coordinate grid face or seam costs \(O(N^{-P})\) even ignoring the cell. Add the finite number of lex equality and seam strips whenever needed. By the auxiliary comparison these atom enlargements also have \(O(N^{-D})\) mass for the equilibrium product. The atomwise relative transfer summed in \(\ell^1\) hence loses no factor counting bins. Enlarging the truncation collar to a sufficiently large fixed multiple of \(\log N\) before choosing the coding width ensures \(O(N^{-D})\) remainder there as well.

At the true clock, first factor the four separated words against the **physical** \(\mu_h\), before comparing to area. The uniform relative cyclic estimate with the \(20J\) spacings applies simultaneously by the same disjoint-label argument. The true-period coding boundary, bad-source and imprimitive-target errors and the finite-to-infinite local replacement are \(O(N^{-D})\) in total norm per placement by increasing \(C_*\) last; none is multiplied by the number of bins. For each ordinary placement the resulting signed bin vector is the tensor product of its two local vectors, times \(e^{mP_h}=1+O(N^{-1})\), up to that error. Its \(\ell^1\) norm is at most \(C M^2 N^{-4-2\sigma}+O(N^{-D})\). The same holds if signs are restricted independently as in the alternative geometric tie rule. Summing \(O(m^5)\) placements gives \(C N^{1-2\sigma}M^2\). A direct comparison of all four words to area before factorization would not prove this bound.

For the two positive asymptotics in (1), use (2), (3) and the same relative transfers with no need for the oscillation gain. The central half-turn has positive absolute mass \(O(1/N)\) at a fixed base, not \(O(M/N)\); this keeps its relative error \(o(1)\). Tied words have \(O(m^3)\) placements rather than \(O(m^5)\), and their absolute errors are lower order on both scales.

## 6. Original lexicographic ties

Twofold ties need only the absolute first factor \(O(M/N)\) with its ordering mark and the second signed factor (7); their total variation is \(O(m^3(M/N)M N^{-2-\sigma})=O(M^2 N^{-\sigma})\).

For the all-equal length word use only its \(O(m^2)\) placements. As in the lex addendum, we can transfer directly to four independent areas and drop the \(Q_h\)'s **at this multiplicity only**. The aggregate error in variation over those placements is
\[
 O\left(m^2 (M/N)^2[N^{-2}\log N+N^{-1}\Delta^{2\sigma}]+m^2 N^{-D}\right)
   =O(M^2 N^{-1}).
\tag{8}
\]
Leave the pressure scalar outside the integral until after cancellation. Write the two pairs as \(P=(a,f)\), \(Q=(b,e)\). First-coordinate equalities of ordinary periodic points were charged by the coding strips above, and they are null for area. At fixed bases \(a,b\) the lex mark splits as
\[
 1_{\{a_1<b_1\}}1_{\{a_1<f_1\}}1_{\{a_1<e_1\}} .
\]
For a fixed base \(b\) and any \(0\le t\le1\), sum absolute values of the conditional bin integrals of \(L(b,e)1_{\{e_1>t\}}\) in \(e\). At each fixed \(x\), every turn where the indicator is constant gives zero by (2). On any other turn, **all** its points have first coordinate within \(C\Delta/M\) of the threshold or a fundamental-domain seam, by (5) and the physical distance bound thereafter. All its points are also within \(C\Delta\) of \(b\) on the torus. The positive half-density is uniformly bounded relative to physical area, so this set costs \(O(\Delta^2/M)=O(1/N)\), uniformly after summing the disjoint bins. The bound is zero unless \(b_1\) is within \(C\Delta\) of \(t\) or a seam. The same reasoning with base \(a\) and threshold \(a_1\) gives \(O(1/N)\) for the other factor. Thus integrating over \(a,b\) costs \(O(\Delta/N^2)\) per placement since the \(b\)-collar has area \(O(\Delta)\). This yields the extra \(O(\Delta)\) in the ordered, freely refined variation bound.

To remove that term for unordered turn labels, use the lex addendum with \(A(P)=\min(a_1,f_1)\), \(s(P)=\operatorname{sgn}(f_1-a_1)\), \(H_j(t)=\int_{A(Q)>t}L_j(Q)dQ\). The threshold argument just proved, integrated also in \(b\) with \(b_1>t\), gives
\[
 \sup_t\sum_j |H_j(t)|\le C\Delta/N .
\tag{9}
\]
There are no base, sign or radial refinements in this last step. Reversal preserves the phase and \(D_\phi\) and the full turn label exactly, since \(j\) is invariant. It changes scaled \(|x|\) by \(O(\Delta^\sigma)\) in either direction by the same wedge and frame calculations as in the lex addendum. Therefore
\[
 \sum_i\int |L_i(P)-L_i(P^{\mathsf T})|\,dP\le C\Delta^\sigma M/N .
\tag{10}
\]
If \(I_{ij}\) denotes the ordered classical lex integral with labels \(i,j\), the part from the constant \(1/2\) of the lex mark cancels in \(I_{ij}+I_{ji}\) by exchange and \(\int L_i=\int L_j=0\). For \(i=j\) it cancels in \(I_{ii}\) alone. The remainder is the sum of the appropriate terms
\(\tfrac14\int [L_i(P)-L_i(P^{\mathsf T})] s(P)H_j(A(P))\,dP\)
by the transposition identity in the lex addendum. Thus the sum of the absolute values over unordered labels is \(O(M\Delta^{1+\sigma}/N^2)\) per placement by (9)–(10). The total for this exceptional word including (8) is
\[
 O(M\Delta^{1+\sigma}+M^2 N^{-1})=O(M^2 N^{-49/50})
\]
since \(M\ge1\) and \((1+\sigma)/2=199/200>49/50\). This completes the original orientation and (1).

## 7. Scope of the extension

The principal new estimate is the within-turn oscillation (6), obtained from an anisotropic two-graph bound and the inverse intrinsic-coordinate modulus; it is not an unquantified cancellation between a large number of turns. The physical selection now spans almost macroscopic radial distances, but the radial annulus, action bounds, four long links, prescribed relinking and good-source criteria still matter. The signed variation is over the indicated bins, never the individual terms. This is not a proof of cancellation on an unrestricted affine cell, arbitrary partial action intervals, arbitrary permutations or the full pinned form factor.
