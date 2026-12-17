# Complete short transfer at \(N=41^{33}\): quadratic primitive and cubic branch bounds

This annex supplies the short estimates of [TRACE-834](physical_native_41_n33_full_four_clock_form_factor.md) for the original zero-character map at \(N=41^{33}\), \(\tau=10^{-80}\). It uses the [wide-to-appended-short p-adic certificate](physical_native_41_n33_wide_to_short_padic_certificate.md) and the [common diagonal certificate](physical_native_41_n33_common_diagonal_certificate.md). The common diagonal, its \(Q_c\) refund, and the whole \(Q\)-source are proved there, not charged a second time here. We do not compute a native matrix element or a physical trace.

Use the conventions of these two texts. In particular \(p=41\), \(N=p^{33}\), \(T=5p^{32}\), \(s=N\tau\), \(\kappa=s^2T\), and all Schatten norms are normalized by \(N\). The final short width is \(J=100\), obtained by **appending** \(2000\to100\) to the chosen wide path. Let \(A_0=V_0\), \(O=\sum_{0<|h|\le J}V_h\), \(K=\mathcal I O\), \(\mathcal I(X)_h=-X_h/(2\pi h)\) for \(h\ne0\), and \(\mathcal I(X)_0=0\). Throughout \(t\in[0,1]\),
\[
 X_t=A_0+tO,\qquad
 L_t=\mathcal I\big([A_0,K]+t[O,K]_{\rm off}\big),\qquad W_t=[X_t,L_t].
\]
The actual testing operator is \(g'(D+P_t)\), where \(P_t=A_0+B_0+tO+(1-t^2)Q\) is the parent interpolation. For the four clocks \(\|g'\|_\infty=k\). The bounds below use either its compression to phase blocks as an arbitrary contraction or its ordinary operator norm; no fixed dominant sine test is substituted for it.

## A. Narrow quadratic primitive and the exceptional cut

Let \(Y_t=\mathcal I(X_tK)_{\rm off}\) in cyclic modes. Then \(L_t=Y_t-Y_t^*\); this follows from \(K^*=-K\) and \((\mathcal I Z)^*=-\mathcal I(Z^*)\). In one ordered product at output \(\nu\ne0\), the scalar kernel before the two factors \(2\pi\) is \(h^{-1}\nu^{-1}\mathbf1_{0<|h|\le J,\ |\nu-h|\le J}\), with an extra \(t\) when \(\nu-h\ne0\). The scale of a raw product is \(\kappa\) times its two raw coefficients.

Here are the narrow-mode details of the primitive Weyl-label orthogonality used in the [wide/short certificate](physical_native_41_n33_wide_to_short_padic_certificate.md). For ordered raw labels \((u,v),(x,y)\), relative Cartan lag \(z=\lambda^\ell\) gives output \((uz+x,v/z+y)\). The norm of that label is \(uv+xy+uyz+xv/z\), so it is invariant under common dilation. Group **primitive** outputs by this norm modulo \(p^2\), and keep a different bin for nonzero divided labels, even if a primitive norm happens to be zero modulo \(p^2\). There are \(5p=205\) lag classes modulo \(p^2\). On each fixed class the exact Parseval mean for \(\sum_h f_h e_T(-h\ell)\) is \(\sum_h|f_h|^2\); the stride-205 alias modulus exceeds the full harmonic span. Thus each class receives its actual fraction \(1/205\). At regular depth zero at most two relative lags give the same full norm; the only possible partner of \(z\) is \(xv/(uyz)\). Count the factor two only if the partner reduces into the order-five Cartan track and the two reduced output labels may belong to the same dilation orbit. With unit first coordinates this tests their ratio and the inverse ratio in the second coordinate; with one zero first coordinate both must be zero and the second-coordinate ratio is used.

For the unique positive-depth tangent class on the order-five track let \(z_*\) lift \(z_*^2=xv/(uy)\). The norm difference from its value at \(z_*\) is \(uy(z-z_*)^2/z\), so the entire tangent class occupies one bin modulo \(p^2\), with no regular depth-zero lags in that bin. At depth \(j\le16\), the exact progressed-branch formula is obtained by changing \(z\) to \(z(1+p^{33-j}\eta a)\). For \(g=uz/x\), the phase-output reindexing slope is \(\theta=g/(g+1)\), and the single Weyl midpoint slope is \(\rho=\eta(uyz+xv/z)/2\), both modulo \(p^j\). Summing the complete branch first therefore restricts \(h\) to \(\nu\theta\pm\rho\pmod{p^j}\), with one sign for one ordered product. There are at most two branches of \(p^j\) dates; the deeper case is already the effective \(j=16\) branch. Their Cauchy factor and exact progression Parseval give \(2p/5\) for one sign. Reversal of \((h,\nu)\) equates the two signs on the symmetric squared support, so a two-sign implementation of a one-product estimate may use \(p/5\). These are the finite orbit fibers of [TRACE-813](physical_native_41_n33_full_M_orbit_local_trace.md) and the [TRACE-825 hard-band antecedent](physical_native_41_n33_first_period_hard_band_antecedent.md), applied to the literal short kernel before any residue simplification.

