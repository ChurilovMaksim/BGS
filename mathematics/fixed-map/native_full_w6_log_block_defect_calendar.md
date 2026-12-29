# Ordered logarithmic defect calendars in the full signed W6 Fredholm wedge

**Scope.** This is a period/excess-histogram theorem for the actual two-shore primitive ratio, not a one-root logarithmic-arc estimate and not an evaluation of the surviving interaction. It refines each long single excess by the complete *ordered* pattern of good and exceptional blocks relative to a positive cyclic choice of cut. Counts are taken only after summing all actual primitive identities within every reported cell. Exact common multiplicities are unrestricted.

Fix the zero-characteristic physical tower \(N=41^n\), the map, the triangular response, \(B>1\), \(0<\epsilon<2\), \(H=\log(3+2\sqrt2)\), and \(D=\lfloor(2-\epsilon)\log N/H\rfloor\) as in BGS-TRACE-2115. Given finitely many nonempty physical open sets \(O_i\), choose positive-radius inner balls \(I_i\Subset O_i\); for each choose a proper intermediate subregion so the hit and miss analytic letters below both have a fixed hole. There exist fixed \(\eta>0\), \(K<\infty\), \(c>0\) and \(M<\infty\) such that, with \(L=\lceil K\log N\rceil\) and \(W=M N\log\log N/\log N\), the following holds for all sufficiently large \(N\).

* A period \(D<d<2L+2\) carries one block of length \(d\), with no uncovered date. For \(d\ge2L+2\), reserve one date and divide the \(d-1\) other dates into consecutive blocks of lengths between \(L\) and \(2L\), adjoining the final remainder to the last full block. Keep their order, including the position of that last block. Let \(\mathcal D(d)\) denote the ordered list, and \(\mathcal S(d)\) all subsets of its indices. The family of positive weights \(P_{\gamma,S}\) below resolves one on each true primitive \(\gamma\). If \(P_{\gamma,S}>0\), **there exists a single cyclic placement of that entire list** on \(\gamma\) for which every block outside \(S\) has \(>\lfloor\eta |J|\rfloor\) visits to each \(O_i\). There is no separate recutting for different blocks or balls.
* Report the complete histogram \(H_{j,d}\) of signed multiplicity differences and periods, refining exactly the cells \(j=\pm1,d>D\) to \(H_{j,d,S}\). For each assignment use its positive marker once per nonzero difference, not once per repetition; other differences keep their original full signed period tags. For each of the two shores let \(h_\pm=\sum d H_{\pm1,d,S}\) be its long single-excess duration; \(s_\pm=\sum s(S)H_{\pm1,d,S}\) its defect duration with \(s(S)=\sum_{J\in S}|J|\); \(k_\pm=\sum_{d\ge2L+2,S}H_{\pm1,d,S}\) its reserved dates; and \(g_\pm=h_\pm-s_\pm-k_\pm\) its declared good block duration. Write \(\sigma_H=s_++s_-\). Let \(e_H(p,r,s)\) be the actual centered coefficient divided by the ordinary matched factor \(R\), and \(K_H(m)\) the actual restored triangular mixed response, as in TRACE2115. Then
\[
 \sum_{\substack{H\ne0,\ p\le BN,\ r,s\\
          p-\min(h_+,h_-)+\sigma_H\ge W}} |e_H(p,r,s)|\le e^{-cW}. \tag{1}
\]
The same conclusion holds with the threshold \(p-\min(g_+,g_-)\ge W\), taking \(M\) sufficiently large and decreasing \(c\). Uniformly for \(N<m\le BN\),
\[
 \sum_{\substack{H\ne0\\
    \min(g_+,g_-)\le\min(m-N,N/2)-W}}|K_H(m)|\le e^{-cW}. \tag{2}
\]
For \(m\le BN\) the same total-variation deletion holds whenever the imbalance mass \(M(H)\) can replace \(p\) on the left of the condition in (1), or in its good-duration form.

