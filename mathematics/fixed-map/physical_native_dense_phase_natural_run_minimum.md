# Alternating signed thresholds for the actual minimum number of broken successor links

**BGS-TRACE-644**. Independently reviewed analytic source.

12 December 2026. **Original fixed-map signed theorem.** The tested property is intrinsic to the labelled binary matrix. There are **no** preselected cuts, minimum gaps, marked wall bits, symbol tests, angular filters, phase choices, external weights or multiplicities. Auxiliary walls arise only to count the Boolean event once.

## 1. Statement

Use the physical \(F\), literal coupling, odd \(N\to\infty,\ m\asymp N\), actual zero-boundary rooted coefficients \(\beta\), and quotient eigenbasis sup norm as in **physical_native_four_switches_intrinsic_cell.md** (A). Put \(\delta=N^{-1/2}\), \(E_{ij}=1_{\{d(F^i x,F^j y)\le\delta\}}\), cyclic dates. For a bijection \(\varrho\) of the dates define
\[
 b(\varrho)=\#\{i:\varrho(i+1)\ne\varrho(i)+1\},\qquad
 b(E)=\min_{\varrho:\ E_{i,\varrho(i)}=1\ \forall i} b(\varrho),
\]
with minimum \(+\infty\) if no perfect matching exists. Define
\[
 T_{\le k}=\sum_{x,y\in{\rm Fix}(F^m)}
             \overline{\beta(x)}\beta(y)\,1_{\{b(E)\le k\}} .
\]
This sum is real by transposition. It is a sum over all ordered rooted pairs, and each pair contributes at most once regardless of how many matchings it has.

For \(k=4j\) or \(4j-1,\ j\ge1\), put \(h=0\) or 1 respectively,
\(d=\lfloor k/2\rfloor,\ p=d-h\), so \(k=2p+3h\) and p is even. Put
\[
 M_{p,h}=\frac{k!}{2^p p!\,3^h h!}
             \int_0^1(1-2t)^p(1-3t+3t^2)^h\,dt .
\]
There is a fixed \(c_0>0\) such that, uniformly in the indicated \(3\le k\le c_0\log m\),
\[
 \boxed{
 T_{\le k}=(1+o(1))\,m\binom mk M_{p,h}
                  (F_2/N)^p(F_3/N^2)^h .
 }\tag{N1}
\]
Here \(F_2,F_3\) are the **physical** local constants defined in §4; at this unit radius
\[
 .02121217325193251235<F_2<.02121217325193251236,\qquad
 -.07813846336531137733<F_3<-.07813846336531137732.
 \tag{N2}
\]
The same formula holds on restricting to distinct primitive orbits; it also holds for \(b(E)=k\) in place of the threshold. Thus at fixed j the \(4j-1\) threshold is strictly negative of order \(m^{2j}\), and the \(4j\) threshold strictly positive of order \(m^{2j+1}\). For example \(T_{\le3}\sim m\binom m3 F_3/N^2\) and \(T_{\le4}\sim m\binom m4(F_2/N)^2\). For the largest allowed thresholds the magnitudes grow like \(\exp(\Theta((\log m)^2))\). In particular the complements \(b(E)>k\) have the **opposite** leading terms for \(k\ge4\), by the full cap \(O(N^2)\). No evaluation of the much smaller full sum or spectral limit is claimed.

The analytic inputs are the real area Gibbs comparison and all-root modulus of **physical_native_two_short_links_absolute_bound.md** (G) §§2–3, the uniform area displacement bound of **displacement_density_trace_bound.md** (D) §1, A §§2,4–7 for the real action, shadow and scalar, **physical_native_many_separated_transpositions.md** (M) §4 for the matching-character argument, and **physical_native_interleaved_winding_threshold.md** §2 for the sharper literal cones. The endpoint action convention is spelled out in [incidence-only obstruction](physical_native_dense_phase_incidence_only_obstruction.md) (O) §2. All uses of Markov coding are for the true physical map at the **area** potential \(-\phi\), with absolute symbolic/geometric boundary discrepancy \(O(e^{-cm})\) for marks of sup norm one. The small positive root measure used in upper estimates is \(e^{-S_m\phi(x)}\), uniformly comparable to \(|\beta(x)|^2\).

