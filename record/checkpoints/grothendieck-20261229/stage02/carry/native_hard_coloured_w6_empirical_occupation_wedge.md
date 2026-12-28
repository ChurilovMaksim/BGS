# Positive empirical occupation on both singly-unmatched shores of the full physical W6 ratio

Fix the literal map, the original zero-characteristic tower \(N=41^n\), and the unchanged triangular Fredholm observable of TRACE1210--1214,1217,1221,1249,2115,2130. There are two separate assertions: an **unweighted hard geometric colour** for isolated invariant sets, and a **positive buffered resolution with exact geometric support** for empirical visit frequencies. The second is not a bound for the unweighted discontinuous subtotal at an arbitrary boundary.

## Statement

Fix \(B>1, 0<\epsilon<2\), let \(H=\log(3+2\sqrt2)\), \(D_N=\lfloor(2-\epsilon)\log N/H\rfloor\), and \(W_N=M N\log\log N/\log N\), with \(M\) sufficiently large depending on the fixed data. The following are choices of a rerooting-invariant binary colour of true primitive orbits, with bad weight \(b_\gamma\in[0,1]\) and good weight \(1-b_\gamma\).

1. If \(S\) is a fixed proper compact locally maximal invariant set, take **exactly** \(b_\gamma=1_{\gamma\subset S}\). A finite union of such predicates is permitted even if their union is not locally maximal.
2. Given any finite collection of nonempty open physical regions \(O_i\), one can fix inner balls \(I_i\Subset O_i\), a number \(0<\eta<1\) independent of \(N,d\), and construct an exact positive binary resolution such that
\[
 1-b_\gamma>0\implies \#\{0\le t<d:F^tx\in O_i\}>\lfloor\eta d\rfloor\quad\text{for every }i .
\tag{1}
\]
If every inner ball receives more than \(\lfloor\eta d\rfloor\) visits, the good weight is exactly one. Intermediate weights can be nontrivial. The assertions refer to genuine discrete dates on the actual orbit, not to independent observations from phase space. A nonempty cylinder defined by finitely many physical itinerary constraints at fixed lags is an allowed open set when the constraint regions are open. Visits need not be consecutive. The same choice can simultaneously include the hard bad sets in 1: the combined good weight is then zero on their union, and is one under the inner-visit condition **only outside every such hard bad set**. Constants need not be uniform in a shrinking region or a growing library.

