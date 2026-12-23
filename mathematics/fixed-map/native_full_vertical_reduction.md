# Full native linear charge reduced to pure vertical branches

**BGS-TRACE-1033.**

Proof for the literal fixed map \(U=KM\), \(\tau=10^{-80}\). Inputs: the [mixed fold/cusp/critical-value certificate](native_mixed_fold_cusp_geometry.md), the [finite mixed nuclear theorem](native_mixed_nuclear_chart_theorem.md) (regular, fold and one-cusp joint charts), and the native full-scale vertical reduced-phase simple-fold bounds in the [sharp Weyl moment proof](native_vertical_caustic_weyl_moments.md). This gives a trace-nuclear reduction for the entire actual \(B\) entering the selected TRACE-1022 linear four-cycle term. It neither evaluates the remaining pure vertical contribution nor asserts full four-cycle or form-factor cancellation. The remaining pure vertical coefficients retain the nonlinear reduced phase throughout fixed smooth carrier neighborhoods; a fixed \(\sqrt N\) Fresnel approximation is not substituted at growing slopes.

## 1. A fixed smooth carrier partition of the actual mixed symbol

Let \(h=N^{-1}\), \(v=(k,\ell)\) integer, \(\xi=v/N\), and \(\mathcal K\) be the exact original finite mixed symbol of \(K\). Its exact finite Fourier coefficients \(u_v\) satisfy
\[
 B U^*=\left(\sum_v |u_v|^2u_v\,e(kq)T_\ell\right)K^*,
\]
because the midpoint phase of \(\kappa_v\) cancels when the cubic coefficient multiplies back \(W_v\). The exact WKB error replacing \(\mathcal K\) by \(e^{iNS}B_0\) is \(O(h)\) in normalized grid \(L^2\), hence in the coefficient \(\ell^2\) norm. Both arrays have uniform pointwise cap \(O(\sqrt h)\) by the existing rank-one stationary estimate. The cubic error is therefore \(O(h^2)\) in normalized Hilbert--Schmidt and nuclear norm. Noncentral Fourier aliases of the smooth WKB term superpolynomially small on the centered square are absorbed in this error.

Choose seven fixed disjoint smooth frequency balls around the seven rail carrier values \((\beta_i,0)\), using smaller concentric plateau balls; exact coincident slopes of 0 and \(1/2\) constitute *one* ball. The exact mixed gradient on every vertical line is its one carrier value. At a given carrier, every other stationary preimage off the vertical lines is Morse by the audited zero-transverse separation; fixed neighborhoods and compactness preserve this property on a sufficiently small ball. More explicitly, choose fixed disjoint position cutoffs near the rail lines equal to one around their q-critical roots on the frequency ball. At the carrier the other retained preimages are isolated Morse and separated; after shrinking the frequency ball they retain a uniform margin, and the remaining nonstationary positions have a uniform gradient gap. For a common carrier both matching q roots are retained and their coefficients add coherently. The choice of balls ensures the critical q root stays in the corresponding real-space plateau for all p. Thus transitions in the spatial cutoffs do not cut a moving rail critical point inside its ball.

On the frequency complement of the plateau balls all stationary preimages of the full symbol are a fixed positive distance from the exact rails. The global fold/cusp theorem with distinct cusp values and the mixed nuclear theorem apply here to the entire selected smooth-frequency cubic, giving \(O(h^2\log^2 N)\) normalized trace norm. In particular no hard horizontal cutoff is made. On each near-carrier ball, after this fixed position partition, the ordinary Fourier coefficient is a sum \(r+s+e\): \(r\) is the coherent sum of the matching vertical branches, \(s\) a finite sum of Morse preimages, and \(e\) nonstationary and/or stationary expansion errors of coefficient \(\ell^2=O(h)\). Use ordinary uniform stationary phase in q on each rail before Fourier transformation in p. The remainder \(O(h^{3/2})\) for each k as a function of p is \(O(h)\) over the full ball by p-Parseval and \(O(h^{-1})\) choices of k. Thus \(r\) may be taken to be the leading q-stationary integrals with their exact nonlinear reduced phases. The Morse terms may likewise be taken with leading amplitudes and their exact phases, with a negligible cubic error. Below, prove that all cubic monomials containing both \(r\) and \(s\) cost \(O(h^2\log N)\) in nuclear norm; the pure s term is \(O(h^2)\) already by the regular coefficient bound. Pure r remains.