## 2. Schedules, short steps and a counting bound

A zero-break bijection is a time translation, so it requires y to be a rotation of x by expansivity. This part costs \(O(m)\) since \(\sum|\beta|^2=O(1)\). For a bijection with \(l>0\) breaks, cut the source at the starts of the l maximal half-open consecutive strings. Write the sorted cyclic starts as \(a_i\), their positive gaps as \(l_i\), and \(c(i)=i+1\) on cut labels. The target order is a single cycle \(\pi c\) where \(\pi\) has **no fixed points**: after the string ending at source cut \(a_j\) the next string starts at source cut \(a_{\pi(j)}\). Fixed points would mean the strings should have been joined. Choose any target start \(b_0\) and then \(b_{\pi(i+1)}=b_i+l_i\bmod m\). Conversely this data gives exactly l breaks. Its only observed test is
\[
 E_{a_i+t,b_i+t}=1\qquad (0\le t<l_i,\ \text{all }i).
 \tag{N3}
\]
The same pair may pass N3 for multiple schedules. Counting them with multiplicity is permitted **only** for absolute upper bounds.

If \(\pi\) has r cycles then \(2r\le l\) and \(r\equiv l\bmod2\), since \({\rm sign}(\pi)=+1\). Among \(l\le k\), the maximum r is d, attained only at \(l=k\) and profile \(2^p3^h\). Indeed if \(k=4j-1\), the possible \(l=2d\) with r=d violates parity. The number of leading permitted \(\pi\) is \(M_{p,h}\). To see this, M §4's averaging proof for a conjugacy class is unchanged: normalized by the class size, the count is
\(\sum_{j'=0}^{k-1}\chi_{j'}(\pi)/(k\binom{k-1}{j'})\) for exterior powers of the augmentation hyperplane. Beta integration and
\[
 \sum_{j'}\chi_{j'}(\pi)t^{j'}=
        (1+t)^{-1}\prod_{\text{cycles }C}(1-(-t)^{|C|})
\]
give the integral displayed in §1. This is valid for the mixed class as well as for pure transpositions. In particular \(M_{p,h}\ge P_d/(C k)\), where \(P_d=(2d)!/(2^d d!)\) is the number of unrestricted pairings of \(2d\) letters, since \(1-3t+3t^2\ge1/4\) and p is even.

Here and below constants are independent of \(k\le c_0\log m\); while proving bounds assume \(k\le\log m\) and choose the smaller \(c_0\) last. For the number of permitted permutations with given l,r, let \(D_0=d-r\) and \(H=l-2r\le 2D_0+h\). Cycles longer than two use at most \(3H\) labels since \(z\le3(z-2)\) for \(z\ge3\). Select and permute these labels, pairing all others, at cost
\[
 \#\{\pi\}_{l,r}\le (k+1)^{C(1+D_0)}P_d
                 \le (k+1)^{C'(1+D_0)}M_{p,h}.
 \tag{N4}
\]
This avoids an uncontrolled factorial comparison between different cycle profiles. Also \(k-l\le 2D_0+h\).

Fix \(J=\lceil A_0\log m\rceil\), with \(A_0\) sufficiently large for the Gibbs and geometric estimates below. We first prove that **all** schedules not of the leading profile, and **all** schedules with at least one gap \(<101J\), are negligible **in absolute sum** compared with N1. Every N3 pair satisfies
\[
 d(x_{a_i},x_{a_{\pi(i)}})\le C\delta
 \tag{N5}
\]
by the last matched date of the incoming string, one Lipschitz step and the first matched date of the outgoing string. This includes single-date strings. For each source and schedule there is at most one target by expansivity. Along every half-open string the sum of the aligned distances is \(O(\delta)\), by the cone estimate on its first and last matched dates. Consequently \(|\beta(x)\beta(y)|\le C e^{-S_m\phi(x)}\) by the Lipschitz unstable potential and G (5), since \(k\delta=o(1)\). This bound needs no separation or symbolic description of y.

### Short gap clusters and their true cost

Let t be the number of short gaps, meaning \(<101J\), and join adjacent source cuts across them. At least one gap is not short, so this gives \(l-t\) clusters of cuts. Observe each whole cluster span padded by J symbols on both ends. These consecutive word blocks are cyclically separated by at least J free symbols. The joint periodic mass of an arbitrary union of such word tuples is at most twice the independent stationary product, up to one \(O(e^{-cm})\) boundary error, by G §3, increasing \(A_0\) if needed. For a tuple actually obeying N5 every stationary extension still satisfies N5 with a larger constant since the cut positions vary by \(O(5^{-J})=o(\delta)\). In the independent product each separate cluster is sampled by one stationary area trajectory; dates *within* that cluster are not made independent.

Make a graph on the clusters by connecting endpoints of the \(\pi\)-edges, retaining loops. Write a for its number of connected components. Call a component repeated if at least one original \(\pi\)-cycle has two of its distinct labels in the same cluster, and let u be the number of such components. Then
\[
 \Pr\{\text{N5 on all pairs}\}
       \le C^l (k+1)^{2u}\ m^{-(l-t-a+u)}
 \tag{N6}
\]
under the independent product, with the fixed enlarged constant. Indeed use a spanning tree in each component. A leaf cluster constrained to its parent at one specified date costs \(C/m\) by area of a ball, and can be integrated out. For a repeated component root that tree at a cluster with the repeated cycle. Along that cycle N5 forces two different dates in the root cluster to be within \(C k\delta\). This necessary root-only condition can be imposed **before** dropping all other non-tree edges. It costs \(C k^2/m\) by D at that nonzero lag; the other roots cost at most 1. This proves N6 without assuming independence along the cycle.

Put \(D_1=r-a+u\). If \(t>0\), \(D_1\ge1\). In fact for each component involving a short gap let \(r_i\) be its number of original cycles. If \(r_i=1\) that component is repeated; otherwise \(r_i-1\ge r_i/2\). Thus at most \(2D_1\) original cycles lie in touched components, and
\[
             t\le 4D_1+H\le4D_1+2D_0+h.
 \tag{N7}
\]
This also holds with zero gaps. These rank losses remain controlled even when all jumps of a long cycle fall inside a single cluster.

For the layout count, label one starting cut, write m as a cyclic composition with l parts and divide by l. The fraction having t or more short gaps is at most \(\binom lt (C lJ/m)^t\): prescribe t parts of sizes \(<101J\), sum over their sizes, and bound the remaining composition count by \(\binom{m-t-1}{l-t-1}\), relative to \(\binom{m-1}{l-1}\). This count is independent of the permutation since the restriction here uses the *number* of short gaps only. Also \(\binom ml/\binom mk\le (2k/m)^{k-l}\). Multiply the layout bound, N4 and N6, allowing m target origins for every layout. The net power of m relative to \(m\binom mk M_{p,h}m^{-(k-d)}\) is
\[
             -(k-l)-t-(l-t-a+u)+(k-d)=-(D_0+D_1).
\]
To compare with the true proposed magnitude in N1, allow another \(C^k\) using N2 and the fixed band. Thus for each l,r,t and value of \(D_1\) the relative upper bound is
\[
 C^k (k+J+1)^{C'(1+D_0+D_1)}m^{-(D_0+D_1)} ,
 \tag{N8}
\]
by N7. For layouts with the given \(D_1\) use N6 uniformly and the larger count for t short gaps, without any implicit independence between the graph and the layout. All absolute coding errors over all schedules remain exponentially negligible: there are \(\exp(O((\log m)^2))\) schedules at most. In the exceptional cases \(D_0+D_1\ge1\), so summing N8 over at most \((k+1)^4\) choices tends to zero on taking \(c_0\) sufficiently small. The key point is that the polylogarithmic losses carry the *defect count*, not k, in their exponent except for a fixed exponential \(C^k\).

## 3. Count every remaining pair only once

Call a source good when no two distinct offsets remain within a fixed small cone tolerance for J consecutive dates. For each leading schedule with gaps \(\ge100J\), its N3 mass on bad sources is bounded by
\[
 C^k m^{-(k-d)}\ m^6 5^{-J}+O(m^2 e^{-cm}).
 \tag{N9}
\]
Indeed a violation forces two distinct midpoint dates to have distance \(\le C5^{-J/2}\). Enclose both by centered radius-J words. If they leave fewer than J free symbols between them on one side, merge along the short direction to a word of length at most \(6J+3\) and use D at the nonzero lag; otherwise use independent area for the two separated words. Either costs \(O(5^{-J})\) with the representative error absorbed. Delete the cut cycles whose radius-J cut blocks meet, or lie within fewer than J free symbols of, the new interval(s). At most two cycles are lost by the spacing, each of length two or three. On each remaining cycle use independent stationary cut words, enlarged N5, and its tree bound \(C^{|C|}m^{-(|C|-1)}\); the cost of the deletion is at most \(C m^4\). Apply G's relative cyclic comparison to all surviving intervals, and sum over at most \(m^2\) date pairs. This proves N9. After summing schedules it is negligible relative to N1 by \(A_0\) large and \(c_0\) small. A good source is primitive and the target cannot be a rotation of it, since neighboring offsets are different on long arcs. For each schedule the source-to-target map on accepted roots is injective by reversing the fixed alignment and applying expansivity. Imprimitive targets therefore cost \(O(m\lambda^{m/2}5^{-m})\) per schedule, using \(|{\rm Fix}F^j|\le C\lambda^j\) and \(e^{-S_m\phi}\le5^{-m}\).

For a leading schedule with all gaps \(\ge100J\) define a **canonical description** to require N3 and, on every cycle of \(\pi\), at least one miss at the first extra incoming date:
\[
       \text{some }i\text{ of the cycle satisfies }
                    E_{a_i,b_{\pi(i)}}=0 .
 \tag{N10}
\]
We use canonical descriptions only in the proof. Every N3 description with gaps \(\ge101J\) on a good source yields such a canonical description. Namely, for a cycle, shift all its source starts and corresponding target starts forward by the largest number of extra dates for which **every** incoming extension keeps hitting. This number is less than J: otherwise the new incoming and the old outgoing offsets would coincide within \(2\delta\) along J dates, although different. The shifts in a cycle must be common to its cuts so that each outgoing start is also the new end of the incoming source string at the paired join. Shifts from different cycles can be made simultaneously. Each string loses only an initial matched part and gains only an allowed incoming extension at the far end. The gaps remain \(\ge100J\); at least one endpoint of each cycle now fails the first-extra-date test. Sorting the displaced starts merely relabels the schedule.

Two canonical descriptions of one ordered pair with good source and gaps \(\ge100J\) must coincide. Compare them in target time: any common J-run forces equal source offsets by goodness. Each join has a join of the other description within J or both its adjacent offsets would agree with one another. This works in both directions, giving an ordered bijection of joins. Corresponding incoming and outgoing offsets agree by comparing the long common interiors. Write \(d_i\), \(|d_i|\le J\), for the slide of the corresponding target join at the start of arc i. Its outgoing source cut is \(a_i+d_i\), so these are all the other source cuts. At the join outgoing to \(\pi(i)\), its incoming source end is \(a_i+d_{\pi(i)}\) by the incoming offset. The only other cut within J of \(a_i\) is \(a_i+d_i\), hence \(d_{\pi(i)}=d_i\), and the cycle incidence is identified. Any nonzero common slide on a cycle contradicts N10 for the earlier description: its missing first extra date lies in the later description's matched incoming continuation with identical offset. Thus every slide is zero, proving uniqueness.

Consequently the Boolean union of all layouts through k agrees with the disjoint sum of canonical leading descriptions with gaps \(\ge100J\) on good sources, up to subsets of the exceptional contributions bounded in §§2–3 and rotations. One need not identify or choose among descriptions of pairs that also have shorter alternatives. A pair with minimal count \(<k\) itself lies in the exceptional or rotation union, so the same calculation applies to the exact-k event. This reasoning compares **absolute** masses of discarded sets to the proposed signed leading size before using a complex asymptotic.

## 4. The actual local constants

Write \(e^u_a,e^s_a\) for the invariant unstable and stable vectors of **unit adapted sup norm** with the signs chosen for positive area. This differs from A's normalized stable vector by its positive normalization. Put
\[
 c_a=(dq\wedge dp)(e^u_a,e^s_a),\quad
 q_a=\|DF^{-1}(a)e^u_a\|_*^{-1},\quad A_a=2\pi c_a .
\]
The dominant components can be fixed at unit magnitude. The literal derivative bounds give \(q_a\in[\lambda-10^{-70},\lambda+10^{-70}]\) by applying the forward expansion at \(F^{-1}a\), and \(c_a=2\sqrt2(1+\epsilon_a)\), \(|\epsilon_a|\le10^{-136}\), by the invariant slope cones of width \(10^{-68}\). The underlying eigenbasis has determinant of magnitude \(2\sqrt2\). All estimates are uniform in a.

For a cycle of length \(z=2\) or 3, enumerate its cut positions \(w_i\) in the \(\pi\) direction, \(w_z=a\). Work with **affine** coordinates
\[
 w_i=a+\delta(u_i e^u_a+v_i e^s_a),\qquad u_z=v_z=0,\quad i\bmod z.
\]
For a bounded group of positions as in N5 the small lifts exist with both coordinates uniformly bounded since the cycle has at most three elements. Lebesgue area for each other position has Jacobian \(c_a\delta^2\). Define
\[
 D_z(q)=\big\{1<\max_i|u_{i+1}-u_i|\le q,\quad
                  \max_i|v_{i+1}-v_i|\le1\big\},\qquad
 Q_z=\sum_i u_{i+1}(v_{i+1}-v_i).
\]
With normalized physical area da, the constants are
\[
 F_z=\int c_a^{z-1}\!\int_{D_z(q_a)}
                   e^{-i A_a Q_z}\,du\,dv\,da .
 \tag{N11}
\]
Here the free coordinates are \(1,\ldots,z-1\). The sign convention is for \(\overline{\beta(x)}\beta(y)\); reversing the global sign of \(Q_z\) gives the same real constants by reflecting v.

We justify the cell and phase for **all** leading layouts. On N5 with any fixed sufficiently large enlargement, the ordered source strings have a unique nearby periodic shadow by A §5's cyclic contraction; every accepted y must equal it by expansivity. For the jump \(w_i\to w_{i+1}\), the isolated shadow at the central date is the local bracket
\(R_i=W^u(w_i)\cap W^s(w_{i+1})\).
By the invariant Lipschitz frames and transverse leaves,
\[
 R_i=a+\delta(u_{i+1}e^u_a+v_i e^s_a)+O(\delta^2).
\]
This follows by integrating the two tangent directions on length-\(O(\delta)\) leaf arcs and solving in the fixed transverse frame. The finite shadow there and one step earlier differ from the isolated one by \(O(5^{-J})\) by A (16), since both follow the same two strings within \(O(\delta)\) for at least \(2J\) dates in either direction. The unpadded hit test is exactly its first and last date on each arc: all intermediate distances stay small by shadowing, then the cone estimate bounds them by the larger endpoint. At this switch these two endpoint comparisons are to **the incoming prediction at date \(-1\)** and the outgoing prediction at date zero. Their distances for the isolated shadow are respectively
\[
 \delta\,|u_{i+1}-u_i|/q_a+O(\delta^2),\qquad
 \delta\,|v_{i+1}-v_i|+O(\delta^2).
\]
The incoming first-extra-date distance is
\(\delta |u_{i+1}-u_i|+O(\delta^2)\).
These formulas come from the affine expansion and the smooth local inverse F. Thus N3 and N10 give exactly \(D_z(q_a)\) up to \(O(\delta)\) strips in scaled test values. Conversely all interior choices away from those strips give the desired finite N3 and N10 by the same shadow comparison. The bounded interior and all wall neighborhoods imply a fixed enlarged N5; one may work on that coarse domain, with no artificial side cutoff intersecting the predicted cells.

The phase for a cycle is the oriented area of the **closed polygon of leaf arcs**
\[
 w_1\to R_1\to w_2\to R_2\to\cdots\to w_z\to R_z\to w_1 .
\]
In particular we do not cancel the non-opposite direct chords at a triple. For detail, in the prequantum action convention of O §2 the edge difference equals its endpoint path changes plus the smooth small ribbon. Along each aligned edge use the short path from reference to shadow at its start, and the short path from the advanced reference to the next shadow at the end. Sum the map-edge differences, retaining both predictions at a switch. Unswitched endpoint paths telescope; at a switch the difference of the incoming and outgoing endpoint paths is the path from \(w_i\) to the shadow and back to \(w_{i+1}\). These paths concatenate in \(\pi\)-cycle order. The deck changes cancel since each reference cut is used once positively and once negatively, and each cycle is in a small common lift by N5. The prequantum edge law here is the one obtained after cancellation of the odd half-term against the comb sign, not a change of physical boundary condition.

Replace the finite orbit near each switch by the isolated bracket shadow. In the \(J\)-collars the error on the smooth ribbons and the endpoint paths in a common lift is \(O(m^{C}5^{-J})\) in scaled angle by the two-cone estimate; outside, the geometric tracking tails give the same bound by A §5. Increasing \(A_0\) makes it \(O(m^{-10})\). In the isolated ribbon replace the negative-date tracking paths by unstable segments, and nonnegative paths by stable segments, retaining both endpoint predictions. The change of an endpoint path is compensated by its signed area change in the adjacent ribbons, since F preserves the area between two paths with the same ends; the remote endpoints vanish by geometric tracking. On each unchanged side the image leaf segments now equal the next leaf segments. Only the oriented endpoint paths above remain, along the two respective leaves. This is the proof of A §2 with the closed polygon in place of its two-jump rectangle. Since \(d(p\,dq)=-dq\wedge dp\), replacing all sides by the affine stair polygon gives action
\(-c_a\delta^2 Q_z+O(\delta^3)\); the side errors cost area \(O(\delta\cdot\delta^2)\) each by the Lipschitz tangent bounds. This formula uses algebraic area and does not require polygon simplicity.

In the actual scalar A (12), the angle from the full \(\theta_h\) sums changes by \(O(k\log m/N+m^{-10})\) by using its sup bound in the \(O(\log m)\) dates near each join and its uniform half-Hölder bound on the geometric tails. The modulus ratio differs from 1 by \(O(k\delta+N^{-1})\) by the Lipschitz \(\phi\) estimate along the aligned strings and G (5). Because \(N\delta^3=\delta\), this proves the pointwise approximation with absolute error \(O(k\delta)\) times \(e^{-S_m\phi(x)}\), on the enlarged coarse domain:
\[
 \overline{\beta(x)}\beta(y)=e^{-S_m\phi(x)}
 \left[\prod_{\text{cycles }C} e^{-i A_{a(C)}Q_{|C|}}+O(k\delta)\right].
 \tag{N12}
\]
Only a polynomially small relative-to-positive error is used, which is sufficient **because** \(k\le c_0\log m\).

For the hard integration, take radius-J words at the cuts. Their physical diameters are \(O(5^{-J})\). Each affine scaled test and scaled phase oscillates by \(O(m^{-10})\) on the enlarged domain with \(A_0\) sufficiently large, since the frames and \(q_a\) are Lipschitz and the scaling is polynomial. Each cycle's scaled domain is bounded; strips of width \(C\delta\) along the finitely many nonconstant affine difference walls have conditional volume \(O(\delta)\) uniformly at fixed a. Apply G's positive cyclic estimate to all enlarged atom tuples. Their mass is at most \(C^k m^{-(k-d)}\), up to \(O(e^{-cm})\); tuples touching any wall strip cost at most \(C^k k\delta\,m^{-(k-d)}\) by summation over the affected cycle, again with the exponentially small boundary correction. On the other tuples use N12 and charge the signed atom discrepancy by the positive mass times the multiplicative error \(O(m^{-10})\) from G. Under the independent area draws the z-cycles factor exactly and give \(N^{-(z-1)}F_z\) by the affine Jacobian. Thus before the negligible exclusions, the signed canonical mass of **one** leading separated schedule is
\[
        (F_2/N)^p(F_3/N^2)^h+
 O(C^k k\delta\,m^{-(k-d)}+e^{-cm}).
 \tag{N13}
\]
It is unnecessary to replace finite-h laws to exponential precision or assume conditional independence in the physical periodic sum.

## 5. Kernels, signs and completion

Set \({\rm Si}(x)=\int_0^x\sin t\,dt/t\) and
\[
 D(t)=\int_0^1\frac{\cos(t(1-w))-\cos t}{w}\,dw,\qquad
 J_3(x)=\int_0^x D(t)\frac{dt}{t}.
\]
Then
\[
 \begin{split}
 F_2&=\frac{2}{\pi}\int\big[{\rm Si}(q_aA_a)-{\rm Si}(A_a)\big]\,da,\\
 F_3&=\frac{6}{\pi^2}\int\big[J_3(q_aA_a)-J_3(A_a)\big]\,da .
 \end{split}\tag{N14}
\]
For the first formula integrate the rectangle \(1<|u|\le q_a,\ |v|\le1\). For the second put \((r_1,r_2)=(u_1-u_2,u_2)\). The phase bilinear form becomes \(r_1v_1+r_2v_2\), the r-domain is the shell between radii 1 and \(q_a\) of \(\max(|r_1|,|r_2|,|r_1+r_2|)\), and the v-domain is \(|v_1|,|v_2|,|v_1-v_2|\le1\). The six sectors of the r-shell give identical integrals by \((r_1,r_2)\mapsto(-r_2,r_1+r_2)\) and the inverse transpose on v. In the positive sector write \(r=(s(1-z),sz),\ 1<s\le q_a,\ 0\le z\le1\). At \(t=A_a s\), the z and v integral of the cosine is \(4D(t)/t^2\): set \(w=v_2-v_1,\ y=(v_1+v_2)/2\), with \(|w|\le1, |y|\le1-|w|/2\), and integrate first in z and y. The remaining integral is
\(8t^{-2}\int_0^1\sin(t(1-w/2))\sin(tw/2)\,dw/w\).
Multiplying by \(6c_a^2 s\,ds\) gives N14.

For reproducible directed bounds use `replay_native_natural_run_physical_unit_sign.py`. Expanding the integral for D gives
\[
 J_3(x)=\sum_{n\ge1}
        \frac{(-1)^{n+1} H_{2n}x^{2n}}{(2n)(2n)!},
 \qquad H_j=\sum_{i=1}^j 1/i .
\]
Both \({\rm Si}\) and \(J_3\) have derivative of modulus at most 1, the latter by \(|\cos(t(1-w))-\cos t|\le tw\). The script bounds \(\pi\) by Machin alternating arctangent intervals and \(\sqrt2\) by integer square root, evaluating the two series at rational endpoints within \(10^{-55}\) of all physical \(A_a,q_aA_a\) including the above literal perturbation margins. For \(0\le x\le104\) the alternating tails through degree 512 are smaller than \(104^{513}/513!<10^{-120}\), by the decreasing terms and \(H_j/j\le1\). Fixed-point outward recurrences at denominator \(10^{150}\) give N2. This is a literal bound on the integrated physical constants, not a replacement of the map by the bare one.

The number of separated leading schedules is
\((1+O(k^2J/m))\,m\binom mk M_{p,h}\) by the same composition bound as in §2. Multiply N13 by that count and use N8 and N9. The local relative error is \(\le C^k k/\sqrt m\), tending to zero after decreasing the fixed \(c_0\); the other relative errors tend to zero by those bounds. This proves N1 and its exact-k and primitive variants. The leading magnitude is bounded below by \(m^{d+1}\exp[-O(k\log(k+1))]\), directly from the count and N2. The zero-break contribution \(O(m)\) is therefore negligible, and the full \(O(N^2)\) cap is negligible for \(k\ge4\). For that cap, the zero-character identity gives \(|\sum\beta|\le N\). The sum of absolute weights of imprimitive roots is \(O(1)\): for a period dividing a proper divisor \(j\mid m\), G (5) bounds the absolute weights by \(C e^{-S_j\phi}5^{-(m/j-2)j/2}\); the \(e^{-S_j\phi}\) partition sums are bounded uniformly by the area pressure, and only \(j=m/2\) lacks exponential decay. Removing identical primitive orbits costs \(O(m)\) by Cauchy–Schwarz on each orbit. This proves the complementary asymptotic also on ordered distinct primitive pairs.