In particular the entire canonical window retains \(N/4-W\) good-block dates on **each** shore of the surviving signed primitive selection. On every contributing macroscopic shell all but \(W\) of each shore's degree can be covered in this sense. All the good blocks have length between \(c_\epsilon\log N\) and \(2L+1\): a short one-list period is still \(>D\). Every one of them carries actual positive visit density in each prescribed set. The assertion survives arbitrary bounded tests of the *whole reported ordered-pattern histogram*. It does not impose a deterministic cut on each primitive, require zero exceptional blocks, remove whole long orbits merely because one arc misses, or permit a test distinguishing identities with the same reported tags. It is not a claim about a sharp unbuffered subtotal.

## 1. Positive chronological resolution and its signed first moment

We use two previously proved exact-source inputs, at their stated scopes: the full hard-coloured empirical wedge (`native_hard_coloured_w6_empirical_occupation_wedge.md`, SHA256 `663cad8fa3d3d737152e508280ac85234e7ba374ae078499c7288e8ce6e34a9e`, §§1–3), and the one-root logarithmic Palm theorem (`native_logarithmic_arc_recurrence_bounded_palm_interference.md`, SHA256 `ba7cfeb18d12a48e6c11a4a5fe90deb57626b8c21c7d5041b25bccdb431fc7f6`, §§1–3). Their common analytic inputs are the direct damped one-body argument f794facb and the plateau input dcc7c4d0 at checkpoint 14785b60. The near-logarithmic \(0.9\nu\) overhead in the first input is needed for the intermediate range \(D<d<2L+2\); the mere bound by a power \(N^C\) in the second would not do there. The second input does not bound arbitrary ordered coloured primitive coefficients.

For block \(J\) and region \(i\) let \(b_{J,i}\) be the sum of coefficients through \(\lfloor\eta |J|\rfloor\) in \(\prod_{t\in J}(1-a_{i,N}(F^t x)+z a_{i,N}(F^t x))\), where \(a_{i,N}\) are the positive heat-majority letters of those sources. The low-block probability is \(r_J=1-\prod_i(1-b_{J,i})\). Clip \(b_{J,i}\) exactly to 1 if actual outer visits are at most the cutoff, to 0 if inner visits exceed it, and otherwise retain it; call the resulting low-block probability \(r_J^*\). These tests are disjoint, and \(|r_J^*-r_J|\le C |J| E_N\), \(E_N=C e^{-cN(\log N)^2}\), by the false-hit/missed-inner union bound. At each cut form
\[
 P_{S}^{*}(x)=\prod_{J\in S}r_J^*(x)\prod_{J\notin S}(1-r_J^*(x)).
\]
Average \(P_S^*\) over the \(d\) possible cyclic cuts, retaining the ordered indices on the list, to obtain \(P_{d,S}(x)\); restrict to \(\gamma\) to define \(P_{\gamma,S}\). The weights are positive, sum exactly to one, and have the asserted simultaneous support by finiteness of the average. A prescribed actual poor outer block is always declared defective at that cut; a block whose every inner region passes can never be declared defective there. Independent auxiliary binary choices are only an algebraic identity for these positive weights and are not independence of real visits.