## 2. Anisotropic finite mixed nuclear lemma

Suppose a tile has q-frequency width \(O(Na)\) and a mixed symbol has demodulated Fourier differences of orders (m,n) in (k,ℓ) bounded in \(\ell^2\) by \(E a^m b^n\), with \(h\le a\le b\le1\) and any fixed orders up to four sufficient. The same trigonometric-polynomial weights as in the mixed nuclear theorem, now with q weight scale \(a\) and input momentum p weight scale \(b\), give normalized HS at most \(CE\) for the weighted operator. The q polynomial enlarges the exact q band only by a fixed number of modes. A right input-momentum ring of width \(O(2^j b)\) is therefore mapped into an output-momentum interval envelope of width \(O(2^j b+a)=O(2^j b)\) around the shifted carrier. The product of left reciprocal position weight and this output projector has normalized HS \(O(\sqrt{a b}\,2^{j/2})\), since Fourier basis vectors have flat position modulus. The right reciprocal momentum weight gives \(O(2^{-2j})\). Schatten Cauchy and the dyadic sum give nuclear bound \(CE\sqrt{ab}\). This is the anisotropic form of the exact finite factorization; in particular q is output position and p is input momentum.

## 3. Rail radial scales and weighted coefficient differences

Fix a carrier frequency \((\beta,0)\). Use a common radial dyad for **every** occurrence of a rail in each coherent cubic at this carrier. Let \(d\) denote a positive dyadic scale for \(|k/N-\beta|\) above \(\sqrt h\), and put \(d=\sqrt h\) in the core. It differs by a fixed multiplier from the normalized angular slope in the rail estimates; constants absorb the literal \(\tau\). For any matching rail \(i\), its q root in this band is
\[
 q_i(p;k/N)=q_i+O_\tau(d),\qquad \partial_p q_i(p;k/N)=O_\tau(d).
\]
These follow by differentiating the exact q stationary equation, using \(\partial_q S(q_i,p)=2\pi\beta\) independent of p and uniform nonzero q curvature. After subtracting the constant and the linear carrier, the reduced p phase is exactly \((k/N-\beta)^2 H_i(p,k/N)\), with smooth analytic \(H_i\). Outside the core and for normalized k-slope \(a=(k/N-\beta)/d\) in its fixed compact nonzero dyad, the normalized p phase \(a^2 H_i\) has exactly two uniform simple folds, with all derivative and motion bounds uniform in d by the rail-curvature analysis. Its natural oscillation clock is \(L=Nd^2\), and normalized p slope is \(b=(\ell/N)/d^2\).

On any bounded normalized b band, use the common smooth fold partitions and the simple-fold dyads \(\sigma_i\ge L^{-1/3}\), including the core, for a selected rail branch. Away from its folds take \(\sigma_i=1\). For two rail inputs choose \(\sigma=\min(\sigma_1,\sigma_2)\); for a single rail set \(\sigma=\sigma_1\). In the normalized frequency (a,b) plane use base tiles of tangential width \(O(\sigma)\), normal width \(O(\sigma^2)\) along the smallest-scale fold; the regular-scale tile uses bounded fixed widths. For the other rail split normal values into intervals of width \(O(\sigma\sigma_2)\) in its own chart, as in the joint simple-fold partition. In this application each normalized fold normal is \(b-b_i(a,d)\), and comparing graphs on the first fold reduces to a real analytic function of a and one dyadic parameter d. On trimmed compact ranges it has a uniformly finite monotonic subdivision, including when a limiting graph difference vanishes identically (factor the smallest power of the single parameter from its derivative at such a value, then use compactness/Rolle). Along each monotonic piece the total variation in the second rail's relevant normal band is \(O(\sigma_2^2)\), so the additional subdivisions cost \(O(1+\sigma_2/\sigma)\); the \(\sigma^2\) transverse thickness changes normal bins by a bounded amount. There are \(O(1/\sigma)\) nonempty tiles. Ordinary smooth regular preimages need no further partition.

