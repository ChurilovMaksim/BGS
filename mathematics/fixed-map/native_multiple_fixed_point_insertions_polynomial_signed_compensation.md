# Arbitrarily high polynomial mandatory signed cancellation from actual multiple fixed-point insertions

Keep the original literal zero-character native map \(F=C_\tau L\), \(\tau=10^{-80}\), \(N=41^n\), the actual full W6 primitive traces \(\beta_\gamma=\operatorname{Tr}T_{\gamma,N}\), and unchanged canonical squared tent \(w\). Fix one true hyperbolic fixed point \(p\) of \(F\) with positive expanding multiplier \(\lambda_p>5\), and fix any positive integer \(k\). All constants can depend on \(k\). Take
\[
  r=\left\lceil {\log N\over\log\lambda_p}\right\rceil+b
\]
with a sufficiently large fixed integer \(b\). At each canonical clock \(m\in I_N=[5N/4,7N/4]\cap\mathbb Z\), let \(d=m-kr\).

We construct selected actual distinct-geometric-primitive ordered pairs of total period \(m\) by inserting exactly \(r\) dates of the true fixed point \(p\) at each of \(k\) well-separated visits of a true period-\(d\) source. Multiple choices of visit sets on the same geometric source produce different actual target primitives; their common source and fixed-point phase is unchanged. Sort these targets into eight fixed circular bins of their explicit summed local ribbon angle, and retain every ordered pair of different targets with the same source and bin. This specifies a deterministic physical selection, not an independent phase sample, rephasing, or unsigned substitute.

**Theorem.** Let \(\mathcal S_{k,N}\) be the complete signed normalized canonical subtotal of the selected ordered distinct-primitive pairs, including all \(m^2\) root choices. Then for every fixed \(k\ge1\),
\[
                  c_k N^k\ \le\ \mathcal S_{k,N}\ \le\ C_k N^k
 \tag{1}
\]
eventually, for fixed positive constants \(c_k,C_k\). It is real because both orders of each pair occur. In particular with \(J_{2,N}\) the full actual distinct-primitive first-lap canonical subtotal, the remaining distinct-primitive pairs satisfy
\[
 J_{2,N}-\mathcal S_{k,N}
        =-\mathcal S_{k,N}+O(N/\log N)
        =-\mathcal S_{k,N}(1+o(1)).
 \tag{2}
\]
Thus at the original fixed pin there is compulsory physical cancellation between positive and negative signed subtotals of **arbitrarily prescribed polynomial order**, with the individual subtotals themselves diverging. The statement does not assert uniformity in growing \(k\), does not assert absolute positivity of unselected histories, and does not determine the residual \(J_{2,N}\) on its desired order-one scale. The phase bins are explicit and use only actual local area phases; they are part of the selected sector, not a phase-blind partition into arbitrary histories. Equation (2) is not inferred by assuming BGS.

## 1. Two-sided physical aperture, actual pressure-zero sources, and the number of insertion sets

Use the true product chart \(\Psi_p(u,s)\) and area density \(q_p\) of TRACE599/772 and the earlier physical insertion theorems TRACE1137/1141. On this chart \(F\) is exactly \((u,s)\mapsto(\lambda_p u,\lambda_p^{-1}s)\) on overlapping chart domains. Fix an asymmetric product box \(U_0=\{|u|<\delta_u,\ |s|<\delta_s\}\) with very small positive fixed widths (one may take \(\delta_s\) much smaller than \(\delta_u\) to retain the fixed local cone). Choose constants \(\lambda_p^{-1}<a_u<b_u<1\), \(\lambda_p^{-1}<a_s<b_s<1\), and the fixed two-sided aperture
\[
 B=\{a_u\delta_u\le|u|\le b_u\delta_u,\quad
          a_s\delta_s\le|s|\le b_s\delta_s\}.
 \tag{3}
\]
Both the unstable successor and stable predecessor leave the respective box by a fixed positive margin. Shrink the box so it, and its one-step margins, lie in the available product chart and the expansivity tolerance. Take a fixed larger small chart box \(U\) containing a neighborhood of \(U_0\) of radius greater than the uniform periodic shadowing error \(C\max(\delta_u,\delta_s)\). This can be done by shrinking the original widths, since the shadowing constant is uniform. All later comparisons of source forecasts use a small enough error for expansivity.

