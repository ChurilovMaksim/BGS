# Actual unmarked W6: a complete positive signed full-primitive interference plateau on the first thirty-two literal tower levels

Let \(N=41^n,\ s=N10^{-80},\ U=e^{isA}M\) be the original fixed physical zero-character unitary, not a phase-averaged or marked model. At raw clock \(m\), let \(Z_m=\operatorname{Fix}(L^m)\), \(\beta_{m,X}\) its exact physical winding coefficients; the structural identification \(X\mapsto H X\) takes these to the genuine geometric orbits, preserving primitive period, and \(\sum_X\beta_{m,X}=\operatorname{Tr}U^m\) (TRACE625/690/1208). Let
\[
 J_{\rm pr}(N)=N^{-2}\sum_m w(m/N)\!
 \sum_{\substack{X,Y\in Z_m\ {\rm both\ of\ least\ period}\ m\\
                        Y\notin\{L^jX:j\in\mathbb Z\}}}
                   \beta_{m,X}\overline{\beta_{m,Y}},
 \qquad w(t)=(4-16|t-3/2|)_+^2 .
\]
This is the COMPLETE, once-counted, original signed ordered pair of distinct full-length primitive orbits in the raw power-trace expansion, with no encounter or sector restriction. It is not the unmatched multiplicity statistic in the half-degree triangular representation (TRACE1210), whose matched plateau is different, and is not the complement of an approximate encounter mask (TRACE899). Write \(V_N=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U^m|^2\). For all literal \(1\le n\le32\),
\[
 \left|J_{\rm pr}(N)-
 \left[V_N-4+\frac{16N-12}{N^3}\right]\right|<10^{-3};
 \quad\text{for }2\le n\le32\text{ the error is }<10^{-18}.             \tag{1}
\]
Consequently \(J_{\rm pr}(N)>16.83\) at EVERY one of these 32 nonzero-coupling pinned levels, and on the formerly missing interval, actually
\[
 17.74014104481368<J_{\rm pr}(41^n)<17.74014104481375
 \quad(25\le n\le29).                                                   \tag{2}
\]
No infinitely often lower bound, limiting positive sign or counterexample to \(J_{\rm pr}\to-4/3\) is asserted.

## Explicit Gauss suppression at every proper period, with all true kick words

Use the bare plane metaplectic lift of the same cat, \(\Lambda=3+2\sqrt2,\ H_m=|Z_m|=\Lambda^m(1-\Lambda^{-m})^2\). By TRACE899 §1 the exactly normalized *bare* rooted vector is \(H_m^{-1/2}\zeta_{N,m} q_m(X)\), \(|\zeta|=|q_m|=1\), where \(q_m\)'s polarization is \(e(N\det((L^m-I)X,Y))\), \(e(u)=e^{2\pi i u}\). The unmultiplied pairing on \(Z_m\) is perfect. It is essential not to replace the deformed vectors by these bare coefficients. Expand each of the actual finite Fourier kick exponentials \(e^{isA}\) on the PLANE. Its 32 raw unit-frequency generators have Wiener norm \(<1.151\) by TRACE980, also as plane Weyls. Ordered Weyl multiplication and conjugating translations across the bare metaplectic step consolidate every word into a scalar phase times \(T_{a/N}M^m,\ a\in\mathbb Z^2\), with total absolute word-coefficient mass \(\le e^{1.151 |s|m}\). At these literal levels this exponential is not necessarily near one and is retained.

