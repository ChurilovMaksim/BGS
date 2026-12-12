# The first quantum defect between q turns and one turn: a nonzero fourth pressure coefficient

**BGS-TRACE-648**. Independently reviewed analytic source.

12 December 2026. **Analytic extension for audit** of raw_clock_zero_free_turns (Z). Use all its notation, including \(U(t)=e^{itA}M,\ t=N\tau_N,\ R\) odd, \(N=h_R,\ F_{q,R}(z)=\bar\rho^q\operatorname{tr}(U(z/q)^{qR})\), with normalized trace. Here a common **total quantum kick** z is divided among q full turns. The asymptotic statement changes the coupling and does not apply at the fixed pin as \(N\to\infty\).

## 1. Result

Uniformly for all integers \(q\ge1\) and \(|z|\le5\cdot10^{-7}\), as odd \(R\to\infty\), the analytic branch of Z satisfies
\[
 \boxed{\displaystyle
 R^{-1}\log F_{q,R}(z)=
 -\frac{\sigma^2 z^2}2-\frac{i\kappa_3 z^3}6+
 \frac{z^4}{24}\left\{\kappa_4-(1-q^{-2})\mathcal D\right\}
 +O(|z|^3/N+|z|^5).}
\tag{Q1}
\]
Here \(\sigma^2,\kappa_3\) are as in Z (the same bare cubic as in physical_parametric_echo_signed_skew); the classical fourth cumulant and the additional **positive** quantum defect are
\[
 \kappa_4=-13640224739177/64000000000000,\qquad
 .76282651181261497131<\mathcal D<.76282651181261497132 .
\tag{Q2}
\]
In particular \(F_{q,R}(z)/F_{1,R}(z)\) has the following relative transition, **not captured by the leading Gaussian**. For real \(z=z_R\to0\),
\[
 \begin{split}
 R z^4=O(1):\quad&
 \frac{F_{q,R}(z)}{F_{1,R}(z)}
 = \exp[-(1-q^{-2})\mathcal D R z^4/24]\,(1+o(1)),\\
 R z^4\to\infty,\quad q\ge2:\quad&
 \frac1{Rz^4}\log\left|\frac{F_{q,R}(z)}{F_{1,R}(z)}\right|
                 =-(1-q^{-2})\mathcal D/24+o(1).
 \end{split}
\tag{Q3}
\]
Both estimates are uniform in q. At \(z\asymp R^{-1/4}\) this is an order-one relative correction to **already small** normalized traces. The same formula at the formal endpoint \(q=\infty\) gives the normalized trace of \(\exp(iz B)\), \(B=\sum_{j<R} M^j A M^{-j}\), by the elementary matrix exponential limit at fixed R.

## 2. Why the dependence on q is exact at fourth order

At each fixed R the one-turn matrix
\[
 W(t)=\bar\rho U(t)^R=\prod_{j=0}^{R-1} e^{itA_j},
 \qquad A_j=M^j A M^{-j},
\]
has a matrix logarithm near zero \(L(t)=\sum_{j\ge1}t^j L_j\). Each coefficient is skew-Hermitian, each has trace zero by the centered generator and \(\det W=1\), and \(L_1=iB\). We use **only its derivatives at zero**, without a uniform disk for this matrix log. Put
\[
 H_{q,R}=\frac{24}R[z^4]\log F_{q,R}(z).
\]
Since \(F_{q,R}=\operatorname{tr}\exp(qL(z/q))\) near zero, the fourth ordinary Taylor coefficient is
\[
 [z^4]F_{q,R}=
 \tfrac1{24}\operatorname{tr} L_1^4+
 \tfrac1{2q}\operatorname{tr}(L_1^2 L_2)+
 q^{-2}\operatorname{tr}(L_1L_3+L_2^2/2).
\]
The linear coefficient vanishes; the fourth log coefficient further subtracts the q-independent real term \((\operatorname{tr}B^2)^2/8\). The term with \(q^{-1}\) is purely imaginary and that with \(q^{-2}\) is real. Thus exactly
\[
 H_{q,R}
 =H_{\infty,R}+q^{-2}(\Re H_{1,R}-H_{\infty,R})
       +i q^{-1}\Im H_{1,R},\qquad
 H_{\infty,R}=\frac{\operatorname{tr}B^4-3(\operatorname{tr}B^2)^2}{R}.
 \tag{Q4}
\]
It remains to establish
\[
 H_{1,R}=\kappa_4+O(1/N),\qquad
 \Re H_{1,R}-H_{\infty,R}=\mathcal D+O(1/N).
 \tag{Q5}
\]
Equations (Q4)–(Q5) and the uniform Cauchy remainder of Z imply (Q1), and hence (Q3). If taking the \(q=\infty\) endpoint beyond jets, \(W(z/q)^q\to e^{izB}\) uniformly on each compact z-set at fixed R by Taylor expansion of the matrix logarithm, and the uniform positive lower bound from Z on the scalar modulus passes to that limit.