For an inverse alignment, the reciprocal lag partner differs by a negative Cartan rotation and cannot be in the same odd Cartan orbit. A nonzero divided exact depth \(e\) contributes only if \(p^e\mid\nu\); the two nested alias-free Parseval restrictions at depths \(e,e+1\) have difference \(1/(5p^{e-1})-1/(5p^e)\), multiplied by the orbit normalization \(p^e\), namely \(8\). In the short band only \(e=1\) occurs. An exact zero Weyl label cannot contribute to \(\nu\ne0\).

Take the raw-amplitude triangle inside each bin after these squared spectral bounds, and sum the bin squares orthogonally. The exact directed replay gives \(\|Y_1\|_2<.00368999\); the common-seam change leaves \(\|Y_1\|_2<.00369\) in RMS. In fact, for fixed \(a,h\), opening both hops instead of only their net output changes the input-phase mask of \(V_aV_h\) on at most \((|a|+|h|+|a+h|)/T\) of the seams per input column. Columnwise squared summation gives the stated RMS estimate; triangle over the denominators, with the uniform fourth-mode moment of [TRACE-815](physical_native_41_n33_two_energy_signed_cutoff.md), charges less than \(1.3\cdot10^{-10}\). This is not an assertion that opening contracts the product. Multiplication by \(t\) is on the disjoint part \(\nu-h\ne0\) of the one-product kernel; the upper squared sums only decrease. Consequently the uniform \(L_t\) bound is \(2(.00369)=.00738\) before the very-deep clipping.

For completeness, the clipping used in the parent is harmless uniformly in the norms here. Let \(E\) be the union of coordinate shells \(a\ge24\) and the five deepest bare phases; \(\epsilon=\operatorname{tr}_N E\le p^{-24}+1325/N\). It commutes with the phase projectors. Replacing \(V_h\) by \((I-E)V_h(I-E)\) does not increase its HS norm. Endpoint trace changes cost at most \(2k\sqrt\epsilon\) times the respective linear HS norm, from \(EV+(I-E)VE\). For each Born product the two exterior \(E\) insertions are bounded by \(\sqrt\epsilon\|V_hV_{-h}\|_2\), and the interior one by \(\|V_h E\|_2\|EV_{-h}\|_2\le\sqrt\epsilon\sqrt{1.443}\). Thus the complete Born-zero change before multiplying by the clock is at most
\[
 3\sqrt\epsilon\sqrt{1.443}\sum_{h\ne0,\ |h|\le J}(2\pi|h|)^{-1}.
\]
The regular \(Q\) of the common diagonal annex is not changed.

We also need the \(L_t\) norm after this clipping, without assuming HS contraction of a product. A fixed raw mode has at least one primitive endpoint, so at most \(2\cdot8\cdot265\) possibly nonzero entries per phase block. A deepest primitive phase, at residue zero, cannot be an endpoint of a primitive double root: the corresponding stationary residue would be \(0\) or \(-1\). For an old endpoint of depth \(a\ge24\), write \(b=v_p(h\pm K_a)\le2\). At \(a\le29\) the divided derivative has one simple unit root with amplitude at most \(p\,s\sqrt N\); at \(a\ge30\) the direct orbit length and its normalization give at most \(p^{3/2}s\sqrt N\), including the fixed coordinate. At a shallow old endpoint in a deepest phase the only potentially secondary case is \(a=b\le2\): the reduced discriminant is a unit since \(r/p^{2a}\equiv0\) and \((h\pm K_a)/p^a\) is a unit. There are at most two roots of amplitude at most \(p\,s\sqrt N\). If one deepest endpoint is primitive and its paired endpoint old, then \(h\equiv0\pmod p\) and the old derivative is a unit. These statements also follow from the divided polynomial below. Thus
\[
 \|V_hE\|_\infty,\ \|EV_h\|_\infty
 \le \sqrt{2\cdot8\cdot265}\,2p^{3/2}s\sqrt N\sum|A_a|<30000 .
\]
The fourth norm of the change in a mode is at most \(60000\,\epsilon^{1/4}\). In the expression for \(L_t\), apply normalized Schatten \(4,4\to2\) to each changed product, triangle over \(h\), sum the squared \(\nu^{-1}\) weights over nonzero \(\nu\), and include the adjoint:
\[
 \|L_t^{\rm clipped}-L_t\|_2
 \le \frac{4\cdot60000\,\epsilon^{1/4}\,1.443^{1/4}
              (2\sum_{h=1}^{100}h^{-1})\sqrt{2\zeta(2)}}{(2\pi)^2}
 < .000027 .
\]
Thus \(\|L_t^{\rm clipped}\|_2<.00742\). The change of \(Q\mathcal I K\) uses \(\|Q\|_\infty<.064\), the \(\nu^{-2}\) weights, and \(\|V_h-V_h^{\rm clipped}\|_2\le2\,1.443^{1/4}\epsilon^{1/4}\). With the endpoint and Born changes above it is within the parent's \(10^{-6}\) trace cushion. These estimates use normalized ranks and do not assert that exponentiating a finite-rank perturbation changes only that many eigenvalues.

