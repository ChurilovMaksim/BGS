# Arbitrarily many separated transpositions in physical hard action cells

**BGS-TRACE-601.** 12 December 2026. Work at the original fixed physical
\(F\), \(\tau=10^{-80}\), true odd-\(N\) rooted coefficients and compact
Heisenberg band \(a_*N\le m\le b_*N\).
Write (A) for the [fixed half-density action chart and exact paired
kernel](physical_native_four_switches_intrinsic_cell.md). The improved
local signed estimate is from the [two-graph theorem](physical_native_intrinsic_cell_two_graphs.md).
Here the number of disjoint transpositions is allowed to grow, and
all matchings are included whose partner is a single cycle. The
cell, separation, and goodness assumptions remain restrictions;
there is no claim for arbitrary permutations or the full form factor.

## 1. The selected family and bounds

Take a positive integer \(S=S_N\ge2\) with \(S^2\log N=O(N)\). Put
\[
 J=\lceil C_* S\log N\rceil,\qquad L=20J,\qquad
 r=(2\pi N)^{-1/2},\qquad h=r^2.
\]
Here \(C_*\) is a sufficiently large absolute constant for the fixed map and band, chosen below independently of \(S\). Use one common goodness condition for all sizes: the source \(p\) has no two distinct offsets that stay within the fixed small cone tolerance for \(J\) consecutive dates anywhere on its cycle.

For \(2\le s\le S\), put \(n=2s\). On the source take a cyclic set of \(n\) distinct cuts \(a_0,\ldots,a_{n-1}\), with positive cyclic gaps \(l_i=a_{i+1}-a_i\ge L\), subscripts cyclic. Let \(c(i)=i+1\bmod n\) and \(I_i=[a_i,a_{i+1})\). Choose the label 0 so that the **midpoint**
\(p_{a_0+\lfloor l_0/2\rfloor}\)
is lexicographically least in \([0,1)^2\) among the \(n\) arc midpoints. A good source is primitive, so this is unique even if all gaps agree. Label the others in positive source order. The rule is applied before the cell tests.

Take any fixed-point-free involution \(\pi\) on the \(n\) labels such that \(\pi c\) is a single cycle. This defines the target word: after \(I_i\) follow \(I_{\pi(i+1)}\). At the resulting jump the source endpoint \(a_{i+1}\) goes to \(a_{\pi(i+1)}\). Thus every transposition appears once in each direction. For each unordered pair \(i<\pi(i)\) use the base \(a=p_{a_i}\), partner \(b=p_{a_{\pi(i)}}\), and the fixed classical
half-density cell of (A), at scale \(r\):
\[
 d\le |x|\le2d,\qquad |xy|\le \pi_{\rm num},\qquad (x,y)=(U',V')/r.
\tag{cell}
\]
Here \(d>0\) is fixed, \((U',V')\) are the intrinsic coordinates of (A), and \(\pi_{\rm num}\) distinguishes the real constant from the permutation. Let \(q\) be the true periodic shadow of the target word. Keep distinct primitive orbit pairs only.

Let \(T_s\) be the ordinary complex sum of \(\overline{\beta(p)}\beta(q)\) over the selected ordered orbit pairs of size \(s\) with both roots arbitrary, equivalently \(m^2\) times the unrooted sum. No smooth multiplier, phase averaging, or multiplicity weight is inserted. Let \(T_{s,\mathrm{abs}}\) replace terms by magnitudes, and \(T_{s,+}\) use the half interval \(|j|\le \pi_{\rm num}h/2\) in each hard cell. An impossible size has zero sum.

**Theorem.** These families are disjoint across sizes and count each pair once up to the two root choices. Odd \(s\) cannot occur. In the fixed intrinsic cell,
\[
 \sum_{2\le s\le S}|T_s|=O(N^{-49/50}),\qquad
 \sum_{4\le s\le S}|T_s|=O(N^{-74/25}).
\]
The bounds are uniform at the stated growing order.

