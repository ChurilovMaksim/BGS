# Near-microscopic phase-weighted classical long Planck occupation and the exact remaining quantum drift defect

**Native theorem candidate.** On the actual doubled physical torus, \(\widetilde F=F\times F\), let \(0\le a_N(x,y)\le1\) be any fixed-profile positive smooth relative Planck aperture supported where \(\operatorname{dist}(x,y)\le c_0 N^{-1/2}\), with Lipschitz norm \(O(N^C)\) (a fixed polynomial), e.g. a periodized compact smooth relative Gaussian plateau. Let \(v_m=N^{-1/2}\operatorname{vec}(U_N^m)\) in the actual doubled quantum Hilbert space, and \(\mathcal A_N\) the positive doubled coherent-frame quantization specified below. For every fixed \(0<A<B<\infty\), \(AN\le H\le BN\), we prove, uniformly in **all** integer \(m\),
\[
 \boxed{
 \left\|\mathcal A_N\!\left[
   \frac1H\sum_{d=1}^H a_N\circ\widetilde F^d
 \right]\right\|_{op} \le C_{A,B}\frac{\log N}{N}.
 }\tag{1}
\]
In particular the bound holds in the actual invariant \(v_m\), and also in its centered invariant component of norm at most one. The same result holds for a fixed decaying relative Gaussian \(a_N(x,y)\) (uniform Gaussian shell envelope) instead of compact support. The positive quantum operator in (1) quantizes a **classical long-time averaged symbol**; its uniform operator bound in particular controls the phase-weighted expectation in the exact quantum state, but it is not the long quantum Fejér operator. The quantization defect of a single classical long-memory escape is then exactly isolated in §4. It has not been bounded to \(O(N^{-1})\) or any claimed improvement. Thus (1) breaks the logarithmic *pointwise* escape obstruction in the actual phase-weighted classical average, but not yet for the quantum scalar BGS law.

The key new input is a multi-hit unstable-family weight recurrence, plus uniform Gibbs cylinder mixing across separated time clusters even when the moment order grows as \(\log N\). It does not differentiate the orbit \(F^H\), nor assume independence of quantum root phases.

## 1. Uniform multi-hit relative volume by positive unstable-family weights

Put \(\delta=N^{-1/2}\). In the actual map the local unstable flow boxes have uniform area densities comparable to arclength times a transverse coordinate, and the unstable curve curvature is uniformly bounded because the actual unstable direction field is \(C^1\) (TRACE1524). Use also the uniform inverse expansion \(\lambda_*>1\) and fixed Hölder unstable log-Jacobian from 20873fd1. We strengthen its two-ball return estimate to arbitrary ordered hits: for any fixed \(x\), arbitrary target centers \(z_j\), and integer gaps \(d_j\ge0\), \(j=2,\ldots,q\),
\[
 \operatorname{Area}\{y:\operatorname{dist}(y,z_1)\le C_0\delta,\ 
       \operatorname{dist}(F^{d_2+\cdots+d_j}y,z_j)\le C_0\delta
                     \text{ for }2\le j\le q\}
 \le C^q \delta^2\prod_{j=2}^q(\delta+\lambda_*^{-d_j}).
\tag{2}
\]
All constants are independent of \(q,d_j,N\) and centers, for sufficiently small \(\delta\). Enlarging the fixed \(C_0\) just changes \(C\). Setting \(z_j\) on the trajectory of \(x\) and integrating \(x\) makes this an actual doubled area estimate of ordered relative hits.

Here are the arclength weight details that avoid an uncontrolled number of orbit pieces. Cover the initial physical ball by a local unstable product rectangle: transversal width \(O(\delta)\), each leaf segment length \(O(\delta)\), area disintegration density bounded above and below by fixed constants. It suffices to overcount the whole rectangle. On each initial unstable leaf, after any number of previous hits and chronological transports, track its surviving image as a disjoint family of parametrized unstable segments (multiplicity retained if images overlap globally), each of length \(O(\delta)\), with its positive pushforward arclength density \(g_I\). Define the family's weight
\[
 W=\delta\sum_I\sup_I g_I .
\]
Then its total mass is at most \(C W\), since every segment has length \(O(\delta)\). Initially \(W\le C\delta\) per transverse parameter.