Let \(\beta_d(x)\) be the full rooted literal W6 amplitude. We prove that for some fixed \(t>0\),
\[
 \sum_S e^{t s(S)}\left|\sum_{F^d x=x}\beta_d(x)P_{d,S}(x)\right|\le C_B N
 \qquad(D<d\le BN).                                                    \tag{3}
\]
First \(d\ge2L+2\). Before clipping, let \(R_J\) denote the corrected-transfer operator representing the entire low-block polynomial and \(U^0_J\) the unmarked chronological product. For any one sequence of genuine bounded-digit phases, the Palm source §2 gives \(\|R_J\|\le\varepsilon_{|J|}=C N^\xi e^{-c_0|J|}\), with fixed \(\xi,c_0>0\), by expansion in low words and the uniform moving-hole packet estimate. In particular the individual digit is inserted just once per physical date. An unmarked consecutive product of any length at most \(BN\), not merely one block, has norm \(\le C_B\) by TRACE1521. Let \(Q_S\) be the ordered product with \(R_J\) at \(J\in S\) and \(U_J^0-R_J\) elsewhere. Expanding only the latter, each \(T\supset S\) leaves at most \(|T|+1\) **contiguous** unmarked segments; all intervening noncommuting factors stay ordered. Thus
\[
 \sum_S e^{t s(S)}\|Q_S\|
 \le C_B\sum_T\prod_{J\in T} C_B\varepsilon_{|J|}(1+e^{t|J|})
 \le C_B\exp\!\left[\sum_J C_B\varepsilon_{|J|}(1+e^{t|J|})\right]
 \le 2C_B.                                                            \tag{4}
\]
Choose \(K\) large so this holds for every \(0<t\le c_0/2\), using at most \(BN\) blocks and \(N^{1+\xi}e^{-c_0 L/2}=o(1)\). Extract the reserved genuine trace-class step, of trace norm \(O_B(N)\), before summing the weighted absolute trace bounds. At the scalar graph trace the nonnegative pattern probabilities before clipping sum to one. The total weighted cost of removing the vertical determinant is at most \(C_B e^{td}(.2\lambda/\sqrt5)^d\), \(\lambda=e^H\), by the same uniform literal absolute half-density estimate in the direct damped proof; take \(t\) small so this still decays. For the actual corrected-to-literal trace multiplier use the bounded full-period bare Wiener norm, uniform in \(d\le BN\), of TRACE2130 §3: apply (4) for each of its actual bounded-digit deck modes, then sum their absolute coefficients. This order of summation does not assume that taking absolute values commutes with the literal ratio. It also works after adding any fixed deck character. The product-Bernoulli total variation bound \(\sum_S|P_S^*-P_S^0|\le2\sum_J|r_J^*-r_J|\), by telescoping one coordinate at a time, costs \(O_B(d E_N e^{td+Cd})\) against the full absolute root mass. Here \(P_S^0\) is the corresponding unclipped pattern at that cut. The estimate holds at every cut (equivalently reroot the deck mode), hence on their average. This proves (3) in the large range.

For \(D<d<2L+2\) there is one block. The low full-root sum before absolute values is bounded by \(C_B N^{1+0.9\nu} e^{-(\nu-s_0)d}+O_B(e^{-c N\log^2N})\), by the hard-coloured source §§1–2 and its low-word library of exponent \(s_0<\nu/50\). The good sum is the unmarked trace minus the low sum. If \(d>\lfloor\log N\rfloor\), multiplying the latter by \(1+e^{td}\) costs \(O_B(N)\) when \(t+s_0<.09\nu\); use \(|\operatorname{Tr}U_N^d|\le N\) for the unmarked part. For smaller \(d\) the absolute rooted half amplitude is at most \(C_B e^{Hd/2}\) (by true count, inverse stability and Cauchy–Schwarz); \(H/2+t<1\) suffices. This proves (3) for the untwisted trace needed below.

## 2. Positive exponential moments under real squared stability and the double cover

