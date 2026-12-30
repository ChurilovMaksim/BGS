# A growing force–winding uncertainty principle for the unheated physical map

Fix the unchanged kicked map at \(\tau=10^{-80}\), the tower \(N=41^n\), and every integer \(5N/4\le m\le7N/4\). On the genuine displacement group \(G_m=\operatorname{Fix}L^m\) let \(k(v)\) be the least number of true raw force letters, at arbitrary dates with repetitions, whose bare polarized charge equals \(\Phi(v)\), as in b2258a1b. This is a label complexity of the *unmarked physical displacement*, not a Taylor truncation of the kick. Use \(+\infty\) if there is no such word. The 32 actual labels include unit-coordinate generators; no coverage claim is needed. Write \(\sigma(v)\) for the number of nonzero centered winding digits of the true unheated orbit \(L^jv\), and \(W_m(v)=\sum_X|\beta_X\beta_{X+v}|\) for the ordinary **nonnegative** overlap. Put \(L_n=\log n/\log\log n\) for large \(n\). Then
\[
  \liminf_{n\to\infty}\ \inf_{5N/4\le m\le7N/4,\ 0\ne v\in G_m}
                 \frac{k(v)+\sigma(v)}{L_n}\ \ge 1.                      \tag{1}
\]
In particular, for every \(0<\epsilon<1\), uniformly at every such clock and all sufficiently large \(n\),
\[
 \sup_{\substack{v\ne0\\ k(v)\le(1-\epsilon)L_n}}
     \sum_X|\beta_X\beta_{X+v}|
       \ \le C_\tau \exp(-c_\tau\epsilon L_n/2).                         \tag{2}
\]
The supremum of an empty family is taken to be zero. Every fixed force order, and even this growing set of orders, is thus incompatible with a displacement retaining positive unheated affinity. Equivalently a nonzero sequence with \(W_m(v)\ge\exp[-o(L_n)]\) needs \(k(v)\ge(1-o(1))L_n\). The restriction is real: the binary one-pulse directions of TRACE1862 have \(\sigma=1\) and actual \(W_m(v)\ge c_\tau>0\). Those directions necessarily have growing force length. This is a pointwise positive-weight theorem, not an absolute sum over all the represented directions. The stronger *total* positive S2/S3 estimates use additional low-order arithmetic. A signed-after-summing-over-\(X\) bound is not a substitute: the maintained physical_logarithmic_blank_winding_suppression_2026-12-04.md already gives \(\sup_{v\ne0}|C_m(v)|\le C_\tau e^{-c_\tau m/\log(2N)}\) without any force restriction. No fixed-coupling BGS or microscopic density value is asserted.

## 1. Exact integer carrier and a short mixed nonzero relation

