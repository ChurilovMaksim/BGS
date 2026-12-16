# Pinned short-imbalance primitive sector: a negative order-one limit

**BGS-TRACE-791.**

This computes an actual unweighted distinct-primitive orbit subtotal of the original odd zero-character quantum band at literal \(\tau=10^{-80}\). It is not a bound for the full band. TRACE-594 had only the absolute short-link estimate; TRACE-781 computes a linear phase but not the physical Gibbs coefficient.

## S1. Statement

Let \(U_N=e^{iN\tau A_N}M_N\), \(F=C_\tau L\), \(m\in[5N/4,7N/4]\), \(w(t)=16(1-4|t-3/2|)_+^2\), \(R^2=3/5\), \(\delta=R/\sqrt N\). Define \(e(t)=\exp(2\pi i t)\), \(\rho_m(x)=\exp(-S_m\phi(x))\) for the actual unstable log multiplier \(\phi\). For each \(p\in\operatorname{Fix}F\), use the normalized symplectic product chart \(\Psi_p(u,s)\) of TRACE-599 §2(4); its density \(q_p\) satisfies \(q_p(u,0)=q_p(0,s)=1\). Put
\[
B_{p,N}=\{\Psi_p(u,s):\delta/\lambda_p<|u|\le\delta,\ |s|\le\delta\},
\]
where \(\lambda_p\) is the true unstable multiplier of the fixed point. This is a hard fixed-point last-unstable section with both stable and unstable signs and no phase taper. “Good” excludes any two unequal cyclic offsets tracking one another within the fixed cone tolerance for \(J=\lceil C_J\log N\rceil\) consecutive dates anywhere. Use \(C_J\) large enough for the prior \(O(N^{-20})\) bad-weight bound (TRACE-599 §7 / TRACE-768 §1).

For a good rooted source \(x\), choose \(A\bmod m\), integer \(h=C-A\in[7m/25,3m/10]\), and a target clock \(q\bmod m\). The source strings W, X, W', Z have starts \(A,B=A+1,C,D=C+2\), lengths \(1,g=h-1,2,\ell=m-h-2\). Require \(x_A,x_C\in B_{p,N}\) for the same fixed point. The target \(y\) is the true periodic shadow of W Z W' X with W starting at \(q\). Retain good primitive shores. Let \(E_m\) be the actual set of these rooted ordered pairs; its transpose is disjoint (S3).

For the original exact coherent/comb sector weight \(\beta_{N,m}(x)\), before discarding the transverse summand,
\[
\begin{split}
 \lim_{N\to\infty\mathrm{\ odd}}\frac{1}{N^2}\sum_m w(m/N)
      \sum_{(x,y)\in E_m\sqcup E_m^\top}
      \overline{\beta_{N,m}(x)}\,\beta_{N,m}(y)
 &=\frac{363}{1000}\sum_{p\in\mathrm{Fix}F}
    J_{\lambda_p}(1-\lambda_p^{-1})J_{\lambda_p}(\lambda_p-1)<0,\\
 J_\lambda(a)&=\frac{2}{\pi a}\left[
    \mathrm{Si}(2\pi aR^2)-\mathrm{Si}(2\pi aR^2/\lambda)\right], \quad a>0.
\end{split}
\tag{S1}
\]
The right side is near \(-0.06291718354\). The expression uses the actual \(\lambda_p\); substituting the bare \(\lambda_0=3+\sqrt8\) only sizes the constant. Moreover \(E_m\) is **exactly the same set** if the two short lengths are allowed to be any positive \(k,k+1\), provided both short source stays, including endpoints, remain in one fixed sufficiently small neighborhood of \(p\), with A,C,q as above. The proof uses the canonical \(k=1\) count and pays no residence-length factor. This is the union within the fixed-point aperture, not all unequal short elapsed times or all short-link reconnections.

## S2. Actual physical phase

TRACE-772 §2(3) proves exact normalized axis covariance. The product map between the charts at \(z,Fz\) is separated in its two labels; restricting its area identity to each coordinate axis makes its two derivatives constant \(\lambda_z,\lambda_z^{-1}\). In particular \(F\) equals \((u,s)\mapsto(\lambda_pu,\lambda_p^{-1}s)\) in the \(p\) chart on sufficiently small overlaps. These charts have uniformly bounded first derivatives, with \(q_p(u,s)=1+O((|u|+|s|)^{1/2})\); \(5<\lambda_z<6\).

At the four defects for \(k=1\) the reference mismatches are \(O(\delta)\). TRACE-594 §5 gives the unique actual periodic shadow uniformly \(O(\delta)\)-close, by the cyclic inverse of \(v_{j+1}-Lv_j\) and small nonlinear derivative. On either long arc, include the one extra true image at its end, before the next reference jump. Exact axis covariance along the successive source-centered charts contracts the **arrival stable** and **departure unstable** label differences down to \(O(\delta5^{-\min(g,\ell)})\). Changing the end charts to the common \(p\) chart multiplies these coordinate errors by bounded constants, since transitions are separated. All relevant short arcs and connectors lie in that same chart.