For a geometric primitive source \(\eta\) of period \(d\), denote its pressure-zero stability weight by \(\rho_\eta=\Lambda_\eta^{-1}\), and \(K_B(\eta)\) its number of rooted dates in \(B\). Work with the actual invariant geometric source weights \(d\rho_\eta\), of total \(1+o(1)\) by the true pressure-zero primitive partition. The actual weighted periodic equidistribution theorem and fixed-boundary approximation give
\[
 \sum_{\eta:d} \rho_\eta K_B(\eta)=|B|+o(1).
 \tag{4}
\]
All sums are over genuine least period \(d\); the pressure-zero weight of proper repetitions is exponentially small. These facts apply uniformly because \(d=m-kr\asymp N\) for the fixed \(k\).

Remove every source having any run of \(r\) consecutive dates in \(U\). The weight in the rooted periodic law of a prescribed run is \(O(\lambda_p^{-r})+o(N^{-2})\): exact chart covariance forces the initial unstable label into width \(O(\lambda_p^{-r})\), with stable label in the fixed box. A positive cutoff of the same volume scale and polynomial fixed Hölder norm majorizes this thin rectangle; the actual stability-weighted periodic equidistribution theorem gives the stated uniform bound since \(d\asymp N\). By invariance, the union over \(d\) dates costs \(O(d\lambda_p^{-r})+o(1)\). Choose \(b\) sufficiently large that this is eventually \(<|B|/4\). It follows from (4) that the retained sources contribute at least a fixed positive amount to the weighted aperture count. Since \(0\le K_B/d\le1\), there are constants \(c_0,c_1>0\) and a family \(\mathcal H_d\) of retained true primitive sources satisfying
\[
 K_B(\eta)\ge c_0d\ (\eta\in\mathcal H_d),\qquad
             \sum_{\eta\in\mathcal H_d}\rho_\eta\ge c_1/d .
 \tag{5}
\]
Indeed under the geometric source law proportional to \(d\rho_\eta\), the retained aperture fraction \(1_{\rm retained}K_B/d\) has mean bounded below; on the event that it is smaller than half that lower bound its contribution is at most that half, so the complementary event has probability bounded below. This uses only positive actual pressure-zero source weights, not a joint count assumption.

For each \(\eta\in\mathcal H_d\), let \(\mathcal L_\eta\) be the set of unordered \(k\)-subsets of its aperture visits with every pair of chosen dates at cyclic distance at least \(\ell=\lfloor\kappa_k d\rfloor\), where \(0<\kappa_k<c_0/(8k)\) is fixed. For \(k=1\) the separation condition is empty. Greedily choose the sites: each previously chosen date excludes at most \(2\ell+1\) choices, so each of \(k\) choices has at least \(c_0d/2\) options eventually. Divide the resulting ordered tuple count by \(k!\). The upper bound by all subsets yields
\[
        c_k d^k\le M_\eta:=|\mathcal L_\eta|
                    \le \binom{d}{k}\le d^k .
 \tag{6}
\]
This construction is on geometric sources and subsets of their actual rooted visits, not a count of the \(d\) cyclic representations of the same subset.

## 2. Exact long-run marker and injectivity across geometric sources and site sets

For \(S\in\mathcal L_\eta\), insert \(r\) copies of the fixed point \(p\) immediately before each of the chosen source dates \(x\in S\) in the cyclic reference. Its total period is \(m=d+kr\). Every seam error is small, so the fixed-map periodic shadowing theorem used in TRACE594/599 gives a genuine \(F^m\)-fixed shadow \(Y(\eta,S)\), with uniform small tracking error. Consecutive insertion seams are separated in the source by at least \(\ell\asymp_k d\); therefore each insertion can be compared on both neighboring collars to its isolated two-ended physical splice. The cone argument gives errors exponentially small in \(\ell\) on the inserted segment and on fixed positive fractions of the neighboring collars. Constants are uniform for the fixed \(k\) and \(r=O(\log N)\).