Write \(\mu_m=\sum_{F^m x=x}\Lambda_m(x)^{-1}\delta_x\) with the true unstable multiplier. This finite positive measure has total mass bounded by a fixed constant. Uniformly for any family \(\mathcal J\) of pairwise date-disjoint cyclic blocks in \(C_m\), each of length \(\ge L\), with \(m\le BN\),
\[
 \int \prod_{J\in T} r_J\,d\mu_m
     \le C C_0^{|T|}\exp[-q\textstyle\sum_{J\in T}|J|]
                 \quad(T\subset\mathcal J).                          \tag{5}
\]
Indeed use \(r_J\le\sum_i b_{J,i}\), summing the finitely many choices of one ball per selected block and its complete low word. In each specified block the word count is at most \(e^{\mathcal H(\eta)|J|}\). For each fixed word the padded-cylinder proof in the hard-coloured source §2 applies inside the *union* of the selected intervals: retain disjoint complete forcing cells of the fixed size \(Q\) inside each interval, discard the unselected gaps since all factors are at most one, and condition on the past after each completed cell. A designated middle date of each retained cell carries the prescribed letter; the complete symbolic forced extension lands there in its buffered hole with conditional probability at least \(p>0\), uniformly in the entire past. For a root its assigned padded cylinder has mass at least \(c\Lambda_m^{-1}\), distinct roots have disjoint cylinders, and each forcing test is constant on the assigned cylinder. At most \(O(1)\) cells per selected interval are lost, including the extra split of the at-most-one interval crossing the chosen cyclic cut. Hence the number of complete cells is at least \(\sum |J|/Q-C(|T|+1)\). No comparison of conditional probabilities on a periodic Gibbs bridge is needed. The resulting factor \((1-p(1-E_N))^{\sum |J|/Q-C(|T|+1)}\) beats the low-word entropy after choosing \(\eta\) sufficiently small; the finite ball choices cost only another \(C_0^{|T|}\). Formula (5) holds also for the single block with length \(D<d<2L+2\), without requiring its length to exceed \(L\), by the same argument. In fact (5) itself needs no lower length when the \(C_0\) loss per block is kept.

It follows for every fixed \(0\le u\le q/2\), after increasing \(K\) if necessary, that
\[
 \int\prod_{J\in\mathcal J}
       [1+(e^{u|J|}-1)r_J]\,d\mu_m
 \le C \prod_{J\in\mathcal J}[1+C_0 e^{-(q-u)|J|}]\le C_B.           \tag{6}
\]
Here \(N e^{-qL/2}=o(1)\). The same holds for one intermediate block by (5); no growth from a product is present then. Any instance of (6), including the repeated-cover estimate below, can use the clipped \(r_J^*\): either compare the pattern laws by the telescoping total variation bound, with error \(O_B(d E_N e^{u d})\), or expand the scalar product and telescope on \([0,1]\) using the same bound. The total \(\mu_m\)-mass is bounded.

In particular if \(|u_S|\le1\) and \(|z|\le e^t\) then
\[
 \sum_{\gamma:d}d\rho_\gamma^2
       \left|\sum_S u_S z^{s(S)}P_{\gamma,S}\right|^2\le C_B,
 \qquad \rho_\gamma=\Lambda_\gamma^{-1/2}e^{C d/N^2}.                \tag{7}
\]
Indeed for each orbit Jensen bounds the squared left marker by \(\sum_S e^{2t s(S)}P_{\gamma,S}\); before cut averaging this equals \(\prod_J[1+(e^{2t|J|}-1)r_J^*]\). Use (6) at period \(d\) with \(2t\le q/2\); the geometric primitive sum is a positive submeasure of the full root sum, up to \(e^{O_B(1)}\). No sign cancellation was assigned to a modulus square.

To pass (3) to a **once-primitive signed row**, remove the proper repeats *before* estimating the row of independent markers. On \(d=je\), \(j\ge3\), the full absolute repeated mass is at most \(C_B d(.415)^{d/3}\) by TRACE2115 §2, so the total weighted cost is bounded if \(e^t (.415)^{1/3}<1\), since \(\sum_S P_{d,S}=1\). On the double cover \(d=2e\), one has \(|\operatorname{Tr}T_\gamma^2|\le C_B\Lambda_\gamma^{-1}\). If \(e<2L+2\), the crude cost \(C_Be^{t d}\le C_B e^{(4L+4)t}\le C_B N^{1/2}\) suffices after choosing \(4Kt<1/2\). If \(e\ge2L+2\), project the \(d\)-list modulo \(e\) onto the **same actual** \(e\)-periodic root. Each projected cyclic interval still has its original length \(\le2L\), and every physical residue date is covered at most twice. These intervals split into at most four pairwise-disjoint-by-date subfamilies. Indeed at most two contain a fixed cut site; give them separate colours. The rest are linear intervals of depth at most two, greedily 2-colourable by increasing left endpoint, treating an interval containing the new left endpoint as active. Over the positive measure \(\mu_e\), use Hölder with four factors (including an empty family as constant one) and
\[
        [1+(e^{t b}-1)y]^4\le 1+(e^{4t b}-1)y
                         \qquad(0\le y\le1),                          \tag{8}
\]
by convexity. Each resulting integral is a disjoint-family moment (6) at period \(e\), uniformly bounded when \(4t\le q/2\). For any fixed cut the sum of weighted nonnegative \(d\)-pattern probabilities is the product in (6) with \(u=t\) on those projected intervals, and clipping does not affect the bound. Cut averaging preserves it. This bounds the entire weighted double-repeat price for \(e\ge2L+2\) by \(C_B\), without squaring a fictitious primitive colour or replacing the second half by an independent orbit. Combining with (3) gives
\[
 \sum_S e^{t s(S)}
       \left|\sum_{\gamma:d}\beta_\gamma P_{\gamma,S}\right|
                         \le C_B N/d
              \quad(D<d\le BN),\qquad \beta_\gamma=\operatorname{Tr}T_\gamma.
                                                                        \tag{9}
\]
All constant choices are consistent: first take small common word entropy and obtain \(q,c_0,\xi,\nu,s_0\); next fix sufficiently large \(K\) for (4),(6); last fix strictly positive \(t\) as small as needed for all the preceding and the cubic margin below. The error exponent \(c\) in (1) is not uniform as \(K\) or the targets vary.

