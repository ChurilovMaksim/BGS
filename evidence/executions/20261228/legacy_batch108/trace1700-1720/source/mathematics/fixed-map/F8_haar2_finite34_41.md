# Finite uniform complete conditional Haar-2 through tower levels 34–41

**Registry:** BGS-TRACE-1712. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Independent strengthening of the weak-strength continuation; independent mathematical audits passed for this exact scope.** Combine the exact full-cover partial-trace identity in F6_conditional_haar2_weak_complete.md and the explicit approximate Schur budget (A)–(E) in F7_haar2_finite_schur_budget.md with the elementary prime-power long-arc coercivity proved below. Credit the independent long-orbit four-leg/MUB and restricted additive-energy mechanism from the deck reviewer; the weighted completion-frequency layer improvement in §2 below avoids the weaker worst-complete-sum exponent for higher levels. All quantities concern the true same-return chartwise balanced degree-two conditional channel on each compatible deck, not a surrogate or a pinned boundary. No unavailable prior proof/receipt is claimed recovered.

**Theorem (conditional on the independent audit of F7's proved quantitative bounds).** At literal \(t=\tau=10^{-80}\), every \(N=41^n\), \(34\le n\le41\), every compatible deck h, and every integer \(m\ge5N/4\), the actual conditional complete balanced moment from F6 satisfies
\[
             \|\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\|_1<10^{-500}.
\]
It is the superoperator trace norm; consequently the fourth trace moment differs from 2 by less than the same error. This gives a finite range, not uniform literal \(n\to\infty\), not all moments, and not a pin.

## 1. Long split orbit and physical generator

Put \(p=41\), \(N=p^n\), and \(L=10^{42}\) (this finite window length is an integer; use \(\mathscr L\) for the transfer, and \(T\) for the integer cat). On the finite label group \((\mathbb Z/N)^2\) take the L consecutive distinct labels \(v_j=T^j(7,0)\), \(0\le j<L\). Work throughout in a consistent symmetric **modular-half** Weyl convention for the labels, which differs from the original ordinary-midpoint phases by unit scalars and does not change \(\|[J_v,g]\|\). The physical coefficient \(g_{(7,0)}=.45\) follows from the actual score table (TRACE1609); both signs are singleton integer base Fourier orbits (TRACE527/540).

The split eigenvalue of T is \(\mu=3+2\sqrt2\) in \(\mathbb Z_p^\times\). The root \(\sqrt2\equiv17\bmod p\) lifts uniquely since 34 is a unit. Modulo \(p^2=1681\) this lift is 58, so \(\mu\equiv37\bmod41,\ \mu\equiv119\bmod1681,\ \mu^5\equiv83=1+2p\bmod p^2\). The residue 37 has order 5. Binomial induction shows \(\mu^5\) has valuation-one logarithm and exact order \(p^{s-1}\) modulo every \(p^s\): \((1+p^k a)^p\equiv1+p^{k+1}a\bmod p^{k+2}\) with a unit. Hence the full orbit period is \(P_s=5p^{s-1}\) at conductor \(p^s\); the consecutive arc at N is injective because \(L<P_n\).

The eigenvectors \((1,\pm\sqrt2)\) form an invertible basis over \(\mathbb Z_p\); the coordinates of \((7,0)\) are \((7/2,7/2)\), both units. Thus, by a fixed invertible linear change with unit factors, the label orbit is the arc \((u_j,u_j^{-1})\), \(u_j=\mu^j\). A nonzero dual label a of additive order \(q=p^s\) gives the phase
\[
  [v_j,a]/N=(A\mu^j+B\mu^{-j})/q\pmod1,
\]
with \(A,B\bmod p^s\) not both divisible by p; conversely primitiveness of at least one of A,B follows from the invertible change. We need a uniform upper bound for
\[
 R(a)=\Re\,\frac1L\sum_{j=0}^{L-1}e([v_j,a]/N).
\]
Clearly \(R(0)=1\).

## 2. Elementary completion-frequency layer estimate (all high conductors)

For \(s\ge2,\ q=p^s,\ P=5p^{s-1},\ t=\lfloor s/2\rfloor,\ k=\lceil s/2\rceil\), define the twisted complete sums
\[
 C(h)=\sum_{j=0}^{P-1}e_q(A\mu^j+B\mu^{-j})e_P(hj),\quad h\bmod P,\qquad
 e_q(v)=e(v/q).
\]
Write \(j=r+5a\), \(0\le r<5,\ 0\le a<p^{s-1}\), and substitute \(u=\mu^r(\mu^5)^a\), ranging exactly over the full coset \(u\equiv\mu^r\bmod p\). The extra Fourier twist after the fixed \(e_P(hr)\) is a multiplicative character \(\chi_h((\mu^5)^a)=e_{p^{s-1}}(ha)\) on \(1+p\mathbb Z/p^s\mathbb Z\). We need only its **finite** restriction to \(1+p^k\mathbb Z/p^s\mathbb Z\); no global p-adic logarithm is needed. Write \(\alpha=((\mu^5)^{p^{k-1}}-1)/p^k\bmod p^t\), a unit by the proved valuation. Since \(2k\ge s\),
\[
 (\mu^5)^{p^{k-1}b}=1+p^k\alpha b\bmod p^s,\qquad
 \chi_h(1+p^k x)=e_{p^t}(h\alpha^{-1}x).
\]
Choose \(c_h=\alpha^{-1}h\bmod p^t\), a unit multiple of h (h need not itself be a unit). On splitting \(u=u_0+p^k x\), \(u_0\bmod p^k,\ x\bmod p^t\), expand the rational phase modulo \(p^s\), and factor the multiplicative twist as \(\chi_h(u/u_0)=e_{p^t}(c_h x/u_0)\). The fixed factor \(\chi_h(u_0/\mu^r)\) is constant on the inner sum. Its remaining x-dependence is exactly
\[
 e_{p^t}\big(x(A-B/u_0^2+c_h/u_0)\big).
\]
This follows from the one-step inverse expansion, whose second-order term vanishes modulo \(p^s\). The inner finite geometric sum is zero unless \(Au_0^2+c_hu_0-B=0\bmod p^t\), and otherwise has absolute value \(p^t\). Over the five disjoint cosets the number of admissible \(u_0\) is at most \(p^{k-t}R_t(h)\), with \(R_t(h)\) the number of unit roots of that quadratic modulo \(p^t\). Thus
\[
                    |C(h)|/P\le (p/5)p^{-t} R_t(h).
\tag{1}
\]
If A is not a unit then B is: there are no roots mod p when \(c_h\equiv0\bmod p\), and otherwise at most one simple root lifting uniquely. If A is a unit, completing the square and counting roots of \(x^2\equiv c_h^2+4AB\bmod p^t\) gives \(R_t(h)\le2 p^{d_h/2}\), \(d_h=\min(t,\operatorname{val}_p(c_h^2+4AB))\). Indeed if valuation <t is odd there are no roots; valuation \(2v<t\) with square unit part gives two classes and \(p^v\) lifts per class; zero discriminant mod \(p^t\) gives \(p^{\lfloor t/2\rfloor}\) roots. In the nonunit-A case use \(d_h=0\). Since \(2p/5=16.4\), (1) gives
\[
                         |C(h)|/P\le17p^{-t}p^{d_h/2}.
\tag{2}
\]

**Crucial averaging over completion frequencies.** The condition \(d_h\ge j\), \(1\le j\le t\), in the unit-A case is \(h^2\equiv-4AB\alpha^2\bmod p^j\). This defines at most two arithmetic progression classes modulo \(p^{\lceil j/2\rceil}\), or classes of a larger modulus. In the zero-right-hand-value case it is one class modulo \(p^{\lceil j/2\rceil}\); for valuation \(2v<j\) it is at most two classes modulo \(p^{j-v}\), \(j-v\ge\lceil j/2\rceil\); for odd valuation none. In the nonunit-A case all j≥1 sets are empty. This count is valid on every interval of integer h, not just uniformly random h.

Fourier completion of the length-L interval, with h represented in \([-(P-1)/2,(P-1)/2]\), bounds the incomplete mean by \(\sum_h |C(h)|/P\,W(h)\), where
\[
 W(0)=1,\qquad W(h)\le\min(1,P/(2L|h|))\quad(h\ne0)
\]
by the geometric sum and \(\sin(\pi|h|/P)\ge2|h|/P\). The sign of h in the completion is irrelevant because every discriminant condition is unchanged under h↦−h. For any one arithmetic class of modulus d, the sum of W on that class is at most \(1+(P/(Ld))(2+\log(2P))\). To see this, one point closest to zero costs ≤1; on each side other points can be bounded by distances \((u-1/2)d\), \(u=1,2,\ldots,\lceil P/d\rceil\). Sum the reciprocal harmonic bound \(2+\log(2P)\) on each side, including the factor \(1/2\) in W. This estimate also holds for \(L>P\).

Use \(p^{d_h/2}\le\sum_{j=0}^t p^{j/2}1_{d_h\ge j}\) and write \(H_0=2+\log(2P)\). The j=0 contribution is ≤\(1+(P/L)H_0\); each j≥1 contributes at most \(2 p^{j/2}+2(P/L)H_0\) by the arithmetic class count. Sum \(\sum_{j=1}^t p^{j/2}\le p^{t/2}/(1-p^{-1/2})\). For \(p=41\), \(1+2/(1-p^{-1/2})<3.4\). Applying (2), we obtain
\[
 \boxed{
 \left|\frac1L\sum_{j=0}^{L-1}e_q(A\mu^j+B\mu^{-j})\right|
   \le 58p^{-t/2}
    +17(1+2t)\frac{P}{L p^t}(2+\log(2P)).
 }\tag{3}
\]
This differs from using the worst individual twisted complete coefficient: the rare degeneracies contribute the term \(58p^{-t/2}\), not a large maximal-complete-norm divided by L. No external estimate on incomplete multiplicative character sums is invoked.

In our finite range and high conductors \(12\le s\le n\le41\), \(t\ge6\), \(t\le20\), \(P/p^t\le5p^{20}\), \(2+\log(2P)<160\). With \(L=10^{42}\),
\[
  58/p^3 +17\cdot41\cdot5p^{20}\cdot160/10^{42}
       < 0.000943 =:\eta <0.001 .
\]
All inequalities here have rational guards (use \(\log41<15/4\), which gives \(2+\log(2P)\le2+\log(2)+41\cdot15/4<157\)). Thus every high conductor has \(|R(a)|<\eta\).

## 3. Low conductors, and restricted additive energy on the actual arc

For \(2\le s\le11\), the untwisted complete sum h=0 in (1) has at most two simple stationary roots if A,B both units, since the discriminant \(4AB\) is a unit; if one is nonunit there are no unit roots. Consequently its absolute normalized mean ≤\(17/p^t\le17/41<.415\). For \(s=1\), the exact five-element orbit \(\{1,37,16,18,10\}\) can be enumerated over the \(41^2-1\) primitive (A,B) pairs. The maximum **real part** is \(0.83780233389879\ldots\); the separate rational check certifies it below .839 by evaluating cosines from above (no reliance on floating rounding). Since a length-L average differs from the complete-period mean by at most \(2P/L\), and \(P\le5p^{10}\), all nonzero low conductor labels satisfy \(R(a)<.84\). Combining with (3), this upper bound holds for every a≠0.

For the mixed Weyl operator estimate, let \(U=\{\mu^j:0\le j<L\}\subset(\mathbb Z/N)^\times\); its additive arc is \(O=\{(u,u^{-1}):u\in U\}\). The integer label change above preserves additive energy. Since −1 is absent from the odd-order five-element group modulo p, every sum \(d=u_1+u_2\) is a unit. Equality of two additive pairs of O means equal sums \(d\) and equal inverse sums \(d/(u_1u_2)\); hence products are equal. For any given first pair, possible \(u_3\) are the roots of \(X^2-d X+u_1u_2\equiv0\bmod N\), with \(u_4=d-u_3\) determined. Let \(v=\operatorname{val}_p(u_1-u_2)\) (truncate at n for equality), \(r(v)=\min(v,\lfloor n/2\rfloor)\). If \(2v<n\), the congruence \((u_3-u_1)(u_3-u_2)=0\bmod p^n\) forces \(u_3\equiv u_1\) or \(u_2\bmod p^{n-v}\). Indeed otherwise neither factor can have large enough valuation: if one is \(>v\), the other is exactly v, and if neither is \(>v\) the sum is ≤2v<n. If \(2v\ge n\), the roots lie in one class modulo \(p^{\lceil n/2\rceil}\), since any valuation of \(u_3-u_1\) smaller than this is also the valuation of \(u_3-u_2\), giving product valuation <n. Therefore at most two classes modulo \(p^{n-r(v)}\) occur, and U meets each class at most \(1+L/P_{n-r(v)}\) times because the exponent period at that modulus is known exactly.

Let \(t_n=\lfloor n/2\rfloor\). For each \(1\le k\le t_n\), \(v\ge k\) requires exponent difference divisible by \(P_k=5p^{k-1}\); at most \(L(1+2L/P_k)\) ordered pairs satisfy this. Hence
\[
 \sum_{u_1,u_2\in U}p^{r(v)}
 \le L^2+L\sum_{k=1}^{t_n}p^k+2L^2\sum_{k=1}^{t_n}p^k/P_k
 \le 9n L^2
\]
using \(\sqrt N<L\), \(p/(p-1)=41/40\), \(p^k/P_k=p/5\). The identical pairs are included in this bound. Consequently the additive energy
\[
 E^+(O)\le 2L^2+\sum_{u_1,u_2}\frac{2L}{P_{n-r(v)}}
 \le 2L^2+148 n L^3/N .\tag{4}
\]
The last constant is safe since \(2(p/5)9=147.6<148\).

Every mixed same-side Weyl family of central parameter \(\pm2\) on odd N (see §4) decomposes into N-dimensional irreducible blocks with the usual trace-orthogonality: take the eigenbasis of the first fundamental Weyl generator, and its orbit under the other generator, which cycles N distinct eigenvalues since 2 is a unit modulo N; this generates invariant orthogonal N-dimensional blocks. Equivalently use the finite Weyl relations with a consistent mod-half rephasing; any remaining scalar character does not affect the following norm bound. On a single such block the fourth trace of the arc average \(A=L^{-1}\sum_{v\in O}U_v\) is ≤\(N E^+(O)/L^4\), since a four-factor Weyl monomial has zero trace unless its signed labels sum to zero (and then absolute trace ≤N). The spectral norm fourth power is bounded by that nonnegative trace. Taking the maximum over the invariant blocks proves a **full** operator bound
\[
              \|A\|\le\left(2N/L^2+148n/L\right)^{1/4}<.000041=:\mu .
\tag{5}
\]
The last strict inequality follows by replacing N,n by \(41^{41},41\) and powering the desired comparison to four; it is an exact rational inequality. This controls the same-side arcs even on tensor vector spaces of large multiplicity, not using their whole dimension as a fourth-moment prefactor.

## 4. Four-leg sector coercivity, including zero total complement

Use normalized HS coordinates on \(\mathcal K\). For one fixed total residue d write the orthonormal basis \(F_a=T_a\otimes T_{d-a}\). Let \(L_i(v),R_i(v)\) denote unitary left and right multiplication by \(T_v\) in tensor slot i; these are all genuine integer Weyls. The Lie operator is \(L_1+L_2-R_1-R_2\). Its squared norm on X in sector d, expanded into four squared norms and six distinct pairings, gives after averaging over v the contribution \(4\|X\|^2\), two same-side positive-sign terms with absolute total error ≤\(4\mu\|X\|^2\), and four negative-sign left-right terms. The two same-side unitary families \(L_1^*L_2\) and \(R_1^*R_2\) carry central parameter \(+2\) and \(-2\) respectively, since reversing one label does not reverse its symplectic product, and right multiplication reverses order. Thus (5) applies to both. The phases of rephasing ordinary Weyls drop out of all pairings.

The two matched-slot pairs \(L_1^*R_1,L_2^*R_2\) contribute the multiplication operator \(V_d\) diagonal in \(F_a\) with real value \(R(a)+R(d-a)\). The other two pairs give \(S V_d S\), where S is right multiplication by swap; S is a selfadjoint unitary commuting with left multiplication and interchanging the right slot factors. To see the mutual unbiasedness exactly, use
\[
 \mathrm{Swap}=N^{-1}\sum_w T_w\otimes T_w^*,\qquad
 S F_a= N^{-1}\sum_w c(a,w)c(d-a,-w)F_{a+w}
\]
with \(c(\cdot,\cdot)\) unit Weyl phases. Thus every entry has absolute value \(1/N\), no averaging over independent bases.

Let P project onto the labels for which a or \(d-a\) has additive order \(\le p^{11}\) (including zero). Rank ≤\(2p^{22}\). The norm of \(PSP\) is bounded by its HS norm ≤\(\operatorname{rank}P/N\le2p^{22}/N\). For two orthogonal projections \(P,SPS\), their sum has norm ≤\(1+\|PSP\|\): for the operator \([P,SPS]\) on the direct sum, the Gram matrix's diagonal blocks have norm ≤1 and off-diagonal norms ≤\(\|P(SPS)\|=\|PSP\|\), yielding this inequality directly. Therefore the sum of the two pairing potentials is bounded above in quadratic form by
\[
                  4\eta+(1+.84)(1+2p^{22}/N).
\]
Indeed \(V_d\le2\eta I+(1+.84)P\) because both labels outside P are high conductor and if d≠0 at most one is zero. When d=0 and X is orthogonal to the two invariant lines, the first pairing coefficient at a=0 (identity) and the recoupled one at a=0 (swap) vanish: \(S F_0= \mathrm{Swap}\). Replace the value \(V_0(0)=2\) by zero in each expectation; on all remaining labels \(V_0(a)=2R(a)\le2(.84)\le1+.84\), giving the same bound. The d=0 case **must** use both invariant orthogonalities.

It follows for every X orthogonal to Haar invariants in any fixed d sector that
\[
 \frac1L\sum_{j=0}^{L-1}\|[J_{v_j},X]\|^2
  \ge \left[4-8\eta-2(1+.84)(1+2p^{22}/N)-4\mu\right]\|X\|^2>.312\|X\|^2 .
\tag{6}
\]
In the last inequality use \(N\ge p^{34}\), \(\eta=.000943,\ \mu=.000041\). For any X in the full Haar complement, sum this inequality over d: for fixed v the shifted different d+v sectors remain orthogonal. This does not assume the bare transport preserves each individual d over time; the averaging acts on one fixed X and equation (6) is valid uniformly after orthogonal decomposition. In particular it applies to the actual approximate P-vector g of F7.

## 5. Exclude approximate kernels and deduce the actual finite result

For n=34 set \(c=.046\). For \(35\le n\le41\) put \(m_0=5N/4\) (real lower bound on m) and \(c=2000/(\beta^2m_0)\), which lies in \((0,.046]\). All these literal values satisfy \(|\beta|\le10^{-12}\). F7 shows that a would-be approximate kernel at \(|z|\ge1-c\beta^2\), weighted residual \(\varepsilon=10^{-6}c\beta^2\), would obey
\[
 I(g)\le2.00002c,\qquad \delta=\|Dg-\zeta g\|<4.2\beta^2\sqrt c .
\]
The physical \(g_{\pm(7,0)}=.45\) imply \(I(g)\ge.405\|[J_{(7,0)},g]\|^2\): the positive and negative commutator norms coincide because the collective operator \(J_v\) is normal (\([J_v,J_v^*]=0\)), hence its adjoint differential is normal. Exact metaplectic transport and telescope using \(\|[J_v,\cdot]\|\le4\) give the contradictory upper
\[
 \frac1L\sum_{j=0}^{L-1}\|[J_{v_j},g]\|^2
       \le \left(\sqrt{2.00002c/.405}+16.8L\beta^2\sqrt c\right)^2
       < .228. \tag{7}
\]
The numerical guard checks this strictly using rationals at all eight n; one can bound the two summands separately, but the stated check evaluates their squared combination with a rational square inequality. For n34 c=.046 is the largest contribution and the second term is very small; for n41 c is tiny and the transport term remains \(<.008\). In particular (6) has substantial slack. Thus the F7 near-kernel is excluded with the exact residual tolerance. The genuine full-cover resolvent then yields its complete-channel bound
\[
       \frac{3.4\cdot10^9}{c\beta^2}N^4e^{-c\beta^2(m-1)} .
\]
For n34 and \(m\ge m_0\), its decimal logarithm is rigorously below −515 by the accompanying rational exponential comparison; for later n, \(c\beta^2m_0=2000\) and the prefactor is exactly \(2.125\cdot10^6 N^5\), so even at n41 its decimal-log upper is below −531. The difference between m and m−1 costs \(c\beta^2<10^{-20}\). The bound is uniform at every h and m in the stated corridor and indeed for all later times. This finishes the finite theorem subject to the separate quantitative-audit gate.

**Scientific boundary.** No conclusion about larger n at fixed literal strength follows. The qualitative F6 theorem independently handles every \(\beta=N^{-a}\), \(0<a<1/2\), and a subpower weak corridor. Here the exact long-arc estimates and residual parameters specifically bridge the finite levels 34–41, including same-return full conditional operator, with all constants audited separately. No proof of the pinned BGS law, which would require new pin control, is being asserted.