Because \(I-L^m\) is invertible over \(\mathbb R\), write \(\xi=(I-L^m)^{-1}a/N\). Plane Weyl covariance gives \(T_{a/N}M^m=e^{i\phi}T_\xi M^m T_{-\xi}\), with one scalar independent of the Bloch fibre. Commuting \(T_\xi\) across integer translations shifts the boundary character by \(w\mapsto e(\pm N\det(w,\xi))\); the shifted character belongs to the compatible return group since \(N(I-L^m)\xi\) is integral and \(L\) preserves the symplectic determinant. Thus in EACH return product the trace of this translated word is the bare return trace at its shifted return character, times the same word scalar. Finite-group Fourier inversion of B4 at zero test (or R6) proves that each word's rooted vector is exactly the bare quadratic vector multiplied by ONE character of \(Z_m\) and a scalar phase. This argument includes shifts reducing to central Weyls, no arbitrary fibre phase or Gauss-square root is chosen.

For each proper \(d\mid m\), set \(k=m/d\). On \(X,Y\in Z_d\), modulo integers,
\[
 \det((L^m-I)X,Y)\equiv k\det((L^d-I)X,Y)
\]
since \(L^{-jd}Y-Y\) is integral and \((L^d-I)X\) is integral. Hence the radical of the restricted polarization is \(Z_d[kN]\), of cardinality at most \((kN)^2\) by its embedding into the two-torus. For any character \(\omega\) of \(Z_d\), squaring \(\sum_{X\in Z_d}q_m(X)\omega(X)\) and taking differences shows its squared modulus is at most \(H_d |Z_d[kN]|\); inner nontrivial characters vanish. The bound is uniform over the arbitrary affine kick word. Applying its absolute Wiener mass only AFTER this cancellation gives
\[
 \left|\sum_{X\in Z_d}\beta_{m,X}\right|\le kN e^{1.151|s|m}
                 \sqrt{H_d/H_m},\qquad
 \max_X|\beta_{m,X}|\le e^{1.151|s|m}/\sqrt{H_m}.                     \tag{3}
\]
More generally (3) holds for any finite Fourier kick of Wiener norm \(a\), replacing \(1.151|s|\) by \(a|s|\); thus this part is effective well beyond infinitesimal \(ms\), up to a fixed per-step Wiener budget below \(\tfrac14\log\Lambda\) for the proper-period estimate. It is not uniform as \(N\tau\to\infty\).

Let \(r_m=\sum_{X:\,{\rm per}(X)<m}\beta_{m,X}\), \(\rho_m=\sum_{X:\,{\rm per}(X)<m}|\beta_{m,X}|^2\). The exact least-period indicator is a divisor Möbius combination of the \(1_{Z_d}\); for \(r_m\) all coefficients over proper divisors have modulus at most one. For \(\rho_m\) use the ordinary union and the pointwise part of (3). Since \(d\le m/2,\ \sqrt{H_m}\ge \Lambda^{m/2}/\sqrt2\) for \(m\ge2\), for all the band clocks,
\[
 |r_m|\le 2N m^2 e^{1.151 |s|m}\Lambda^{-m/4},\qquad
 \rho_m\le 2m e^{2.302 |s|m}\Lambda^{-m/2}.                             \tag{4}
\]
Thus even the troublesome exact half-period class is bounded for the ORIGINAL coherent amplitude, not by an insufficient count times pointwise bound.

## Exact vacuum trace for the unmarked diagonal; signed difference

Return-character Plancherel, with both unmarked shores, is the sum of diagonal entries of the genuine integer transfer \(\mathcal V^m=P_0+Q^m\). Indeed B4–B6's diagonal starts at a centered residue \(v\), ends at \(v+Nw\), and survives the finite compatible average exactly when \(w=(T^m-I)\ell\); rebasing to \(v-N\ell\) gives a closed integer path with identical complex coefficients. Absolute convergence at finite \(m,N\) follows before rebasing from bounded sine kick and the finite initial residue list. On each nonzero integer frequency the positive weighted column bound (2) of TRACE501 gives \(e^{-22}\) at every flight and \(e^{-\|v\|_\infty/10}\) at the initial input. Input/output weights cancel on a diagonal entry. Thus, for the ACTUAL winding vector,
\[
 \left|\sum_{X\in Z_m}|\beta_{m,X}|^2-1\right|
   \le e^{-22m}\sum_{v\in\mathbb Z^2\setminus\{0\}}e^{-\|v\|_\infty/10}
   <1000 e^{-22m}.
\]
The shell cardinality is \(8j\), with \(e^{-1/10}<10/11\) giving a bound \(8(10/11)/(1-10/11)^2=880\). The estimate is an explicit column bound, not a postulated uniform rate for the semiclassical transfer. It uses precisely the small fixed physical \(\tau\) of TRACE501's arithmetic proof (its elementary bound holds at the stated odd \(N\ge41\) without a large-time threshold for an individual column).

