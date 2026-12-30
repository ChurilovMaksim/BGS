# Weighted three-copy geometric adjacency and exact sewn two-alignment overlap

Use the original literal physical map \(F\), \(U_N\), \(\tau=10^{-80}\), zero characteristic, \(N=41^n\). This result uses a fixed fine Gevrey partition of unity \(\{\chi_i\}\), its actual coherent effects \(A_i\), and the symmetric geometric adjacency relation \(i\sim j\) from the geometric-adjacency scalar-survival theorem. In particular every adjacent support pair lies in a fixed sufficiently small physical chord tube, whereas overlapping supports are always adjacent. No entropy-overlap count of the form \(4^r\) is used. The result is a genuinely **three-copy** suppression but its exact sewn application is a pair trace on two original periodic orbits, with two disjoint marked windows on the second orbit.

Fix \(0<A<B<\infty\). For any prescribed \(D>0\), there exists a fixed \(C_D\) such that at \(r=\lceil C_D\log N\rceil\), the actual complete three-copy adjacency monitor
\[
  \mathcal B_3(r)=
   \sum_{\substack{u,v,w\in\mathcal A^r\\
                    u_j\sim v_j,\ u_j\sim w_j\ (1\le j\le r)}}
      B_u\otimes\bar B_v\otimes\bar B_w,\qquad
  B_u=A_{u_r}U_N\cdots A_{u_1}U_N
\]
obeys \(\|\mathcal B_3(r)\|_1=O_D(N^{-D})\); in fact the triangle sum of the products of the three individual nuclear norms has the same bound. The original unchanged TRACE-765 three-copy lift of this operator has the same arbitrary-power nuclear suppression at a possibly larger fixed logarithmic run duration.

