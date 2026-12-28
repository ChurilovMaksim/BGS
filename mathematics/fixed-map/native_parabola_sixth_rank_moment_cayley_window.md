# BGS-TRACE-2020: an integral parabola incidence bound transfers the first six arithmetic factorial orders

## 1. Statement

Use the original zero-characteristic \(M_N,\ N=41^n\), and \(U_N(t)=e^{iNtA_N}M_N,\ u=N^2|t|\). Take the actual native Hermitian kick or, as in TRACE-2016, any Hermitian split Weyl array with uniformly bounded number of terms, bounded coefficient sum, and both translation and frequency units for each term. For each fixed \(2\le k\le6\), every compact Lipschitz or finite hard rectangle local common-origin \(k\)-factorial statistic transfers uniformly to the exact bare arithmetic law whenever
\[
                        0\le u\le b_N=O(N^{1/2-\eta}),\quad\eta>0.          \tag{1}
\]
The new orders are \(4,5,6\); TRACE-2009/2016 already give better specified logarithmic endpoints at orders two and three. For every fixed \(k\ge7\) transfer holds on
\[
          b_N=O\!\left(N^{(3k+16)/(9k+14)-\eta}\right),\qquad \eta>0.     \tag{2}
\]
There is no assertion at the half-exponent logarithmic boundary or for fixed nonzero \(\tau\). This estimate uses the arithmetic *joint* incidence of several large entries, not just row or column counts.

## 2. Simultaneous edges on an exceptional cut box

Recall the exact rank truncation of TRACE-2016 §§2–3. Fix a positive cut offset \(\epsilon<\min(1,(N/T)/8)\) and either sign; \(T=5p^{n-1},p=41\). Set \(L=u^2/N,\ J=C(1+n)^4\). Each exceptional dyadic arithmetic piece has side lengths \(X,Y\ge1\) (dyads of the two circular distances plus one), amplitude parameter \(A\), and
\[
        XY\le t_N A,\qquad t_N=C_\epsilon L J^2=o(1).
\]
Use \(H=\max(X,Y),\ h=\min(X,Y)\). Its rank \(R_j\) is at most \(C h\), and at most eight times the number of admissible tooth edges in the box at cut \(j\bmod T\). Write \(\langle\cdot\rangle=N^{-1}\sum_{j\bmod T}\). From TRACE-2016, \(\langle R_j^3\rangle\le C (XY/A)^2\). For all noncubic types its additional coarse grid bound yields \(R_j\le C(1+\sqrt{t_N})\), since there \(A/p^{r+2e_0}\le1\) (the exceptional singleton is bounded separately). Their sixth moment therefore obeys the same upper bound up to constants. We henceforth analyze cubic types.