After the next gap \(d\ge1\), partition each expanded arc \(F^d I\) in chronological arclength into disjoint full arcs of a fixed small length \(\ell_0\), with at most two incomplete ends. For each full arc \(J\), the pushforward density \(g_J\) has ratio of supremum to infimum bounded uniformly, even after the whole previous history: two points on this fixed short unstable arc pull back along the **same** initial leaf under all earlier iterates, their backward arclength separation contracts geometrically, so the sum of Hölder log unstable multiplier differences over the entire history is bounded by the usual geometric series; the initial flow-box density ratio is bounded as well. This is the same backward distortion argument as in 20873fd1, now applied to the inherited positive density, and restrictions at earlier hits only select subintervals (do not change their positive density). Thus for a full arc,
\(\sup_J g_J\le C \ell_0^{-1}\int_J g_J\).
Summing these suprema over complete arcs from the family costs at most a fixed multiple of its incoming mass. For an incomplete end, direct lower expansion along the latest gap instead gives \(\sup g_J\le C\lambda_*^{-d}\sup_I g_I\).

Each arc of length at most \(\ell_0\) has a local injective lift, and its intersection with the new target ball has arclength \(O(\delta)\) and is an interval (or at worst a fixed bounded number of intervals on the fixed chart). To see the interval assertion, choose \(\ell_0\) and \(\delta\) sufficiently small; on any such lifted arc that meets the ball, unit speed parameterization has curvature bounded by a fixed \(K\), and the second derivative of its squared distance to the ball center is
\(2+2(\gamma-z_j)\cdot\gamma''\ge1\)
since on the whole arc the distance is at most \(\ell_0+C_0\delta\). Thus the sublevel set is an interval; at most a fixed number of lifts/charts are needed. The returned pieces have length \(O(\delta)\) and inherit the same positive density. It follows that
\[
 W_{\rm new}\le C\big(\delta\,\text{incoming mass}+
                              \lambda_*^{-d}W_{\rm old}\big)
       \le C(\delta+\lambda_*^{-d})W_{\rm old}.
\]
Full arcs are charged by their disjoint preimages' mass, not by their potentially huge number. For \(d=0\) an additional hit only restricts the current segment and the same bound holds with \(\lambda_*^0=1\). Iterate this inequality and integrate over the initial transverse interval of width \(O(\delta)\); this proves (2). The bound remains true for arbitrarily many hits, with only the fixed constant per hit shown. There is no smooth symbolic coding assumption for this geometric multi-hit bound.

## 2. Visit count moments through linear classical times, including p logarithmic in N

Let \(Z_H(x,y)=\sum_{d=1}^{H}a_N(\widetilde F^d(x,y))\) under ordinary doubled area. We prove that for \(1\le p\le\lfloor c_1\log N\rfloor\) (any fixed sufficiently small \(c_1>0\) works),
\[
 \boxed{\quad \iint Z_H^p\,dx\,dy\le p!\,C^p,
               \qquad 0<H\le BN.\quad}\tag{3}
\]
Constants may depend on the fixed profile and \(B,c_1\) but not on \(p,H,N\). Positive bounded marks permit overcount by indicators of the relative \(\delta\)-tube in (2). The proof separates close hit clusters from widely separated clusters and uses only actual Gibbs mixing of finite local blocks.

**Uniform block mixing.** Take the fixed primitive Markov coding of actual \(F\) from weighted_periodic_equidistribution.md, and its product coding for \(\widetilde F\). The doubled area is the product Gibbs equilibrium, hence its symbolic transfer has the fixed mixing future potential which is the sum of the two inherited future potentials. Normalize by its positive leading eigenfunction and pressure into the conditional probability potential \(f\), so its one-sided Ruelle transfer \(\mathcal L\) satisfies \(\mathcal L 1=1\), preserves the stationary probability \(\nu\), and has the usual fixed Hölder spectral-gap bound \(\|\mathcal L^g h-\nu(h)\|_\infty\le C q_0^g\|h\|_\theta\), \(q_0,\theta<1\). These are the same fixed positive Hölder Gibbs inputs authenticated in weighted_periodic_equidistribution §3. Only this fixed mixing gap is used, not a perturbation depending on \(p,N\).

