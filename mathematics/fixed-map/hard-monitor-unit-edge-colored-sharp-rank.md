# A phase-space coloring removes the logarithmic rank loss at the unit-circle edge

**Registry:** BGS-TRACE-1836. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Theorem.** In the same literal native setting write \(d=N^4\), \(D=PQP\), \(c=(\log\lambda)D_2/2\). There is \(b_*>0\) such that, for every fixed \(b>b_*\), uniformly over \(|z|=1\) and all sufficiently large tower levels,
\[
 \#\{j:\sigma_j(D-zI)\le b/\log N\}
                 \asymp_{b,\tau} N^{\,4-\pi c/(2b)}.              \tag{1}
\]
The lower bound now has **no logarithmic prefactor loss**. This only asserts two-sided comparison by constants, not convergence after division by this power. If necessary \(b_*\) is larger than in the preceding log-squared-loss theorem. We do not change that independent earlier proof.

## 1. Select enough starts with different translates separated as entire sets

Use the actual inner/outer area bound from the interior-polynomial proof. Fix \(M\ge1\) large enough for its comparison between survival in \(G/2\) through \(T\) and survival in \(3G\) through \(T+M\). For \(T\le a\log N\), with a positive sufficiently small constant \(a\) specified below, equal-area cell rounding gives a set of grid centers with fraction \(\ge c_0e^{-cT}\). Each of these starts \(x\) has all dates \(0,\ldots,T\) strictly interior to \(G\), for instance in \(3G/4\), and has at least one date \(q_x\in[T+1,T+M]\) beyond a fixed positive distance from \(2G\). These strict, **fixed physical margins** are part of the selection. The resulting signed-total values at an interior and a designated exterior date are separated by a fixed torus distance. The earlier finite-time input is \(d(F_4^j x,F_4^j y)\le C\Lambda^{|j|} d(x,y)\) in either signed direction, in a fixed product metric; the ordinary total \(v\) is Lipschitz in this metric.

Fix a high leakage exponent, say \(B=30\). At the uniform subcritical expansion margin choose the fixed moment order of the native smooth-damped and free packet estimates so high, and then its admissible localization-radius exponent \(\nu_*>0\) so small, that two packets whose free centers lie farther than a fixed large multiple of \(N^{-\nu_*}\) apart have overlap \(O(N^{-B})\). This follows by the positive product Husimi bounds and exact frame Cauchy--Schwarz (choose squared mass exponent \(>2B+2\)); constants are uniform on the short signed interval. The vector tested on either side may be freely propagated; the other may be smoothly damped, without product assumptions. Choose \(0<\nu<\nu_*/4\), \(w=N^{-\nu}\), and decrease \(a>0\) so that:
- every relevant time \(T+M\) has the uniform expansion margin;
- \(a\log\Lambda<\nu/2\), \(ac<\min(1,8\nu)\);
- area/grid errors \(O(\Lambda^{T+M}/N)=o(w)\).
All choices are fixed before the tower limit.

For each of the **fixed finite lags** \(1\le m<M\), remove starts that satisfy \(d(F_4^m x,x)\le C_Mw\). The unweighted grid loss is \(O_M(w^8)=o(e^{-cT})\), since the zeros of \(F_4^m-\mathrm{id}\) are finite and nondegenerate in the smooth eight-dimensional product as in the interior-polynomial proof; rounding costs merely \(O_M(N^{-1})=o(w)\). Choose the finite \(C_M\) larger than the cube and finite-lag Lipschitz margins below. If \(M=1\) no exclusion is needed.