At depth \(r\) and valuation layer \(s\) one has \(A=p^r p^{s/2}\), \(0\le s\le \lfloor2(n-2r)/3\rfloor\le n-2r-1\). Put \(Q=A^2=p^{2r+s}\mid T\). Represent the relative offsets \(x=j-l,\ y=j-l'\) by centered signed integers (\(|x|<2X,\ |y|<2Y\), each dyad a bounded union of ordinary intervals). One may break the single wrap tie arbitrarily. The class condition in TRACE-2016 implies
\[
          (ab-\kappa(l-l'))^2-4ab\kappa l'\equiv0\pmod Q
\]
after multiplying its reduced discriminant by \(p^{2r}\). Substituting \(l'=j-y,\ l-l'=y-x\) gives the same congruence at **every** cubic depth:
\[
 j\equiv\beta+\frac{x+y}{2}+\lambda(y-x)^2\pmod Q,\qquad
       \lambda=\frac{\kappa}{4ab},\ \beta=\frac{ab}{4\kappa}.            \tag{3}
\]
All denominators are \(p\)-units, and \(Q\mid T\) permits the integer lifts even across the circular cut. Equation (3) is a necessary condition, not an assertion that every edge it allows is present. A decisive uniform inequality is
\[
                     Q/H^2\ \ge\ h^2/t_N^2\longrightarrow\infty.         \tag{4}
\]
This holds even in a thin box with \(h=1\). At \(u=0\) there are no discrepancies; otherwise all sufficiently large \(N\) in the windows have the required slack.

**Two-edge energy.** Let \(E_j\) count all offset pairs of the box obeying (3), a majorant for the number of actual edges, and write \(d_i=y_i-x_i,\ v_i=x_i+y_i\) for two pairs. To hit the same cut they must satisfy
\[
              2\lambda(d_1^2-d_2^2)\equiv v_2-v_1\pmod Q.              \tag{5}
\]
For each of \(O(H)\) integer choices of \(v_2-v_1\), there is at most one possible integer \(m=d_1^2-d_2^2\) of magnitude \(O(H^2)\): the multiplier is a unit and (4) makes the whole range shorter than \(Q\). If \(m\ne0\), the identity
\((d_1-d_2)(d_1+d_2)=m\) gives \(O_\delta(N^\delta)\) ordered choices of \((d_1,d_2)\), for every \(\delta>0\), by the divisor bound. If \(m=0\), then \(v_2-v_1=0\) by (4), and \(d_1=\pm d_2\) gives \(O(H)\) choices in this *single* case. For each resulting triple \((d_1,d_2,v_2-v_1)\) there are \(O(h)\) ways to choose the first pair: use its coordinate on the shorter side and \(d_1\). This fixes \(v_1,v_2\) and hence the second pair. Thus there are only \(O_\delta(N^\delta H h)\) compatible ordered pairs of offsets, including equal edges. Given the first pair, (3) fixes \(j\bmod Q\), so at most \(T/Q\) cuts can contribute. Consequently
\[
                          \langle E_j^2\rangle
                       \le C_\delta N^\delta Hh/Q .                      \tag{6}
\]
Here and below the elementary bound for the number of divisors \(d(b)\ll_\delta b^\delta\) is enough: write \(b=\prod q^a\). For primes \(q\ge2^{1/\delta}\), \(a+1\le 2^a\le q^{\delta a}\); each of the finitely many smaller primes contributes at most \(\sup_{a\ge0}(a+1)q^{-\delta a}<\infty\) after removing \(q^{\delta a}\). Relabel the arbitrary exponent when \(b=O(N^2)\).

## 3. Short-box rigidity of the parabola

Uniformly at each cut,
\[
                     R_j\le C_\delta N^\delta (Hh)^{1/4}.                \tag{7}
\]
If \(h^3\le H\), then \(R_j\le C h\le C(Hh)^{1/4}\). Suppose \(h^3\ge H\). Split the shorter side into its at most two arcs and the longer side into \(O(1+\sqrt H/h)\) integer intervals of length at most \(\ell=\min(H,\lceil h\sqrt H\rceil)\), up to a fixed factor. In one resulting box, fix an edge \((d_0,v_0)\), if any. For every other edge form integer differences
\[
             m_i=d_i^2-d_0^2,\qquad t_i=v_i-v_0.
\]
On that box \(|d_i|=O(H)\), \(|d_i-d_0|+|t_i|=O(\ell)\), since \(\ell\ge h\). By (3), \(t_i\equiv-2\lambda m_i\bmod Q\); hence \(Q\) divides \(m_i t_k-m_k t_i\). Its absolute value is \(O(H\ell^2)=O(H^2h^2)\): this is why the long side was cut into shorter intervals. As \(H^2h^2/Q\le t_N^2=o(1)\), every such determinant is **zero over the integers**.

If all \(m_i=0\), also \(t_i=0\), giving at most two edges since \(d_i=\pm d_0\). Otherwise some \(m_i\ne0\); its \(t_i\) is nonzero by (4) and the unit coefficient in (5). There is a rational number \(a_1/b_1\ne0\) in lowest terms, \(b_1>0,\ b_1=O(H^2)\), with \(t_i=a_1m_i/b_1\) for every edge by vanishing determinants. In particular \(d_i^2\equiv d_0^2\bmod b_1\). If \(b_1=\prod_q q^{a_q}\), these roots belong to at most \(4^{\omega(b_1)}\) classes modulo \(B=\prod_q q^{\lceil a_q/2\rceil}\ge\sqrt{b_1}\) (take \(B=1\) for \(b_1=1\)). Here is the full elementary justification. A square root of a right side zero modulo \(q^a\) is divisible by \(q^{\lceil a/2\rceil}\). Otherwise its valuation \(v\) is prescribed with \(2v<a\). After division the unit square roots give at most two classes modulo \(q^{a-2v}\) for odd \(q\) and at most four for \(q=2\). For the latter, two odd roots \(z,z'\) have \(2^{a-2v}\mid(z-z')(z+z')\), with one factor of valuation exactly one when the exponent is at least two, hence \(z\equiv\pm z'\bmod 2^{a-2v-1}\); the small exponents are immediate. Lifting back gives classes modulo \(q^{a-v}\), in particular the desired coarser modulus. The Chinese remainder theorem proves the claim. Finally \(4^{\omega(b_1)}\ll_\delta N^\delta\), by absorbing four into \(q^{\delta'}\) for each sufficiently large prime and bounding the finite remaining set.

Within each such progression \(d=d_*+Bz,\ z\in\mathbb Z\), the coordinate on the narrow side is \((v_i+d_i)/2\) or \((v_i-d_i)/2\), with \(v_i=v_0+a_1(d_i^2-d_0^2)/b_1\). This is a quadratic in \(z\) with leading coefficient of absolute value \(|a_1|B^2/(2b_1)\ge1/2\). Its values must lie in an interval of length \(O(h)\), so only \(O(1+\sqrt h)\) integers \(z\) can qualify. Indeed complete the square: on each of its two monotone half axes the preimage of a value interval of width \(O(h)\) has length \(O(\sqrt h)\), independently of the vertex and the position of that interval. Each value of \(d\) fixes \(v\) and both offsets. Thus at most \(C_\delta N^\delta\sqrt h\) edges lie in each short box. Restoring the longer side gives
\[
 R_j\le C E_j\le C_\delta N^\delta\big(\sqrt h+\sqrt{H/h}\big)
       \le C'_\delta N^\delta (Hh)^{1/4}
\]
when \(h^3\ge H\), using \(h\le H\). This proves (7) for all aspect ratios. No equidistribution of incomplete quadratic sums or irrationality estimate for \(\kappa\) was assumed.

## 4. Sixth rank moment and spectral consequences

As \(R_j\le C E_j\), combining (6) and (7), with the loss exponent reduced first, gives
\[
                    \langle R_j^6\rangle
           \le C_\delta N^\delta (Hh)^2/Q
           \le C_{\delta,\epsilon} N^\delta L^2 J^4.                   \tag{8}
\]
All simple and terminal pieces obey this bound as noted in §2. By the rank summation of TRACE-2016, the total cut inertia discrepancy satisfies
\[
                      \langle(D^\pm)^6\rangle
              \le C_{\delta,\epsilon}N^\delta L^2 J^{10}.             \tag{9}
\]
Indeed the triangle inequality in \(\ell^6\) over at most \(J\) terms multiplies sixth powers by \(J^6\); all nonexceptional pieces together with the higher tangent correction have norm less than one *before* applying the rank inequality. On (1), choose \(\delta<4\eta\) and absorb the fixed logarithmic powers. The lower fixed cut moments also vanish by Hölder (the normalized total mass \(T/N\) is bounded).

For clarity, a sharper maximum than that used in TRACE-2016 also follows from (7). Set \(B_0=C_\epsilon L J^2 N^{1/3}\) and \(P=p^r\). On a cubic box \(A=P p^{s/2}\le N^{1/3}P^{1/3}\). The incidence rank bound (7) and the coarse global grids of TRACE-2016 give respectively
\[
  R_j\le C_\delta N^\delta B_0^{1/4}P^{1/12},\qquad
  R_j\le C(1+B_0^{1/2}P^{-4/3}).
\]
For \(B_0\le1\) the second bound suffices. For \(B_0>1\) use the first for \(P\le B_0^{3/17}\) and the second otherwise: both are \(O_\delta(N^\delta(1+B_0^{9/34}))\). The noncubic exceptional ranks are \(O(1)\). Summing at most \(J\) terms and using (9) yields, for any fixed \(k\ge7\), a bound
\[
 \langle(D^\pm)^k\rangle
 \le C_{k,\delta,\epsilon} N^\delta L^2 J^{10}
                [J(1+B_0^{9/34})]^{k-6},                            \tag{10}
\]
where the arbitrary loss in the separate estimates is chosen small enough depending on \(k\). For \(u=O(N^\alpha)\) with \(\alpha>1/3\), its non-logarithmic exponent, apart from \(\delta\), is
\[
 4\alpha-2+(k-6)\tfrac9{34}(2\alpha-2/3)
       =\tfrac{(9k+14)\alpha-(3k+16)}{17}.
\]
For \(\alpha\le1/3\) it is at most \(-2/3\). Choosing the free \(\delta\) after the fixed power margin in (2) proves vanishing.

The pole-inclusive half-open counts and unmatched-bin argument of TRACE-2016 §4 transfer these native cut bounds to the stated factorial readouts; this is not an inference from weak convergence of local processes. The canonical pair window is already stronger at its logarithmic endpoint in TRACE-2009. The extra incidence and integer-point bounds apply to a fixed bounded number of oriented unit Weyls; they do not justify replacing this by arbitrary growing Wiener support. There is no claim of identifying the pinned microscopic law at fixed strength.

**Why six is natural for this incidence estimate, not asserted optimal for the propagator.** For the abstract graph congruence \(j\equiv(x+y)/2+(y-x)^2\pmod Q\), take a large power of two \(H\), an odd modulus \(Q\gg H^4\), and integer cuts \(3H\le j\le3.05H\). There are \(\gg\sqrt H\) even integers \(d\) with \(1.2H\le d^2\le1.3H\). Set \(x=j-d^2-d/2,\ y=j-d^2+d/2\). For large \(H\), both \(1+x,1+y\in[H,2H)\). These offsets satisfy the graph congruence; each coordinate strictly decreases with the selected positive \(d\)'s. They form a matching of size \(\gg\sqrt H\) at each of \(\gg H\) such cuts. The matching size thus has \(k\)th normalized moment \(\gg H^{1+k/2}/Q\), of order \(H^4/Q\) at \(k=6\). This illustrates the barrier for arguments using only support/structural rank; it is not a native matrix lower bound or a counterexample to a larger true corridor.
