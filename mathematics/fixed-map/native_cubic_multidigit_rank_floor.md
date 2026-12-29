# A cubic-in-level unconditional independent-charge budget across the actual arithmetic tower

Use only the original \(N=41^n\) root families and the same literal coupling as
the two companion proofs. Let
\[
  B(n)=8n+7\binom n2+8\binom{n+1}{3}.
\]
For every finite set \(S\) of distinct tower exponents the joint scaled
generator-difference space has rational dimension at least
\(\sum_{n\in S} B(n)\). Consequently **any** \(B(n)\) or fewer
rationally independent balanced charge readings at each selected level
are jointly algebraically independent, by the mixed-rank theorem; a level
can use its own actual phases, its own positive inverse-secular coordinates,
or one of the nonresonant coordinate systems specified there. In particular,
on a single level fewer than \(B(n)\) independent readouts do not
algebraically determine the actual \(V_N\). This is information about
the literal physical spectrum, not a local metric estimate or a solution
of its microscopic limit. The cubic floor is not claimed optimal.

## 1. The actual joined differences and two jet comparisons

Use the prime and normalization of TRACE-826 and TRACE-1354:
\(v=v_{\pi_n}\), \(v(41)=e_n=40\cdot41^{n-1}\), \(v(\eta)=1\),
\(\theta=(200a-180)/(-49\eta^2)\). Each base branch \(\beta\) has split
and slope orders \(s=s_\beta\in[0,7]\), \(m=m_\beta\in[8,15]\).
For a join scale \(Q=41^j\), \(1\le j\le n-1\), put \(h_Q=Q/41\),
\(d_Q=(\zeta_N^Q-1)/\eta\) (valuation \(Q-1\)).
\(\Delta_Q\) denotes the forward **difference on the actual integer tile
label** by \(h_Q\), not differentiation in a physical coupling. All
differences below start with lower tile label zero in the fixed branch.
Up to three shifts, repeated shifts allowed, remain within the actual
index range since \(3\cdot41^{n-2}<41^{n-1}\). At an intermediate
larger join all selected smaller shifts likewise remain legal lower
prefixes. Supplied nonarchimedean error bounds are coefficientwise on
the indicated Tate disks; \(O_v(c)\) means valuation at least \(c\).