Partition the product torus into congruent coordinate cubes of side \(\lceil1/w\rceil^{-1}\in[w/2,w]\), in fixed periodic coordinates. Make a finite undirected graph of the cubes containing a remaining start. Connect a pair (also testing for a self-loop) when for some \(1\le m<M\) one cube lies at set distance at most \(2w\) from the image of the other under \(F_4^m\). Every cube has at most \(D_M\) neighbors uniformly in \(N\): the image of a cube has diameter \(O_M(w)\) and an \(O_M(w)\) ball meets only \(O_M(1)\) of the grid cubes. The same incoming bound follows from the uniform Lipschitz constants of these finitely many inverse maps. Periodic boundary crossings cause only a fixed metric factor. A self-loop at an occupied cube would imply \(d(F_4^m x,x)\le(2+C_{\rm cube}(1+\operatorname{Lip}F_4^m))w\) for any selected \(x\) in the cube, contradicting the preceding exclusion. The graph is loop-free after the exclusion. A greedy coloring uses at most \(D_M+1\) colors. Weight each occupied cube by the number of retained grid centers in it and retain a color of largest total weight (not simply the largest number of cubes). Its set \(\mathcal S\) has fraction \(\ge c_1e^{-cT}\) and
\[
       d(F_4^m x,x')\ge w,\qquad x,x'\in\mathcal S,\quad 1\le m<M .
\tag{2}
\]
This covers starts in the same cube as well as different cubes; no continuum regularity of an arbitrary measurable coloring is assumed.

For every **longer lag \(M\le m\le T+1\)** the same separation holds for a different deterministic reason. With the designated exit \(q_x\), the integer \(q_x-m\) belongs to \([0,T]\). At that many further steps the center \(F_4^m x\) is at its outer exit, while \(x'\) is still strictly interior. The total coordinates at those two dates differ by at least a fixed \(\delta>0\). By the Lipschitz bound for the total and the iterate, their distance is at most \(C\Lambda^{q_x-m} d(F_4^m x,x')\). Since \(q_x-m\le T\), this implies
\[
                  d(F_4^m x,x')\ge c_2\Lambda^{-T}\ge w
\tag{3}
\]
for large \(N\). Thus (2) holds for all \(1\le m\le T+1\) and **arbitrary pairs of retained starts**, not just for each start separately. No disjointness claim is made for \(m>T+1\).

## 2. Transfer small *matrix elements* to operator estimates on many vectors

Let \(\Gamma_x\) be the actual unit-norm coherent vectors, with common weight \(\omega=N^{-4}\), and define the weighted synthesis \(V:\ell^2(\mathcal S)\to\mathcal H\) by \(Ve_x=\sqrt{\omega}\Gamma_x\). Then \(F_\mathcal S=VV^*\le I\) and \(v={\rm Tr}\,F_\mathcal S\ge c_1d e^{-cT}\). Put \(\vartheta=v/(2d)>0\) and \(\mathcal E=\mathrm{ran}\,\mathbf1_{[\vartheta,1]}(F_\mathcal S)\). The trace on the complement is at most \(d\vartheta=v/2\); as \(F_\mathcal S\le I\), \(\dim\mathcal E\ge v/2\). By the singular value decomposition, for every \(\xi\in\mathcal E\) one can choose coefficients \(u\) with
\[
             \xi=Vu,\qquad \|u\|\le\vartheta^{-1/2}\|\xi\|.
\tag{4}
\]
The coefficient cost is allowed to be polynomially large: \(\vartheta^{-1}\le C e^{cT}\le C N^{ac}\). Thresholding at a fixed constant would not automatically give this many vectors.

Fix \(0\le p<T,\ 0\le j<T+M,\ j\ne p\), interchanging the two early terms when needed, and suppose first that \(|j-p|\le T+1\). If \(p<j\), (2),(3) and the inverse Lipschitz bound give for all \(x,x'\in\mathcal S\)
\[
 d(F_4^j x,F_4^p x')\ge C^{-1}\Lambda^{-p}d(F_4^{j-p}x,x')
       \ge C^{-1}\Lambda^{-T}w\gg N^{-\nu_*}.                       \tag{5}
\]
For \(j<p\) both indices are early and the reversed argument applies. The hard paths before date \(T\) are freely propagated up to arbitrary fixed inverse powers uniformly on these strictly interior starts. At a late date \(T\le j<T+M\), \(D^j=PK^jP+O_A(N^{-A})\) for the actual smooth ambient \(K=BQ\), with the true initial \(P\) almost fixing \(\Gamma_x\); the early test \(Q^p\Gamma_{x'}\) is also strictly interior and sees its terminal \(P\) as identity up to the same precision. Hence (5) and the high-order cap estimates give
\[
          |\langle D^p\Gamma_{x'},D^j\Gamma_x\rangle|
                       \le C N^{-B}.
\tag{6}
\]
A zero index denotes the actual identity. We nowhere assume that a late vector itself is unaffected by intermediate sharp cuts.

The matrix of \(V^*(D^p)^*D^jV\) has \(|\mathcal S|^2\) entries bounded by \(\omega C N^{-B}\). Thus its operator norm is at most its Hilbert--Schmidt norm, which is bounded by \(\omega |\mathcal S| C N^{-B}=v C N^{-B}\le d C N^{-B}\). With (4) this implies **for every \(\xi\in\mathcal E\)**,
\[
      |\langle D^p\xi,D^j\xi\rangle|
        \le C\vartheta^{-1}dN^{-B}\|\xi\|^2
        =O(N^{-b_1})\|\xi\|^2                                         \tag{7}
\]
for some \(b_1>0\) (indeed \(B=30,\ d=N^4,\ ac<1\)). On each early diagonal, \(\|(D^p-Q^p)V\|\le C_A\sqrt d\,N^{-A}\) by the Hilbert--Schmidt sum of the packet defects; so \(\|D^p\xi\|^2=(1+O(N^{-b_1}))\|\xi\|^2\) after using (4). The same synthesis argument for the actual delayed outer exit gives \(\|D^{T+M}\xi\|\le O(N^{-b_1})\|\xi\|\). Here \(A\) is any sufficiently large **fixed** order. No squared frame cardinality is mistaken for a rank and both dimension costs are explicitly paid.

## 3. Uniform min--max rather than a subframe Markov estimate

As in the finite unit-edge proof, write \(k=T+M\), \(s_T=2\sin(\pi/(4T+2))\). Let \(u_{-1}=0,\ u_j=\sin((j+1)\pi/(2T+1))\) for \(0\le j<T\), extending by \(u_{T-1}\) for \(T\le j<k\). Then \(B_T=\sum_{j<T}u_j^2=(2T+1)/4\) and \(\sum_{j<T}(u_j-u_{j-1})^2=s_T^2 B_T\), with nonnegative indices in the sums. Put \(L_{T,z}=\sum_{j<k} z^{-j}u_jD^j\). For every \(\xi\in\mathcal E\), (7) and the diagonal bound show that the early part of \(\|L_{T,z}\xi\|^2\) differs from \(B_T\|\xi\|^2\) by \(O(k^2N^{-b_1})\|\xi\|^2\). Its cross terms with late indices are covered by (7) except possibly \(0\le p<T,\ T\le j\le T+M-1,\ j-p>T+1\). There are \(O(M^2)\) such pairs and all have \(p<M\), so \(|u_p|\le C_M/T\). Bound each unmatched overlap by \(\|\xi\|^2\), using contraction. The late/late square norm is nonnegative. Thus
\[
             \|L_{T,z}\xi\|^2
              \ge [B_T-C_M/T-O(k^2N^{-b_1})]\|\xi\|^2.            \tag{8}
\]
No cross-separation outside the time range established in (2),(3) is needed.

As before all late coefficients cancel in \((D-zI)L_{T,z}\xi\), apart from the terminal \(D^k\xi=O(N^{-b_1})\|\xi\|\). All early/early distinct pairs are covered by (7). Therefore
\[
 \|(D-zI)L_{T,z}\xi\|^2
       \le [s_T^2 B_T+C k^2N^{-b_2}]\|\xi\|^2                     \tag{9}
\]
for some fixed \(b_2>0\), uniformly in \(|z|=1\). On \(T\asymp\log N\), dividing (9) by (8) yields a Rayleigh quotient bounded by \(s_T^2+O_M(T^{-4})\): the relative denominator loss is \(O(T^{-2})\) and \(s_T^2=O(T^{-2})\). Moreover (8) makes \(L_{T,z}\) injective on \(\mathcal E\). Choose \(x=b/\log N\) and the slightly longer lower clock \(T=\pi/(2x)+O(1)\) from the preceding proof, with \(x-s_T\ge c_3T^{-2}\). Then \(x^2-s_T^2\ge c_4T^{-3}\), larger than the Rayleigh error. The entire image \(L_{T,z}\mathcal E\) has squared shifted loss quotient \(\le x^2\), so min--max gives at least \(\dim\mathcal E\ge c d e^{-cT}\) singular values \(\le x\). This removes the prior trace–rank loss.

The preceding exact unitary-defect observation upper bound at the slightly shorter even clock is unchanged: its singular floor on a subspace of codimension at most the approximation rank is strictly above the chosen threshold, so at most \(C d e^{-cT}\) singular values lie at or below it. For \(b>\pi/(2a)\), both clocks are in the new fixed shorter corridor eventually and their exponential weights are comparable to \(N^{-\pi c/(2b)}\), proving (1). The exterior zero block and removal of the fixed rank-two permutation block have the same harmless effects as in the preceding result. No uniform assertion is made for arbitrarily small \(b\), a radius or threshold depending on its own phase, or the bare uncompressed quantum map.
