# The true signed orbit-matching symbol at every subexponential order, and its sharp turning cone

Use the original all-odd W6 Heisenberg band, true shared geometric multiplicities including repeats, and notation of LH (native_signed_laguerre_matched_multiplicity_hierarchy, SHA256 a746841688884418b4d19dbbbf89010345d35707b0197e6a0ee7fc53309e64cf). Thus \(z_\gamma=d_\gamma\beta_\gamma\), \(A=\sum|z_\gamma|^2=m(1+O(e^{-c m}))\), \(Z=\max|z_\gamma|\le Cm5^{-m/2}\), \(S=\sum z_\gamma\) is the original trace up to a common phase, \(x=|S|^2/A\le N^2/A\), \(N<m<2N\). Write \(c_q=C_{r,r-q}/(r! A^r)\), where \(q\) is the unmatched count on each shore, and \(V_q(x)=(-1)^qL_q(x)\). Each stratum is real by interchanging shores. All estimates below concern the original signed sums; the argument does not randomize the orbit phases.

**All-order symbol.** Uniformly in every \(0\le q\le r\) and on every sequence with \(\log(1+r)=o(m)\),
\[
 \left|\binom rq^{-1}c_q -V_q(x)\right|
    \le \exp[-(\tfrac12\log 5-\tfrac12-o(1))m].                         \tag{1}
\]
Here and below \(\binom rq^{-1}\) denotes the reciprocal of the binomial coefficient. This is an *absolute* error per binomial, not a relative approximation to a vanishing polynomial. Unlike LH's absolute bound before removing the binomial, it is valid far above linear order and at every true clock. Both estimates have their own normalization.

**Sign cone.** For every integer \(q\ge0\) with \(4q\le x\) the true \(c_q>0\), uniformly for sufficiently large dimensions in (1). For each fixed \(0<\epsilon<4\) there are \(J_\epsilon,c_\epsilon>0\) such that whenever \(q\to\infty\), \(q+J_\epsilon\le r\), and \(x\le(4-\epsilon)q\), some \(h_+,h_-\in[0,J_\epsilon]\cap\mathbb Z\) satisfy
\[
  \pm c_{q+h_\pm}\ \ge c_\epsilon (1+q)^{-3/2}\binom r{q+h_\pm}.        \tag{2}
\]
In particular, on every sequence on which \(x\to\infty\) and \(r\ge(1/4+\delta)x\) for a fixed \(\delta>0\), the *first actual negative signed orbit-multiplicity layer*, counted by unmatched order \(q\), exists and satisfies
\[
                 \min\{q:c_q<0\}/x\longrightarrow 1/4.                 \tag{3}
\]
There is no assertion of a sign at a specified individual oscillatory zero. For every fixed \(\delta>0\), every original clock with \(r\ge(1/4+\delta)N^2/m\), \(\log(1+r)=o(m)\), has a bulk block of both actual signs, each of size at least \(r! A^r e^{c_\delta r}\) in original units: take \(q/r\) a fixed fraction strictly between \((1+4\delta)^{-1}\) and 1, use \(x\le(1+o(1))N^2/m\) and (2). This is a local cancellation result, *not* a claim on the sign of the algebraic subtotal combining all non-hard layers.

On every sequence with \(r\to\infty,\ \log(1+r)=o(m),\ x/r\to0\), the two sign measures obey the binomial entropy/LDP and the four-layer conclusion of DE (ec732b53179236fad46d757047ae62787b62864548b380b7874921ca8f897e87), with no restriction \(r=o(m)\). In particular this holds on **all** true clocks when \(N=o(r)\), and on the locally density-one clocks of DE throughout \(N/\log N=o(r)\) wherever its short-time Hilbert-space clock bound yields \(x/r\to0\). The diffusive standing-wave and Gaussian regimes of carry's central theorem (be41f53c3538d0af091af4d239f2d0bcdefd2c364bdbb6fa0629d499eab030a2) also extend to these sequences, with the same exact central Laguerre scales, by the transfer justification below.