Use \(T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(J(x_1,x_2)=(-x_2,x_1)\), \(L=JTJ^{-1}\), \(\lambda=3+2\sqrt2\). It is enough to take a word of length \(k=k(v)<\infty\), \(r=k+\sigma(v)\le\log n\), since for larger \(r\) (1) is immediate. Its summed raw impulses are \(d_j\); when counting retain all the individual letters, including repetitions. The exact forced-lift identity of b2258a1b (3) says that the unique bounded periodic solution of \(y_{j+1}=Ty_j+d_j\) satisfies \(N J^{-1}v=y_0\bmod\mathbb Z^2\). The stable/unstable geometric kernels yield \(\sup_j\|y_j\|_\infty\le Ck\) independent of the dates. Choose the **original** centered lifts of \(L^jv\) and rotate them by \(J^{-1}\) to \(z_j\); this preserves the original convention even on a face. Put \(e_j=z_{j+1}-Tz_j\). They are integral, bounded by 4, with exactly \(\sigma(v)\) nonzero. The periodic real sequence
\[
 h_j=N z_j-y_j\in\mathbb Z^2,\qquad h_{j+1}=Th_j+N e_j-d_j,\qquad
             \|h_j\|_\infty\le N/2+Ck                                  \tag{3}
\]
uses actual integers, not just residues. Integrality at time zero propagates by the equation.

Call a transition occupied if it has a raw letter or \(e_j\ne0\); at most \(r\) transitions are occupied. On a consecutive blank run of length \(B=\lceil C_0\log(2N+2k)\rceil\), (3) is homogeneous. At its middle, bound the expanding eigenform from the terminal endpoint and the contracting eigenform from the initial endpoint. The resulting integer vector has norm at most \(C(N+k)\lambda^{-\lfloor B/2\rfloor}<1\) for fixed sufficiently large \(C_0\); hence it is zero, and so is \(h\) along the whole run including its endpoints. There is at least one such run since \(m\asymp N\) and \(r\le\log n\). Cut the cyclic word on every such blank: each remaining occupied cluster has both boundary carriers zero and span at most \(1+r(B+1)\). Unrolling its recurrence gives the exact vector identity
\[
            \sum_i T^{u_i}d_i^{\rm raw}
                = N\sum_j T^{v_j}e_j,\qquad
            0\le u_i,v_j\le C r n.                                      \tag{4}
\]
Different clusters have independently chosen terminal origins for these exponents. At least one cluster has a nonzero common vector: otherwise all cluster sums of the \(e_j\)'s separately vanish. Cutting the full word in a blank then gives \((I-T^m)z_{\rm cut}=0\) by the true recurrence for \(z\); since \(T^m\) has no eigenvalue one, \(z_{\rm cut}=0\), contradicting \(v\ne0\). The empty word/pure radical case causes no exception: if there are no raw letters the stated sparse assumption on \(r\) already contradicts this argument.

Apply the injective integer-lattice eigenform \(U(x)=2x_1+\sqrt2 x_2\), for which \(U(Tx)=\lambda U(x)\). The remaining coefficients, including the minus signs from moving a shore, are nonzero elements of a **fixed finite** subset of \(\mathbb Z[\sqrt2]\). Decompose the terms of this nonzero-shore identity into minimal nonempty zero subsums, removing one at a time. At least one minimal block contains both shores: if every block were pure, each original shore would total zero. In such a mixed block no proper nonempty subcollection sums to zero, including any nonempty proper prefix and any single-shore portion. Its term count \(t\) satisfies \(2\le t\le r\).

## 2. Bound every ordered scale gap with only three real logarithms

Each term in that minimal block has the form \(c_i\exp(s_i)\), with \(c_i\) drawn from the fixed alphabet in its chosen real embedding and
\[
                 s_i=u_i\log\lambda+\epsilon_i n\log41,\qquad
                 \epsilon_i\in\{0,1\},\quad 0\le u_i\le C r n .
\]
Sort in decreasing \(s_i\), breaking ties arbitrarily. Set \(w_j=s_1-s_j\), \(l=1+\log(2r)\), \(H=3+C(r+1)(n+1)\). The constants below are independent of every word, clock and level. For any prefix \(j<t\) normalize the sum of each nonempty shore separately by its largest power \(\lambda^{E_b}\), where \(E_b\) is the highest \(u_i\) in that prefix on shore \(b\). Its coefficient is
\[
                P_b=\sum_{i\le j:\epsilon_i=b} c_i\lambda^{u_i-E_b}.
\]
It is a nonzero algebraic integer in the fixed real quadratic field, since \(\lambda\) is a unit. Moreover \(|P_b|\le C r\) and \(|\overline{P_b}|\le C r e^{w_j}\): the within-shore exponent spread times \(\log\lambda\) is at most \(w_j\) and the other embedding inverts \(\lambda\). Integer norm and the height formula therefore give \(|P_b|\ge (Cr e^{w_j})^{-1}\) and \(h(P_b)\le C(w_j+l)\). These estimates also hold for either full shore at \(j=t\), still a proper nonempty subcollection.

For clarity, the one external lower bound is the real, fixed-field specialization of E. M. Matveev, *An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II*, [Izv. Math. 64 (2000), pp. 1217–1269, Corollary 2.3, (2.4),(2.6)](https://doi.org/10.1070/IM2000v064n06ABEH000314). For fixed positive algebraic \(41,\lambda\), positive \(\eta\) in our fixed quadratic field, integer \(|a|,|b|\le H\), a nonzero real form \(a\log41+b\log\lambda+\log\eta\) has logarithm of its absolute value at least \(-C(1+h(\eta))\log(eH)\). Indeed the first two height/log factors are fixed, and \(|\log\eta|\le2h(\eta)\); use the permitted coarse coefficient maximum of (1.4) in Corollary 2.3. The corollary does not require independence of the logarithms. A zero logarithm can be dropped, with the same bound after increasing a fixed constant. This is a proved published bound, not a conjectured lower bound for a moving-coefficient sum.

We claim for every \(j<t\)
\[
 \left|\sum_{i\le j}c_i e^{s_i}\right|\ \ge
                 e^{s_1}\exp[-C(w_j+l)\log(eH)].                        \tag{5}
\]
With just one shore present this is the integer-norm bound above; with both real contributions of the same sign their larger absolute lower bound suffices. For opposite signs, factor out the first shore \(\lambda^{E_0}|P_0|\ge e^{s_1-w_j}/(Cr e^{w_j})\). The remaining absolute factor is \(|1-Q|\), \(Q=41^n\lambda^{E_1-E_0}|P_1/P_0|>0\). It is not zero, by minimality of the mixed block and \(j<t\). If \(Q\notin[1/2,2]\) there is a constant lower bound. Otherwise \(|1-Q|\ge \frac12|\log Q|\), and the cited real logarithm bound applies with \(\eta=|P_1/P_0|\) (pick the positive sign in the chosen embedding), \(h(\eta)\le h(P_1)+h(P_0)\), and \(|E_1-E_0|,n\le H\). This proves (5), even when a shore sum is very small from its own signs or the first two scales coincide.

The complementary tail has modulus at most \(Cr e^{s_{j+1}}\); the entire block vanishes. Thus \(w_{j+1}+l\le C_1\log(eH)(w_j+l)\), and iteration from \(w_1=0\) gives
\[
                        w_t+l\le l\,[C_1\log(eH)]^{t-1}.                \tag{6}
\]
Finally normalize both FULL shores as above. Their nonzero algebraic integers satisfy \(P_0=-41^n\lambda^{E_1-E_0}P_1\). Since the quadratic norm of \(\lambda\) is exactly one, \(41^{2n}\le|\operatorname{Norm}P_0|\le C^2r^2e^{w_t}\). The lower bound is independent of the displaced maximum exponents. Combining with (6) yields \(n\le C l[C_1\log(eH)]^{r-1}\). In the only nontrivial range \(r\le\log n\), \(\log\log(eH)=\log\log n+o(1)\), and \(\log(C l)=o(\log n)\). Taking logarithms proves (1), with leading lower coefficient one, not a matching upper bound. The physical estimate (2) now follows from the actual support-sensitive Gibbs/Hellinger bound \(W_m(v)\le C_\tau\exp(Cm/N^2-c_\tau\sigma(v))\) in physical_arithmetic_radical_suppression_20261204.md §1, (2). In the reciprocal formulation logarithms of that same upper bound give \(\sigma=o(L_n)\).

**Attribution and boundary.** Lower bounds via ordered gaps and linear forms in logarithms are classical in digit-sum problems, notably C. L. Stewart, *On the representation of an integer in two different bases*, [J. reine angew. Math. 319 (1980), 63–72](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/j-reine-ange-math-1980.pdf). Our force and winding words are not the two ordinary radix expansions of a single integer: signed algebraic-unit digits, a cyclic clock, the actual toral lift, and the multiplier \(41^n\) all matter. The new native statement is their quantitative incompatibility and the resulting absolute physical-affinity escape, uniform in every surviving date pattern and every lift. Direct internal inputs: b2258a1b exact forced-residue identity with its 32-letter physical dictionary (through the genuine bare polarization); the physical winding affinity estimate just cited; TRACE1862 only for the positive single-carry contrast. There is no assumption of random phases, Fourier-tail smallness at fixed physical coupling, or control on the sum of exponentially many remaining correlations.