For each nonzero primitive multiplicity difference \(j=k-\ell\), retain the **complete** histogram \(H_{j,d,c}\) of its signed difference, period and colour \(c\in\{b,g\}\), in the positive resolution. On that primitive assignment multiply the local term by the sum of its two independent formal markers times \(b_\gamma,1-b_\gamma\), respectively. Do this once per nonzero difference, not once per net repetition. All common repetitions on all primitive identities are retained; \(j=0\) is unmarked. Write \(e_H(p,r,s)\) for the actual centred coefficients of this histogram divided by the ordinary matched factor \(R\) of TRACE2115, and \(K_H(m)\) for the actual triangular mixed response after multiplying back by \(R\). Let \(g_\pm=\sum_{d>D_N} d H_{\pm1,d,g}\) be the long good singleton load on each orientation. Uniformly for large \(N\),
\[
 \sum_{\substack{H\ne0,\ p\le BN,\ r,s\ge0\\ p-\min(g_+,g_-)\ge W_N}}
 |e_H(p,r,s)|\le e^{-cW_N};
 \qquad
 \sum_{\substack{H\ne0\\ \min(g_+,g_-)\le\min(m-N,N/2)-W_N}}
 |K_H(m)|\le e^{-c'W_N}\quad (N<m\le BN).
\tag{2}
\]
The condition in the first sum applies to each coefficient. Histograms with imbalance mass on one shore \(M(H)-\min(g_+,g_-)\ge W_N\) also have exponentially small total absolute physical response, at **all** clocks up to \(BN\). Thus in the actual canonical window the surviving signed interaction admits an exact-resolution sum, up to \(O(e^{-c' W_N})\), with **both** shores carrying at least \(N/4-W_N\) units of clock in singly-unmatched long primitive orbits that meet (1); at each contributing macroscopic shell all but \(W_N\) of each shore's degree is of this type. The statement is stable under every joint test of the reported complete histogram bounded by one. It is not a conditional probability law on a signed statistic. In case 1 no positive interpolation or boundary regularity of an arbitrary coding is being silently used.

The essential difference from the single-root hard deletion is control of the full multiorbit Taylor coefficients **before** the physical projection, including the opposite-sign quadratic and the critical square-repeat. TRACE2130 controls an everywhere finitely observed *soft* low-hit mark, uniformly exponentially small on each individual geometric orbit. Here a fixed point avoiding \(O_i\) receives bad weight **one**, for every \(N\); in 1 entire positive-entropy horseshoes may receive weight one. Neither the old pointwise mark bound nor a whole-trace norm bound at proportional times is enough for (2).

## 1. Uniform chronological packet estimate at the required logarithmic onset

Use the audited exact physical damped one-body argument in `native_hard_open_hole_direct_damped_fup_and_exponential_w6_deletion.md` (f794facbcee48ec289876c7bca7c912302fab1017624b89b15c06a972ab2e708, checkpoint 25) and its heat-majority construction in `native_exact_hard_locally_maximal_horseshoe_w6_signed_deletion.md` (dcc7c4d0930b8d61db4a56fc0b301ae3b42f2bdf2662376ce039760fa43e10ed). We need both a finite alphabet of moving holes and a bound on the incomplete-block cost, not just the final fixed-hole proportional-clock corollary. Here are the details.

An admissible letter \(f_{N,l}\) is real on the physical torus, lies in \([0,1]\), is analytic for each \(N\), and for every fixed \(D,C_*>0\) has Fourier bound
\[
 \sum_k(1+|k|)^D e^{C_*|k|/\sqrt N}|\widehat f_{N,l}(k)|\le C(\log N)^C .
\tag{3}
\]
On a fixed positive-radius ball with a fixed smaller buffered ball it is bounded by \(E_N=C e^{-cN(\log N)^2}\). All families here are fixed finite alphabets; finite products of letters from different alphabets still satisfy (3), are at most one, and inherit a hole from any factor. Fixed analytic bounded-digit phases of TRACE1521 can multiply every letter independently. For a length-\(d\) word \(w\) let \(P_w(x)=\prod_{t=0}^{d-1}f_{N,w_t}(F^t x)\). The chosen origin at \(t=0\) merely cyclically shifts the marked transfer. For some sufficiently small \(\nu>0\), uniformly in \(d\le BN\), the word and any deck character,
\[
 \left|\sum_{F^d x=x}\beta_{N,d}(x)\psi(x)P_w(x)\right|
       \le C_B N^{1+0.9\nu}e^{-\nu d}.
\tag{4}
\]
In particular the extra power over \(N\) costs **less than** a full \(\nu\log N\) clocks. Merely knowing an unspecified \(N^C e^{-cd}\) would not give the needed near-logarithmic bound.

In the one-dimensional true unstable-axis test of the hard-hole proof, grow an interval of length \(u\ge h^\sigma\), \(h=(2\pi N)^{-1}\), to the fixed macroscopic arclength, say after \(n\) iterates. Choose a *single* extra \(J_0\ge1\) so at the exact date \(n+J_0\) the middle subsegment contains a buffered subinterval in the hole of **any prescribed letter at that date**. Indeed under the fixed structural conjugacy every such macroscopic unstable interval contains a bare subsegment of length bounded below; under \(L^{J_0}\) this exceeds the maximum of the finite irrational-line hitting lengths for the buffered inner balls. The uniform hitting-length property holds for every translate, on the middle third after increasing \(J_0\). Extra length can only improve this continuous-line density property at that exact date. The physical buffered hit contains a subinterval of fixed positive length by compact margins, uniform continuity of the conjugacies, and the fixed-time derivative bound. Pullback yields a hole of length \(\ge c u\). Bounded distortion before macroscopic expansion, and enlargement of the reference stopping threshold, make **every point** on this pulled-back interval eligible at that date under its own geometric stop. The same proof in inverse time holds on the stable axis at the letter prescribed at the negative date. Thus all stopped projected sets and fixed-chart thickenings in the two different half-word images of f794 §§1--2 remain uniformly porous at its specified scales. One does not switch the chosen phase of the word at a root or demand hitting one prescribed ball at every possible date in an interval.

For completeness, in the actual forward and adjoint propagation the chronological symbols still have diagonal canonical relations and fixed-order derivatives polylogarithmic by (3). The rescaled chart uses the same \(h^{2\kappa}\); derivative losses at each fixed order are absorbed by the available positive powers, and the actual profile norm bound per date is uniform by the rescaled operator norm estimate of f794 §1. At the one relevant escape date its prescribed letter is \(O(E_N)\) throughout a fixed buffered neighborhood; the split into local and disjoint cutoffs there is arbitrary-power small by the same weighted Fourier high/low split and disjoint-support calculus. Subsequent true steps have norm at most \(1+O(h\log^C N)\). For the backward half the letter acts before inverse propagation, exactly at states \(0,-1,\ldots,-L+1\); choose \(L\) at least two longer than the stop plus \(J_0\). The angle-to-adjacent-cell transitions, \(O(h^{q(1+b_0)})\) projection error and forward/inverse axes in a **common** chart are independent of letter. Finite families permit uniform choices of all buffers. Apply the same one-dimensional Euclidean result of Dyatlov, Jin and Nonnenmacher, *Control of eigenfunctions on surfaces of variable curvature*, Prop. 2.10 (2.73--2.74) and Lemma 2.11, pp. 31--32, [arXiv:1906.08923v2](https://arxiv.org/abs/1906.08923v2), to those two thickened sets at the same complementary scales. The true two-half guiding product therefore has norm \(O(h^{\beta_0})\) for some uniform \(\beta_0>0\), without multiplying the number of different words into the individual estimate.

Use a squeeze exponent \(1/2<\sigma<0.55\), sufficiently close to \(1/2\) for all strict inequalities of that proof. Uniformly, each genuine stop is \(\le (\sigma/\log5)\log N+O(1)\). Indeed TRACE1430 states \(5<\lambda_x<7\) for the actual moving charts; the physical adapted unstable cone and inverse stable cone of **this map** expand by at least five at each date (e.g. `physical_native_two_encounter_gibbs_bound.md`, cone estimate before (5)); changing to the moving analytic axis derivative at the two endpoints changes the product only by a bounded factor. Thus the full two-half block length \(J_N=2L\) may be taken \(\le 0.75\log N\) eventually, since \(2(0.55)/\log5<0.69\), and \(J_0\) and all threshold margins are independent of \(N\). All logarithms are natural. In the actual vacuum blocks the one-step error is \(O(h\log^C N)\); their logarithmic block norm is \(N^{-\beta}\) for some \(0<\beta<\min(\beta_0,1/2)\). The incomplete vacuum bound is \(b_n=2N^{-\beta\lfloor n/J_N\rfloor}\). Choose \(\nu>0\) with \(0.75\nu<\min(\beta/2,1/4)\) and \(e^\nu\rho<1\) for the inner contraction. Then
\[
 \sup_n e^{\nu n} b_n\le 2N^{0.75\nu},\qquad
 \sum_n e^{\nu n} b_n\le C J_N N^{0.75\nu}.
\tag{5}
\]
The fixed true packet vacuum polarization and transverse parity cancel orders zero and one of every connected return, giving \(C h\log^C N\,\ell^2\rho^{(\ell-4)_+}\) at return length \(\ell\ge2\) exactly as in TRACE1521 and f794 §3; (3) is all the multiplier seminorm input. The geometric inner convolution is summable after the tilt. The outer weighted perturbation \(C N^{-1+0.75\nu}\log^{C+1} N=o(1)\) absorbs into the running supremum. Initial vacuum/inner forcing costs \(O(N^{0.75\nu})\), not that power on every return. This proves full extended norm \(C N^{0.75\nu}e^{-\nu n}\). The trace-class end step costs \(N\log^C N\); its logarithm is absorbed into the margin to \(0.9\nu\). Remove the contracting vertical determinant by \((.2\lambda/\sqrt5)^d\), base below one. Use the actual bounded bare Wiener multiplier of TRACE2130 §3 and its arbitrary deck words to pass from corrected to literal W6. Decrease the initially chosen \(\nu\) if necessary *before* (5) so the determinant error is faster. This proves (4), with no orbitwise approximation multiplied by bare half-density entropy.

## 2. Positive-pressure rarity at squared amplitude, including true repeats

An independent estimate for **each** admissible word on the physical orbit grid is
\[
 \sum_{F^d x=x}\Lambda_d(x)^{-1} P_w(x)\le C e^{-q d}
\tag{6}
\]
for some \(q>0\), uniform in \(d,N,w\). Here \(\Lambda_d\) is the true expanding multiplier, not the bare constant. Use the exact pressure-zero symbolic Gibbs input `weighted_periodic_equidistribution.md` §§3--5. Inside the buffered hole of each of the finitely many letters choose a symbolic cylinder whose entire projection is there. By extending cylinders we may take a common two-sided radius. For any symbolic past prefix, primitivity supplies a uniformly bounded-length bridge to the prescribed cylinder in a block of a common fixed length \(Q\), with the visit at the **same designated middle offset** within the new block. Use the largest mixing time across all transitions, pad the destination word to common length, and include the fixed prescribed location to its right. The conditional Gibbs probability of this particular complete extension given the entire prefix is \(\ge p>0\), from bounded distortion and fixed bridge length (§4 of that source). At the designated physical date use the cylinder of the letter actually scheduled there. For each disjoint length-\(Q\) block discard the other marks in the positive bound. The residual factor is \(\le E_N\) on a forced extension, at most one otherwise. Iterated conditional expectation bounds the weighted cylinder sum by \((1-p(1-E_N))^{\lfloor d/Q\rfloor-O(1)}\); the event of a prescribed extension is prefix measurable at each completed block. No independence of blocks or uniform symbolic lift periods is assumed.

Precisely, assign to each geometric \(d\)-periodic root any lift, and use its padded cylinder \([-r,d+r-1]\) as in §5 of the same source. Choose fixed \(r\) large for expansivity and the forcing words. Distinct roots get disjoint cylinders, with Gibbs mass \(\ge c\Lambda_d^{-1}\). For every block wholly inside the clock, the forced letter test is constant on such a cylinder and, if forced, bounds the **actual** mark on its chosen root. Thus the above conditional bound applies to the geometric sum, including partition-boundary and imprimitive roots, proving (6).

Let a cyclically shift-invariant library at clock \(d\) consist of at most \(C e^{s d}\) words from a finite partition alphabet \(\sum_l f_{N,l}=1\). Its weight on a root is \(b(x)=\sum_{w\in\mathcal L_d} P_w(x)\le1\); it descends to an orbit weight at primitive period. Also permit a fixed finite union of bad tests, through the exact positive union formula \(1-\prod_i(1-b_i)\). Intersection terms in its expansion are words of products of date letters. Require that their individual total word counts be \(O(e^{sd})\) for the chosen small \(s\). No disjointness between bad tests is needed. By (4) their full-root signed sum has bound \(C_B N^{1+0.9\nu}e^{-(\nu-s)d}\), with \(\nu\) uniform for this finite set of alphabets. By (6), the once-primitive squares obey
\[
 \sum_{\gamma:d}d\rho_\gamma^2 b_\gamma\le C_B e^{-q' d},\qquad
 \rho_\gamma=\Lambda_\gamma^{-1/2}\exp(Cd/N^2),\quad d\le BN,
\tag{7}
\]
where \(q'>0\) if \(s<q/4\). One may bound a union by the sum of its positive tests in (7).

The signed bound needed is for *once-primitive* \(\beta_\gamma=\operatorname{Tr}T_\gamma\), not all roots. Write \(d=t e\) on a proper repeat of primitive length \(e\). If \(t\ge3\), the full absolute repeat mass, even without the mark, is \(O_B(d(.415)^{d/3})\) by TRACE2115 §2, because \(d-2e\ge d/3\). For \(t=2\), one has \(|\operatorname{Tr}T_\gamma^2|\le C_B\Lambda_\gamma^{-1}\), but the total over all such roots need not be exponentially small absolutely. For each accepted length-\(d\) word discard its second half **only for this positive bound**. The first \(e\) scheduled letters form an admissible word irrespective of the closing of the word, so (6) at period \(e\) gives \(O(e^{-q d/2})\). Paying \(C e^{s d}\) is harmless. No squaring of a purported primitive local marker, no independence of the repeated observations, and no Wald-type replacement are needed. Consequently, choosing \(s<\min(q/4,\nu/50)\) and decreasing a fixed positive rate \(q_1\) if necessary,
\[
 d\left|\sum_{\gamma:d}\beta_\gamma b_\gamma\right|
 \le C_B\{N^{1+0.9\nu}e^{-(\nu-s)d}+e^{-q_1 d}\}.
\tag{8}
\]
The same bound holds in the conjugate orientation. For single hard locally maximal predicates use the heat-majority keep letter for the isolating neighborhood: its product differs from the exact indicator at every full-period root by \((d+1)E_N\), since a nonmember has a date outside the isolating open set. Products of such words encode intersections. The unrestricted absolute literal mass at \(d\le BN\) is at most \(C_B e^{Cd}\); the change in (7),(8) is \(O_B(e^{-cN\log^2 N})\), absorbed there. This uses the isolating property, not unproved inclusion monotonicity of signed sums.

For 2 choose smaller nested closed buffers for \(I_i\Subset O_i\) and one ball outside the support of a fixed smaller subregion of \(O_i\) (use a proper subregion even if \(O_i\) is the whole torus). Choose a smooth \([0,1]\)-valued bump, equal one on a neighborhood of \(I_i\) and supported compactly in \(O_i\). Apply the exact positive heat-majority filter from dcc7c4d0 §2 to obtain \(a_{i,N}\), satisfying (3), with size \(O(E_N)\) off \(O_i\) and \(1-O(E_N)\) on \(I_i\). Both letters \(a_{i,N},1-a_{i,N}\) have fixed buffered holes. The bad library is **all** binary words with at most \(k_d=\lfloor\eta d\rfloor\) marked hits. Its size is at most \(e^{H_2(\eta)d}\) for \(0<\eta<1/2\): sum the binomial mass at fixed exponential tilt, \(H_2(t)=-t\log t-(1-t)\log(1-t)\). Choose \(\eta>0\) **after** the fixed families, so even the sum of the entropies for all regions is \(<s\). Let \(b_i(x)\) be the original low-word probability. If the true number of \(O_i\) visits is \(\le k_d\), its high probability is \(\le d E_N\) by the union bound on any false hit outside. If the number of \(I_i\) visits is \(>k_d\), its low probability is \(\le d E_N\) by the union bound on any missed inner visit. On the first event reset \(b_i\) **exactly to one**, on the second **exactly to zero**, elsewhere retain it. These events are disjoint, including ties. Use the exact positive union \(b_\gamma=1-\prod_i(1-b_i)\). The reset changes any weighted sum by at most \(C d E_N\) per root before multiplying by \(C_Be^{Cd}\) and therefore preserves (7),(8). It proves the exact support (1); it does not identify every intermediate bit with a sharp hard count. Hard predicates and these tests can coexist using finite inclusion--exclusion; hard intersections require only additional keep letters, not extra entropy.

## 3. Coloured contour and true triangular projection

Recall the full actual primitive ratio polynomials \(P_{\gamma,k}(T^d)\); \(P_0=1,\ P_{k>0}(1)=0,\ P_1=(1-T^d)\beta_\gamma\). Use independent orientation degree variables \(a,b\), numerator variables \(T,T'\), markers \(u_{j,d,c}\) and good-load variables \(v_\pm\). For \(j=k-\ell\ne0\) the exact local summand is
\[
 a^{dk}b^{d\ell}P_{\gamma,k}(T^d)\overline P_{\gamma,\ell}((T')^d)
 \left[b_\gamma u_{j,d,b}+(1-b_\gamma)u_{j,d,g}
        v_{\operatorname{sgn}j}^{d\,1_{\{|j|=1,\ d>D_N\}}}\right].
\tag{9}
\]
For \(j=0\) omit the entire bracket. The negative polynomial conjugates its coefficients only. Retain all common multiplicities even when \(d>BN\); as in TRACE2115 omit nonzero differences with \(d>BN\) or \(|j|d>2BN\) without changing the centre up to \(BN\). Summing formal colours at value one exactly restores the physical germ. The full product divided by \(R\) has an analytic representative: use TRACE1221/1249's exact matched factorization \(Z_{\rm match}=R L_h\), with bounded analytic remainder on a fixed tridisk beyond one, large-period invertible \(G_\gamma\), finite small factors unlogged/removed from the explicit small product rather than divided at zeros. These are precisely the contours and analytic normalization of TRACE2115 §1, since (9) is a convex interpolation at each identity.

Consider both contours of that source. In the first,
\[
 |a|\le e^\delta,\quad |b|,|T|,|T'|,|u_{j,d,c}|\le1,\quad
 |v_+|\le e^{-\delta-\kappa_N},\quad |v_-|\le e^{-\kappa_N},\qquad
 \kappa_N=K\frac{\log\log N}{\log N}.
\tag{10}
\]
Take \(\delta>0\) fixed sufficiently small and \(K\) fixed sufficiently large as specified by the strict margins below. The second swaps the orientation attaining the radius \(e^\delta\) and its extra \(e^{-\delta}\) compensation. For \(d\) beyond a fixed \(d_0\) the logarithm of each local factor divided by \(G_\gamma\) equals
\[
 L_\gamma+a^{2d}P_{\gamma,2}(T^d)
      \big[b_\gamma u_{2,d,b}+(1-b_\gamma)u_{2,d,g}\big]
 +b^{2d}\overline P_{\gamma,2}((T')^d)
      \big[b_\gamma u_{-2,d,b}+(1-b_\gamma)u_{-2,d,g}\big]
 -\tfrac12 L_\gamma^2+O((C\rho_\gamma e^{\delta d})^3).
\tag{11}
\]
Here \(L_\gamma\) collects the \(j=\pm1\), total local order-one terms of (9). The \(k=\ell=1\) matched piece is removed exactly, not mistaken for \(-L^2/2\). The error bound follows as in TRACE2115 §2 by the small Fredholm argument \(|P_{\gamma,k}|\le C(C_1\rho_\gamma)^k\); each convex marker bound costs at most one on (10) apart from the displayed orientation radius. The summed cubic error is uniformly bounded because \(\sum_{\gamma:d}\rho_\gamma^3\le C_B 5^{-d/2}/d\) and we take \(3\delta<\log(5)/2\).

Let \(D_*=\max(\lfloor\log N\rfloor,D_N)\) and \(c_*=\max(1,(2-\epsilon)/H)\). Then \(c_* H/2<1\). Through \(D_*\), Cauchy--Schwarz between the full count and inverse-stability sum gives \(\sum_{\gamma:d}|\beta_\gamma|\le C_B e^{Hd/2}/d\). Thus the entire short linear log costs \(O_B(N^{1-\zeta})\) for some \(\zeta>0\), taking \(c_*(H/2+\delta)<1\). No signed square or partial trace is needed here. Above \(D_*\) the bad signed linear term is bounded using (8) with its \(e^{\delta d}\) multiplier. As \(d>\lfloor\log N\rfloor\), taking \(s+\delta<0.08\nu\) gives
\[
 \sum_{d>D_*}\frac{N^{1+0.9\nu} e^{-(\nu-s-\delta)d}
                           + e^{-(q_1-\delta)d}}d
   =O_B(N^{1-\zeta'})
\tag{12}
\]
for a fixed \(\zeta'>0\), after \(\delta<q_1/2\). Each good signed linear sum is the total minus the bad sum. Above \(D_*\) its contour multiplier is at most \(e^{-\kappa_N d}\); the bad part is bounded by (12) and the total part by the exact unitarity/absolute-repeat cap \(|\sum_{\gamma:d}\beta_\gamma|\le (N+C_B)/d\) of TRACE2115 §2. Hence its full log cost is \(O_B(N/(\log N)^3)\) by the geometric-tail integral and \(D_*\gtrsim\log N\). For a real hard colour the \(u\)'s still cannot distinguish identities *within* a fixed signed cell and colour; exactly that aggregation is used before absolute values.

In the quadratic terms from (11), expand every interpolated marker as
\[
 u_g+(u_b-u_g)b_\gamma
\]
with its pertinent good multiplier included in \(u_g\), e.g. \(u_{+,g}v_+^d\) for a long singleton. Every term with one or more bad weights, after the maximum contour factor \(e^{2\delta d}\), has absolute sum \(O_B(e^{-(q'-2\delta)d}/d)\) by (7), \(b_\gamma^2\le b_\gamma\) and the Fredholm square bounds. This controls the positive opposite-sign product \(|\beta_\gamma|^2 b_\gamma\); it was **not** assigned a squared-phase cancellation. With no bad weight the entire quadratic expression is precisely the uncoloured one of TRACE2115 with the good markers. In detail the pure \(P_2\) equals
\[
 \tfrac12[(1-T^{2d})\operatorname{Tr}(T_\gamma^2)
                   +(1-T^d)^2\beta_\gamma^2] .
\]
The two pure squared-phase sums are exponentially small for \(d>C_B'\log N\) by TRACE1217/W17 at the stated scope (use \(2\delta<c_{\rm W17}\)); below use \(O_B(1/d)\) times \(e^{2\delta d}\), shrinking \(2\delta C_B'<1/2\). The uncoloured opposite-sign product uses only \(O_B(1/d)\): below \(D_N\) it costs \(e^{2\delta d}\), above it both dressed factors are at most \(e^{-\kappa_N d}\). The same argument applies to the swapped contour. These bounds, (11)--(12), and the fixed small analytic factors prove a sup bound \(\exp(C_B N/(\log N)^2)\) for the full coloured quotient on each of (10).

Extract the coefficient of a given histogram on the independent unit-marker circles, and take original balanced degree \(a^pb^p\). The two possible choices of (10) give
\[
 |e_H(p,r,s)|\le \exp\left(C_B N/(\log N)^2
    -\delta[p-\min(g_+,g_-)]+\kappa_N(g_++g_-)\right),\qquad g_\pm\le p.
\tag{13}
\]
For nonzero \(H\), the two one-source margins vanish *separately* exactly as in TRACE2115 §1: setting \(T=1\) kills every positive degree on its own orientation, and centre balance forces the other degree to be zero; likewise for \(T'=1\), and \(R=1\) on either margin. Support \(p\ge\max(r,s,M(H))\) persists after multiplying by \(R^{-1}\). The extra colour only doubles the number of types; through total imbalance \(2BN\) the number of signed histograms is \(\exp(O_B(N^{2/3}))\) by the same positive Euler product proof with \(\prod_{j,d\ge1}(1-e^{-xjd})^{-4}\), \(x=N^{-1/3}\). There are \(O_B(N^3)\) degree triples. Take \(M>4 B K/\delta\) with slack. Summing (13) gives the coefficient tail in (2). The TRACE1210 §6 physical multiplier costs at most \(O_B(N^2)\) on \(p\le m\), zero otherwise. For \(m>N\) the one-source row/column margin identity of TRACE1212 on **each** nonzero coloured \(p\)-shell requires \(p\ge\min(m-N,N/2)\) for a nonzero response (isolated case \(p=m\) included). This proves the claimed total-variation bounds without applying the colour to an already-reflected surrogate. Bounded canonical weights and clock summation cost only a polynomial.

## Scope of the inverse statement

The geometric bad class in 1 is sharp within each reported histogram; it is not bounded by taking absolute values before summing primitive phases. In 2 the positive two-colour weights sum exactly to one and the good weight vanishes identically unless (1) holds. This is stronger than an abstract low-entropy label count and weaker than a signed estimate for the hard event defined by one discontinuous visit threshold without inner/outer buffering. Cells with a bounded number of bad periods are not individually removed by this theorem merely because they contain a bad orbit. Almost all *excess degree*, not necessarily almost all identities or all common matched periods, must be long, singly unmatched and positively recurrent at each of the chosen regions. This restricts which terms can furnish the required macroscopic signed correction; it does not calculate the correction or prove Sine₂ convergence.