In physical frequency units the tile has q width \(O(d\sigma)\) and transverse normal width \(O(d^2\sigma^2)\) along a graph of slope \(O(d)\). It contains \(O(N^2 d^3\sigma^3)\) grid labels: first count \(O(Nd\sigma)\) q labels, then \(O(Nd^2\sigma^2)\) transverse labels per q. The condition \(Nd^2\sigma^3\ge1\) absorbs all endpoints. Derivatives of tile cutoffs cost at most \(h/(d\sigma^2)\le d\sigma\) in a q-frequency lattice difference, and \(h/(d^2\sigma^2)\le\sigma\) in a p-frequency lattice difference (the factor d in the first follows by differentiating the p-fold graph). Higher fixed-order stencil bounds follow by smooth scaled differentiation.

On each permitted simple-fold side split the two rail stationary branches if their own \(\sigma_i\) is larger than a fixed multiple of \(\sigma\), retaining common fold-center chart otherwise. Within a tile, each rail's p stationary center moves by \(O(\sigma)\): use the square-root inverse of its scaled normal distance and its \(O(\sigma\sigma_i)\) normal variation. Its q center moves by \(O(d\sigma)\) by the q-root derivative estimates above. An offrail Morse stationary center moves by \(O(d\sigma)\) in both coordinates because the physical frequency tile diameter is \(O(d\sigma)\). These statements hold for a fixed representative spatial center on each tile and each separately centered branch.

After demodulation at these centers the q- and p-frequency differences of orders (m,n) have pointwise bounds
\[
 \begin{array}{ll}
 \text{rail input at }\sigma_i:
 &O_{\tau,m,n}\big(h\,d^{-1}\sigma_i^{-1/2}(d\sigma)^m\sigma^n\big),\\
 \text{offrail Morse input}:&
 O_{\tau,m,n}\big(h(d\sigma)^m\sigma^n\big).
 \end{array}
\]
To justify the anisotropic factors, an exact lattice difference on the original oscillatory integral inserts its factor \(e^{-2\pi i(q-q_c)}-1\) or \(e^{-2\pi i(p-p_c)}-1\). In the q stationary stage the derivative losses of the q amplitude are paid by powers of \(\sqrt h\le d\sigma\). In the p stage of a rail chart, q-root variations obey \(|q_*(p)-q_c|\lesssim d(|p-p_c|+\sigma)\) and their scaled derivatives satisfy the same ledger by \(\partial^j_p q_*=O_{\tau,j}(d)\) for \(j\ge1\), from the exact vertical slope and smooth root equation. Thus the inserted q factors cost \(d^m\) times the same physical localization powers as p factors. The weighted second/third derivative proof and dyadic nonstationarity of the simple-fold theorem apply with oscillation parameter \(L\) in p; quantum width at a larger allowed scale is \((L\sigma_i)^{-1/2}\le\sigma\). On the forbidden side and outside both permitted saddle charts sufficiently high fixed-order nonstationarity pays any ratio \(\sigma_i/\sigma\). The q stage remains nondegenerate, contributing \(\sqrt h\); the p stage contributes \(L^{-1/2}\sigma_i^{-1/2}\), giving the stated amplitude \(h/d\). This proves the bounds also for a finite sum of possible rail or offrail stationary charts by separately demodulating each coherent product, not by assuming different phases incoherent. These weighted bounds apply to leading q/p profiles as used after the \(O(h)\) coefficient correction: the q amplitude and its root derivatives have the same estimates, and for a regular Morse branch one may equivalently use the full localized ordinary Fourier integral, whose uniform \(O(h^2)\) remainder over \(O(N^2)\) frequencies costs \(O(h)\) in coefficient \(\ell^2\).

At the carrier core \(d=\sqrt h\), \(L=1\), take \(\sigma_i=\sigma=1\). The q stage remains nondegenerate, while all bounded transverse labels are controlled by smoothness of the p integral. The same difference factors \(d^m\) in q and one in p hold, since the q critical centers all stay within \(O(d)\) of the rail and derivatives of the reduced p phase are bounded after multiplication by N.