## 3. Complete-calendar coefficient tariffs and histogram entropy

In the two-orientation Fredholm quotient of TRACE2115 §1 give each \(j=\pm1,d>D\) its linear-in-colours marker
\[
 v_\pm^d M_{\gamma,\pm},\qquad
 M_{\gamma,\pm}=\sum_{S\in\mathcal S(d)}
        u_{\pm1,d,S} z^{s(S)} P_{\gamma,S}.
\]
For all other \(j\ne0\) keep \(u_{j,d}\), for \(j=0\) keep 1. This is once per local multiplicity difference \(j=k-\ell\), even when there are nonzero common repetitions. Setting all markers to one gives the exact physical germ, and a histogram monomial has \(v\)-degrees \(h_\pm\) and \(z\)-degree \(\sigma_H\). As in TRACE2115 truncate only nonzero differences with \(d>BN\) or \(|j|d>2BN\), retain the entire matched factor there, and use the analytic matched factorization \(Z_{\rm match}=R L_h\) with finite small factors left unlogged. The positive interpolation now has modulus up to \(e^{td}\), not 1; this is included in the estimates below.

Take both TRACE2115 contours: in the first \(|a|\le e^\delta,\ |b|,|T|,|T'|,|u_\bullet|\le1\), \(|v_+|\le e^{-\delta-\kappa_N}\), \(|v_-|\le e^{-\kappa_N}\), \(|z|\le e^t\), and in the second swap the two orientation choices; \(\kappa_N=C_1\log\log N/\log N\). For large \(d\) the logarithm of the normalized local factor has the same exact expansion as TRACE2115 (6): the two linear singletons \(L_\gamma\), the two pure degree-two \(u_{\pm2,d}P_{\gamma,2}\), minus \(L_\gamma^2/2\), with no additional matched quadratic. Every high-order local remainder has cost \(O((C\rho_\gamma e^{(\delta+t)d})^3)\); the bracket is small for fixed large \(d\) and its summed cube is bounded by inverse-stability pressure once \(3(\delta+t)<(\log5)/2\). For the non-logarithmic finite small periods the additional marker is absent eventually.

At \(d\le D\) use the ordinary short absolute linear bound \(C_B e^{Hd/2}/d\), whose entire contour log costs \(O_B(N^{1-\zeta})\) for a sufficiently small fixed \(\delta>0\). At \(d>D\) the signed linear cost after summing actual primitive identities in each ordered pattern is at most \(C_B(N/d)e^{-\kappa_Nd}\) by (9), in both orientations; independent unit marker phases can vary over *all* patterns. The sum is \(O_B(N/(\log N)^3)\) by a sufficiently large \(C_1\) since \(D\asymp_\epsilon\log N\). For each long pure or mixed term in \(L_\gamma^2\) its two orientation factors, including the \(v\)'s, cost at most \(e^{-2\kappa_Nd}\). Bound the absolute mass of the remaining product of amplitude marks by \(C_B/d\) by (7), Cauchy–Schwarz and \(|\beta_\gamma|\le C_B\rho_\gamma\). This handles the positive opposite-sign product, and does **not** apply squared-phase cancellation to a coloured subtotal. At \(d\le D\) the same old undressed quadratic has cost \(C_B e^{2\delta d}/d\); make \(2\delta D<\tfrac12\log N\). The pure \(P_{\gamma,2}\) terms are unrefined, so the original TRACE1217/W17 true signed squared-phase estimates at \(d>C'_B\log N\) and the original absolute \(C_B/d\) below this threshold apply, choosing \(2\delta<c_{\rm W17}\) and \(2\delta C'_B<1/2\). This distinction matters: for a long *single* squared, the marker need not be constant on the period, but both single loads carry the compensating radii, whereas a single *double* has no compensation and its marker is constant in the period. Together with the exact cubic and bounded finite matched terms this proves the same quotient sup bound \(\exp(C_B N/(\log N)^2)\) on both enlarged contours.

Cauchy extraction on unit-radius independent histogram tags, the balanced orientation degree \(a^pb^p\), both orientations' load degrees, and the defect circle \(|z|=e^t\), yields
\[
 |e_H(p,r,s)|\le\exp\{C_B N/(\log N)^2-\delta[p-\min(h_+,h_-)]
                   +\kappa_N(h_++h_-)-t\sigma_H\}.                  \tag{10}
\]
There are exponentially many ordered tags at very long periods, so the old estimate with a fixed number of types per period cannot simply be reused. For each \(d>D\) there are at most \(2^{1+d/L}\) possible patterns and two orientations. Set \(x=2\log 2/L\), for large \(N\). In the positive histogram count with imbalance mass on both shores totaling \(\le2BN\), the logarithm of the extra Euler product is bounded by
\[
 C\sum_{d>D}2^{d/L}[-\log(1-e^{-x d})]\le C_{B,\epsilon,K}L .
\]
Indeed \(xD\) is bounded away from zero, and \(-\log(1-y)\le C y\) there; the remaining geometric sum has ratio \(e^{-\log2/L}\). The old unrefined product over \(j,d\ge1\) and both orientations has logarithm \(O(x^{-1}(1+|\log x|))\), by the ordinary divisor sum in TRACE2115 §3. Therefore the entire number of admissible histograms is \(\le\exp(2BNx+O_{B,\epsilon,K}(L\log L))=\exp(o(W))\). This count includes arbitrary ordering of the chosen block indices *inside the label*; throwing away their order is not part of the proof.

Now \(h_\pm\le p\le BN\), and the number of triples \((p,r,s)\) is polynomial. Take \(M\) sufficiently large relative to \(B C_1/\min(\delta,t)\), sum (10) and absorb the count, giving (1) with slack at \(W/2\) if desired. Also \(0\le k_\pm\le BN/(D+1)=o(W)\), hence
\[
        p-\min(g_+,g_-)\le p-\min(h_+,h_-)+\sigma_H+\max(k_+,k_-).
\]
This gives the good-duration version. Each nonzero balanced histogram still has separately vanishing one-source row and column margins because \(P_{\gamma,k>0}(1)=0\), all the new markers are independent of \(T,T'\), equality of the original orientation degrees is imposed, and \(R=1\) on either one-source margin. Support \(p\ge M(H),r,s\) persists after multiplying by \(R^{-1}\). Thus the physical kernel costs only \(O_B(N^2)\), vanishes for \(p>m\), and for \(m>N\) its shell on every one of these histograms is zero unless \(p\ge\min(m-N,N/2)\), by the exact triangular margin identity TRACE1212. Apply (1) after this restriction, absorbing the polynomial; this proves all stated physical deletions. The final interacting extensive, mostly logarithmically recurrent singleton content remains signed; its value is not determined by the calendar estimate.