## 3. The one-turn fourth term is classical to leading order

For an atom label u put \(g_u=(-1)^{u_1u_2}a_u\) as in Z. Define the classical Fourier functions on \(\mathbb T^2\)
\[
      f_j(x)=\sum_{u} g_u e^{2\pi i (S^ju)\cdot x},
       \qquad C(j)=\int f_0 f_j .
\]
Then
\[
 \kappa_4=\sum_{a,b,c\in\mathbb Z}
  \left[\int f_0 f_a f_b f_c -
      C(a)C(c-b)-C(b)C(c-a)-C(c)C(b-a)\right].
 \tag{Q6}
\]
This sum is finite. Sort the four times. If two consecutive times have gap \(d\ge4\), split at that gap. On an integer zero-sum tuple let v be the vector sum of the right part transported back to its first time. If the left part has l atoms, then \(|v^-|\le14(4-l)\), \(|v^+|\le14 l \lambda^{-d}\), in the projections of Z. Hence \(|v^+v^-|\le4\cdot196\lambda^{-4}<1\), so v vanishes by the integer norm \(x^2-2y^2\). The left sum must also vanish. One atom cannot vanish; a pair cannot close across such a gap by the same argument. Thus the only nonempty contribution across that gap is exactly cancelled by the indicated product of two covariances. Gaps at most 3 imply diameter at most 9. The exact guard enumerates (Q6) on that finite range.

Here are details transferring to the quantum expression. Write \(A_j=\sum_u a_u T(S^ju)\). In \(24[z^4]F_{1,R}\) sum over all ordered labelled quadruples of dates and atoms and evaluate the Weyls in **chronological order** (stable sorting within tied dates), as in Z §4. Subtract, for each temporal quadruple, the three products of pair traces for that quadruple. After summation this is precisely \(3(\operatorname{tr}B^2)^2\). We may anchor the first labelled date to 0 and cancel the factor R: common shifts conjugate the Weyls, and sorting after a shift cyclically rotates whole equal-time blocks without changing the trace. Let “local” mean that all other dates are within signed cyclic distance 400 of that first date.

On local quadruples, the raw modular zero-sum condition is the ordinary integer zero-sum condition in these fixed signed lags, for all sufficiently large R. The plane-midpoint sign conversion is unchanged by the common recentering since \(S\equiv I\bmod2\). As in Z §4 all remaining plane phases differ from 1 by \(O(1/N)\), including in any order, since all lifted coordinates are bounded independently of R. The pair traces are exactly the corresponding classical covariances. Thus the local contribution after subtraction is exactly (Q6) up to \(O(1/N)\).

On a nonlocal quadruple, any modular closure has **two** separate two-atom runs by (Z6)–(Z8): a single run has length at most 88 and no run can contain just one atom. In particular each pair within its run closes modulo N and its dates are within distance 44 of one another. Conversely any simultaneous closing of two pairs gives closure of the whole tuple. The pairing is then unique by the temporal separation (otherwise all four dates are within 132 of one another), and each pair in the chronological cycle is consecutive as a block. Here a closing pair on its own also has a run of length at most 44 by the same carry estimate. The chronological product phase is 1, even across the cyclic cut, since each pair consists of opposite Weyls. Hence all these nonlocal contributions cancel **exactly** against the disconnected subtractions. This proves the first assertion of (Q5).

## 4. The antipodal correction

Compare now the chronological fourth moment with the fourth moment of B. Their disconnected subtractions are identical. The fourth moment of B sums the same ordered labelled quadruples but multiplies in tuple order rather than chronological order. Again the local discrepancy is \(O(1/N)\) after division by R. For the nonlocal quadruples there are three possible pairings of the tuple slots; the two nonalternating pairings have phase 1 also in tuple order. Only \((13)(24)\) contributes, with tuple labels \(u,v,-u,-v\bmod N\) **after transport**. Its tuple product is \(e_N(\det(u,v))\), rather than 1. There is no extra factor of three. For a direct count with q independent repetitions per atom, two distant pairs alternate in cyclic time with probability \((1-q^{-2})/3\): if the first pair's turn labels have directed separation \(1\le j<q\), the two others must occupy opposite arcs of sizes j and \(q-j\), including one endpoint each since the two pairs occupy separated time blocks. This yields \(2q\sum_{j=1}^{q-1}j(q-j)/q^4\). Formula (Q4) avoids any need to use this count with tied labels.