Write \(\Lambda=\lambda_p\) and use subscripts A,B,C,D for source labels. The actual target at jump \(C\to A\) has stable label \(s_C\) up to the long-arm error, and its one-step future has unstable label \(u_D=\Lambda^2u_C\). The target at \(A\to C\) has stable label \(s_A\); its two-step future has unstable label \(u_B=\Lambda u_A\). Hence the four actual target unstable labels, indexed by **incoming port**, are
\[
(\widehat u_A,\widehat u_B,\widehat u_C,\widehat u_D)
=(\Lambda^{-1}u_A,\Lambda^2u_C,\Lambda u_C,\Lambda u_A)
   +O(\delta5^{-\min(g,\ell)}).
\]
Also \(s_B=\Lambda^{-1}s_A\), \(s_D=\Lambda^{-2}s_C\) exactly. TRACE-780 §1(1) gives the actual connection action with incoming permutation \(\sigma=(AC)(BD)\). Both whole swap cycles, including connectors, lie in the same contractible chart, so there is no unidentified deck term. Its exact row is \(j_p(\widehat u_i,s_i)-j_p(\widehat u_{\sigma^{-1}i},s_i)\), \(j_p(u,s)=\int_0^u\int_0^s q_p(v,r)\,dr\,dv\). Replace \(j_p\) by \(us+O(\delta^{5/2})\) only in these finite rows. The leading part is
\[
(s_A-s_C)(\Lambda^{-1}u_A-\Lambda u_C)
+(\Lambda^{-1}s_A-\Lambda^{-2}s_C)(\Lambda^2u_C-\Lambda u_A)
=(\Lambda^{-1}-1)u_As_A+(\Lambda-1)u_Cs_C.
\tag{S2}
\]
Thus \(A_y-A_x\) equals (S2) modulo one with error \(O(\delta^{5/2}+\delta^2 5^{-\min(g,\ell)})\). The mixed terms cancel exactly. No error is summed along an extensive arc.

For the literal quantum weights, TRACE-113, fixed_kick_uniform_trace_bound.md §2 equation (4), writes the actual trace at every \(m\) as \(\zeta_N^m\) times the root sum of rank-one weights plus an error at most \(2(.421)^m\). The principal action and the trace multiplier agree in the needed convention by the odd-comb half-winding cancellation in TRACE-768, §2; no identification of the two implicit and explicit symbolic multipliers is needed. The exact coherent/comb sector weights retain the per-root transverse terms, so their sum is the trace up to the common unit scalar. The relative version is physical_primitive_diagonal_phase_modulus_joint_20261208.md §1 (3)–(4) and TRACE-599 §4(12): \(|\beta_{N,m}(x)|^2=\rho_m(x)(1+O(N^{-1}))\) on this band, and the extra angle \(\theta_h\) in the implicit scalar is uniformly Hölder (TRACE-599 §4 also gives \(h b_1+O(h^2)\)). Any fixed Hölder power of the tracking errors sums to \(O(\delta^\gamma)\) over the four arcs, since the two long tails decay geometrically and the other arcs are fixed length. Reordering source dates does not change any cyclic sum. Thus the scalar angle difference is \(o(1)\), and \(\rho_m(y)/\rho_m(x)=1+O(\delta^\gamma)\). In particular with some \(\eta>0\) (any fixed \(\eta<1/4\) under the cited half-Hölder bounds),
\[
 \overline{\beta_{N,m}(x)}\beta_{N,m}(y)
 =\rho_m(x)\big[e\!\left(N[(\Lambda^{-1}-1)u_As_A+(\Lambda-1)u_Cs_C]\right)
                +O(N^{-\eta})\big]
\tag{S3}
\]
uniformly at all marked schedules. The exponent is \(2\pi N\) times action in turns; the scaling is \(u,s\) times \(\sqrt N\), not the semiclassical length times a separate \(2\pi\). This computes a subset of the original orbit components inside \(|\operatorname{Tr}U_N^m|^2\). It does not identify a special set of quantum coordinate histories.

## S3. Exact rooted and transpose counting

On the target's long intervals the predicted source dates are \(j+d_X,j+d_Z\), with \(d_X=C-q\), \(d_Z=C-q+1\) modulo \(m\). X ends at \(q\), Z starts at \(q+1\), and if \(T=q+1+\ell\) is the start of W', then Z ends at \(T\) and \(d_Z=A-T\). A target that was a rotation of \(x\) would give a differing offset on one long interval, contradicting source goodness. Thus the selected pairs are of different primitive orbits.