Unmarked cyclic invariance makes the once-counted same FULL primitive contribution exactly \(m\sum_{{\rm per}(X)=m}|\beta_{m,X}|^2\): every full primitive orbit contains \(m\) equal rooted contributions. The total on both full primitive shores is \(|p_m-r_m|^2,\ p_m=\operatorname{Tr}U^m\). Subtract and use \(|p_m|\le N\) to bound the per-clock difference from \(|p_m|^2-m\) by
\[
 2N|r_m|+|r_m|^2+m(\rho_m+1000e^{-22m}).                                \tag{5}
\]
In particular no nonpositive sector has been dropped to infer the final signed lower.

For \(n\le32,\ 1.151|s|<.002,\ \log\Lambda>1.75\). In (4) safe envelopes are \(|r_m|\le2N m^2e^{-.43m},\ \rho_m\le2m e^{-.86m}\). At every supported integer clock \(m\ge52,\ N<4m/5\). The functions \(x^j e^{-cx}\) used here decrease above 52 (in particular \(j\le3,c\ge.43\)). Hence \(|r_m|<(8/5)52^3e^{-.43(52)}<.00005,\ \rho_m<104e^{-.86(52)}<10^{-16}\); \(1000e^{-22m}\) is smaller still. If \(n\ge2\) replace 52 by 2101 (all actual supported clocks are larger), obtaining \(|r_m|,\rho_m,1000e^{-22m}<10^{-30}\). For \(N=4a+1\) the exact symmetric tent on either half has values \(256(j-1/4)^2/N^2,\ 1\le j\le a\). Pair \(m\) with \(3N-m\). The identity
\[
 N^{-2}\sum_m m\,w(m/N)
  =768N^{-3}\sum_{j=1}^a(j-1/4)^2
  =4-(16N-12)/N^3
\]
also gives \(\sum_m w(m/N)<3N\). Sum (5) with \(N^{-2}w\). The bound is \(<6r_*+3r_*^2/N+4(\rho_*+1000e^{-22m_{\min}})\), proving (1).

Finally 84f1c482 (TRACE2543 proposed) gives \(\delta=T_N W_1(\nu_U,\nu_M)<1/10000\) with \(T_N=5N/41\), in turns, on every one of the first 32 levels. At the four bare exact clocks \(m=kT_N,\ k=11,12,13,14\), the actual normalized trace modulus is \(\ge1-2\pi k\delta\). Their exact nonnegative raw weights total \(35648/1681\) by direct substitution, so \(V_N>(35648/1681)(1-28\pi/10000)^2>20.8348\). All other clocks are nonnegative in the raw energy, NOT necessarily in the signed sector. Combining with (1) gives the promised \(>16.83\). At \(25\le n\le29\) substitute the actual complete two-sided raw enclosure from 84f1c482 and \((16N-12)/N^3<10^{-20}\), obtaining (2).

**Direct sources.** TRACE501 weighted column (2); TRACE625/690 and TRACE1208 §1 (rooted return, true primitive/repetition identification); TRACE899 §1 for the bare quadratic coefficient/perfect pairing; TRACE980 §1 for actual coefficients; 84f1c482 for literal transport and complete raw statistics. No external import. This establishes finite signed native interference, not a proof of the infinite-tower plateau and not mere evidence transferred from a different Hamiltonian.