## 1. Adapt the coefficient contour to the true Hermitian pair and the binomial mode

Use the exact entire orbit product of LH
\[
 F=\prod_\gamma\sum_{a,b\ge0}
       \frac{(z_\gamma u)^a(\bar z_\gamma v)^b}{a!b!} t^{\min(a,b)},
 \qquad c_q=\frac{r!}{A^r}[u^rv^rt^{r-q}]F .
\]
For \(q\ge1, j=r-q\), set \(R^2=q/A\), \(|u|=|v|=R\), \(|t|=T=j/q\) (set \(t=0\) if \(j=0\)). Each term of degree \(a+b\) is majorized by using the common per-orbit radius \(\delta_\gamma=\sqrt{1+T}R|z_\gamma|=\sqrt{r/A}|z_\gamma|\), since \(T^{\min(a,b)}\le(1+T)^{(a+b)/2}\). Thus the local analytic logarithm is valid near that entire contour and the same Taylor expansion, now permitting unbounded \(T\), gives
\[
 F=\exp(Su+\bar S v+(t-1)Auv+E),\qquad
 |E|\le C\sum_\gamma \delta_\gamma^3\le C r^{3/2}Z/\sqrt A .
\]
The right side tends to zero exponentially in the stated range. If \(u=R e^{i\alpha},v=R e^{i\beta}\), put \(y=|\cos((\alpha+\beta)/2)|\). The two linear coefficients are conjugate, whence their combined real part is at most \(2|S|Ry\); meanwhile \(-\Re Auv=q-2qy^2\). Completing the square gives the crucial uniform bound
\[
 \Re(Su+\bar S v-Auv)\le q+x/2,\qquad
 \Re(tAuv)\le j.
\]
Therefore the difference between \(F\) and its explicit quadratic exponential on the contour is at most \(C r^{3/2} (Z/\sqrt A)e^{r+x/2}\). Extract the three coefficients. Dividing by the binomial, the remaining contour factor times \(e^r\) is
\[
  \frac{e^r r!}{r^r}\,
  \frac{1}{\binom rq(q/r)^q(j/r)^j}\le C\sqrt{1+r}(r+1).
\]
Indeed the displayed binomial probability is the modal atom of a probability on \(r+1\) integers, and Stirling bounds the first factor; the endpoint \(j=0\) uses \(0^0=1\) and only the two remaining circles. The quadratic exponential has exact normalized coefficient \(\binom rq V_q(x)\) by LH. This proves an error at most \(C(1+r)^3 e^{x/2} Z/\sqrt A\). For \(q=0\) use the exact hard occupancy formula: its normalized mass is the expectation of \(1/\prod n_\gamma!\) in \(r\) iid draws with probabilities \(|z_\gamma|^2/A\). Collision probability is at most \(r^2 Z^2/(2A)\), independent of any orbit-phase law. Finally \(x/2\le N^2/(2A)\le(1+o(1))m/2\) proves (1); \(r=0\) is exact.

## 2. A global polynomial floor for every adjacent Laguerre pair