Compare two descriptions of a fixed rooted ordered pair. Each long interval has \(J\) consecutive dates in common with some long interval in the other description, since the short intervals cover just 3 dates and the long lengths exceed \(m/4\). Goodness forces the matched offsets equal, and the two matches are distinct. The relation \(d_Z-d_X=+1\bmod m\) forces the same labels X,Z, since \(+1\not\equiv-1\bmod m\). Opposite-label intersections have at most \(2J\) dates (at most two components, each with length \(<J\)), and the two X intervals differ in at most \(4J+6\) dates. Both X lengths are smaller than \(m/3\), larger than \(m/4\). Cut outside their union; their respective endpoint shifts are then \(O(J)\) with consistent lifts. Thus \(q'-q,T'-T=O(J)\), since the respective X starts are \(T+2,T'+2\). Their source shifts are \(C'-C=q'-q\), \(A'-A=T'-T\).

If \(q'>q\), the dates \(j=q+1,\ldots,q'-1\) belong to old Z and new X by the macroscopic margins. There the two predicted source positions differ by one clock, so \(\operatorname{dist}(x_{j+d_X},Fx_{j+d_X})\le C\delta\). Initial and terminal dates are obtained from \(x_C\) or the last overlapping date by a bounded number of steps. For a shift of only one date this local assertion follows from \(F(p)=p\) and Lipschitz continuity alone. The fixed points are all nondegenerate. Inverse function near their zeros and compactness outside gives \(\operatorname{dist}(v,\operatorname{Fix}F)\le C_F\operatorname{dist}(v,Fv)\) whenever the latter is small. Consecutive visits within \(O(\delta)\) of \(\operatorname{Fix}F\) must remain near the same \(p\) by Lipschitz continuity and separation. Hence the \(p\) chart is valid throughout the slide, so \(|u_C'|=\Lambda^{q'-q}|u_C|\), incompatible with the two last-exit annuli. Interchange the schedules to exclude the negative shift. At \(T,T'\) use old X and new Z after the two dates of W' (if any overlap). Their predicted source clocks differ by minus one when followed at the \(d_Z\) clock. Apply the same argument to the displacement by \(F^{-1}\) and use forward chart expansion along the source slide. Thus \(A'=A,C'=C,q'=q\). The fixed point is determined by the disjoint chart cells.

If the pair were selected also in reverse, the old inverse tracking intervals on the \(x\) clock would have offsets \(-d_X,-d_Z\) and the original source X and Z lengths respectively. The old and new **longer** intervals have lengths at least \(0.69m\) and so intersect in \(J\) consecutive dates. Goodness of \(y\), now the source, forces their offsets equal to \(-d_Z\). The old shorter inverse interval must overlap one of the new two long intervals for at least \(J\) dates. Its overlap with the new longer interval cannot last \(J\) dates, because that interval has the distinct offset \(-d_Z\). Thus the new shorter interval has offset \(-d_X\). But the new rule for the longer-minus-shorter offset is \(+1\), whereas \(-d_Z-(-d_X)=-1\). This proves exact disjointness of transposes.

For fixed schedule the shadow assignment is injective: if targets agree, then undoing the same permutation reconstructs uniformly close true sources for all times, hence identical by expansivity. The bad source \(\rho_m\)-mass is \(O(N^{-20})\) (TRACE-599 §7 / TRACE-768 §1); bad targets cost the same by injection and \(\rho_m(y)/\rho_m(x)=O(1)\). Imprimitive points also fail goodness, or can be removed with \(O(m\lambda_0^{m/2}5^{-m})\) elementary cost before the relative phase estimate. The four physical fixed points follow from \(|\det(L-I)|=4\) by structural conjugacy and are separated.

**Exact short-length resummation.** Fix \(A,C,q\) and allow \(k,k+1\) as in S1. All jumps then remain small by the same stay condition. Increasing \(k\) from 1 leaves the two ends of the long intervals (\(q,T\)) and their offsets unchanged. The two starts move forward by \(k-1\). The two rearranged words differ only at those altered prefix dates, on which each follows one of the stipulated local stays. The words are thus uniformly close and their true shadows are also uniformly close by the cyclic inverse. Choose the fixed neighborhood sufficiently small relative to expansivity; the two rooted shadows are identical. Conversely \(k=1\) is admitted for all large \(N\). The timing condition is by \(C-A\), not by either long length, so it remains identical. Such stays have length \(O(\log N)\) by exact \(\Lambda\) expansion from the lower annulus.

## S4. Hard Gibbs volume and coefficient

For each fixed \((A,C,q)\) there are two separated sampled source positions (not four independently mixed ones). Apply TRACE-594 §3(9) to centered code words at \(A,C\) of radius \(C'\log N\). Free gaps are macroscopic in both directions. The true \(\rho_m\)-weighted periodic mass compares relatively on every joint atom to products of the pressure-zero stationary law for \(-\phi\), with geometric pushforward area. Geometric/code boundary costs \(O(e^{-cm})\) for bounded marks by weighted_periodic_equidistribution.md §5. Choose \(C'\) so center positions vary by \(N^{-30}\). In the \(C^1\) charts, the finitely many hard rectangular-wall strips of unscaled thickness \(O(N^{-30})\) have area \(O(\delta N^{-30})\). The oscillatory marks in (S3) have polynomial Lipschitz norm \(O(N)\) there. Thus atom enlargement and relative comparison give signed-mark and support-transfer errors \(O(N^{-10})\), without multiplying the error by the raw number of atoms. Under product area the support has mass \(O(N^{-2})\), including all four fixed points. Multiplication by the (S3) error, or by \(q_p-1=O(N^{-1/4})\) at either visit, costs \(O(N^{-2-\eta})\).

The two local area variables scaled by \(\sqrt N\) each have \(N^{-1}\,du\,ds\) on \(R/\Lambda<|u|\le R,\ |s|\le R\) to this accuracy. The inner \(s\) integral is even in the area coefficient. Its subsequent \(u\) integral is exactly \(J_\Lambda(a)\) in (S1). Consequently the unnormalized product sum over \(x\) at one fixed schedule is
\[
 N^{-2}\sum_{p\in\operatorname{Fix}F}J_{\lambda_p}(1-\lambda_p^{-1})J_{\lambda_p}(\lambda_p-1)
   +O(N^{-2-\eta}).
\]
There are exactly \(m^2(m/50+O(1))\) schedules: the two root-clock anchors \(A,q\) and \(m/50+O(1)\) choices for \(C-A\). The rooted \(x\)-sum is already in Gibbs, so there is no further factor \(m\). Section S3 identifies this exact schedule expansion with the actual pair subset; adding disjoint transposes gives twice its real part. Including the band factor \(N^{-2}\), the weight factor \(m^3/N^4\) per clock is of order \(1/N\). Riemann summation gives \(2(1/50)\int t^3 w(t)\,dt=363/1000\) since \(\int t^3w(t)\,dt=363/40\). The weighted error is \(O(N^{-\eta})\), including the smaller \(O(1/N)\) timing and Riemann errors.

**Exact sign certificate.** For any \(\Lambda\in[5,6]\), set \(a=(6\pi/5)(1-\Lambda^{-1})\in[24\pi/25,\pi]\) and \(b=\Lambda a\ge24\pi/5\). Then \(\mathrm{Si}(a)-\mathrm{Si}(a/\Lambda)>0\). The tail at \(\pi\) is at most \(-1/\pi+1/\pi^2\) by two integrations by parts; the absolute tail at \(b\) is at most \(2/b\). The loss from moving \(\pi\) down to \(a\) is at most \(\log(25/24)<1/24\). Hence
\[
 \mathrm{Si}(a)-\mathrm{Si}(b)>7/(12\pi)-1/\pi^2-1/24
       >49/264-1/9-1/24=13/396.
\]
Thus \(J_\Lambda(\Lambda-1)<0\) independently of a numerical multiplier calculation.

## S5. Ledger boundary

The unmarked exact same-primitive diagonal contributes \(4+o(1)\). The imprimitive shore has absolute unnormalized mass \(O(1)\) per clock (twice-repeats use the pressure-zero repeated amplitude and higher repeats are exponentially small). Combining its normalized band energy \(O(1/N)\) with the actual \(V_N=O(N/\log N)\) cap gives an \(O((\log N)^{-1/2})\) band cross error. Thus if \(\kappa>0\) denotes minus (S1), the **full exterior distinct-primitive** band is \(V_N-4+\kappa+o(1)\). It would need to tend to \(-4/3+\kappa\) under CUE. This note does not prove that limit, a strict CUE gap, or the sign of the exterior.

Primary locators in canonical mathematics/fixed-map: TRACE-594 physical_native_two_short_links_absolute_bound.md; TRACE-599 physical_native_four_switches_intrinsic_cell.md; TRACE-768 physical_native_negative_ap_relinked_primitive_family.md; TRACE-772 physical_native_canonical_comparable_relinking.md; TRACE-780 physical_native_exact_finite_relinking_phase.md; TRACE-781 physical_native_abstract_constrained_green_arcs.md.

## S6. Full oriented separated timing, with a large negative constant

The restricted macroscopic timing of S1 is **not needed**. Choose \(J=\lceil C_J\log N\rceil\) in the goodness condition as before, and \(L_N=\lceil C_L\log N\rceil\) with \(C_L\) sufficiently large relative both to \(C_J\) and to the coding radius constant in S4. Replace its timing range by the whole
\[
 L_N\le C-A\le \left\lfloor m/2-L_N\right\rfloor .
\tag{S4}
\]
The two long links then have lengths \(g=C-A-1\ge L_N-1\) and \(\ell=m-(C-A)-2\ge m/2+L_N-2\). This selects the oriented short/long asymmetry but has no interior macroscopic time cut. The proof of (S2)–(S3) holds with \(\min(g,\ell)\ge L_N-1\). The free gaps between the logarithmic coding words in S4 can still be made long enough for an \(N^{-30}\) Gibbs relative error by the choice of \(C_L\); no change to the selected cell is needed.

In S3, each old long interval still has an overlap with a new one of length at least \((L_N-4)/4>J\), using at most four connected overlap components and only three unavailable dates. Opposite-label intersection caps \(2J\) and the symmetric difference \(4J+6\) are unchanged. Each X has length \(<m/2-L_N\), so their union still has a nonempty common complement. The interval alignment and the controlled old-Z/new-X and old-X/new-Z overlaps through each slide need only \(L_N\gg J\), not macroscopic shorter links. For the transpose, both longer intervals now exceed \(m/2+L_N-2\); their common overlap of length at least \(2L_N-4\) has at most two components, so one contains \(J\) consecutive dates. Thus the same offset contradiction holds. The exact short-length resummation remains valid because the rule is still on \(C-A\). A separately allowed \(k=O(\log N)\) never enters the count; use the canonical \(k=1\).

The number of schedules is \(m^2(m/2+O(\log N))\). The only leading change is multiplication of (S1) by 25, so the signed limit is
\[
 C_{\rm short}=\frac{363}{40}\sum_{p\in\operatorname{Fix}F}
       J_{\lambda_p}(1-\lambda_p^{-1})J_{\lambda_p}(\lambda_p-1)
   \in (-1.57292958839,-1.57292958837).
\tag{S5}
\]
The \(O(\log N/N)\) cost of the trimmed timings is below the existing relative \(O(N^{-\eta})\) error. The numerical interval in (S5) is a certified outward rational computation: enclose the actual \(\lambda_p\) within \(10^{-20}\) of \(3+\sqrt8\) using the derivative bound in TRACE-599 §2; use the alternating Machin arctan series for \(\pi\), integer square root of the scaled 8, and the alternating \(\mathrm{Si}\) series with the first omitted term once terms decrease. The separate exact sine sign in S4 is purely analytic. This coefficient is strictly below \(-4/3\), so under CUE the rest of the actual distinct-primitive band would have to be **positive** at the limiting value \(-4/3-C_{\rm short}=0.239596255\ldots\). Unconditionally, the exterior is exactly \(V_N-4-C_{\rm short}+o(1)\). This is not a proof of CUE, a refutation, or an unconditional sign on the exterior.

## S7. Disjointness from the established three-port AP sector; unconditional joint exterior

The S6 short family (including transposes) is disjoint from TRACE-768's actual fixed-\(R\) AP three-port negative family (including transposes) for all sufficiently large \(N\). Indeed, orient the comparisons on the same target clock: the present short family has only two distinct long source offsets covering all but 3 dates, also after inversion of the rooted correspondence. The AP family has three **distinct** source offsets on macroscopically long arcs (the offsets differ by its AP step), also after inversion, which merely negates the offsets and retains the three original source arcs as domains. Every AP arc therefore intersects one of the two short-family long arcs in \(J\) consecutive dates. Goodness of the common source (both short-family shores were required good) would force each AP offset to be one of only two, impossible. Stronger: this argument applies to any independently counted family with three or more distinct offsets supported on such macroscopic intervals and a fixed tracking aperture. For TRACE-768's fixed aperture \(R=10^{100}\), its tracking error is \(O_R(N^{-1/2})\), eventually beneath the short family's goodness tolerance. Both families use the same exact older comb coefficients, as specified for TRACE-768. It does not assert disjointness between AP families.

TRACE-768's exact signed limit \(S_R<0\), at its fixed aperture \(R=10^{100}\) (this \(R\) is distinct from the present \(R^2=3/5\)), obeys
\[
 |S_R|\ge \frac{363}{1000\pi^2}(\log2)\log(R^2/8)
 >\frac{45\,861\,057}{4\,000\,000}=11.46526425 .
\]
The integrand lower bound is \(\log((2-x)/(1-x))\ge\log2\) in its exact sine integral. For the last strict rational inequality use \(\pi^2<10\), \(\log2>69/100\), \(\log8<9/4\), and \(\log10=3\log2+\log(5/4)>932/405>23/10\). The log lower bounds follow from the first three positive terms of \(2\,\mathrm{atanh}(1/3)\) and the first term of \(2\,\mathrm{atanh}(1/9)\); the upper for \(\log8\) follows by bounding the same first entire \(\log2\) series by \(2\sum_{n\ge0}3^{-(2n+1)}=3/4\).

Consequently, for the full actual distinct-primitive exterior with **both** disjoint sectors removed, its contribution to the canonical band is \(V_N-4-S_R-C_{\rm short}+o(1)\). Unconditionally \(V_N\ge0\), so its limiting lower bound is strictly greater than \(11.46526425+1.57292958837-4=9.03819383837\). This is an unconditional signed estimate on an actual joint exterior, not a strict comparison or asymptotic for \(V_N\); no CUE assumption is used. It is not permissible to add separately proven selected contributions without checking this disjointness.

[Finite verification and scope](../../evidence/research/20261216_short_imbalance_signed_sector/README.md).

## Two positive compensating families

Same literal fixed \(\tau=10^{-80}\), zero character, odd \(N\), actual canonical squared-tent band \(m\in[5N/4,7N/4]\), \(w(t)=16(1-4|t-3/2|)_+^2\), normalized by \(N^{-2}\). All sets consist of once-counted rooted ordered pairs of **different primitive orbits**. Use the same exact original coherent/comb coefficients \(\beta_{N,m}(x)\) throughout (TRACE-113 §2(4), exact per-root interpretation and relative errors in TRACE-599 §4). Write \(W_N(S)\) for their original complex product sum on a set \(S\), with the canonical weights and clock sum. Selected pair sets are symmetrized with their disjoint transposes, hence these band sums are real. No replacement of fixed-strength phases or averaging over dimensions. Neither whole exterior nor \(V_N\) is computed.

## A1. Actual AP hard shell at the same timings

Let \(E_{\rm AP}\) be the original fixed-radius negative family of TRACE-768, including its transposes, with \(R_a=10^{100}\) the **fixed** radius in its affine aperture \(K_{R_a}\). Its actual signed limit is \(S_{R_a}< -11.46526425\) by TRACE-768's formula and the elementary log estimates in the short-imbalance note S7. Let \(G_{\rm AP}(\delta)\) be the exact **descending before transpose** hard last-exit class of TRACE-774, but with only the AP timings \(d_1=d_2=d\) of TRACE-768: \(7m/25\le d\le3m/10,\ d_3=m-2d\), source \(A,B,C\), target \(A,C,B\), same largest-gap timing anchor, independent leftmost unstable phase anchor. Its selection requires that somewhere on this synchronized local lens the unstable and stable spans satisfy \(U,S\le\delta\). It has no phase taper or ratio weight. We may impose the tiny orientation collars from TRACE-774 §2, which have negligible absolute weight; fixed nonzero ratio pairs below never meet them. Counting uses the single last \(U\le\delta\) phase date, exactly as TRACE-774 §2:
\[
  \delta/\lambda_a<u\le\delta,\quad 0<v<u,\quad
  \max(|s|,|t|,|s-t|)\le\delta .
\tag{A1}
\]
The synchronized slide preserves both lengths separately, so it preserves AP timing and the exact clocks. The three possible phase anchors are distinct components of the independent spatial mark, not a free extra clock. In particular the restricted AP shell retains the same single-representation proof as the full-free-time shell, now with \(m^2(m/50+O(1))\) schedules instead of \(m^2(m/50+O(1))^2\). The source root is already in its periodic sum.

Set \(\delta=N^{-8/17}\), \(K=2\pi N\delta^2\). The **per-schedule** TRACE-774 §§3–4 estimates hold uniformly for these AP schedules: every source gap still exceeds \(0.28m\), all block comparison and finite-to-isolated exponential errors are unchanged, and the same hard faces and moving lower wall are tested. The spatial integral at one phase anchor is \(\delta^4 I(1/\lambda_a,K)\) averaged in physical \(a\), with \(\sup_{L\in[1/6,1/5]}|I(L,K)|\ll K^{-3}\log(2+K)\). This is the whole hard stable hexagon in TRACE-774 §3, not a smooth surrogate. Flat phase replacement costs \(O(N\delta^{5/2}\delta^4)\) per schedule; amplitude and chart error costs \(O(\delta^{9/2})\); positive tilt and localized quantum-correction errors are smaller. Geometry collars cost at most \(O(\delta^4N^{-3})\). Thus the AP outer count \(O(N^2)\) after normalization and canonical band gives
\[
 |W_N(G_{\rm AP}(\delta))|
 \ll N^2\delta^4 K^{-3}\log(2+K)+N^3\delta^{13/2}
                     +N^2\delta^{9/2}+o(1)
 =O(N^{-1/17}\log N).
\tag{A2}
\]
For clarity, the first term is \(O(N^{-1}\delta^{-2}\log(2+K))\); the second is \(N^{3-52/17}=N^{-1/17}\), the third \(N^{2-36/17}=N^{-2/17}\). Terms called \(o(1)\) in the source are here superpolynomial in the clock or polynomially negligible by choosing code precision, with moving-wall collars \(O(N^{-3})\) times absolute selected volume, so may be included in this bound. This is a new application of the uniform per-schedule proof before summing, **not** a division of a previously bounded signed sum by N.

## A2. Physical containment and exact positive AP collar

For one oriented TRACE-768 \(K_{R_a}\) presentation, the affine moving frame at its timing port A has scaled unstable labels \(0,u,v\) with \(R_a\le u\le2R_a\), \(v\ge R_a/2\), \(D=u-v\ge4/R_a\). Its two stable labels are also in a fixed bounded scaled set. In the actual normalized product chart centered at the same A, the discrepancy from that affine frame is \(O_{R_a}((N^{-1/2})^{3/2})\) in the unscaled coordinates by TRACE-599 §2 normalized charts and their common symplectic tangent frame. The gaps \(v\) and \(D\) in units \(N^{-1/2}\) thus remain positive with their fixed lower margins for all sufficiently large \(N\). This is exactly the descending order \((A_\mathrm{left},B_\mathrm{right},C_\mathrm{middle})\) required before transpose in TRACE-774. Both normalized spans are \(O_{R_a}(N^{-1/2})\ll\delta\). The raw gap ratio is bounded below by a positive constant depending on the fixed \(R_a\); it stays invariant along normalized local slides by the common unstable scaling, and the last section's total span is \(>\delta/6\). Hence neither orientation collar can remove these pairs. This shows membership in the actual hard lens, not in an unrelated nearby patch. TRACE-774's synchronized slide to its last unstable date leaves the primitive pair, both roots, and the AP schedule lengths unchanged; the hard check is an existence condition on the same pair. The odd deck/prequantum phase and the exact \(\beta\) are the same in A1 and here.

If the goodness convention in \(G_{\rm AP}\) requires good target as well, or uses a longer padding and a different small cone tolerance than TRACE-768, remove the corresponding bad-source or bad-target subset from \(E_{\rm AP}\) first. Each threshold uses the uniform bad-root \(\rho_m\)-mass bound (TRACE-599 §7 / TRACE-768 §1, even \(O(N^{-20})\)). For a fixed schedule the map to the shadow is injective by undoing the same permutation and expansivity. The two positive root weights have bounded ratio by the actual close tracking and corresponding unstable potential (TRACE-768 §3), so bad targets cost \(O(N^{-20})\) as well. After the \(O(N^2)\) normalized outer count these exceptional subsets have negligible **absolute** band weight. If desired choose the union of the two bad tests to make both locators use exactly the same good source/target convention; no normalization changes. In particular \(W_N^{\rm abs}(E_{\rm AP}\setminus G_{\rm AP}(\delta))=o(1)\), and comparison is with the original \(E_{\rm AP}\) not with a possible signed subsum.

Define the actual unweighted exact set difference
\[
 P_{\rm AP}=G_{\rm AP}(\delta)\setminus E_{\rm AP}.
\]
It is disjoint from \(E_{\rm AP}\) at every \(m,N\), and (A2) and the localized exceptional estimate give
\[
        W_N(P_{\rm AP})\longrightarrow -S_{R_a}>11.46526425 .
\tag{A3}
\]
This follows from the Boolean difference \(W_N(G\setminus E)=W_N(G)-W_N(E)+W_N(E\setminus G)\), not monotonicity of a complex measure. The exact coefficient is
\[
 \frac{363}{1000\pi^2}\int_{4/R_a^2}^{1/2}
               \log\!\left(\frac{2-x}{1-x}\right)\frac{dx}{x}.
\]
It is roughly \(11.69882620344\). This is the actual positive compensation for the full selected TRACE-768 negative constant, in a hard class fixed by the same topology and AP times.

## B1. Unweighted outer collar of the fixed-imbalance short plays

Use the independently audited fixed \(d=1\) short sector, including disjoint transposes, on the full oriented separated timings \(L_N\le C-A\le m/2-L_N\) of the short-imbalance note S6. Call it \(E_{\rm sh}(R_b)\), \(R_b^2=3/5\). For any radius \(R\) replace \(\delta=R/\sqrt N\) in the normalized p-chart last-exit cells, retaining precisely the same short lengths 1,2, timing, good roots, inverse patterns and exact phases. Let \(R_N=N^{1/100}\). Its broad set \(G_{\rm sh}=E_{\rm sh}(R_N)\) has
\[
  W_N(G_{\rm sh})=o(1).
\tag{B1}
\]
Here is the quantitative justification, since the fixed-\(R\) theorem is not a uniform-in-\(R\) limit by itself. The defect/trace/phase calculation S2 is uniform for any \(\delta\) tending to zero, with relative errors \(O(N\delta^{5/2}+\delta^{1/2}+N^{-1})\) after using the physical first scalar jet (or a weaker Hölder error sufficient here). On this new width the whole positive selected mass per schedule is \(O(\delta^4)\); same two-block Gibbs comparison at polynomial precision, fixed point chart walls, and local density \(1+O(\delta^{1/2})\). Thus the band error for physical versus flat phases is
\[
   O(N^3\delta^{13/2}+N^2\delta^{9/2})
   =O(N^{-37/200})+O(N^{-41/200})
\]
with \(\delta=N^{-49/100}\). More explicitly \(3-13(49)/(200)=-37/200\), \(2-9(49)/(200)=-41/200\). Any slower Hölder exponent should not be substituted into that first bound; TRACE-599 and S2 give the needed half-Hölder chart and the stabilized scalar estimate. Good source/target and weighted primitive removals are uniformly negligible. The exact once-counting and transpose argument of S3/S6 uses only the local annulus and \(O(\delta)\) small defects, not that \(R\) was fixed. Timing and clock Riemann errors are \(O(N^{-1}R_N^4\log N)\) even if estimated absolutely.

The flat signed band is the S6 expression evaluated at \(R=R_N\), using
\[
 J_{\Lambda,R}(a)=\frac{2}{\pi a}\left[
              \mathrm{Si}(2\pi aR^2)-\mathrm{Si}(2\pi aR^2/\Lambda)\right].
\]
Both \(a=1-\Lambda^{-1}\) and \(a=\Lambda-1\) are bounded below. The elementary sine tail bound \(2/x\) gives \(|J_{\Lambda,R}(a)|\le 2(1+\Lambda)/(\pi^2a^2R^2)\) uniformly \(5<\Lambda<6\). Their product is \(O(R_N^{-4})=o(1)\), proving (B1).

## B2. Nesting up to an absolutely negligible timing wall

Take one genuine short \(E_{\rm sh}(R_b)\) pair with canonical cuts \(A,C\) and target short starts \(q,T\). Advance the A and C visits **independently** along the original orbit to the last unstable date at the radius \(R_N/\sqrt N\); choose advances \(a_0,c_0\ge0\), each \(O(\log N)\). Exact p-chart covariance applies throughout, since all coordinates stay \(O(R_N/\sqrt N)\), the unstable grows by \(\Lambda>5\), and the stable coordinate decreases. Consequently the two new visits meet the enlarged hard stable and unstable walls. Set \(A'=A+a_0,\ C'=C+c_0,\ T'=T+a_0,\ q'=q+c_0\). The two long translation offsets and the short lengths remain unchanged. The two pseudowords have identical prediction on the common long intervals and differ only in \(O(\log N)\) dates near the corresponding short switches. On every altered date they use points along one of the two local p visits or a bounded extension (bounded by \(O(R_N/\sqrt N)\) in the p chart); all are uniformly close. This follows by successively applying the exact local axis map from the old to new switches, including at the short endpoints of the adjacent long arc predictions; those predictions are locally \(d=1\) translates of the same visit. Thus the original and new genuine shadows coincide by expansivity; the fixed rooted pair did not change. Source/target goodness likewise did not change.

The only way the advanced cuts can fail the enlarged sector is the deterministic \(C-A\) timing wall, because \(|(C'-A')-(C-A)|=O(\log N)\). In the \(O(\log N)\) possible old timings near the two walls, bound those **old** pairs by the old absolute band estimate: \(O(N^{-2})\) per small-radius schedule, \(m^2 O(\log N)\) schedules per clock, band normalization \(N^{-2}\), yielding total \(O(\log N/N)\). This proves \(W_N^{\rm abs}(E_{\rm sh}(R_b)\setminus G_{\rm sh})=o(1)\); no absolute large-radius subtraction is used.

The actual set difference \(P_{\rm sh}=G_{\rm sh}\setminus E_{\rm sh}(R_b)\) therefore satisfies
\[
    W_N(P_{\rm sh})\longrightarrow -C_{\rm short}\in
        (1.57292958837,1.57292958839).
\tag{B2}
\]
Unlike A1, this uses varying radii with an explicit positive support error budget. It is not a difference of two illegitimately extrapolated fixed-radius formulas.

## C. Joint disjointness and ledger

Every pair in either short set has two distinct long source offsets covering all but three target dates; after transpose the inverse offsets on the original source have this same property. Every pair in either AP set has three mutually distinct source offsets on macroscopically long arcs, again preserved as a property after inversion. On a common rooted comparison the short pair's good source would force each AP offset to equal one of the two short offsets by an overlap of \(J\) dates, impossible (short-imbalance note S7). This is literal pair disjointness, not a claim that two positive measures are mutually singular by pressure. In particular \(P_{\rm AP},P_{\rm sh}\) are mutually disjoint and each is disjoint from both previous negative selections. Each is a genuine subset of the full actual distinct-primitive exterior with those previous negative selections removed.

The sum of these two actual positive sectors has limit \(-S_{R_a}-C_{\rm short}>13.03819383837\) (approximately \(13.27175579182\)). It exactly compensates the two selected negatives at order one. Subtracting both full broad sets instead leaves the entire distinct-primitive scalar \(V_N-4+o(1)\) unresolved. Thus this result locates a sizable actual compensation explicitly, but neither proves that the remaining sectors cancel to the CUE constant nor supplies a strict counterexample.

Canonical sources: physical_native_negative_ap_relinked_primitive_family.md (TRACE-768); physical_native_full_hard_quantum_close_three_port_section.md (TRACE-774); physical_native_canonical_comparable_relinking.md (TRACE-772); fixed_kick_uniform_trace_bound.md (TRACE-113); and the separately audited pinned short-imbalance note S1–S7.