The audited TRACE-1354 source
*Exact two- and three-occupation additive rigidity of the literal
41-power generator* gives explicit first-/second- and cubic-root/macro-
derivative expansions. We use its **estimates**, not the additive Sidon
conclusion by itself. For a lower tile branch \(\mu_r(u)\) write
\(\mu_1=\mu'_r(0)\), \(\mu_2=\mu''_r(0)/2\).
At a fixed lower shift \(q=41^j\), a higher tile admitting that shift
obeys the following two comparisons at zero:
\[
 v(\Delta_q\mu')=q-1-s,\qquad
 v(\Delta_q\mu'')=q-1-2s-m.                                            \tag{1}
\]
The first is TRACE-1354, “Derivative separation”. We check the second,
including the potentially dangerous first open endpoint.

For \(q\ge1681\) the join error relative to the translated child branch is
strictly above \(3q-3-2s-m\) on the disk \(v(u)\ge q-1\), as proved
in TRACE-1354, “Persistence through higher joins”. Taking two derivatives
at zero costs at most \(2(q-1)\) in valuation. The second derivative of
the translated child at digit \(a\) is
\(\zeta_N^{2qa}\mu''(u_a)\), \(u_a=(\zeta_N^{qa}-1)/\eta\) at zero.
Compare \(a=1\) to \(a=0\). The factor \(\zeta_N^{2q}-1\) costs \(q\);
multiplication by \(\mu''(u_1)\) of valuation \(-s\) is negligible at the
desired order. Furthermore
\[
 \bigl(\mu''(u_1)-\mu''(0)\bigr)/u_1
 =2\{\mu[u_1,u_1,u_1,0]+\mu[u_1,u_1,0,0]+\mu[u_1,0,0,0]\}.
\]
This follows by three successive replacements of a repeated argument in
second divided differences. The three third divided differences have the
same nonzero leading residue and valuation \(-2s-m\) on this disk by
TRACE-1354; \(6\) is a 41-adic unit. Multiplication by \(u_1=d_q\)
gives the second valuation in (1). All higher, zero-digit joins change
each second derivative by strictly larger valuation: a join at \(R>q\)
has second derivative error \(>R-1-2s-m\) and its zero-digit affine
shift is the identity.

At \(q=41\) use the actual first-join formula of TRACE-1354, “First
join”, not the later persistence bound. With \(d=d_q\), \(T=u/d\), this
formula through error \(O_v(V+1)\) on the unit Tate disk is
\[
 \beta(u_a)+K\bigl[
  {\bf1}_{a>0}(T+a)^4-{\bf1}_{a<40}(T+a+1)^4\bigr],
 \quad v(K)=V=3(q-1)-2s-m,
 \quad u_a=(\zeta_N^{qa}(1+\eta u)-1)/\eta .
\]
Twice differentiating at zero and subtracting the \(a=0\) branch from
\(a=1\), the bracket gives exactly \(-24K/d^2\), with valuation
\(q-1-2s-m\); this uses the actual endpoint indicators.
For the unjoined term the \(\zeta_N^{2q}-1\) contribution is negligible
as before. The earlier unjoined Taylor estimates
\(v(\beta_3)\ge-2s\), \(v(\beta_k)\ge(1-2k)s\) for \(k\ge4\)
give \(\beta''(d)-\beta''(0)\) strictly higher valuation:
the cubic term costs at least \(40-2s\), and terms \(k\ge4\) cost
at least \(80-7s>40-2s-m\), increasing thereafter because
\(40-2s>0\). The error after differentiation is \(>V-2(q-1)\).
This proves (1) at \(q=41\), with the same higher zero-digit persistence.

## 2. Mixed differences up to third order, including repeated scales

For actual unscaled \(\theta_{n,\beta,b}(0)\) the following formulas hold
with unordered scales in \(\{41,41^2,\ldots,41^{n-1}\}\):
\[
\begin{split}
 v(\Delta_{q_1}\Delta_{q_2}\theta)&=q_1+q_2-2-s,\\
 v(\Delta_{q_1}\Delta_{q_2}\Delta_{q_3}\theta)
    &=q_1+q_2+q_3-3-2s-m .                                             \tag{2}
\end{split}
\]
They are valuations of honest integer linear combinations, not Taylor
coefficients of the infinite-dimensional physical map. Here are the
details that allow distinct digit scales to be combined.

First the macro-digit expansion in TRACE-1354 at \(Q\), prefix \(r\),
implies
\[
 \Delta_Q\theta_r = d_Q\mu'_r(0)+O_v(2Q-2-s).
\]
For \(q<Q\) applying another difference to the errors still costs at least
that displayed valuation, whereas
\(v(d_Q\Delta_q\mu')=Q-1+q-1-s\) by (1). If \(q=Q\), the actual
quadratic coefficient in the macro digit \(A\) has valuation \(2Q-2-s\)
and is multiplied by \(2\) by the second forward difference; all terms
of higher order are smaller in the 41-adic norm. This proves the first line.

For the third line first compute the corresponding two differences of
the *derivative* of any tile admitting both smaller digit shifts. At
\(Q\ge1681\) the explicit derivative expansion of TRACE-1354,
“Cubic root and quadratic derivative expansions”, gives
\[
 \Delta_Q\theta'_r
 =d_Q\big(\mu''_r(0)+\eta\mu'_r(0)\big)
      +O_v(W_Q),\qquad W_Q=2Q-2-2s-m.                                  \tag{3}
\]
This uses its full digit range including higher zero digits. For \(q<Q\),
the two valuations on the difference of the parenthesis are
\(q-1-2s-m\) and \(q-s\) by (1). The former is strictly smaller.
Its total with \(Q-1\) is strictly below \(W_Q\). For \(q=Q\) use instead
the same source's quadratic derivative polynomial in \(A\), valid already
at \(Q=41\), whose quadratic coefficient has exact valuation \(W_Q\);
its second difference has leading factor \(2\). Hence for any admissible
\(q,Q\), equal or not,
\(v(\Delta_q\Delta_Q\theta')=q+Q-2-2s-m\). No case \(q<Q=41\)
occurs.

Sort \(q_1\le q_2\le q_3\). If \(Q=q_3>q_2\) apply both lower
differences to \(\Delta_Q\theta_r=d_Q\mu'_r(0)+O_v(2Q-2-s)\).
The just-computed derivative valuation gives the second line of (2)
strictly below the error; indeed \(q_1+q_2\le2Q/41\).
If \(Q=q_3=q_2>q_1\), then \(Q\ge1681\). The actual high-join root
expansion of TRACE-1354 through cubic precision gives
\[
 \Delta_Q^2\theta_r
 = d_Q^2\big(\mu''_r(0)+\eta\mu'_r(0)\big)
       +O_v(3Q-3-2s-m).
\]
Specifically its terms through quadratic order are
\(d_Q\mu_1 A+d_Q(\zeta_N^Q-1)\mu_1(A^2-A)/2+d_Q^2\mu_2 A^2\);
the cubic term is of the displayed error order. Taking \(\Delta_{q_1}\)
and (1) gives (2) strictly below the error because \(q_1<Q\).
Finally if all three are \(Q\), apply the third forward difference at
\(A=0,1,2,3\) to that source's actual macro-digit polynomial with
error \(O_v(3Q-3-2s-m+1)\); the cubic coefficient has valuation
\(3Q-3-2s-m\) also at the first join. Its multiplier \(6\) is a unit.
These cases exhaust the multiplicity patterns.

## 3. Distinct valuation classes and the unconditional budget

As all differences in (2) annihilate constants, converting from \(\theta\)
to the raw energy multiplies by a nonzero constant of \(v\)-valuation 2.
In addition to the companion's \(8n\) distinct first-order/base classes,
choose the following numerators for fractional valuations (denominator
\(e_n\)):
\[
\begin{array}{ll}
 q_1+q_2-s,& q_1\le q_2,\ 1\le s\le7,\\
 q_1+q_2+q_3-c,& q_1\le q_2\le q_3,\ 16\le c\le23 .
\end{array}                                                            \tag{4}
\]
All branch pairs \((s,m)\) needed for \(c=1+2s+m\in\{16,\ldots,23\}\)
occur in the actual table of TRACE-826 (one can use
\((0,15),(1,14),(2,13),(3,12),(4,11),(5,10),(6,9),(7,8)\)).
All seven positive split orders also occur. The residues modulo 41 of
the new quadratic and cubic classes are respectively \(34,\ldots,40\)
and \(18,\ldots,25\), disjoint from each other and from the first-order
residues \(2,\ldots,16\). Within either type equal numerators require the
same \(s\) or \(c\), and then the base-41 expansion uniquely determines
the unordered multiset of two or three powers (digits at most three,
so no carry). All numerators are positive, \(<40\cdot41^{n-1}\), and
not divisible by 41. There are exactly \(7\binom n2\) and
\(8\binom{n+1}3\) new classes (zero when no join exists).
Their reduced denominators have distinct 41-part at different levels.
A rational multiplier changes valuations only by integers; therefore no
nonempty rational combination of the selected quantities from any levels
can vanish, by uniqueness of the least valuation. The fixed scaling of
the generator energies \(N10^{-80}\) adds only integers at this place.
This proves the claimed joint lower bound and, by the separately proved
mixed exterior theorem, the stated budget for **any** chosen charge
readings at the distinguished algebraic pin.

Provenance: the selected leading arithmetic jets, individual pair scales,
derivative separation, first-join endpoint self-energy and uniform
high-join bounds are prior TRACE-826 and TRACE-1354. Here it is the loss
of precision after taking a specific pair of derivatives, the joint
mixed-digit differences of actual roots, and their large mixed-level
charge-rank consequence that are used. No fourth-order rigidity, full
generator rank \(N-1\), metric lower bounds, or BGS universality follows.