The same weighted estimate holds when the first shore uses the **refined partition** \(\{\chi_i\chi_{i'}:(i,i')\in\mathcal A^2\}\) and its actual coherent effects, with relation \(i\sim j,\ i'\sim k\) at each date; the other two shores use the original partition. This family also sums exactly to one and has local supports. The weighted proof below applies to either case (indeed three fixed local partitions of unity and any relation enforcing the same pairwise geometric closeness to the first shore).

Let \(K_r(y,z)\) be the true smooth pair adjacency selector, the product over \(r\) dates of \(\sum_{i\sim j}\chi_i(F^\ell y)\chi_j(F^\ell z)\), and let \(\beta_{m,y}(N)\) be the original explicit corrected rooted weight. Define the **shared-first-label** intersection
\[
 J_r(y,z;d)=\prod_{\ell=0}^{r-1}
       \sum_{i\sim j,\ i\sim k}\chi_i(F^\ell y)\chi_j(F^\ell z)
                                             \chi_k(F^{\ell+d}z).
\]
The two selectors \(J_r(y,z;d)\) and \(K_r(y,z)K_r(y,F^d z)\) are generally **different**: the former uses one common first-orbit label at each date, the latter two independently summed labels. The refined first-shore partition is exactly what represents the latter. Uniformly at \(AN\le m,n\le BN\) and integer relative displacement \(r\le d\le n-r\), for either selector \(R\) among these two,
\[
 \boxed{\quad
 \sum_{F^m y=y,\ F^n z=z}\beta_{m,y}(N)\overline{\beta_{n,z}(N)}
           R(y,z;d)=O_D(N^{-D}).
 \quad}                                                        \tag{1}
\]
The shared-label version is exactly the two-event intersection if labels are sampled once at each cyclic date of each orbit and both alignments use that same labeling. The two windows of the second orbit are disjoint; the second orbit is counted **once**, not as two independent replicas. This is a true multiple-relative-alignment signed intersection estimate at logarithmic, rather than proportional, duration. Arbitrary relative-shift unions, particularly overlapping windows and exponential inclusion-exclusion, are not asserted.

## 1. Weighted local-block version of the audited moving nuclear proof

Write \(\Lambda_*=5.5\), \(s_*=\Lambda_*^{-1/2}\), and \(h_{\rm top}=\log\lambda_{\rm bare}\), \(\lambda_{\rm bare}=3+2\sqrt2\) by the actual structural conjugacy. The audited full-language moving nuclear proof (the construction of its common-phase correction kernels, joint derivative bounds, and arbitrary fixed WKB order) applies to every actual local aperture word of length between the critical duration and any fixed multiple of \(\log N\).

Here we retain the following weighted refinement of that proof. Fix any integer \(q\ge1\) independent of \(N\). For a length-\(q\) local word \(v\) from any fixed shore partition in the theorem, write its aperture functions as \(\chi_{v_j}\) (including products on the refined shore when used), and put
\[
 w_v=\sup_{z\in\mathbb T^2}\prod_{\ell=0}^{q-1}\chi_{v_{\ell+1}}(F^\ell z),
 \qquad \widehat w_v=w_v+\epsilon_q>0
\]
with a fixed positive cushion \(\epsilon_q\) to be chosen after \(q\). If the convention places the first aperture after its associated step, shift the common initial position by \(F\); the supremum is unchanged. For a length-\(r\) word \(u\) split it into disjoint complete \(q\)-blocks \(v_b\) and remainder \(<q\). Then, at \(r\ge\lceil\log_{\Lambda_*}N\rceil+b_0\) and \(r\le C_0\log N\), for arbitrary fixed WKB order \(L\),
\[
 \|B_u\|_1\le C_{q,L}(1+r)^{C_{q,L}}\sqrt N\,s_*^{r-1}
                           \prod_b\widehat w_{v_b}
                      + C_L(1+r)N^{-L}.                      \tag{2}
\]
The constants can depend on the chosen fixed cushion and block length.

Here are the additional details of the weighted refinement. In the actual moving nuclear proof's graph transport, the principal operator of a complete block multiplies by the product of its \(q\) aperture factors along an actual trajectory, times the transported half-density, then composes the inverse position map. Its principal multiplier therefore has sup norm at most \(s_*^q w_v\), except for the first block where the harmless first-step factor replaces \(s_*^q\) by \(C s_*^{q-1}\). This uses the same uniform horizontal expansion bound after the first step as the audited proof, not an absolute Jacobian of the full map on arbitrary coordinates. The actual trajectory determining each aperture product is the same graph characteristic of that proof, with its deck recentering; the periodic torus supremum bounds it independently of that recentering.

Group the finite triangular WKB transport recurrence into blocks of \(q\) steps. Every retained positive-order block coefficient is a finite sum of differential compositions of the original transport coefficients, with uniformly bounded joint endpoint derivatives at all fixed orders by the audited graph transform. Divide each entire retained block recurrence by its scalar \(\widehat w_v\). Since there are only finitely many possible blocks and \(\widehat w_v\ge\epsilon_q>0\), all the normalized positive-order coefficient bounds are still fixed constants. The normalized principal multiplier has sup at most \(s_*^q\) after the first block. Its fixed differentiated coefficient bounds cost fixed \(q,\epsilon_q\)-dependent constants times \(s_*^q\); the inverse-position graph maps and their mixed parameter derivatives compose with the same uniform bounds as in the original proof. The product rule therefore bounds differentiated normalized leading products by \(C_d(1+r)^{C_d}s_*^{r-1}\): only a fixed number of factors are differentiated, while every undifferentiated factor keeps the strict \(s_*^q\) sup. In the normalized triangular recurrence, an order-\(\ell\) retained correction uses at most \(\ell\) positive-order insertions on top of that leading transport. Their constants and possible fixed powers \(s_*^{-q}\) are harmless, and the number of placements is polynomial in \(r\) for each fixed \(\ell\). Thus every terminal retained coefficient, with its fixed joint derivatives, has bound
\[
 C_{d,q,L}(1+r)^{C_{d,q,L}}s_*^{r-1}\prod_b\widehat w_{v_b}
\]
after restoring the block weights. A final incomplete block of length \(<q\) is absorbed into the fixed constants. No product of all inverse cushions is put into the sampled error: the finite remainder is the original unnormalized recurrence's remainder, and the division above was solely an algebraic estimate of its retained coefficients. The original uniform actual-step error estimate at order \(L+1\), telescoped through the true contracting coherent marks, remains \(O((1+r)h^{L+1})\) per momentum beam.

At these durations the common mixed residual phase, after independent endpoint phase removal, has bounded fixed derivatives exactly as in the moving nuclear proof. The retained joint kernel therefore has absolutely summable ordinary Fourier coefficients with the preceding weighted amplitude estimate; a rank-one endpoint Fourier character has nuclear norm \(N\) in the sampled kernel with amplitude prefactor \(N^{-1/2}\). The original nuclear remainder costs at most \(N\) times its uniform column remainder. This proves (2). For words with no true support-closure trajectory the retained kernels are zero, as in the audited original construction. All expansion and derivative orders are fixed after \(q\) and \(C_0\); none grows with \(N\).

## 2. Weighted triple block pressure: no per-date overlap entropy

Put \(\mathcal R_q\) for the chosen compatibility relation on length-\(q\) triples, the common-first-label relation or the refined first-shore relation above. Fix any small \(\delta_{\rm ent}>0\). We claim, for a sufficiently large fixed \(q\) and then sufficiently small fixed \(\epsilon_q>0\), that
\[
       \sum_{(u,v,w)\in\mathcal R_q}
                        \widehat w_u\widehat w_v\widehat w_w
               \le \exp\big(q(h_{\rm top}+\delta_{\rm ent})\big).     \tag{3}
\]
To prove it first omit the cushions. If one of the weights vanishes the triple contributes zero. Otherwise choose a maximizing actual trajectory for each of the three finite products. They may be chosen independently since the triple weight is the product of the three separate suprema. All three products are positive at their maximizing points, so at every one of the \(q\) marked dates the second and third trajectory have small physical distance from the first by the exact adjacency support condition.

Uniform hyperbolicity then forces the distances at interior dates to be exponentially small in their distance from the block endpoints. One may use the explicit structural-conjugacy estimate already proved in the geometric-adjacency theorem: the ordinary centered linear differences obey the no-wrap recursion and their stable/unstable components decay from the two ends; the inverse conjugacy is Hölder. Thus for any prescribed fixed small \(s>0\), there is a fixed \(l=l(s)\) independent of \(q\) so at \(l\le j<q-l\) both trajectories are within \(s\) of the first. Choose \(s\) so small that, for each of the three fixed shore partitions,
\[
                     \sum_a \sup_{\operatorname{dist}(x,z)\le2s}
                                      \chi_a(x)\le 1+\eta_0
\]
uniformly \(z\), with \(\eta_0>0\) chosen much smaller than \(\delta_{\rm ent}\). This is possible by the fixed finite continuous partitions and exact sums 1. Write \(A_*\) for the maximum of the three fixed alphabet sizes. The loss of four overlap choices per date never appears.

Use an \(s\)-Bowen spanning family of first-orbit \(q\)-segments of cardinal at most \(e^{q(h_{\rm top}+\eta_0)}\) for all sufficiently large fixed \(q\), by the definition of actual topological entropy. Assign each maximizing triple to one such representative of its first orbit. In all but the first and last \(l\) dates, the three maximizing locations are within \(2s\) of that representative. For each representative, upper bound each interior factor of the three weights by the corresponding local symbol supremum about it, and bound the boundary factors by one. Summing over all possible triples assigned to that representative, even dropping their label restrictions, gives at most
\[
                  A_*^{6l}(1+\eta_0)^{3q}.
\]
After summing spanning representatives, choosing \(q\) large enough to absorb the fixed boundary factor, and \(\eta_0\) small enough relative to \(\delta_{\rm ent}\), the original weighted sum is bounded by \(\exp(q(h_{\rm top}+\delta_{\rm ent}/2))\). The finite sum is continuous in the cushion, so increasing all weights by sufficiently small fixed \(\epsilon_q>0\) gives (3). Neither the cushion nor \(q\) depends on \(N\) or any long word.

Now take \(\delta_{\rm ent}\) so that \(g=\frac32\log\Lambda_*-h_{\rm top}-\delta_{\rm ent}>0\) (the raw difference is greater than .79). Apply (2) to each of the three words and split the full length-\(r\) relation into independent upper counts of its complete \(q\)-blocks and a bounded remainder. Their total leading product estimate is at most
\[
            C(1+r)^C N^{3/2}e^{-g r}.
\]
The arbitrary-power WKB error can be paid absolutely: the number of triple words is at most \(A_*^{3r}\le N^{3C_0\log A_*}\), a fixed polynomial on the chosen logarithmic corridor, and the other factors are polynomially bounded (or bounded using the exact contractions). Choose the finite retained order \(L\) sufficiently large afterward. Taking \(r=C_D\log N+O(1)\) with \(C_D\) sufficiently large proves
\[
 \sum_{(u,v,w)\in\mathcal R_r}
               \|B_u\|_1\|B_v\|_1\|B_w\|_1=O_D(N^{-D}).       \tag{4}
\]
This is a strict entropy-pressure gap for the actual three local trajectories, with weights retained rather than a crude overlap cardinality.

## 3. Transfer of the entire three-copy monitor to the original unchanged lift

For each shore \(l=1,2,3\) put \(T_i^{(l)}=M_{\chi_{i,N}^{(l)}}E_N\), the original base-identity uncorrected mark of its own fixed partition, with Gevrey truncation \(|d|_\infty\le N^2\), and
\[
 T_3=\sum_{(i,j,k)\in\mathcal R_1}T_i^{(1)}\otimes\bar T_j^{(2)}\otimes\bar T_k^{(3)} .
\]
This is a nuclear operator on the triple original packet space, with one-step nuclear norm \(O(N^3)\). In the physical triple Hilbert space the exact guiding mask \(\sum_{(i,j,k)\in\mathcal R_1}A_i^{(1)}\otimes\bar A_j^{(2)}\otimes\bar A_k^{(3)}\) is positive and at most the identity, because the partition sum is exactly one. The truncated ordinary Weyl guiding mask differs by \(O(h)\), \(h=1/N\), in the fixed smooth comparison. The degree-zero lifted operator factors as this common guiding matrix times the common zero-degree triple unmarked step, so the fixed tiny literal bare perturbation is not amplified by an alphabet cardinal estimate.

Use exactly the original degree-one real packet Taylor comparison, fixed complex disk Cauchy argument and adapted vacuum norm from the uncorrected smooth-run theorem. They transfer to this finite triple marked sum: the bare vacuum complement in the triple has norm at most .3, degree-zero guiding norm is at most \(1+O(h)\), and the uniform polynomial coefficient bounds give adapted polynomial and actual operator norms at most \(1+\gamma\) on a fixed disk, with \(\gamma\) chosen small fixed (e.g. .001). Let \(\Pi_3\) be the product of the three original unmarked outer projectors (conjugated on the two conjugate copies), and \(Q_3'=I-\Pi_3\). The complement compressed step has norm \(\|Q_3'T_3Q_3'\|\le .4\) by the same direct perturbation from the bare complement. For each fixed \(s\), the outer coefficient-zero vacuum identity for arbitrary central Fourier words holds separately on all three copies, and total first degree vanishes by simultaneous transverse parity. Uniform product/Cauchy on the fixed complex disk, and telescoping the actual one-step errors, therefore give, under the original uniformly conditioned triple outer identification,
\[
 \left\|\Phi_3\Pi_3 T_3^s\Pi_3\Phi_3^{-1}
                       -\mathcal B_3(s)\right\|
             \le C(1+s)h(1+\gamma)^s                         \tag{5}
\]
for logarithmic \(s\), with superpolynomial finite truncation error and \(O(h s)\) AW/Weyl physical comparison absorbed. This is an outer **operator** estimate; it is not multiplied by the dimension \(N^3\).

Choose a fixed \(t_N=C_*\log N+O(1)\) long enough that the physical norm in (4) is \(O(N^{-1})\) through \(t_N\le s\le3t_N+2\), using for example an entropy margin \(g>.6\) and \(C_*>5\) fixed. Choose the coefficient disk with \(\gamma\) small fixed so \(h(1+3t_N)(1+\gamma)^{3t_N+2}=o(N^{-1/2})\); the tiny fixed literal perturbation leaves ample room. Then the outer compressions in that interval have norm \(O(N^{-1/2})\). Use the exact first/last crossing formulas of the original marked power proof: after \(s=3t_N+2\) steps each term has either one outer interval of length at least \(t_N\) or a complementary interval of that length. The first is \(O(N^{-1/2})\); the second is suppressed by \(.4^{t_N}\) with at most polynomial-in-\(N\) factor \((1+\gamma)^{3t_N+2}\). The \(O(t_N^2)\) terms therefore give a full triple lifted block norm \(O(N^{-c})\) for a fixed \(c>0\). Iterate actual blocks, bounding residual shorter powers by \((1+\gamma)^{3t_N+2}\): for any prescribed \(D\) a sufficiently large fixed logarithmic duration \(r\) gives \(\|T_3^{r-1}\|=O(N^{-D-3})\). One nuclear step \(\|T_3\|_1=O(N^3)\) proves \(\|T_3^r\|_1=O(N^{-D})\). This argument never invokes degree-two marked corrections or pays an \(N^3h\) dimension error.

## 4. Exact two-window sewing to a single second orbit

First observe the finite physical identity; the same algebra applies to the actual trace-class lift. If \(\mathfrak S_{23}\) swaps the two equal conjugate spaces, then for matrices \(X,Y,Z\) (or trace-class products with bounded returns)
\[
 \operatorname{Tr}\big[(X\otimes Y\otimes Z)(I\otimes\mathfrak S_{23})\big]
                              =\operatorname{Tr}X\ \operatorname{Tr}(YZ).
\]
This is an index contraction, not a random replica average. The swap remains unitary also on identical equivalent adapted Hilbert factors.

Expand the triple monitor for \(r\) dates. A word triple \(u,v,w\) in the relation contributes \(T_u\otimes\bar T_v\otimes\bar T_w\), with \(T_u=T_{u_r}\cdots T_{u_1}\) and likewise. At disjoint second-clock windows \(r\le d\le n-r\), insert the return
\[
   \left(E_N^{m-r}\otimes\overline{E_N}^{\,d-r}
                            \otimes\overline{E_N}^{\,n-d-r}\right)
                      (I\otimes\mathfrak S_{23}).
\]
The resulting sewn trace is exactly the sum of products
\[
 \operatorname{Tr}(T_u E_N^{m-r})
 \ \overline{\operatorname{Tr}(T_v E_N^{d-r}T_w E_N^{n-d-r})}.
 \tag{6}
\]
The two second-copy blocks are in the same chronological cyclic trace; their start separation is \(d\) up to exchanging \(v,w\), which leaves the relation unchanged. All unmarked powers at these proportional-clock ranges are uniformly bounded by the original TRACE-765 band-plus-inner estimate. Even if one exponent is zero, the triple marked operator is nuclear and the rest bounded. Thus the whole sewn trace is \(O_D(N^{-D})\) by Section 3.

For each fixed word triple apply the original horizontal heat flat trace identity to the first trace and the single sewn second trace in (6). The original scalar feedback and base graph are unchanged. Summing the polynomial number \(A_*^{3r}\) of triples gives the paired graph with the appropriate adjacency relation summed per date: it is \(J_r(y,z;d)\) for the common-first-label relation, or the exact product \(K_r(y,z)K_r(y,F^d z)\) for the refined first-shore relation \(\chi_i\chi_{i'}\). In either case it has the original unsimplified vertical factor on each *orbit*, not three factors. The same one-shore simplification argument as in the previous paired theorems applies: a one-shore exponential absolute vertical error multiplies the other-shore polynomial signed trace (one or two logarithmic marked windows and bounded unmarked returns), not its unsigned orbit count. Truncated Gevrey selector removal costs superexponentially small error uniformly because the total number of marked dates is \(O(\log N)\) and \(m,n=O(N)\). The resulting graph is exactly (1), with each original rooted orbit counted once and its original coefficient \(\beta\).

## 5. Scope for higher intersection relations

There is a useful exact **physical matrix** strengthening for the **shared-label** interpretation if an arbitrary finite collection of relative alignment constraints contains two disjoint windows \(v,w\) of length \(r\). For any fixed first word \(u\), all constraints on each second-orbit date say that its label must lie in the intersection of adjacency sets specified by the appropriate \(u_j\)'s. At all second-orbit dates outside the two selected windows, sum those labels exactly into the positive effect \(A_{S_t}=\sum_{a\in S_t}A_a\le I\) (or \(I\) if unconstrained). The corresponding returns in the second trace are therefore contractions, though they may depend on \(u\) and on the chosen list of alignments. Inside the selected windows retain their actual labels; additional constraints there only restrict the set of allowable triples. Trace duality and the nuclear ideal inequality bound the absolute word-triple sum by
\(\sum_{\rm adjacent\,triples}\|B_u\|_1\|B_v\|_1\|B_w\|_1\).
Thus the physical **entire intersection** is uniformly arbitrarily inverse-power by (4), even with many additional constraints, as long as it contains two disjoint full windows.

This last argument has not replaced the old lifted signed intersection by a uniformly tiny one for arbitrary word-dependent intervening marked returns: Section 4 used a common unmarked return, and Section 3 established aggregate triple operator decay, not a wordwise old-lift nuclear triangle bound for all possible word-dependent returns. Nor does an arbitrary inverse power per intersection justify exponentially many inclusion-exclusion terms. Overlapping relative windows (no two disjoint selected windows) require additional structure. These distinctions are explicit: (1) is the proved original corrected two-disjoint-alignment intersection, while the stronger many-constraint bound is stated for the physical matrix pair expansion only. No full relative-alignment union, total signed complement evaluation, or BGS limit is claimed.