The key extra feature of (3) is an exact observable marker of each insertion's duration in the true shadow. For a chosen source \(x=\Psi_p(u,s)\) the isolated splice begins at \(y=\Psi_p(u/\lambda_p^r,s)\) and ends at \(F^r y=\Psi_p(u,s/\lambda_p^r)\), on its local unstable and stable leaves. All \(r+1\) successive dates from \(y\) through \(F^r y\) lie strictly inside \(U_0\) by the margins in (3) and exact covariance. The immediately preceding date has stable label \(\lambda_p s\) and the immediately following date has unstable label \(\lambda_p u\), so both lie outside \(U_0\) by fixed positive margins. Their coordinates remain in the larger product-chart domain by the original smallness choice. The finite shadow is exponentially close to this splice on the inserted dates and adjacent dates (use the adjacent source collars of length a fixed fraction of \(\ell\)); eventually these in/out inequalities remain exact for the true target. Thus each insertion gives a **maximal sequence of exactly \(r+1\) dates in \(U_0\)**. In the reference, the first \(r\) of those are the inserted fixed-point dates, the last is the first source date following the insertion. This exact run classification is why two-sided margins rather than merely a last-unstable aperture are used.

No other maximal \(U_0\)-run of length at least \(r\) exists. Such a run cannot extend or intersect one of the identified maximal runs, and therefore would consist entirely of reference source dates, consecutively on the source. The tracking error and the inclusion in \(U\) would give \(r\) successive source dates in \(U\), contrary to eligibility. Hence all \(k\) marked runs and the first \(r\) dates in each are intrinsically identifiable in the true target, irrespective of where its period is rooted.

Delete those first \(r\) dates from each run. The remaining \(d\) target dates, in their cyclic order, are uniformly close to the entire true reference source in its cyclic order. This proves both primitivity and injectivity:

* If the target has a proper least period \(e=m/s\) with integer \(s\ge2\), shift by \(e\) preserves the intrinsic run starts and their first-\(r\) deletion set. The retained-date pattern is thus \(s\) repetitions; it has \(d/s\ge1\) retained dates in each \(e\)-period. The corresponding retained target points repeat exactly after the cyclic shift by \(d/s<d\). Their true source forecasts consequently track one another at that shift for every one of the \(d\) dates, within twice the shadowing tolerance. Expansivity makes the source periodic with period \(d/s\), contradicting that it is a primitive period-\(d\) source. Thus \(Y(\eta,S)\) has least period exactly \(m\).
* If two representations with the fixed \(k,r,m\) give the same geometric target, its long runs and deletion set agree intrinsically. After a cyclic alignment of the retained dates, both full period-\(d\) reference sources are close to the same retained target sequence, and hence agree by expansivity. The chosen sites are exactly the first retained dates immediately after the deleted intervals. These dates determine the same unordered set of visits on this recovered geometric source. This yields \(\eta=\eta'\), \(S=S'\) as geometric data. It does not merely identify the target up to multiple rooted descriptions.

We may therefore write the genuine geometric primitive target as \(\gamma(\eta,S)\), with all distinct site sets and sources giving distinct targets. Every selected ordered pair has exactly \(m^2\) possible root choices, as used in (1).

## 3. Exact source phase factor and coherent arc bins

The one-copy physical fixed-point insertion action calculation is that of the adjacent-clock insertion theorem (with its explicit middle-collar comparison), itself the physical prequantum ribbon calculation of TRACE1137/1141. At each isolated insertion it gives the signed rectangle area
\[
 \Delta_r(x)=\pm\int_{u/\lambda_p^r}^u\int_0^s q_p(v,t)\,dt\,dv,
 \qquad x=\Psi_p(u,s).
 \tag{7}
\]
For completeness, applying the true local splice \(y=(u/\lambda_p^r,s)\), transport its \(p\)-to-\(y\) connector by the actual map along the repeated fixed-point dates; the inner ribbons vanish by connection invariance. Unstable connectors on the past source tail and stable connectors on the future source tail telescope, leaving precisely this rectangle. In the multi-insertion cyclic reference all direct seam connector pairs are inverse; its reference holonomy is the single true source holonomy and \(kr\) copies of the true \(p\) holonomy.