For every \(n\) and every arbitrary observation \(A\in[0,1]\) of the first \(n\) symbols, \(\|\mathcal L^n A\|_\theta\le C\) **uniformly in \(n\) and \(A\)**. In fact for two futures sharing their first \(k\ge1\) symbols, their admissible preceding words of length \(n\) agree (first next symbol determines admissibility in the fixed one-step coding). The conditional weight of any such past word \(w\) is \(e^{S_nf(w x)}\). Its ratio in the two futures differs from one by \(O(\theta^k)\) uniformly over all words and lengths: sum Hölder variations \(C\sum_{j=0}^{n-1}\theta^{n-j+k}\le C'\theta^k\). The conditional weights sum to one, so even after arbitrary \(A\in[0,1]\) multiplication their sum differs by at most \(C''\theta^k\). For futures sharing zero symbols use the sup difference at most one. This proves the claimed uniform bound. It also covers observations of selected sites within a long finite block by viewing them as functions of the whole block. Hence for a gap \(g\) and any future observation \(B\in[0,1]\) (even depending on an arbitrarily long block),
\[
 |\nu(A\, B\circ\sigma^{n+g})-\nu(A)\nu(B)|
    =|\nu[B(\mathcal L^g\mathcal L^n A-\nu(A))]|
    \le C q_0^g .
\tag{4}
\]
Iterating (4) separates any finite collection of disjoint ordered blocks with errors bounded by their number times \(C q_0^{\min g}\). It does not differentiate a single orbit function spanning widely separated times. This absolute approximation can be made polynomially small enough for moments of order \(p\); we do not need relative mixing of tiny cluster probabilities.

**Local window approximation.** Agreement on a two-sided coding window \([-L,L]\) makes the physical positions differ by at most \(C b^L\), \(b<1\), in the fixed product coding. Choose a representative per admissible window and approximate \(a_N\) by its representative value, obtaining an exact window observation in \([0,1]\) with uniform error \(C N^C b^L\). Since the product coding equilibrium pushes forward exactly to doubled area, these are legitimate probability approximations. For each \(p,N\) take \(L=O((p+5)\log N)\) so the error is at most \(N^{-(p+5)}\). For products of at most \(p\) factors the pointwise error is at most \(pN^{-(p+5)}\) by the bounded product telescope. Reindex each window as an ordinary future block of length \(2L+1\) by a common shift of all observation times, using stationarity. Choose the cluster gap threshold \(G=O((p+5)\log N)\), larger than \(2L\), so that the gap between the full local windows of any two separated clusters gives (4) error \(O(N^{-(p+5)})\). This choice is possible with constants independent of \(p,N\). For \(p\le c_1\log N\), we have \(G=O((\log N)^2)\) and \(\delta G=o(1)\).

**Moment combinatorics.** Expand \(Z_H^p\), overcount by \(p!\) times nondecreasing ordered time tuples, and split each such tuple into clusters at every successive gap larger than \(G\). A cluster with \(r\) hits has internal nonnegative integer gaps \(d_2,\dots,d_r\le G\). For the exact positive physical marks, its joint area expectation is at most \(C^r\delta^2\prod_{j=2}^r(\delta+\lambda_*^{-d_j})\) by (2). Therefore summing its internal gap patterns, even allowing all gaps independently, gives
\[
 \sum_{d_2,\dots,d_r\le G}\mathbb E_{\rm area}
           [a_N \cdot a_N\circ\widetilde F^{d_2}\cdots]
 \le C^r\delta^2\left[\delta(G+1)+
                  \sum_{d\ge0}\lambda_*^{-d}\right]^{r-1}
 \le C_2^r/N.
\tag{5}
\]
Repeated times are included by \(d=0\). By the window approximation and (4), for a tuple with \(s\) clusters its true expectation differs from the product of true cluster means by at most \(C p^2 N^{-(p+5)}\), since all quantities are bounded by one. Summed over the at most \(H^p\) tuples these errors cost at most \(C p^2 B^p N^{-5}\), absorbed in a fixed exponential in \(p\).

For each fixed composition \(r_1+\cdots+r_s=p\), overcount the choices of cluster start dates by \(H^s\). By (5), the sum of their independent cluster mean products is at most \(C_2^p(H/N)^s\le C_3^p\) for \(H\le BN\). There are at most \(2^{p-1}\) compositions, and the initial \(p!\) permutation factor. This proves (3). No asymptotic Poisson point-process assertion is made for these visits; clustered hits are fully counted.

## 3. Exact coherent quantization and phase-weighted occupation

Take the actual finite ordinary torus coherent grid \(\{G_c:c\in X_N=(\mathbb Z/N)^2\}\) with unit norms and exact \(N^{-1}\sum_c |G_c\rangle\langle G_c|=I\) (TRACE556 and the exact coherent frame inputs). To quantify arbitrary classical nonlocal functions without sampling or smoothing ambiguity, use equal square cells of area \(N^{-2}\) around grid labels and the piecewise constant vectors \(G_x=G_{c(x)}\) on them. Then \(\int |G_x\rangle\langle G_x|dx=I/N\) exactly. Define for bounded measurable \(f(x,y)\) the genuine positive frame quantization on the doubled quantum space
\[
 \mathcal A_N(f)=N^2\iint f(x,y)
      |G_x\otimes\bar G_y\rangle\langle G_x\otimes\bar G_y|\,dx\,dy.
\]
It is positive and unital; the cell integration uses the **true classical area** even for long-iterate functions, so no high-oscillation quadrature assertion is hidden. In the exact vectorization convention \(v_m=N^{-1/2}\mathrm{vec}(U_N^m)\), its expectation is integration against the nonnegative Husimi density
\[
 H_m(x,y)=N\,|\langle G_x,U_N^m G_y\rangle|^2
       \le N.
\tag{6}
\]
It is a probability density, with both marginals exactly uniform (by the coherent resolution and unitarity). No eigenfunction distribution premise is required, and the same bound holds for every unitary vectorization, not just the actual powers.

More generally for any normalized doubled vector \(v\), not necessarily the vectorization of a unitary, its coherent probability density is
\[
  H_v(x,y)=N^2|\langle G_x\otimes\bar G_y,v\rangle|^2\le N^2
\]
by unit norms and Cauchy--Schwarz, and integrates to one by the exact frame resolution. For \(H\asymp N\), Hölder for this probability density and (3) give uniformly over all such vectors
\[
 \langle v,\mathcal A_N(Z_H/H)v\rangle
   \le \frac{(N^2p!\,C^p)^{1/p}}{H}
   \le C_{A,B}\frac{p\,N^{2/p}}N .
\]
Choose \(p=\lfloor c_1\log N\rfloor\) for large \(N\); \(N^{2/p}\) is bounded by a fixed constant. Since the operator is positive, taking the supremum of its quadratic form over all normalized vectors proves (1). Actual unitary vectorizations enjoy the stronger bound (6) and the uniform marginals, but neither is needed for this logarithmic operator estimate.

For a broad relative Gaussian with envelope \(C\sum_{j\ge0}e^{-c4^j}{\bf1}_{\{\operatorname{dist}(x,y)\le2^j\delta\}}\), a direct proof uses smooth positive broadened tube cutoffs at radii \(\delta_j=2^j\delta\), with polynomial Lipschitz norms (one fixed profile rescaled). For every shell with \(\delta_j(G+1)\le1\) the proof of (3) at that radius yields
\(\mathbb E Z_{H,j}^p\le p! C^p(1+H\delta_j^2)^p\), by the same cluster calculation replacing \(1/N\) with \(\delta_j^2\) and summing the possible cluster counts. Thus its operator bound is \(\le C p N^{2/p}(1+H\delta_j^2)/H\). Sum against \(e^{-c4^j}\); since \(H\asymp N\), the extra \((1+4^j)\) is harmless. Shells with \(\delta_j(G+1)>1\) have \(4^j\ge N/(G+1)^2\), so their total weighted contribution is superpolynomially small by the trivial normalized occupation \(\le1\), including radii too large for the local leaf geometry. This proves the Gaussian-envelope extension under the same logarithmic order. Fixed-radius profile constants are uniform on the scaled shells.

## 4. Exact quantum phase-weighted long-memory drift residual

For a relative mark \(a_N(x,y)=\varphi_N(y-x)\) as used above, its cell-averaged weights depend only on the grid difference \(r\). Joint discrete Weyl translation covariance of the coherent grid implies \(\mathcal A_N(a_N)\) commutes with every \(W_c\otimes\bar W_c\). These act diagonally on the normalized vectorized Weyl basis \(N^{-1/2}\mathrm{vec}(W_k)\), with distinct characters over the full finite displacement group; hence the positive operator \(\mathcal A_N(a_N)\) is itself diagonal there. Its exact eigenvalue is
\[
 \frac1N\sum_{r\in X_N}\bar a_N(r)
                 |\langle G_0,W_k G_r\rangle|^2
\tag{7}
\]
where \(\bar a_N(r)\) is the relative cell-average. Indeed the pair frame sum has coefficient \(N^{-2}\), the normalized Weyl vector contributes another \(N^{-1}\), and the \(N^2\) center values give the stated factor \(N^{-1}\). Sign of the fixed displacement rotation depends on the matched Weyl convention and is irrelevant for radial relative marks.

For any fixed Planck annular weight \(C_\chi=\operatorname{diag}\chi(k/\sqrt N)\), choose a broader compact positive relative mark equal one on \(|y-x|\le C_\chi' N^{-1/2}\) with fixed margin. For each such \(k\), labels \(r\) within \(c/\sqrt N\) of the negative Weyl displacement have coherent overlap bounded below by the true Gaussian grid overlap (the same native input used in c24b10d8), and their cell mark remains one by the fixed margin. There are at least \(c'N\) such labels. Formula (7) gives the actual positive operator domination \(C_\chi^2\le C\mathcal A_N(a_N)\). For the full Gaussian diagonal \(C_g^2=\operatorname{diag}(e^{-\pi|k|^2/N})\), take instead a sufficiently broad periodized Gaussian relative mark, with bounded normalization and envelope as in §3. The cell-average for those same \(r\) is bounded below by \(c e^{-c'|k|^2/N}\), choosing the width so \(c'\le\pi\) (the physical Weyl rotation and fixed \(c/\sqrt N\) margin only change constants). Hence \(C_g^2\le C\mathcal A_N(a_N)\) on the entire principal Weyl cell as well. This is an exact positive majorization, not a long-time equality of symbols. Projecting away the identity can only reduce the quadratic form.

Define the classical memory function
\[
 b_H(z)=\sum_{d=0}^{H-1}(1-d/H)a_N(\widetilde F^d z),
 \qquad z=(x,y).
\]
Its exact one-step drift is
\[
 b_H\circ\widetilde F-b_H=-a_N+\frac1H\sum_{d=1}^H a_N\circ\widetilde F^d.
\]
The doubled native quantum operator \(Q_N=\operatorname{Ad} U_N\), viewed under vectorization (or its inverse for the matched physical orientation), fixes \(v_m\) exactly. Therefore in this state
\[
 \left\langle v_m,\mathcal A_N(a_N)v_m\right\rangle
 \le C\frac{\log N}{N}+
 \left|\left\langle v_m,
 \bigl(Q_N^{-1}\mathcal A_N(b_H)Q_N
                  -\mathcal A_N(b_H\circ\widetilde F)\bigr)v_m
                 \right\rangle\right| .
\tag{8}
\]
Here (1) evaluated the classical positive long-memory occupation; the second term is **one exact actual phase-weighted quantum-classical defect**, with no extrapolation of an Egorov estimate. For the actual **centered** response, put \(e_0=N^{-1/2}\operatorname{vec}(I)\), \(q_m=\langle e_0,v_m\rangle=N^{-1}\operatorname{Tr}U_N^m\), \(v_{m,c}=v_m-q_m e_0\). Then \(Q_N v_{m,c}=v_{m,c}\) and \(\|v_{m,c}\|^2=1-|q_m|^2\le1\); no division by this possibly small norm is needed. By the uniform (1), the very same inequality (8) holds with \(v_{m,c}\) in place of \(v_m\). Since \(C_\chi\) avoids the identity, \(\|C_\chi v_m\|=\|C_\chi v_{m,c}\|\); for the full Gaussian the centered response is \(\|C_g v_{m,c}\|^2\). Thus (7) and the centered version of (8) isolate the exact phase-sensitive missing defect in the desired centered energy.

There is an immediate reason the missing defect cannot be estimated uniformly just from invariance and bounded Husimi density: take \(v=e_0\), an exact invariant maximally entangled vector. Its broad relative Gaussian quantum label mark is exactly one, and any fixed broad Planck aperture majorizing that mark has expectation bounded below by a positive constant. Yet the long classical occupation operator in (1) has norm \(O(\log N/N)\) even in this vector. Therefore the one-step quantum-classical defect in (8) must be of order one for this identity vector. Even a classical **away-identity** positive Planck aperture generally has nonzero coherent-smearing overlap with the identity; its anti-Wick quantization is not an exact annular Weyl-label projection at this scale. The positive domination (7) is one-sided, not equality. The identity obstruction does not apply directly to \(v_{m,c}\), but simply removing \(e_0\) has not supplied a bound on the defect there (there are many other invariant quantum directions). A phase-sensitive actual centered time-line estimate is needed. The long-memory symbol \(b_H\) is highly oscillatory, and its centered phase-weighted defect is not estimated by the present proof. Replacing it by a fixed smooth-symbol Egorov remainder, or claiming that the cell quantization of a long classical product is the genuine long quantum product, would be unjustified.

This is why the result does not itself produce the desired quantum \(O(\log N/N)\) or \(O(1/N)\) response: it removes the classical phase-weighted global drift barrier at the near-natural scale, whereas the previously proved pointwise logarithmic obstruction 581adf07 remains entirely consistent with rare short periodic pairs. A further native quantum-specific estimate of (8)'s signed one-step defect is needed.