## 4. Sum of mixed monomials and transverse tails

For a term with two rail inputs \(\sigma_1\le\sigma_2\) and one regular input, combine the three centers, with a minus for the conjugated one. The cubic coefficient amplitude is \(O(h^3d^{-2}(\sigma_1\sigma_2)^{-1/2})\); after counting the tile its normalized HS difference constants have base \(E=O(h^2 d^{-1/2}\sigma_1/\sqrt{\sigma_2})\), with difference scales \(a=d\sigma_1,\ b=\sigma_1\). The anisotropic nuclear bound gives \(O(h^2\sigma_1^2/\sqrt{\sigma_2})\) per tile. Summing \(O(1/\sigma_1)\) tiles, then larger scales \(\sigma_2\ge\sigma_1\), gives \(O(h^2\sqrt{\sigma_1})\); summing the smallest scales is geometric. If the two occurrences are from the same matching rail, use their common fold partition before cubic expansion, as in the cusp theorem. Coincident or tangent p-fold graphs for different rails are already included in the joint tile argument. For one rail \(\sigma\) and two regular inputs the analogous per-tile bound is \(O(h^2 d\sigma^2)\), again summable after the tile count. Hence the bounded normalized transverse band costs \(O(h^2)\) per radial dyad.

For completeness the near-carrier frequency ball also contains transverse labels far outside the normalized band. Split \(\mu=|\ell|/N\gg d^2\) dyadically, including both signs. The reduced rail p phase has derivatives \(O(Nd^2)\) while the transverse carrier has derivative \(\asymp N\mu\). Arbitrary fixed-order nonstationarity bounds each rail input by
\[
  O_{\tau,A}\!\left((h/d)(\mu/d^2)^{-A}\right).
\]
It has the same weighted difference ledger with physical q scale d and p scale one: the q root stays within \(O(d)\) of the rail, and inserted p factors and their fixed derivatives are bounded. The cutoff lengths d in q frequency and \(\mu\) in p frequency cost \(h/d\le d\) and \(h/\mu\le1\). The Morse center can move by \(O(d+\mu)\) in q, so take common q scale \(a\asymp d+\mu\) (bounded by one), p scale one, and employ the same anisotropic nuclear bound. Compared to the bounded normalized band at scale \(\sigma=1\), the label count's square root gains at most \((\mu/d^2)^{1/2}\), and the q nuclear gain grows by at most another \((1+\mu/d^2)^{1/2}\). The arbitrary inverse power from at least one rail input beats both increases. Thus summing all transverse tails still costs \(O(h^2)\) per radial dyad, including the carrier core. Summing \(O(\log N)\) radial dyads proves the asserted mixed nuclear bound.

Let \(r_B(v)\) denote the coherent leading q-stationary rail coefficient sum in carrier ball \(B\), and let \(\chi_B\) be its exact smooth frequency partition weight. What remains of the linear insertion is
\[
 A_{\mathrm{vert}}=
 \left(\sum_v \sum_{B} \chi_B(v/N)|r_B(v)|^2 r_B(v)\,
                            e(kq)T_\ell\right)K^*,
 \qquad
 \|BU^*-A_{\mathrm{vert}}\|_{1,N}\ll_\tau N^{-2}\log^2 N .
\]
The coincident 0 and \(1/2\) rail coefficients occur *inside* the same cubic. All remaining stationary mixed phases in this explicit expression are the actual branch phases at the literal kick. In particular the growing-\(|k-N\beta|\) portions remain, and cannot be replaced by only the fixed-window Fresnel limit. The log-free interior TRACE-1022 estimate with \(p=2,q=6\) gives \(O((\log N)^{-1/2})\) for the timed linear difference, keeping all three untouched original traces. Nothing here bounds the signed native insertion of \(A_{\mathrm{vert}}\).

## 5. Sharp global nuclear scale