For \(n\ge0,x>0\) the ordinary Laguerre recurrence and the polynomial derivative identity \(x L_n'=n(L_n-L_{n-1})\) give
\[
 x\sum_{k=0}^n L_k(x)^2
  =(n+1)\{(n+1)(L_{n+1}-L_n)^2+xL_nL_{n+1}\}.                       \tag{4}
\]
Indeed, differentiating the three-term recurrence and subtracting the original recurrence times the derivative telescopes the discrete Wronskian to \(\sum_{k=0}^n L_k^2=(n+1)(L_n'L_{n+1}-L_{n+1}'L_n)\). Substitute \(xL_{n+1}'=(n+1)(L_{n+1}-L_n)\), \(xL_n'=(n+1)(L_{n+1}-L_n)+xL_n\), both immediate from the defining polynomial and recurrence. This is the classical diagonal Christoffel–Darboux identity written as an adjacent-pair inequality. The sum contains \(L_0^2=1\). For \((n+1)x\ge 1/4\), (4) gives
\[
 \max(|L_n|,|L_{n+1}|)\ge [4(n+1)^2/x+(n+1)]^{-1/2}
                      \ge [17(n+1)^3]^{-1/2}.
\]
If \((n+1)x<1/4\), the defining polynomial gives \(|L_n-1|\le e^{nx}-1<1/2\), including \(x=0\). Thus a uniform polynomial floor holds without assumptions on \(x/n\), or loss depending exponentially on \(x\).

## 3. Sharp separation of the two sign regimes

The exact signed recurrence is
\[
  (k+1)V_{k+1}+kV_{k-1}=(x-2k-1)V_k,\qquad V_0=1,\quad V_1=x-1.
\]
If \(4q\le x\), induction to \(q\) gives \(V_k\ge V_{k-1}\ge1\): \((k+1)(V_{k+1}-V_k)\ge(x-4k-2)V_k\ge0\) for \(k\le q-1\), and \(V_1\ge1\) when needed. This and (1) establish actual positivity.

For \(x\le(4-\epsilon)q\), normalize \((V_q,V_{q+1})\) by its maximum absolute coordinate. On every fixed following block the resulting recurrence differs uniformly by \(O_J(1/q)\) from \(w_{k+1}=a w_k-w_{k-1}\), \(a=x/q-2\in[-2,2-\epsilon]\), with the same starting pair. Each nonzero such limiting solution takes both strictly positive and strictly negative values at finite nonnegative indices. Indeed, if it remained nonnegative, its forward differences would decrease by \((2-a)w_k\ge\epsilon w_k\); once any difference were negative it would cross zero. All differences would therefore have to stay nonnegative, forcing a positive lower bound on the tail of \(w_k\) and ultimately a negative difference, a contradiction. Apply the same proof to \(-w\). Compactness of the parameter interval times the max-norm-unit real starting pairs gives uniform finite \(J_\epsilon\) and a strictly positive margin for both values: the increasing open conditions that the two strict signs already occur cover the compact set; at the resulting finite index the continuous minimum of the two sign maxima is positive. Finite-step perturbation preserves half that margin. By (4) the normalizing max is at least \(c(1+q)^{-3/2}\), which dominates (1) since \(\log(1+r)=o(m)\). This proves (2). For (3), no earlier layer up through \(\lfloor x/4\rfloor\) is negative, while (2) finds one before \((1/4+\eta)x+O_\eta(1)\) for each fixed \(0<\eta<\delta\). No uniform finite-block assertion is made *at* the turning point.

If \(x/r\to0\) and \(q/r\) is in a compact bulk, the sign recurrence shows a neighbor opposite to a largest member \(V_n\) of \(V_q,V_{q+1}\), with magnitude \(\ge |V_n|/3\) for large \(r\), as the sum of its adjacent values with positive weights equals \(-(2n+1-x)V_n\). Thus four layers suffice. The upper bound \(|L_q|\le e^{2\sqrt{qx}}=e^{o(r)}\), the polynomial floor and (1) give DE's local exponential bounds, then its global LDP by Stirling and compactness (open endpoint neighborhoods contain interior points). For the central diffusive extension, either central scale in the cited theorem controls the adjacent unscaled pair up to an absolute factor, and so is \(\ge c(1+r)^{-3/2}\). After division by \(2^r\) times that scale the error in using (1) is \(O((1+r)^{3/2}e^{-cm})\), or with any fixed polynomial in the diffusive count still \(o(1)\). All remaining binomial and transfer estimates of the cited central theorem are in \(r,x\) alone, using only \(x=o(r)\). The new extension therefore preserves the distinction between bounded-trace moving-node densities and diverging-trace Gaussian homogenization; no unqualified Gaussian claim follows.

The onset (3) is expressed through the still unknown original trace, not an assertion that it diverges along any specified sequence. The unconditional order bound based on \(N^2/m\) uses only unitarity. No first-order negative interaction value, trace-size law, Sine₂ limit, or registry closure of BGS follows from these results.