Here the \(k\) separated source collars permit this computation simultaneously: choose outer collars of lengths a small fixed fraction of \(\ell\) on each side of each insertion, mutually disjoint, and inner collars with smaller fixed fraction, leaving a proportional buffer. The two-ended cone estimate compares the finite shadow on the inserted segment and inner collars to the isolated splice with error \(O(e^{-c_kd})\); on the remaining reference-source portions the tracking tails are exponentially small. Connection invariance cancels all connector gauge changes on the closed finite trajectory, and all ribbon replacement errors are \(O_k(m e^{-c_kd})\). Thus the action of the *one-copy* source with all \(k\) insertions satisfies
\[
 A_{\gamma(\eta,S)}
       = A_\eta+kr A_p+\sum_{x\in S}\Delta_r(x)
                         +O_k(m e^{-c_kd})\pmod1 .
 \tag{8}
\]
There are no unmatched long source actions in the difference between two such targets of the same source.

For the literal W6 phases use the exact calibrated common per-step phase and ground scalar of TRACE1221 (equations (2)–(3) and §4), and the real smooth angular periodic representative \(I_h\) of `native_true_w6_all_polynomial_intensity_measurements.md` §1 (crediting TRACE629), with fixed Hölder norm \(O(h)\), \(h=(2\pi N)^{-1}\). The ground phase is the product of the calibrated scalar, the true winding/action factor, and this quantum angular correction. The sum of \(I_h\) on each shadow differs from its reference sum \(S_d I_h(\eta)+kr I_h(p)\) by \(O_k(h)\), since the tracking errors have two geometric tails at each insertion. The exact full primitive trace differs from its nonzero ground scalar by relative \(O(.175)^m\). Consequently the full phase of each \(\beta_{\gamma(\eta,S)}\) equals, up to \(o(1)\) uniformly for fixed \(k\), a unit phase depending only on \(\eta,N,k,r\) times
\[
                        e^{\,2\pi iN\sum_{x\in S}\Delta_r(x)} .
 \tag{9}
\]
The exponentially small error in (8) remains negligible after multiplication by \(N\). The source phase factor is the actual physical one, not a phase chosen separately for different targets.

For the magnitude, the actual Hölder unstable logarithm \(\phi\) and summable two-ended tracking tails give \(\log\Lambda_{\gamma}=\log\Lambda_\eta+kr\log\lambda_p+O_k(1)\). The original W6 ground modulus comparison with relative transverse error, uniform at \(m\asymp N\), gives
\[
        |\beta_{\gamma(\eta,S)}|
           \asymp_k \rho_\eta^{1/2}\lambda_p^{-kr/2}.
 \tag{10}
\]
This is the actual half density, including all full monodromy factors through the ground comparison.

For each source separately, partition its site sets into eight bins by the angle in (9), in turns modulo one, using the fixed half-open intervals \([a/8,(a+1)/8)\), \(a=0,\ldots,7\). Denote the classes \(\mathcal L_{\eta,a}\), sizes \(M_{\eta,a}\). For two different site sets in the same class, the angle difference is at most \(\pi/4\) in radians before the uniform \(o(1)\) correction in (9). In particular, eventually
\[
 \operatorname{Re}\big(\beta_{\gamma(\eta,S)}
                      \overline{\beta_{\gamma(\eta,T)}}\big)
       \ge c_k\,\rho_\eta\lambda_p^{-kr},
 \quad S\ne T,\quad S,T\in\mathcal L_{\eta,a}.
 \tag{11}
\]
The corresponding modulus is bounded above by \(C_k\rho_\eta\lambda_p^{-kr}\). This is an actual signed positivity inequality for every selected pair, not a positive stability expectation substituted for unknown signs.