## B. The literal primitive fold and the old secondary fold

Use the 32 Gaussian-integer carriers, split components \((u,v)\) and \(K_a=\eta uv\) of the [common diagonal certificate, §B](physical_native_41_n33_common_diagonal_certificate.md). A raw hop is a map from a bare phase \(r\) to \(r+h\). In the primitive-to-primitive region write its position \(x=uy\), with \(y,y+1\) units. On a fixed residue and fixed mod-five torsion component, the variable part of its action is
\[
 S(y)=uv(y+\tfrac12)
          +\frac{r+h}{\eta}\log\langle y+1\rangle
          -\frac r\eta\log\langle y\rangle .
\]
Indeed the Weyl carrier contributes its linear phase, and the two Fourier characters of the dilation cycles contribute the principal-unit logarithms divided by \(\eta\); the omitted terms are constant on the residue. In the forward-hop convention its derivative is
\[
 S'(y)=\frac{K_a y^2+(h+K_a)y-r}{\eta y(y+1)}.
\]
An inverse sign convention changes all hop signs together. The bracket condition and the source/target cosets of the common-diagonal certificate therefore describe an actual phase block, not just a necessary continuum condition. Primitive simple, old simple, and the coarea identity giving the exact modal squared mass are as in that certificate.

At a primitive double root the local derivative is an analytic unit times \((y-y_c)^2-\Delta_*\), with \(y_c=-(h+K_a)/(2K_a)\), and \(\Delta_*\) affine in \(r\) with unit derivative; its center is \(r_*=- (h+K_a)^2/(4K_a)\). The following finite conductor calculation is used for both kinds of folds. Write \(p^n\) for the effective conductor, \(L=\lfloor n/3\rfloor\), and \(d=v_p(\Delta_*)\). On the annulus \(v_p(y-y_c)=j<L\), away from a matched square-root residue, the derivative valuation is \(e=\min(d,2j)\). Translation by \(p^{n-e-1}\) stays on this annulus and inserts a nontrivial last-digit character. The quadratic Taylor term has valuation at least \(2(n-e-1)+\min(j,e)\ge n\), and the higher terms have valuation at least \(i(n-e-1)-v_p(i)\ge n\) for \(i\ge3\). Thus the full annulus cancels. The same translation cancels the deep ball \(v_p(y-y_c)\ge L\) if \(d<2L\); otherwise its cardinality is at most \(p^{n-L}\).

A matching annulus requires \(d=2j<2L\) and square unit part. It has two simple lifted centers. In \(y=y_\pm+p^{j+1}z\) the quadratic term starts at \(p^{3j+2}\) with unit coefficient, and the rest has an extra \(p\). The change \(z\mapsto z\sqrt{1+pzG(z)}\) is a bijection on the reduced residue ring (derivative \(1\bmod p\)). The Gaussian on conductor \(p^{n-3j-2}\), times its repeated lifts, has modulus \(p^{(n+j)/2}\) per branch. Here \(n\in\{29,31,33\}\) and \(n-3j-2\ge1\). This proves both the exact mod-\(p^2\) support and the following positive upper for the **squared** primitive fold amplitude in units of \((|A_a|s\sqrt N)^2\):
\[
 \sum_{j=1}^{11} d_j\mathbf1_{r\equiv r_*\bmod p^{2j}},\qquad
 d_1=4p,\quad d_j=4(p^j-p^{j-1})\ (2\le j\le10),\quad
 d_{11}=p^{11}-4p^{10}.                                                 \tag{B.1}
\]
The primitive fold lives in its one coarse port pair. Its conditional squared mean over the supported class mod \(p^2\) is at most \(p\), by the exact coarea identity restricted to its coarse position root. The conditional third moment, in units of \(|A_a|s\sqrt N\), is at most
\[
 B_3=4p(p-1)\sum_{j=1}^{10}p^{-j/2}+p^{-7/2}<1215.                       \tag{B.2}
\]
For the shallow annulus multiply \((2p^{j/2})^3\) by \(p^{2-2j}(1-1/p)/2\), its square-unit conditional frequency. The deepest term uses \(p^{33/2-11}=p^{11/2}\) and conditional frequency \(p^{-20}\). These are statements about a residue population, not pointwise bounds \(O(s\sqrt N)\) on folds.