The same anisotropic tiles give a useful estimate for the explicit pure vertical expression, without asserting signed cancellation. At each carrier and radial dyad d, expand the coherent cubic into its finite branch products, using a common partition for repeated occurrences of one rail and keeping both matching rails inside the same cubic. For a three-rail product with \(\sigma_1\le\sigma_2\le\sigma_3\), the pointwise amplitude is \(O(h^3d^{-3}/\sqrt{\sigma_1\sigma_2\sigma_3})\). The joint normal-bin partition of §3 with both other normals costs \(O(1/\sigma_1)\) tiles, because the two finite-monotonic subdivision lists are simply combined; the derivative widths of the intersected cutoffs are still at least those used for \(\sigma_1\). On each tile the weighted HS constant is \(E=O(h^2 d^{-3/2}\sigma_1/\sqrt{\sigma_2\sigma_3})\). The nuclear gain \(\sqrt d\,\sigma_1\) yields per-tile bound \(O(h^2 d^{-1}\sigma_1^2/\sqrt{\sigma_2\sigma_3})\). Sum the tiles and the two larger scales geometrically. The number of smallest Airy scales is \(O(\log(2+Nd^2))\), so the entire radial dyad costs \(O(h^2d^{-1}\log(2+Nd^2))\). In the large transverse tail all rail factors have the nonstationary gain of §4; the same calculation with \(\sigma=1\) and the extra tail gains gives \(O(h^2/d)\) there. Thus for \(\sqrt h\le d=2^m\sqrt h\),
\[
 \sum_d h^2d^{-1}\log(2+Nd^2)
  \ll h^{3/2}\sum_{m\ge0}2^{-m}(1+m)
  \ll h^{3/2}.
\]
In particular \(\|A_{\mathrm{vert}}\|_{1,N}=O(N^{-3/2})\). The contribution of radial dyads \(d>R\sqrt h\) has norm at most \(O(N^{-3/2}(1+\log(2+R))/(1+R))\), a nuclear tail estimate but not a signed timed bound at fixed R. For the actual insertion, \(\operatorname{tr}_N(BU^*)=\sum_v|\kappa_v|^4\gtrsim_\tau N^{-3/2}\) by the actual vertical-caustic moment theorem and Weyl orthogonality. Consequently
\[
             \|B\|_{1,N}=\|BU^*\|_{1,N}\asymp_\tau N^{-3/2}.
\]
This sharp norm scale still exceeds what an unsigned global timed bound could use for cancellation.

Technical ordering of the derivative estimates: the exact demodulated lattice differences in §3 are first taken on the smooth localized **original two-dimensional oscillatory integrals**, so the inserted exponential differences are exact. Apply the weighted q/p stationary estimates there, including arbitrary fixed-order expansions as needed for those estimates. For the final expression of \(A_{\mathrm{vert}}\) one may then replace each original matching-rail integral by its leading q-stationary Fourier integral, with \(O(h^{3/2})\) error in p norm per k, hence \(O(h)\) coefficient \(\ell^2\) over all k. Their uniform \(O(\sqrt h)\) sup bound yields \(O(h^2)\) cubic nuclear error by the Lipschitz bound. This replacement comes after the weighted estimate, and does not differentiate an unquantified q-stage remainder or identify the mixed phase with the center phase.

## 6. Low horizontal Fourier-period removal for the full, non-diagonal vertical matrix

This is a further exact removal within the full vertical model, including its nonzero transverse shifts and its q=0 rail. Write \(A_{\mathrm{vert}}=D_{\mathrm{vert}}K^*\), with \(D_{\mathrm{vert}}=\sum_\ell D_\ell(q)T_\ell\) and \(Y_j=MU^{j-1}\), which is unitary for every signed clock. The linear charged trace is \(\operatorname{tr}_N(D_{\mathrm{vert}}Y_j)\). For fixed \(\ell\), averaging the horizontal Weyl index k over its shifts by \(Q=41^e\mid N\) projects onto Q-periodic sequences and exactly retains only positions \(q=v/Q\), since
\[
 \operatorname{tr}_N(e(kq)T_\ell Y_j)
  =N^{-1}\sum_x e(kx/N)(Y_j)_{x+\ell,x}.
\]
Thus the low-period charge equals
\[
 h\sum_{q=v/Q}\sum_\ell D_\ell(q)(Y_j)_{Nq+\ell,Nq}
\]
with indices taken mod N. By the column norm of \(Y_j\), its absolute value is at most \(h\sum_{q=v/Q}\|D_\bullet(q)\|_{\ell^2_\ell}\). This applies regardless of whether a rail center itself lies on the Q-grid.

