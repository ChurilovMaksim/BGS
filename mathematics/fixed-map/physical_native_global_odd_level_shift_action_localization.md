# Odd-level shifts and smooth global action localization

**BGS-TRACE-778.** Use the original pinned map at literal \(\tau=10^{-80}\), zero character and odd dimensions. The result concerns the entire actual **corrected unmarked distinct-primitive** band, whose unmarked energy matches the physical one additively. A smooth average over nearby odd dimensions localizes this signed band in a normalized Fejér test. It is not a hard relative-action cutoff, a sign or value for the retained residual, or a full or averaged discrepancy from \(8/3\).

Write \(w(t)=16(1-4|t-3/2|)_+^2\), \(V_N=\sum_m w(m/N)|\operatorname{tr}_N U_N^m|^2\). For an original fixed point \(x\) of \(F^m\), let \(A_x\) be its level-one prequantum action modulo one and \(b_x\) its corrected vertical periodic scalar. In the exact corrected distinct-primitive pair expansion put
\[
 C_N[f]=\frac1{N^2}\sum_m w(m/N)
 \sum_{\substack{x,y\ \mathrm{primitive}\\
                x,y\ \mathrm{on\ different\ orbits}}}
 \frac{e(N(A_y-A_x))\exp[(b_y+\overline{b_x})/N]}
      {\sqrt{|\det(I-DF_x^m)|\,|\det(I-DF_y^m)|}}\,
        f(2(A_y-A_x)),\qquad e(t)=e^{2\pi it}.
\]
Here the correction is purely imaginary on the real periodic fibre; the choice of putting \(y\) on the unconjugated shore fixes the sign convention. Fix \(a\in C_c^\infty(1,2)\), \(a\ge0\), \(a\not\equiv0\), and set \(p_X(N)=a(N/X)/Z_X\) on odd dimensions, \(Z_X=\sum_{N\ {\rm odd}}a(N/X)\). Overbars denote this average. For the normalized kernel
\[
 f_K(\theta)=K^{-2}\left|\sum_{j=0}^{K-1}e(j\theta)\right|^2
   =\sum_{|\ell|<K}c_\ell e(\ell\theta),\qquad
 c_\ell=\frac{K-|\ell|}{K^2},
\]
the following hold uniformly for integer \(K=o(\sqrt X)\):
\[
 \overline{C_N[f_K]}=\overline{V_N}-4+
      O\big((\log X)^{-1/2}+K^2/X\big),\qquad
 \overline{C_N[1-f_K]}=O\big((\log X)^{-1/2}+K^2/X\big)=o(1).             \tag{1}
\]
The representation and both sides of (1) use the actual pinned map, not an ensemble. If \(K\to\infty\), the two action aliases selected by this profile are \(\Delta A=A_y-A_x=0\) or \(1/2\) modulo one.

## 1. Exact even level shift with the scalar coefficient frozen