We can include all alternating paired tuples, even the local ones, at cost \(O(1/N)\) after division by R: local phases differ from 1 by \(O(1/N)\) and the anchored number is bounded. Write \(b_u\) for the raw coefficient of \(T(u)\) in B, with \(b_{-u}=\overline b_u\). Factoring the paired coefficients **after** this inclusion therefore gives
\[
 \Re H_{1,R}-H_{\infty,R}
   =\frac1R\sum_{u,v\bmod N}|b_u|^2|b_v|^2
                (1-\cos(2\pi \det(u,v)/N))+O(1/N).
\tag{Q7}
\]
No commutator bound in absolute values has replaced the signed moment.

Take one representative w per integer S-orbit of the 32 labels, from their actual support. Set
\[
             d_w=\left|\sum_{u\in S^\mathbb Z w} g_u\right|^2 .
\]
For large R each represented orbit has exactly R distinct residues and the represented orbits are disjoint: if \(S^j u=v\bmod N\) for two atoms, take \(|j|\le(R-1)/2\) and use the algebraic norm of the integer difference. It is \(O(\lambda^{|j|})=O(N)\), since one projection is bounded, and divisible by \(N^2\), so it vanishes. Thus equality holds over the integers, forcing bounded lag by \(|u^\pm|<14,\ |u^+u^-|\ge1\). A nonzero vector cannot equal a nontrivial integer S-iterate of itself. Raw and plane signs are constant on each orbit. Hence the explicit sum in (Q7) becomes
\[
 \sum_{w,v}d_w d_v\!
 \sum_{j=-(R-1)/2}^{(R-1)/2}
       (1-\cos(2\pi\det(w,S^jv)/N)).
\]
Write \(\Pi_+,\Pi_-\) for the expanding and contracting projections of S. For each sign and \(j=\pm((R-1)/2-l)\ne0\), use \(N=(\lambda^{R/2}-\lambda^{-R/2})/2\) to get
\[
 \det(w,S^jv)/N =
  2\lambda^{-l-1/2}\det(w,\Pi_{\pm}v)
        +O(\lambda^{-R/2-|j|}+\lambda^{-R-l-1/2}).
\]
The total error is \(O(1/N)\) by Lipschitz continuity of cosine and geometric summation. The term at zero and the missing infinite tail each cost \(O(1/N^2)\). Thus (Q5) holds for
\[
 \boxed{\displaystyle
 \mathcal D=\sum_{w,v}d_w d_v\sum_{s=\pm}\sum_{l\ge0}
       [1-\cos(4\pi\lambda^{-l-1/2}\det(w,\Pi_s v))].}
 \tag{Q8}
\]
In particular this quantity is strictly positive: use \(w=v=(0,7)\), of nonzero weight, and take l large enough to get a nonzero small angle.

## 5. Guarded arithmetic

The replay computes (Q6) by meeting two Fourier pairs, and (Q8) by 135 grouped labels and the terms \(0\le l<20\). For \(w=(x,y),v=(u,v_2)\), twice the argument of cosine in turns (equivalently the radian argument divided by \(\pi\)) is
\[
 \big\{2(xv_2-yu)\pm\sqrt2(xu-2yv_2)\big\}(\sqrt2-1)^{2l+1}.
\]
For the tail use \(|\det(w,\Pi_s v)|\le70,\ \sum d_w=\sigma^2<1/2\), and \(1-\cos x\le x^2/2\). For each retained term, approximate \(\sqrt2,\pi\) to absolute error \(10^{-60}\) by integer square root and the alternating series in Machin's identity. The multiplier of \(\sqrt2\) in the displayed expression after exact reduction to \(a+b\sqrt2\) is bounded by \(10^{22}\) in the replay. Reduce the approximate value modulo 2, multiply by the approximate \(\pi\), round down to a multiple of \(10^{-30}\), and use the exact rational degree-52 cosine polynomial at that point. The angle is bounded by 4, the analytic remainder by \(4^{53}/53!\), so the total per-cosine error is \(<3\cdot10^{-30}\). The same routine applies to the rational phases below with zero irrational coefficient.

As an independent finite comparison, the guard directly enumerates **306,132** anchored modular quadruples in total for \(R=15,21,27\), using both multiplication orders. It verifies
\[
 \left|\Re H_{1,R}-\kappa_4\right|<1000/N^2,\quad
 |\Re H_{1,R}-H_{\infty,R}-\mathcal D|<1/N,\quad
                 4/N<\Im H_{1,R}<5/N
\]
at these three finite sizes only. Here \(H_{1,R}\) uses the same variance subtraction; the replay separately checks the finite pair collision moment. The accumulated trig rounding for each comparison is below \(10^{-20}\) using the absolute fourth degree mass \(R^3(6/5)^4\) after anchoring. In particular the imaginary term is not assumed exactly zero. The asymptotic claims use the analytic proof above, not extrapolation from those finite comparisons.