For each anisotropic tile of §5 let \(a=d\sigma_1\) be its q spatial scale and let \(E\) be its weighted mixed \(L^2\) constant. Multiply its mixed symbol in q and p by the polynomial weights used in §2, giving grid \(L^2\) at most \(CE\), with at most \(CNa\) q Fourier modes. Vector-valued Cauchy–Schwarz across those modes, followed by Parseval in p and division by the q weight, gives at every mesh site
\[
 \|D_{\bullet,\mathrm{tile}}(q)\|_{\ell^2}
 \ll \sqrt{Na}\,E
        \left(1+\frac{\operatorname{dist}(q,q_c)^2}{a^2}\right)^{-1}.
\]
Undoing the positive p weight only reduces the p norm. The sum of the displayed weight on any Q-grid is \(O(1+Qa)\) by distance sorting, with no rational nonresonance assumption. The projected charge per tile is thus \(O(h\sqrt{Na}\,E(1+Qa))\), uniform in \(j\).

For pure rail tiles insert \(E\ll h^2d^{-3/2}\sigma_1/\sqrt{\sigma_2\sigma_3}\), the \(O(1/\sigma_1)\) tile count and the ordered scales of §5. Summing the two larger scales geometrically and then \(\sigma_1\ge (Nd^2)^{-1/3}\) gives per radial dyad
\[
 O_\tau\!\left(h^{5/2}d^{-1}
           \sum_{\sigma_1}\sigma_1^{-1/2}(1+Qd\sigma_1)\right)
 =O_\tau(h^{7/3}d^{-2/3}+Qh^{5/2}).
\]
As in §5 the far transverse tails are bounded by the same calculation with \(\sigma_1=1\) and an arbitrarily high geometric gain. The row-by-row bound also controls the normalized nuclear norm of the left Q-grid restriction by the rank-one row decomposition. The sum over radial dyads \(d\ge\sqrt h\) is \(O_\tau(h^2+Qh^{5/2}\log N)\), at most \(O_\tau(h^2\log N)\) for \(Q\le\sqrt N\). This estimate holds at **every** clock, with no cancellation assumed among the p-shift terms or times. The linear timed term therefore costs \(O_\tau((\log N)^{-1/2})\) either by the unrestricted interior inequality or by the exponent-vector count and the three original trace caps.

The same removal holds for the full exact insertion after §5: the difference of the exact and vertical models has the already established small timed trace-nuclear size, and multiplying its mixed matrix on the left by the Q-grid position projector is a nuclear contraction. If several other filters are applied to the echo simultaneously, one should specify an ordering and bound intersection terms separately rather than assume that position restriction and Weyl truncation commute. No assertion is made for the untouched high spatial denominator diagonal.

## 7. Full-model arithmetic: bare and sparse echo exclusions


This is a deduction from the full vertical cubic reduction just proved and its uniform q-stationary/p-Airy estimates. It extends the fixed-window bare comparison to the full retained vertical frequency neighborhoods, not the native coherent-echo bound. The other three traces in the signed four-cycle coefficient remain actual. Use the same signed duration-count estimate
\[
 |\mathcal S_{k,4}^{\mathrm{lin}}[b]|\ll N(\log N)^{-3/2}\sum_{|j|\le2N}|b_j|.
\]
For any rail i, after q stationary phase write its reduced coefficient as \(r_i(k,\ell)=N^{-1/2}I_i(k,\ell)\) with harmless fixed constants. On a dyadic normalized q-slope deviation d≥N^-1/2 (including the central core) put L≈1+Nd². The effective p phase is a smooth simple-fold family of parameter L; its Fourier coefficients obey the audited uniform Airy bounds. For every integer stride g≥1 and arbitrary residue class r,
\[
 \sum_{\ell\equiv r\bmod g}|I_i(k,\ell)|^3
   \ll_\tau g^{-1}L^{-1/2}+L^{-1} .                    \tag{7.1}
\]
To prove this, within O(L^(1/3)) of either moving fold frequency, use |I|³≲L^-1 and count O(1+L^(1/3)/g) labels. In the remainder of the O(L) band the bound is L^-3/4 h^-3/4 at distance h≥L^(1/3) from a fold. A monotone one-sided arithmetic progression sum is at most its maximum L^-1 plus g^-1 times the integral of the same envelope, which is O(g^-1 L^-1/2). On regular charts the O(L/g+1) labels of size O(L^-3/2) give the same estimate, and repeated first-derivative integration beyond the band gives a smaller contribution (uniformly in offset). Bounded L is covered by smoothness. Thus (1) uses no cancellation of the Gauss phase or of different rail phases.