In [the exact guiding-center and line-bundle split, TRACE-765 B–G](physical_native_corrected_prequantum_bridge.md), the level-\(N\) prequantum line lift raises the level-one multiplier to the \(N\)th power. This includes the deck half-sign \((-1)^{Nn_qn_p}\). The calibrating bare scalar can depend on \(N,m\), but is common to all roots at that clock and cancels in squared magnitudes. Thus raising the level from \(N\) to \(M=N+2\ell\) inserts exactly \(e(2\ell\Delta A)\) in pair products and preserves odd parity. It does **not** change the coefficient of the scalar \(b_x\) when implementing the mark. The scalar is independent of \(M\), and pure imaginary by [TRACE-765 J](physical_native_corrected_prequantum_bridge.md#j-corrected-periodic-weights-have-exactly-unit-modulus).

For real \(\zeta\) write
\[
 P_{M,\zeta}(m)=\sum_{F^m x=x}
    \frac{e(M A_x)\exp(\zeta b_x)}{\sqrt{|\det(I-DF_x^m)|}} .
\]
Before removing any pairs, the \(\ell\)-marked band is **exactly**
\[
 \frac1{N^2}\sum_m w(m/N)\,|P_{N+2\ell,\,1/N}(m)|^2 .                  \tag{2}
\]
Replacing \(1/N\) by \(1/(N+2\ell)\) in (2) would not be an exact level shift.

At fixed \(M\), put \(h_M=1/M,\ \varepsilon=\sqrt{h_M}\). In the corrected transfer of TRACE-765 keep the same prequantum and vertical dynamics and replace the scalar weight \(a_{\rm tr}+h_M b\) by \(a_{\rm tr}+\zeta b\). Here \(a_{\rm tr}\) is the lift amplitude, distinct from the caller weight \(a\). In the exact residual generator of [TRACE-765 C–D](physical_native_corrected_prequantum_bridge.md#c-smooth-vertical-transport-and-scalar-feedback), the added term at time \(t\) is
\[
 (\zeta-h_M)\sum_d (K_t^{-1}W_dK_t)\otimes
              \exp(\varepsilon S_d)\widehat b_d .
\]
The central matrices are unitary and supply no factor \(M\). The transverse displacement is real and small, and the fixed polynomial vertical coefficients act by the same moment shifts and shifted Gaussian kernel as in TRACE-765 D. Across any fixed positive radius gap this insertion is uniformly bounded. The weighted real evolution estimate is unchanged in its analytic derivative-loss term; the added scalar term is a bounded vertical polynomial shift across the same positive radius gap. For real \(|\zeta|\le1\) the one-kick radii can be kept inside the fixed margin \(0.001\); the bare step restores a fixed radius gain. In the Duhamel formula for the first derivative split off one fixed spare gap for the insertion. For the second derivative use two ordered insertions and two smaller spare gaps, with the same radius gain at the bare step. Uniform bounds for the segments and for each insertion give uniform first and second operator derivative bounds on \(H_0\). The same real weighted dense core construction as TRACE-765 D gives the differentiations, and the compact radius gain gives uniformly \(O(M)\) trace norm for the full single-step transfer \(E_M(\zeta)\). This varies a scalar at one fixed \(M\), not the semiclassical dimension or an unconditioned spectrum.

Near \(\zeta=h_M\) the two Riesz contours and compact decomposition persist, with rank \(M\) on the outer band. Derivatives of the Riesz projector \(\Pi_\zeta\) are the differentiated resolvent products; they are uniformly bounded through order two. In the common conditioned \(C,J\) identification of TRACE-765 F use the finite matrix
\[
 B_M(\zeta)=(C E_M(\zeta)\Pi_\zeta J)(C\Pi_\zeta J)^{-1}.
\]
The inverse stays uniformly bounded, \(B_M\) is \(C^2\) with uniform bounds, and
\[
 \|B_M(\zeta)-U_M\|\le C(M^{-2}+|\zeta-h_M|).
\]
The graph trace has the same determinant and periodic points as before, with the changed factor \(\exp(\zeta b_x)\). Vertical determinant omission has absolute decay since the pointwise \(O(.2^m)\) multiplies at most \(O(\lambda^m)\) roots and each determinant weight is \(O(5^{-m/2})\), \(.2\lambda/\sqrt5<.53\), \(\lambda=3+2\sqrt2\). Inner-band trace decay uses the uniform \(O(M)\) trace norm and the fixed inner contour. For \(m,M,N\asymp X\) and \(\zeta=1/N\) near \(h_M\), this gives
\[
 M^{-1}P_{M,\zeta}(m)=\gamma_{M,m}\operatorname{tr}_M B_M(\zeta)^m
             +O(e^{-cm}),\qquad|\gamma_{M,m}|=1 .
\]
No per-orbit difference is multiplied by an exponential root count to compare the shifted levels.

## 2. Abel and primitive bookkeeping

By [the unconditional short-log/Abel energy bound, TRACE-115](../trace-bridge/microscopic_unitary_stability_20261027.md), \(\sum_{m\in[cM,CM]}|\operatorname{tr}_M U_M^m|^2=O(M/\log M)\) for any fixed \(0<c<C\). For \(M=N+2\ell\asymp N\) and \(|\ell|\le c_0 N\) with a small fixed \(c_0\), the conditioned matrix perturbation is \(O((1+|\ell|)/N^2)\); the norm-powers product expansion at \(m\asymp N\) costs \(O((1+|\ell|)/N)\) in normalized trace, with bounded exponential prefactor.

Removing both imprimitive shores from (2) costs \(O((\log N)^{-1/2}+(1+|\ell|)/N)\). Indeed their unnormalized trace has absolute bound \(O(1)\): for double repeats the determinant weight is the inverse unstable period multiplier at \(m/2\), and its positive sum is \(O(1)\) by pressure zero; repetitions of order at least three are exponentially small using the root count and unstable multiplier. This works unchanged at the frozen \(\zeta\), since the extra factor has unit modulus. Cauchy with the Abel bound and the preceding norm-powers estimate gives the stated energy error. The [signed imprimitive bound W17](physical_native_split_line_fejer_bridge.md#w6-exponential-removal-of-signed-repeated-roots) is the prior stronger marked removal in its scope; here the elementary unmarked absolute bound suffices at all odd dimensions for the frozen weight. The [same-primitive band](physical_native_negative_ap_relinked_primitive_family.md#5-accounting-consequence-using-the-prior-unmarked-diagonal) is \(4+O(N^{-1})\) and is unchanged by the inserted characters since the action is cyclic on each primitive orbit.

In particular the pointwise consequence for a single character is
\[
 C_N[e(\ell\,\cdot)]=V_{N+2\ell}-4+
       O\big((1+|\ell|)(\log N)^{-1/2}+(1+|\ell|)^2/N\big).              \tag{3}
\]
Indeed shifting the tent center and the normalization from \(N\) to \(M\) costs \(O(|\ell|/\log N)\) by the energy bound on an enlarged compact band and Lipschitz continuity of \(w\). The bound in (3) is additive \(o(1)\) for \(|\ell|=o(\sqrt{\log N})\), not merely for arbitrarily unspecified “logarithmically small” shifts. The better averaged range in (1) does not follow by summing (3).

## 3. Symmetric difference at the same guiding dimension

Reindex the all-root term with \(M=N+2\ell\), \(t=N-M=-2\ell\) and set
\[
 q_M(t)=p_X(M+t)(M/(M+t))^2,\quad
 z_m(t)=\operatorname{tr}_M B_M(1/(M+t))^m,\quad
 G_M(t)=q_M(t)\sum_m w(m/(M+t))|z_m(t)|^2 .
\]
For \(t\) real in this expression extend \(p_X(t)=a(t/X)/Z_X\); the actual sum remains over odd dimensions. Only \(O(X)\) guiding levels \(M\asymp X\) occur, with clocks confined to a fixed compact \(X\)-band. The two opposite shifts are evaluated at \(t=\pm2\ell\) at the **same \(M\)**. In particular there is no derivative of \(U_M\) in \(M\).

On \(|t|\le2K\), \(B_M-U_M=O((1+K)/X^2)\), all powers at \(m\asymp X\) have uniformly bounded norm, and the first two \(t\)-derivatives of \(B_M(1/(M+t))\) are \(O(X^{-2})\), \(O(X^{-3})\). Product differentiation at fixed \(m\) gives
\[
 |z_m|=O(1),\quad |z_m'|=O(X^{-1}),\quad |z_m''|=O(X^{-2}).
\]
Likewise \(q_M^{(j)}=O(X^{-1-j})\) for \(0\le j\le2\). On each smooth tent piece the composed weight has size and derivative bounds \(O(1),O(X^{-1}),O(X^{-2})\); summing \(O(X)\) clocks gives \(|G_M''|=O(X^{-2})\) away from cusps.

The support endpoints of the squared tent have zero first derivative and create no atom. At the center \(m/(M+t)=3/2\), one clock contributes a first-derivative jump \(O(X^{-2})\) in \(G_M\): the weight's composed derivative jump is \(O(X^{-1})\) and \(q_M=O(X^{-1})\). There are \(O(1+|\ell|)\) such clock cusps in \([-2|\ell|,2|\ell|]\). The same bound would include a cusp at the center of the triangular kernel. Integrate the triangular second-difference kernel against the smooth derivative and these atoms. For every nonzero integer \(\ell\),
\[
 |G_M(2\ell)+G_M(-2\ell)-2G_M(0)|\le C\ell^2/X^2 .
\]
Summing guiding levels gives \(O(\ell^2/X)\). The Fejér coefficients are even, sum to one, and have second moment \((K^2-1)/6\), so the all-root character mixture differs from its unmarked shifted-free value by \(O(K^2/X)\). The graph-trace errors are exponential uniformly; baseline comparison and removing imprimitive shores cost \(O((\log X)^{-1/2}+K/X)\), and the unchanged cyclic term is \(4+O(X^{-1})\). This proves (1).

## 4. Aliases, signed scope and true exponential within-bin mass

For \(K\ge2\), \(f_K=1\) exactly on the integer argument: hence the aliases in \(\Delta A\bmod1\) are exactly 0 and \(1/2\), not quarters. The profile \(1-f_K\) is nonnegative, and is \(1-O([K\,\operatorname{dist}(2\Delta A,\mathbb Z)]^{-2})\) away from its layer. Nonnegativity of the profile does **not** imply nonnegative signed pair mass. Nor does (1) allow replacement by a discontinuous off-resonant set: wide or uncontrolled shifts, or a polynomial uniform approximation against exponentially large actual positive variation, need not have vanishing error.

The retained layer contains true exponentially large **positive** subtotals. At each \(m\asymp X\) bin primitive roots by full \(A_x\bmod1\) in intervals of width \(\le1/(100X)\), and in addition by the bounded real average \(b_x/(im)\) in bins of sufficiently small fixed width. This partition can be held fixed across \(N\in[X,2X]\) for fixed \(m\). For the canonical clocks, within-bin products have real part at least .9 of the product of their moduli: the first phase difference is at most \(2\pi\cdot2/100\), and the second is at most \(7/4\) times the chosen small bin width. Using full action prevents an untracked opposite sign from the half alias. There are \(O(X)\) bins. By the actual root count (structural conjugacy and divisor exclusion) and the upper unstable expansion \(6^m\), the sum of determinant moduli over primitive roots is at least \(c(\lambda/\sqrt6)^m\). Cauchy on bin totals makes the within-bin modulus product sum at least \(c(\lambda/\sqrt6)^{2m}/X\). Removing same-primitive pairs costs only \(O(m)\) per clock by pressure mass. The remaining positive subtotal is still exponential, even in one interior clock and after \(N^{-2}\) and normalization of the dimension weights. It also survives \(f_K\) since \(K|\Delta A|=o(1)\) on these bins. The signed exterior of this particular subset therefore supplies exponential negative compensation, since the total averaged marked band is at most the polynomial bound from (1) and the Abel estimate. That exterior can include nearby bins and half-alias pairs; it is not shown to lie at distant action.

This explains the obstruction to turning level averaging alone into an order-one residual estimate. No value or strict averaged gap for the full weighted form factor follows.

## 5. A logarithmic improvement of the resolution

The same theorem holds for \(K=o(\sqrt{X\log X})\) with error
\[
 O\big((\log X)^{-1/2}+K/X+K^2/(X\log X)\big)                            \tag{4}
\]
in both parts of (1). To retain the logarithm in the symmetric difference, combine the Abel argument with a short-interval marked bound. For \(J=\lfloor c\log M\rfloor\) with \(c>0\) small, the [uniform original-family trace bound, TRACE-113 (1)](fixed_kick_uniform_trace_bound.md#1-the-exact-quantifiers) gives \(|\operatorname{tr}_M U_M^j|=O(M^{-1/2})\) for \(1\le j\le J\). The positive empirical eigenphase probability \(\mu\) convolved with the standard mass-one Fejér kernel of order \(J\) is uniformly bounded by Fourier expansion. The lower bound of this kernel on arcs of width \(c'/J\) gives \(\mu(I)\le C(|I|+1/J)\) for any arc \(I\). In the physical orthonormal eigenbasis the diagonal measure of any finite matrix \(G\) has variation at most \(\|G\|\mu\). For any consecutive clock interval \(I\) of length \(L\), majorize the interval by a translated Fejér coefficient sequence of order \(2L+O(1)\). Translation inserts only a unit phase in the double spectral integral. The absolute bound by the nonnegative \(O(L/(1+L^2\operatorname{dist}^2))\) kernel, using the arc bound in dyadic annuli, gives
\[
 \sum_{m\in I}|\operatorname{tr}_M(U_M^mG)|^2
       \le C\|G\|^2(1+L/J).                                             \tag{5}
\]
This holds for any translation of \(I\), not only the initial clocks.

For fixed \(M\), let \(h=2|\ell|\) and \(|t|\le h=O(\sqrt{X\log X})\); scalar weights and cutoffs are as in §3. Every power substitution \(B_M^j\mapsto U_M^j\) up to \(j=O(X)\) costs \(O((1+h)/X)\) in norm. Cyclicity puts the first trace derivative into \(m\zeta'\operatorname{tr}_M(B_M^{m-1}G)\), \(G=B_M'(\zeta)\); apply (5) after substituting \(U_M\). The second derivative's single insertion is identical with the appropriate \(O(X^{-3})\) coefficient. Its double insertion is
\[
 m(\zeta')^2\sum_{j=0}^{m-2}\operatorname{tr}_M(B_M^j G B_M^{m-2-j}G).
\]
After substituting both powers, use cyclicity at fixed \(j\) to obtain the mark \(G_j=G U_M^j G U_M^{-j}\), of bounded norm, against \(U_M^{m-2}\). For each \(j\), the restriction \(m\ge j+2\) is an interval. Apply (5) to that interval and sum in \(j\) by Minkowski. The accumulated power replacement error is \(O((1+h)/X^{5/2})\) in the second derivative's clock \(\ell^2\) norm. Altogether
\[
 \|z\|_2=O\!\left(\sqrt{X/\log X}+(1+h)/\sqrt X\right),\quad
 \|z'\|_2=O\!\left((X\log X)^{-1/2}+(1+h)/X^{3/2}\right),\quad
 \|z''\|_2=O\!\left((X^3\log X)^{-1/2}+(1+h)/X^{5/2}\right).
\]
Hence the clock sum of the absolute second derivatives of \(|z_m|^2\) is \(O(1/(X\log X))\), and that of the first derivatives is \(O(1/\log X)\). With the size and derivative bounds on \(q_M,w\), the smooth part of the second difference is \(O(h^2/(X^2\log X))\) per \(M\).

The cusp locations \(t_m\) vary with \(m\). Compare each \(z_m(t_m)\) with the same physical family \(\operatorname{tr}_M U_M^m\) before summing the jump magnitudes. Estimate (5) on the cusp strip and the pointwise replacement error give
\(\sum_{\rm cusp}|z_m(t_m)|^2=O(1+h/\log X+h(1+h)^2/X^2)\).
Combining this with the triangular kernel, the \(O(X^{-2})\) factor in each cusp jump per unit of trace square, and \(O(X)\) guiding levels gives
\[
 O\!\left(h/X+h^2/(X\log X)+h^2(1+h)^2/X^3\right).
\]
The last term is absorbed in the middle one over the asserted range. The unchanged primitive removal and comparison of the baseline give (4) after summing the even Fejér coefficients. This gains one logarithmic factor in the squared resolution range, not hard \(1/X\) action resolution. The exponential within-bin obstruction of §4 persists even inside this refined Fejér-weighted band, since \(K|\Delta A|=o(1)\) there.

[Exact finite verification and scope](../../evidence/research/20261215_global_odd_level_shift_action_localization/README.md).