Set \(M_s=\#\{\pi:\pi^2=1,\ \pi(i)\ne i,\ \pi c\ \text{one cycle}\}\) and, for \(2sL\le m\),
\[
 B_{m,s,L}=\frac{m}{2s}\binom{m-2sL+2s-1}{2s-1}.
\]
For feasible even \(s\),
\[
 \begin{split}
 T_{s,\mathrm{abs}}&=(1+o(1))\,m\,M_s B_{m,s,L}
                                  \left(\frac{2\log 2}{N}\right)^s,\\
 T_{s,+}&=(1+o(1))\,m\,M_s B_{m,s,L}
                                  \left(\frac{2\log 2}{\pi_{\rm num}N}\right)^s .
 \end{split}                                                     \tag{3}
\]
The errors are uniform in \(s\); the second \(o(1)\) may be complex. Section 4 proves the exact closed formula for the matching count. The sign of \(\pi c\) compared with \(c\) requires \(s\) even. Conversely \(\pi(i)=i+s\bmod 2s\) gives one cycle when \(s\) is even since \(\gcd(s+1,2s)=1\).

At constant \(S\), gaps need only be a sufficiently large constant times \(\log N\). For any \(S\to\infty\) the gap cutoff is \(O(S\log N)\). For example take
\[
 S=\max\!\left(2,\left\lceil\sqrt{\frac{b_*N}{40C_*\log N}}\right\rceil\right).
\]
Then \(2L S\ge b_*N\), so **every possible size** obeying the common separation \(L=O(\sqrt{N\log N})\) is included, with no further upper cutoff. The size is not taken arbitrarily large at a fixed logarithmic gap using a nonuniform argument.

## 2. Uniqueness with an unknown number of switches

The inverse and tracking proof of (A) §5 is uniform in the number of jumps: the cyclic Green inverse acts on the sup norm with bound less than 2, the nonlinear Lipschitz constant is \(10^{-70}\), and every jump is \(O(r)\) in the intrinsic cell. Thus the shadow is unique near the reference with error \(O(r)\). It tracks the prescribed source offsets on each closed arc, with the two predictions both valid within \(O(r)\) at a switch. Each jump changes the source offset by \(a_{\pi(i)}-a_i\not\equiv0\bmod m\). Nonadjacent offsets need not be distinct.

For two descriptions of the same primitive ordered pair with the same root clocks, every common run of \(J\) dates enforces identical source offsets there, by goodness. Each switch must have a switch of the other description within \(J\): otherwise the preceding and the following \(J\) dates would force its two distinct adjacent offsets to agree. The argument works in **both directions**. Separation \(L\ge20J\) gives a bijection, hence the same number of switches and the same cyclic order. Comparing \(J\) dates beginning \(J+1\) dates after each matched switch, and similarly before it, identifies its two offsets. Along a nonempty slide, including both endpoints, the incoming and outgoing source predictions stay \(O(r)\)-close by the two descriptions. The scaled unstable component at both endpoints is between \(d-o(1)\) and \(2d+o(1)\) in absolute value, including endpoint reversal by the Lipschitz frame. The forward inequality \(|H_{i+1}|\ge5|H_i|-O(r)\) in (A) §7 forbids even a one-date slide. Thus the switches and offsets coincide exactly.

Each outgoing interval now specifies its source start, length and source end. The incoming endpoint and the next outgoing start determine the transposition at each jump; they reconstruct the unordered pairing of the cuts. The midpoint rule fixes the labels and therefore the permutation uniquely. A target rotation of the good source is impossible, since at least one of the distinct adjacent offsets differs from that rotation and persists on a long interval. This proves the claimed once-counting across all matchings and sizes.

## 3. Product approximation with a size-dependent precision budget

We give details because a fixed polynomial error for each growing-order sum is insufficient. Let \(A_N=N^{-20S}\). All estimates below can use \(N^{-30S}\) before elementary losses. On the full selected domain the product of the \(s\) local kernels \(K_N\) of (A) (14) has uniformly bounded modulus. Indeed each has log modulus \(O(r)\) by the geometric contracting tails and the Hölder estimates for the physical coefficients; \(S r=O(1/\sqrt{\log N})\).

Take collars \(H_0=\lceil100 S\log N\rceil\). Increase \(C_*\) to have \(4H_0+4<L\). The exact same comparison of the true cyclic shadow with isolated single jumps as in (A) §5 gives
\[
 \overline{\beta(p)}\beta(q)=e^{S_m p_h(p)}
 \left[\prod_{i<\pi(i)}K_N(p_{a_i},p_{a_{\pi(i)}})+O(A_N)\right].
\tag{4}
\]
The letter \(S_m\) denotes the length-\(m\) orbit sum, not the size parameter \(S\). For clarity the scalar localization errors are at most \(C(m+nH_0)5^{-H_0/2}\) and the phase errors at most \(CN(m+nH_0)5^{-H_0}\). Each opposite chord cancels exactly, there is no long-distance phase expanded across unrelated jumps, and the closed-period \(p_0\) identity is used before localization. The exponential transverse trace error is smaller than \(A_N\) since \(S\log N=o(N)\). Products on the slightly enlarged masks obey the same uniform bounds. This accounts for a growing number of edges, not just a fixed collection.

For fixed cuts, pairing, and target root convention the source-to-shadow map is injective by the same permutation reversal and expansivity as in (A). Imprimitive targets therefore cost \(O(m\lambda^{m/2}5^{-m})\) in source mass. The bad-source midpoint bound of (A) §7, with padding proportional to \(J\), costs \(O(m^2 5^{-J})+O(e^{-c m})\) under \(e^{S_m p_h}\). For feasible sizes \(m\ge4L=80J\), the padding can be chosen to keep a macroscopic free gap: in midpoint comparison a central coding window of radius \(2J\) determines the two endpoint positions to \(O(5^{-2J})\) by the small Markov rectangles and the broad-cone estimate (16) of (A), and the shorter forward separation is at most \(m/2\). Equivalently a fixed finer partition can first be used. Thus these exclusions are \(O(A_N)\) per schedule by choosing \(C_*\) sufficiently large. None of these errors is multiplied by more than the bounded ratio implicit in (4).

Write \(\mu_h,\nu_h,P_h\) for the normalized symbolic law, its physical projection and the pressure of \(p_h\), as in (A) §6. The following estimate holds for each ordered choice of gaps and matching **including** the lexicographic condition at the midpoints:
\[
 \sum_{p\ {\rm selected}}\overline{\beta(p)}\beta(q)
       =e^{mP_h}\left[\frac1n I_N^s+O(A_N)\right],\qquad
 I_N=\int 1_{\rm cell}\,K_N\,d\nu_h^{\otimes2}.
\tag{5}
\]
The same formula holds for the absolute or half-cell versions, replacing \(I_N\) accordingly. The sum in (5) includes all source roots and one assigned target root. Here are the uniformity details.

* **Cyclic words of growing count.** There are \(2n\) observation dates: the cuts and the midpoints. They are separated by at least \(10J-1\). Take a centered code radius \(R_0=\lceil C_1 S\log N\rceil\), with \(C_1\) chosen before the final choice of \(C_*\). For joint atoms the relative cyclic estimate of (A) §6 now has multiplicative factor \(\exp O(\vartheta^{g/2}+2n q^{g/2})\), where \(g\) is the minimum free gap in symbols and \(0<\vartheta,q<1\). To see this, anchor one prefix of length \(\lfloor g/2\rfloor\) and apply the positive rank-one estimate after each word. The relative errors multiply, giving the displayed exponential; distortion at the closing prefix is still a single geometric sum. Since \(g\ge10J-2R_0-3\), this relative error is \(O(N^{-30S})\) for a sufficiently large \(C_*\). There is no sum of inverse atom probabilities. The geometric/symbolic discrepancy costs \(O(e^{-c m})\) for a bounded mark, independently of the number of dates.
* **Hard walls and order tests.** Truncating the local sums at \(H_0\) costs \(O(N^{-30S})\) even after summing over \(s\) factors. The Hölder cost of each truncated factor is at most \(N^{C_2 S}\) since \(B^{H_0}\le N^{C_3 S}\). The charts and scaled walls cost only a fixed polynomial. Thus \(C_1\) can be chosen so that the oscillation of each factor and scaled wall on localized product words, and the physical diameter of each word, are at most \(N^{-35S}\). Products lose only a factor \(O(s)\) since their moduli on enlarged supports are bounded; one may equivalently use \(C^s\), absorbed by the available margin. Ambiguous words for one hard cell are localized in scaled strips of volume \(O(N^{-35S}r^2)\) under area. Ambiguous comparisons among midpoint positions lie near first-coordinate seams or pairwise first-coordinate equalities of width \(O(N^{-35S})\), of total volume \(O(n^2 N^{-35S})\). No independence of microscopic events on a single trajectory is assumed here.
* **Transferring those small positive masses.** The auxiliary-period proof of (A) (17) at word length \(O(S\log N)\), with a free auxiliary gap \(C_4 S\log N\), gives the relative ratio \(\exp O(S\log N/N^2+N^{-35S})\). On \(2n\) words the cost is \(\exp O(S^2\log N/N^2+n N^{-35S})=O(1)\). Hence the strip bounds hold also under the independent \(\mu_h\) laws. The cyclic comparison then controls the actual periodic words. These larger auxiliary words are used **only for positive boundary estimates**.
* **After separating the words** the cut positions are independent \(\nu_h\) draws; the \(s\) local factors are functions of disjoint pairs, and the midpoint comparison is independent of every one of them. For the latter the probability of label 0 being least is \(1/n\) by exchangeability up to \(O(N^{-30S})\) from equality events already bounded above. In fact exact equalities have probability zero by nonatomicity, but this is unnecessary. The estimates on ambiguous and truncated atoms now give (5). Crucially, after this factorization each single \(I_N\) is estimated using the original \(O(\log N)\)-word comparison of (A) (18), *not* with the growing padding of this section. This keeps the constants and powers in the local bounds independent of \(S\).

## 4. Exact matching number, without invoking an enumeration formula

Write \(n=2s\), \(c=(0\,1\cdots n-1)\) and let \(\pi\) be uniformly random among fixed-point-free involutions. In the permutation representation on \(\mathbb C^n\) put \(a=(1,\ldots,1)\), \(V=a^\perp\). For a permutation \(g\), write \(\chi_k(g)=\operatorname{Tr}(\bigwedge^k g|_V)\). The determinant
\[
  \det(I-g|_V)=n\,1_{\{g\text{ is an }n\text{-cycle}\}}
\tag{count}
\]
vanishes if there are at least two cycles because then \(V\) contains a fixed vector; for a single cycle the quotient \((1-t^n)/(1-t)\) at \(t=1\) gives \(n\).

The average of \(\bigwedge^k\pi\) acts by a scalar on \(\bigwedge^k V\). To see this directly, work first in the full exterior basis \(e_I\), \(|I|=k\). The average commutes with every permutation by conjugacy invariance. Its \(I,J\) entry vanishes when \(|I\setminus J|\ge2\), by composing with a transposition in \(I\setminus J\) fixing \(e_J\) and negating \(e_I\). The diagonal is constant, and the entries with \(|I\setminus J|=1\) form a single orbit up to the exterior signs. The equivariant matrix \(a\wedge\iota_a\), where \(\iota_a\) is contraction by \(a\), has a nonzero entry \(\pm1\) on each of these positions. Subtracting a scalar multiple of it removes all off-diagonal entries simultaneously. On \(\bigwedge^k V\) this map vanishes, proving the scalar assertion; \(k=0\) is immediate. Its scalar on the averaged representation is \(\chi_k(\pi)/\binom{n-1}{k}\), where the trace is common to the class.

By (count), the determinant expansion and \(\chi_k(c)=(-1)^k\) from \((1-(-t)^n)/(1+t)\),
\[
 \Pr(\pi c\text{ one cycle})
   =\sum_{k=0}^{n-1}\frac{\chi_k(\pi)}{n\binom{n-1}k}.
\]
Elementary beta integration gives \(1/[n\binom{n-1}k]=\int_0^1 x^k(1-x)^{n-1-k}dx\); the numerator polynomial is \(\sum_k \chi_k(\pi)t^k=(1-t)^s(1+t)^{s-1}\). The sum thus equals \(\int_0^1(1-2x)^s dx\). Multiplying by the total number \((2s)!/(2^s s!)\) proves
\[
 \boxed{M_s=0\ \text{for odd }s,\qquad
 M_s=\frac{(2s)!}{2^s(s+1)!}\ \text{for even }s.}
\tag{matchings}
\]

## 5. Exact packing polynomial and the resummed coherent subtotal

For even \(2\le s\le S\), define
\[
 P_s=\prod_{j=1}^{2s-1}\left(1-\frac{2sL-j}{m}\right)
   \quad(2sL\le m),\qquad P_s=0\quad(2sL>m),\qquad
 z=\frac{m^2 I_N}{2}.
\]
Here \(P_s\) is a packing factor, distinct from the pressure \(P_h\). Inserting (matchings) into (5) gives the finite uniform formula
\[
 T_s=e^{mP_h} m\,P_s\frac{z^s}{(s+1)!}+O(R_s N^{-20S}).
\tag{packing}
\]
This holds also for the absolute or half-cell versions with their respective \(I_N\); a small-\(z\) argument is **not** appropriate for those positive leading terms. If \(s\) is feasible then \(0\le1-P_s\le 4s^2 L/m\) by the product inequality, also true in the infeasible case by definition. For \(|z|\le1\), summing (packing) and comparing with the convergent Taylor series gives
\[
 \sum_{2\le s\le S} T_s
 =e^{mP_h}m\left(\frac{\sinh z}{z}-1\right)
 +O\left(L|z|^2+
       m\frac{|z|^{s_+}}{(s_++1)!}+N^{-10S}\right),
\tag{resummed}
\]
where \(s_+\) is the smallest even integer \(>S\) and the quotient at 0 is 1. Indeed \(\sum_{s\ge2}s^2|z|^s/(s+1)!=O(|z|^2)\) and the omitted Taylor tail has successive ratios at most \(1/2\). Formula (packing), not its relaxed approximation (resummed), retains the finite-gap packing if a small absolute error is needed. Neither expression identifies a nonzero leading signed coefficient without evaluating \(I_N\).

## 6. Uniform signed and positive estimates

The individual \(I_N\) uses the precise \(O(\log N)\)-word measure comparison,
after the product reduction (5). By the two-graph theorem's local signed
bound, \(I_N=O(N^{-2-99/100})\). Thus \(|z|\le C N^{-99/100}\).
Summing the absolute values of (packing) over even \(s\ge2\) costs
\(O(m|z|^2)=O(N^{-49/50})\); starting at \(s=4\) costs
\(O(m|z|^4)=O(N^{-74/25})\). These estimates also sum absolute signed
contributions over individual admissible cut sets and matchings,
since (5) has a common absolute bound per placement and its count
is the same. In the error term, \(R_s=m^2 M_s\binom{m-2sL+2s-1}{2s-1}\)
or any bound by all labeled schedules suffices; summing the crude
\((CN)^{2s+2}\) count times \(N^{-20S}\) gives \(O(N^{-10S})\).
The use of \(R_s\) in (packing) does not assume cancellation of errors.

For the absolute and half-action versions the respective local
factors are \(2\log 2/N\) and \(2\log 2/(\pi_{\rm num}N)\)
times \(1+O(r)\): in the intrinsic chart the classical mass is exact,
and the physical modulus/phase and pressure comparison in (A),
equations (11), (13), (14), (18), costs at most this relative error.
The latter suffices for \(s r=o(1)\), and \(e^{mP_h}=1+O(N^{-1})\).
The residual \(N^{-20S}\) per placement is negligible even relative
to the \(s\)-th power of a local mass comparable to \(N^{-1}\).
This proves (3) with uniform relative errors. The half-action sum can
be complex, with the displayed positive real leading coefficient.

The exact finite matching and packing constants and the rooted clock
reconstruction are verified by the [execution record](../../evidence/executions/20261212/native-many-transpositions/README.md).
The result controls this family of separated transpositions on a
fixed hard chart. It does not cover short overlap clusters, long
cycles of encounter permutations, or unrestricted signed trace laws.