Let \(D_{\rm vert}\) be the Fourier cubic of the full retained vertical reduced stationary model, with the two zero-slope rails added coherently before cubic weighting and bounded smooth frequency cutoffs. The coefficient absolute values are bounded by a fixed constant times the sum over rails of \(|r_i|^3\), by convexity. For any labeled Weyl translation w and integer j define \(g_j\) by TRACE-786, including \(g_0=N\). Exact affine Gauss support selects a single residue class of *both* Fourier coordinates modulo g_j and has normalized modulus g_j/N there. A dyadic d-band has O(Nd/g_j+1) horizontal labels in that class. By (7.1), the corresponding marked trace is bounded in absolute value by
\[
 C\frac{g_j}{N}N^{-3/2}
 (Nd/g_j+1)\left(g_j^{-1}(Nd^2)^{-1/2}+(Nd^2)^{-1}\right).
\]
Sum d over the O(log N) bands starting at N^-1/2. The four products give respectively O(N^-2 log N/g_j), O(N^-2), O(N^-5/2), and O(g_j N^-5/2). Hence uniformly in w,
\[
 |\operatorname{tr}_N(D_{\rm vert}W_wM^j)|
 \ll N^{-2}(1+\log N/g_j)+g_jN^{-5/2}.                 \tag{7.2}
\]
Since \(\sum_{|j|\le2N}g_j=O(N\log N)\), this yields
\[
 \sum_{|j|\le2N}\sup_w|\operatorname{tr}_N(D_{\rm vert}W_wM^j)|
   \ll N^{-1}\log N.
\]
In particular the bare marked leg, w=0, contributes O((log N)^-1/2) with the three untouched actual traces; any chosen R_N=o(log N) actual Weyl echo coefficients per clock can be removed as well by the normalized HS Cauchy bound \(\sum_{w\in E}|c_w(j)|\le\sqrt{R_N}\). These conclusions hold on the full retained vertical model, not just the fixed horizontal O(√N) windows. They do not bound the dense actual echo. The sharper fixed-window sparse threshold o(log³ N) in the earlier arithmetic theorem concerns its diagonal multiplication packet and is not asserted here. Low-horizontal-period removal for the full model with arbitrary transverse shifts was established separately in §6.

The sharp global nuclear bound makes the entire full tagged charge on the O(√N) signed clocks with time divisor g_j≥√N negligible: each charge is at most O(N^-3/2), hence their clock ℓ¹ sum is O(N^-1). This gives O((log N)^-3/2) for the corresponding switched-band error; the same bound holds for the full actual mark, and after position-grid restriction (a nuclear contraction). The vertical radial tail d≥d₀≥N^-1/2 is \(O(N^{-2}d_0^{-1}(1+\log(2+Nd_0^2)))\) in normalized nuclear norm by §5. In particular with d₀=(log N)^(-a) and any fixed 0<a<2, choose the TRACE-1022 interior exponents 1<p,q<∞ with 1/p+3/q=1 and 3/q<2-a. Since ||b||_p≤N||A||₁,N and ||n||_q³≤C N³/(log N)^(3-3/q) by native arc discrepancy, this tail is o(1) in the unrestricted timed linear coefficient. This does not reduce the remaining native term to fixed Fresnel windows or give cancellation on the dense echo. All masks, clock exclusions and selected actual echo terms are separate or ordered linear estimates, with no claimed simultaneous commutativity.