For an old source write \(x=p^a u z\), with \(z\) a unit, \(p^a\mid r\); for an old target reverse the hop. There is a prefactor \(sp^{a/2}\), and after factoring \(p^a\) in the action its derivative has numerator
\[
 K_a p^a z^2+(h+K_a)z-r/p^a
\]
over the unit \(\eta z(1+p^a z)\). This follows from the same two cycle logarithms with the source cycle of length \(T/p^a\). In the singular case \(b=v_p(h+K_a)>0\), let \(m_0=\min(a,b)\). A last-digit shift forces \(p^{m_0}\mid r/p^a\); equivalently \(a<v_p(r)\). In particular this old vector cannot meet a regular old branch, which is at depth \(v_p(r)\), at an intermediate port. The literal lift check gives \(b\le2\) on the band (and at \(h=0\) the old endpoint is automatically simple); only \(1\le b\le2\) is in use. Factoring the remaining \(p^{m_0}\) on a residue is legitimate: the integrated log-series coefficients only lose \(v_p(i)\) at degree \(i\), absorbed by the residue variable power.

If \(a>b\), the divided residual equation is linear modulo \(p\) and has a unit root only at \(v_p(r)=a+b\), at most one such depth. If \(a<b\), the only case \(a=1,b=2\) has a unit-root quadratic at depth \(v_p(r)=2\), giving at most two branches. If \(a=b\), the residual conductor is \(n=33-2a\in\{29,31\}\). Away from a secondary fold there are at most two ordinary branches of modulus \(p^{b/2}|A_a|s\sqrt N\); a neighboring active \(a>b\) shell is orthogonal in the old coordinate. This gives a pointwise cap \(\sqrt5\,p^{b/2}\) for the ordinary aggregation in normalized amplitude units. At the secondary fold the critical center in the original \(r\) variable is still \(r_*\) (derive with the divided numerator and, for a target, subtract \(h\) after reversal). Apply the preceding conductor argument with squared shallow cap \(4p^{a+j}\) at absolute level \(a+j\) and deepest cap \(p^{11+a}\), since \(a+\lfloor(33-2a)/3\rfloor=11\). Thus (B.1) holds with start at level \(a+1\) and final cap \(p^{11+a}\). The conditional cubed mean on the old support before its further fold conditioning, after removing \(p^{3m_0/2}\), is \(<9\): ordinary contribution at most 8, then \(4(1-1/p)\sum_{j\ge1}p^{-j/2}\) and deepest mass at most \(p^{3n/2-5\lfloor n/3\rfloor}\). Both \(a=1,2\) are included.

For an old macro (all singular old depths at its specified primitive partner port), the entire conditional squared mean over its mod-\(p^2\) support is at most \(p\) by the same coarea bound, including possible shallower shells. The estimates below can add different old depths at endpoints if the test is arbitrary, and can apply Euclidean Cauchy at a genuine matched old intermediate port. There is no assumption that the test preserves old depth. All stated support and phase conditions are for actual branch blocks and can only enlarge counts when intermediate old matches are bounded by a wildcard.

## C. Pure cubic diagonal for an arbitrary phase-block contraction

By expanding \(\Pi_0 W_t\), the \(t\) and \(t^2\) diagonal terms respectively are
\(\Pi_0[[A_0,K],K]\) and \(\Pi_0[[O,K],K]\). For three ordered hops \(a,b,c\) with \(a+b+c=0\) and no zero hop the anchor coefficient has absolute value
\[
 \frac1{(2\pi)^2}\left|\frac1{bc}-\frac2{ac}+\frac1{ab}\right|
     =\frac3{(2\pi)^2|ac|}.
\]
Its integrated multiplier is \(k/3\). With one zero hop the other hops are \(h,-h\); the coefficient has absolute numerator \(1,2,1\) in the three placements of the zero hop, over \((2\pi h)^2\). Its integrated multiplier is \(k/2\). A block of \(g'(H_t)/\|g'\|_\infty\) compressed to the anchor phase is an arbitrary contraction, so the bound cannot use the special support of the dominant sine.

For regular branches form the positive entrywise matrix of a closed three-step word, using the absolute amplitudes of the raw ports. Pre-sum \(1/|ac|\) over the signed literal \(a,c\) in their coarse residues, with \(0<|b|\le J\); in the one-zero case pre-sum the indicated \(1/h^2\) placements. At each \((r,a,c)\bmod p\) multiply the three finite port matrices (eight primitive ports, and eight additional normalized regular old ports at residue zero). To bound its nuclear norm use the smaller of the sum of row Euclidean lengths and the sum of column Euclidean lengths. The normalization for this part is \(T/(Np)=5/p^2\), with \((s\sqrt N)^3<.316\). No true complex phases are required for this upper bound.