## 4. Selected coherent subtotal and mandatory complementary sign

Define precisely
\[
 \mathcal S_{k,N}=N^{-2}\sum_{m\in I_N} w(m/N)m^2
       \sum_{\eta\in\mathcal H_d}\sum_{a=0}^7
          \sum_{\substack{S,T\in\mathcal L_{\eta,a}\\S\ne T}}
                \beta_{\gamma(\eta,S)}\,\overline{\beta_{\gamma(\eta,T)}} .
 \tag{12}
\]
Both orders are retained, so it is real. Every selected pair is a distinct-geometric-primitive first-lap pair of the native actual period-\(m\) expansion by Section 2; no paired history is overcounted. By Cauchy--Schwarz on the eight cardinalities,
\[
 \sum_{a=0}^7 M_{\eta,a}(M_{\eta,a}-1)
       \ge M_\eta^2/8-M_\eta\ge c_k d^{2k}
\]
eventually, by (6); trivially it is at most \(d^{2k}\). Combine (5), (10)–(11) and the upper bound \(\sum_{\eta:d}\rho_\eta\le C/d\) from positive pressure zero. The selected real signed subtotal before the weighted clock sum is between positive constant multiples of \(d^{2k-1}\lambda_p^{-kr}\) at **every** canonical clock. Since \(\lambda_p^{-r}\asymp N^{-1}\), \(d\asymp N\), \(m^2/N^2\asymp1\), and the nonnegative tent has discrete sum \(\asymp N\), (1) follows.

For the unconditional compensation, the true all-clock signed proper-repeat estimate TRACE1237 bounds the difference of the physical trace and its primitive first-lap sum by \(CNe^{-cm}\), uniformly here. Thus replacing \(|p_m|^2\) by the absolute squared complete primitive first-lap sum costs \(o(1)\) after the canonical normalized sum, using the exact unitary bound \(|p_m|\le N\). The genuine same-geometric primitive squared weight is \(m\sum_{\gamma:m}|\beta_\gamma|^2=1+o(1)\) uniformly on the band (TRACE1249, or the real pressure formula TRACE1221 with \(P_h=O(N^{-2})\)). Therefore the normalized same-geometric contribution tends to the actual diagonal integral \(\int t w(t)\,dt=4\), giving
\[
 J_{2,N}
   =N^{-2}\sum_{m\in I_N}w(m/N)m^2
              \sum_{\substack{\gamma,\gamma':\,\mathrm{least}=m\\
                               \gamma\ne\gamma'}}
                    \beta_\gamma\overline{\beta_{\gamma'}}
   =V_N-4+o(1).
\]
The actual short-clock pressure-prefix band estimate TRACE632 gives the unconditional \(0\le V_N=O(N/\log N)\) on the literal map. Subtract (12). Because \(N/\log N=o(N^k)\) for each fixed positive integer \(k\), (2) follows. This proves a compulsory negative complete remainder with the same leading magnitude as the entire selected positive subtotal; no cancellation or randomness hypothesis was used for the omitted pairs.

## Exact scope and prior distinction

The earlier TRACE1137/1141 insertion-shore construction uses two copies of a source and one short insertion, obtaining signed deletion at the same clock. The one-copy adjacent-clock insertion theorem fixes the insertion length critically and compares neighboring clock phases. Its one-insertion same-source phase-bin companion gives the \(k=1\) version of a positive selected subtotal and negative compensation. Here the two-sided exact long-run marker supplies an injector across *all* geometric source orbits and unordered \(k\)-site selections; the fixed positive-mean aperture pressure and \(k\)-subset count yield the arbitrary fixed polynomial order in the full signed same-clock complement. For each fixed \(k\) the selected pairs are real physical distinct primitives. Nevertheless the total signed complement still has an unresolved fine residual; (2) cannot distinguish \(J_{2,N}\to-4/3\), other finite limits or growing \(J_{2,N}\). The theorem shows that large exact positive and negative cancellations are forced at the original pin, rather than evaluating the final plateau. No growing-\(k\) conclusion is claimed.