For exclusively primitive caustic paths enumerate by the first caustic position, match every later caustic center modulo \(p^2\) after its literal phase offset, and require both intermediate port matches and the exact harmonic closure. With exactly one, two, or three caustics the conditional upper products are \(\sqrt p,p,B_3\) in raw simple-amplitude units, using respectively the conditional RMS times the simple maxima, Cauchy–Schwarz, and Hölder with (B.2). The phase mass is \(T/(Np^2)=5/p^3\). In the all-dominant, all-primitive three-caustic case **with three nonzero hops** one can exclude the closed path directly: the signed top translations are all \(\pm u\), their caustic energies are proportional to \(x^2,(x\pm u)^2\bmod p^2\), and at a fixed primitive port a square-root match fixes the sign (the Cartan orbit is odd). Three such steps cannot return to \(x\); to end at \(-x\) they cross \(-u/2\leftrightarrow u/2\), where the phases coincide modulo \(p^2\), giving a zero hop since \(J<p^2\). With an intermediate old port and two adjacent dominant old caustics, the two remaining primitive energies are the same coarse energy proportional to \(u^2\); the middle fold between them would require energy proportional to \(u^2/4\), impossible. This exclusion is not imposed when a hop is allowed to be zero.

Here are the depth sums used when a singular old port occurs; they specify how the arbitrary-anchor case differs from an internal old match. The weights in this table include the full phase-population factors for the old depth and are in units of the corresponding product of simple amplitudes; the outer phase normalization is \(T/N\).

| Arrangement | Upper depth/moment factor |
|---|---:|
| Internal common old depth, remaining regular | \(1/p\) |
| Internal common old depth, remaining primitive fold | \(9^{2/3}B_3^{1/3}\bigl(p^{-1}+p^{-4/3}+p^{-2}/(1-p^{-2/3})\bigr)\) |
| One singular old anchor endpoint, remaining regular middle | \(9^{1/3}p^{-1/2}/(p-1)\) |
| One singular old anchor endpoint, remaining primitive fold | \(9^{1/3}B_3^{1/3}p^{-3/2}/(1-p^{-2/3})\) |
| Two singular old anchor endpoints, regular middle | \(9^{2/3}/(\sqrt p-1)^2\) |
| Two singular old anchor endpoints, primitive fold middle | \(9^{2/3}B_3^{1/3}/(p^{1/3}-1)^2\) |

For the first line use the old-shell exact L² bound before combining two edges: a fixed residue of the old coordinate unit has averaged squared mass \(1/p\) in simple units by the coarea/character calculation; conditioning on \(r\equiv0\bmod p^{a+1}\) gives mass at most one per residue. The eight old ports have 40 residues, and \(40\sum_{a\ge1}p^{-a-1}=1/p\). For the second line put \(q=a+\max(m_1,m_2)\) for the common old shell. If the remaining primitive fold is compatible, Hölder costs \(p^{(q-2)/3}\) in its cubed-mean factor and \(p^{(q-a-m_i)/3}\) in the two old ones, along with the full supporting phase factor \(p^{-q}\) and the amplitude factors \(p^{m_i/2}\). Splitting \(a=1,2,a\ge3\) yields the stated bound, using \(m_i\le\min(a,2)\). For a single old anchor the corresponding depth factors before summing are \(p^{-a-m_0/2}\) and \(p^{-2a/3-m_0/6-2/3}\), with \(m_0\ge1\). For two old anchor endpoints set \(q=\max(a+m_a,b+m_b)\) even for different depths. Hölder conditioning on their common support costs \(p^{(q-a-m_a)/3}p^{(q-b-m_b)/3}\); include the extra \(p^{(q-2)/3}\) only if the compatible primitive fold is present. Combining \(p^{-q}\) and the two amplitude factors gives upper powers \(p^{-(a+b)/2}\) and \(p^{-(a+b)/3}\), respectively. Summation gives the two last rows. Both orientations of the anchor and all necessary primitive port matches are included in the census. Thus dropping a regular/singular old overlap at an intermediate port does not drop old endpoints that an arbitrary test can join.

Words meeting the exceptional deep projection can instead be partitioned by the first exceptional vertex and bounded by normalized Schatten \(4,4,4,4\), using its \(p^{-24}+1325/N\) rank fraction and the all-mode fourth bound. This costs below \(3\cdot10^{-8}\) at \(J=100\) for the three-nonzero-hop diagonal estimate; the one-zero-hop replay also charges its rare cases. This use of the rank factor is in a traced product, not in a spectral perturbation.

The exact residue counts and outward radicals in the diagonal replay, applying the just-described weights before summation, give the following \(k=12\) strict upper charges:
\[
\begin{array}{c|rr}
 &\text{all regular}&\text{caustic and deep}\\ \hline
 (k/3)\text{ test of }\Pi_0[[O,K],K]&.019201&.000304\\
 (k/2)\text{ test of }\Pi_0[[A_0,K],K]&.0037937&.00006446
\end{array}
\]
Their sum is below \(.023364\). Opening a seam only deletes terms of these positive incidence upper bounds. All four charges therefore carry through with factor \(k/12\), including the same arbitrary phase-block test at the physical interpolation.

## D. Nonzero-output cubic: grades, complete folds, and directed numerical bounds

Set \(M_t=\mathcal I\Pi_{\rm off}W_t\). Commutation of \(g'(D+P_t)\) with \(D+P_t\) gives the exact tested equality
\[
 \operatorname{tr}_N g'(D+P_t)\Pi_{\rm off}W_t
 =\operatorname{tr}_N g'(D+P_t)[P_t,M_t].
\]
The latter has absolute value at most \(2\|g'\|_\infty\|P_t\|_2\|M_t\|_2\). As the diagonal and nonzero band are orthogonal in normalized HS, we use the common actual-\(P_t\) envelope
\[
 \|P_t\|_2\le
 \sqrt{\bigl(.153+.007293+.018131(1-t^2)\bigr)^2+(2.159t)^2}.             \tag{D.1}
\]
The bounds on \(B_0\) and \(Q\) are the inherited and fully regular bounds of the common-diagonal certificate. This formula is valid also when the linear bands are clipped as in §A.

For three literal hops \(a,b,c\), each \(|h|\le100\), set \(\nu=a+b+c\). If \(\nu\ne0\), expansion of the two commutators and the two homological inverses gives the cubic coefficient of magnitude
\[
 \frac{|\ell(b,c)-\ell(a,b)|}{(2\pi)^3|\nu|},\qquad
 \ell(a,b)=\frac{a-b}{ab(a+b)}
\]
when the denominator is nonzero, with \(\ell(0,b)=b^{-2}\), \(\ell(a,0)=-a^{-2}\), \(\ell(a,-a)=\ell(0,0)=0\). The zero \(a+b\) inner output is deleted by its actual homological projection, not by a bound. The word has grade \(t^{m-1}\) if \(m\) of its three hops are nonzero, since the innermost \(K\) leg is independent of \(t\). Thus the proof takes absolute harmonic coefficients **within each of the three powers of \(t\)**, rather than evaluating a signed sum at \(t=1\) and reusing it throughout the integral.

### Regular terms: exact five-phase averaging

On a primitive orbit, multiplying a site by \(\lambda\) increments its Cartan exponent by one modulo 5. In the exact source and target characters, shifting their shared bare phase by \(T/5=p^{32}\) changes the regular branch by the fifth character of the difference of these two exponents. On an old shell \(a\), the phase advance in its own orbit is \(p^{32-a}\equiv1\bmod5\). Rescaling a choice of old coset representative by the common old phase unit \(r/p^a\) is a fixed endpoint basis factor and telescopes at intermediate ports. The five-fold CRT phase variable is independent of the remaining \(p^{32}\) residues. This gives the same grade rule for the regular old ports, including those with nontrivial orbit characters. The deepest projection of §A is also independent of the phase-mod-five variable.

For each coarse source \(r\bmod p\), hop \(h\bmod p\), and grade \(g\bmod5\), form the nonnegative \(16\) by \(16\) port matrix \(R_{r,h,g}\) by summing the simple-branch absolute coefficients of that grade. Given \((a\bmod p,b\bmod p,\nu)\), the third coarse hop is determined and the colors of the intermediate sources are \(r+a,r+a+b\bmod p\). Multiply the three port matrices, convolve their grades modulo 5, and sum the above absolute harmonic coefficients in each output \(\nu\) and degree \(m-1\). These operations give a positive envelope **within each grade**, not a pointwise envelope for a complex sum of fifth characters. After squaring, Parseval over the five exact phase shifts separates unequal grades. Apply the ordinary length-five DFT to compute this squared envelope and keep the entire \(3\) by \(3\) Gram matrix in the powers of \(t\). Its regular phase normalization is \(T/(Np)=5/p^2\).

This character orthogonality is used cyclically. A fixed ordered three-mode product opened hop by hop, versus opening its net output, differs by right input-phase masks on the cyclic product. For each input column their difference is nonzero on at most \((|a|+|b|+|c|+|\nu|)/T\le6J/T\) of all seams. This gives the RMS factor \(\sqrt{6J/T}\) times its full product HS norm. Each simple mode has operator norm at most \(2s\sqrt N\sum|A_a|<1.57\). Triangle with that bound over at most \(201^3\) terms, including the homological divisors, gives a negligible addition below the margin of the quoted regular cost. Thus no phase-mod-five cancellation is imposed on a single opened seam.

### Caustic terms: conditional product moments

For one caustic, use its actual supported source class modulo \(p^2\) and the conditional RMS \(\sqrt p\) in its raw simple-amplitude units. Multiply by the two ordinary bounds and keep the intermediate port matches. For each input class \(r\bmod p^2\), positive literal output \(1\le\nu\le300\), degree, and endpoint ports, sum all three caustic locations. A first or last caustic has a grouped regular suffix or prefix (two residue-constrained regular factors); a middle caustic takes an actual regular incoming column into its port and outgoing row from its port. Minkowski within that cell is a positive upper bound on the conditional amplitude, and the three degree crossing terms stay in its Gram. The singular-old macro is distinct from every regular old port. If two old macro endpoints meet at an intermediate vertex, contract their old-shell vectors by Euclidean Cauchy, not as independent states.

For two and three caustics we use the squared nested-support profiles of §B, not an unproved sixth-moment bound. For offsets \(d_i\) of the respective source phases from the input phase, a tuple of indicator levels \(j_i\) in (B.1) is compatible precisely when every two centers \(r_{*,i}-d_i\) agree modulo \(p^{2\min(j_i,j_j)}\). Its common conditional mass is then \(p^{2-2\max_i j_i}\), by nesting of the classes inside \(r\bmod p^2\). Thus centers modulo \(p^{22}\) determine **all** products of interest, including the largest compatible high levels. Square the two or three amplitudes using these nonnegative differences, sum the compatible products, and take an upward rational square root. For an old macro split its ordinary and secondary-fold amplitudes as in §B and use triangle; the ordinary part costs its pointwise cap in a product, except that with all factors ordinary old one takes one exact conditional RMS. With one isolated fold use its exact \(\sqrt p\) RMS. If two primitive centers disagree modulo \(p^4\), at least one squared amplitude is at most \(4p\); splitting on these two possibilities and using the other exact conditional second moment gives conditional squared product at most \(8p^2\). These comparisons are upper bounds, not a claim of independent phase digits.

For each fixed port graph the arithmetic covers all placements of two and three caustics, all literal hops and their exact \(\nu\) and kernel zeros, the old macro at either end or an intermediate port, and every compatible lifted center (the 56 residual all-deep cases are computed, not excluded). Divide each conditional amplitude upper by \(\sqrt p\) before the positive Gram count; with positive \(\nu\) only, symmetry under adjoint yields overall normalization
\[
 2\,\frac{5}{p^2}\frac{N^9}{10^{480}(2\pi)^6}.
\]
Indeed \(T/(Np^2)=5/p^3\) for a class, the \(\sqrt p\) in the amplitude contributes \(p\) to its square, and \((s\sqrt N)^6=N^9/10^{480}\). Distinct endpoint port cells have orthogonal support; summing all candidate paths within each by triangle cannot improve the true bound. Nowhere in this caustic estimate is phase cancellation of cyclic words used, so opening any given seam just removes some allowed summands.

### Directed arithmetic and integration

Use one symmetric upper Gram \(G\) for each of the three sectors (regular, exactly one caustic, two or three caustics). With exponents \(i,j=0,1,2\), all entries are nonnegative and \(\|M_t\|_2^2\le\sum_{i,j}G_{ij}t^{i+j}\) for the indicated sector (with the regular opening discrepancy charged separately). The six upper entries in order \(00,01,02,11,12,22\) are as follows:
\[
\begin{array}{c|rrrrrr}
 \text{regular} &3.38471\,10^{-9}&2.93092\,10^{-9}&2.47276\,10^{-8}
                 &2.33686\,10^{-8}&5.39286\,10^{-8}&7.85266\,10^{-7}\\
 \text{one} &3.883\,10^{-12}&7.552\,10^{-13}&1.143\,10^{-11}
             &3.571\,10^{-10}&1.461\,10^{-10}&6.598\,10^{-9}\\
 \text{two or three} &1.0269\,10^{-8}&4.0\,10^{-13}&3.5\,10^{-12}
             &7.44\,10^{-12}&1.806\,10^{-10}&1.1477\,10^{-6}
\end{array}
\]
Regular raw magnitudes are rounded upward on denominator \(2^{20}\) and the absolute divided kernel on \(2^{35}\). Fifth roots in the length-five Fourier calculation are enclosed using rational square roots of \(5\) and \(10\pm2\sqrt5\). The signed Fourier evaluation is directed using the nonnegative zero-frequency calculation as the absolute-error reference. Absolute error along a product matrix entry is bounded by its positive recurrence times a rounded-operation bound: the short matrix products have 16 ports and the contraction of residue pairs at most \(p^2\) terms. The three degree Gram sums have fewer than \(4\cdot10^7\) products. With binary64 unit roundoff \(2^{-53}\), even using eight real roundings per complex multiply-add and dot-depth bounds, the \(10^{-6}\) positive-reference allowance dominates all these errors and the verified fifth-root approximations. This calculation bounds the exact positive grade Gram; a small computed signed component by itself is not an enclosure.

Caustic raw magnitudes are upward dyadics with denominator \(2^{13}\). The unnormalized integer arrays of raw or paired simple paths fit their checked integer bounds. The harmonic numerators and denominators are integers below \(2^{53}\); their ratios and nonnegative accumulations are binary64, except for grouped harmonic Float32 tables inflated at each update by \(1+2^{-21}\), which exceeds the binary32 rounding error \(2^{-24}\). For any fixed multiple-caustic output cell there are at most \(201^2(32^3+3\cdot32^2)<1.45\cdot10^9\) positive updates: two literal hops determine the third, and a single regular factor is preaggregated. The bound is smaller in the one-caustic computation. The relative error on these positive sums is less than \(1.62\cdot10^{-7}\); squaring and summing their port/residue Grams, with at most 289 ports in the inner sum and \(1681\cdot300\) outer entries, keeps error below \(3.4\cdot10^{-7}\) before the \(10^{-6}\) safety inflation. Zero coefficients remain exactly zero. The nonnegative progression probability and moment sums before this final stage are integer, with square roots directed up. The normalization uses the strict lower decimal \(\pi>3.14159265\); the scale \(s\sqrt N\) can be checked by comparing its rounded decimal enclosure squared to \(N^3/10^{160}\). The displayed decimal caps are then checked with their explicit positive allowances. The arithmetic here is directed finite arithmetic; it is not a claim that the spectral dynamics were numerically diagonalized.

Integrate \(2k\|P_t\|_2\sqrt{\sum G_{ij}t^{i+j}}\) by 1,024 equal rational intervals. In (D.1) use the left endpoint in \(1-t^2\) and the right endpoint in \(t\); the nonnegative Gram polynomial also uses the right endpoint. Square roots are rounded up by integer square root on a fixed rational denominator. The resulting \(k=12\) upper displays are \(0.0137729016\ldots\) for the regular part, and \(0.0011510996\ldots\), \(0.0144756627\ldots\) for the two caustic parts. The original 512-bin regular enclosure is \(0.0137975716\ldots\). With the already bounded regular opening charge the strict cost is \(.0140\,k/12\); the complete caustic cost is \(<.01565\,k/12\). The positive sector bounds are added, not assumed orthogonal between different caustic counts.

Finally the two remaining outer terms of this short estimate satisfy, directly,
\[
 2k\|B_0\|_2\|K\|_2<.00772\,k/12,\qquad
 2k\, .00742\bigl(.007293+\tfrac23\,.018131\bigr)<.00346\,k/12.
\]
The second integrates \(\|B_0+(1-t^2)Q\|_2\) against the clipped \(L_t\) bound; it is not an extra copy of the quadratic source. The inequalities use \(\|K\|_2^2<.001943\). Together with the arbitrary-test diagonal cost in §C, these are precisely the pure and outer short rows of the parent theorem. The inherited \(B_{\rm off}\), width changes, common diagonal, and \(Q\)-source/refund have their own separate rows. At \(t=1\) the comparison uses the true shortened retained operator, up to the explicitly paid very-deep clipping; no caustic term has been declared absent from the physical kick.

## Verification

All files below are relative to this annex.

| Arithmetic | Replay |
|---|---|
| Narrow p² single-product bound and seam margin | [replay_bgs_native_linear_two_gauge_Y_norm_mod_p2_bins_20261218.js](../../computations/verification/replay_bgs_native_linear_two_gauge_Y_norm_mod_p2_bins_20261218.js) |
| Pure diagonal arbitrary contractions, including old anchors and exceptional terms | [replay_native_41_n33_caustic_cubic_real_test_budget_20261218.py](../../computations/verification/replay_native_41_n33_caustic_cubic_real_test_budget_20261218.py) |
| Regular grade and its directed Gram | [replay_native_J100_Woff_linear_regular_grade5_20261218.py](../../computations/verification/replay_native_J100_Woff_linear_regular_grade5_20261218.py) |
| One primitive or old caustic, all slots | [replay_native_J100_Woff_untrimmed_one_caustic_20261218.js](../../computations/verification/replay_native_J100_Woff_untrimmed_one_caustic_20261218.js) |
| Two or three caustics, all nested moments | [replay_native_J100_Woff_untrimmed_multi_caustic_20261218.js](../../computations/verification/replay_native_J100_Woff_untrimmed_multi_caustic_20261218.js) |
| Rational Gram integration, exceptional clipping and all scalar charges | [replay_native_J100_full_four_clock_sign_from_audited_caps_20261218.py](../../computations/verification/replay_native_J100_full_four_clock_sign_from_audited_caps_20261218.py) |

For the diagonal replay use the arguments \(\texttt{100 all any}\) followed, in separate invocations, by \(\texttt{reg},\texttt{cubic},\texttt{regAKK},\texttt{causticAKK}\). The arbitrary-test switch is necessary. For the regular nonzero-output replay use \(\texttt{100 all}\). The two caustic nonzero-output files run directly under Node. If a scalar JS uses the logging alias \(\texttt{text}\), set it to the ordinary console logger before loading the file. These programs enumerate residue histories and certify the scalar majorants; the result does not depend on any saved physical trace, independently sampled window, sideband, or first-period estimate.
