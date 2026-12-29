# Sharp all-phase logarithmic native joint quasimodes by packing one-body orbit tubes

**Registry:** BGS-TRACE-1853. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Theorem (quantitative localized product construction).** Use the actual literal tower \(N=41^n\), \(\tau=10^{-80}\), propagator \(U_N\), actual normalized stable--unstable windings \(W_l\), and \(b_\tau=(1+10^{-70})^{-1}\). Fix \(k\ge1,\ 0<\epsilon<1,\ 0\le\alpha<b_\tau-\tfrac12\). For all sufficiently large \(N\) and **every** \(|\zeta|=1\), in the balanced \(k\)-copy operator Hilbert space there is a subspace \(E_{N,\zeta}\) of dimension at least \(N^{k-\epsilon}\), exactly orthogonal to the genuine Haar invariants, such that in operator norm on its whole unit sphere
\[
 \big\|(\operatorname{Ad}(U_N^{\otimes k})-\zeta)|_E\big\|
       \le C_{k,\alpha,\epsilon}/\log N,\qquad
 \max_{\,l\in\mathbb Z^2,\ |l|\le N^\alpha}
       \big\|(\operatorname{Ad}(W_l^{\otimes k})-I)|_E\big\|
          \le C N^{-c_{k,\alpha,\epsilon}}.                          \tag{1}
\]
The two fixed anchor labels \((7,0),(0,1)\) are included as well, even at \(\alpha=0\). There is an **exact orthonormal basis** of \(E\) of products of \(k\) traceless one-copy operators, each one-body operator supported on at most \(2(T+1)\) orthonormal packet rows, \(T=\lfloor a\log N\rfloor\) with \(a>0\) fixed. At \(k=2\) the true broad ordinary total-residue projection \(P\) of TRACE-1603 has \(\|(I-P)|_E\|\le C N^{-c}\); its polar restriction transfers \(E\) to a true hard-complementary subspace of the same dimension with \(\|(P Q_2 P-\zeta)|_{PE}\|\le C/\log N\). Projection may change exact product rank, but the transported basis is polynomially close in norm to the products. This gives no algebraic eigenvalues for the hard monitor. The raw one-body factors here are localized low-rank operators, **not** unitaries; unlike the separate qualitative character-basis construction, exact flat complete same-sign marginals are not asserted.

In degree one, in conjunction with the phase-uniform lower bound TRACE-1296/1551, the minimum joint residual on unit traceless operators is \(\Theta_{\alpha,\epsilon}(1/\log N)\) at **every individual phase**, uniformly in that phase, with the upper realized on the indicated near-linear-dimensional subspace. The lower needs both fixed anchors; for the radius-one library at \(\alpha=0\) include them explicitly. TRACE-1551 proved the matching upper at \(+1\), including a larger allowed winding exponent there. The result here does not replace that larger winding range.

## 1. Near-Planck localization and collision-free orbit segments

Choose \(0<\eta<\min(1/8,\epsilon/(8k))\) and put \(r=N^{-1/2+\eta}\). All constants will be chosen before the level; \(a\) below may be reduced a finite number of times. At all dates \(j\le T+1\), all native one-body grid Gaussians propagated by the *actual* \(U_N^j\) have positive Husimi mass \(O(N^{-B})\) outside radius \(r\) of \(F^j x\), for any fixed sufficiently large prescribed \(B\), by choosing \(a\) small and then the fixed moment order high. Here is why the radius is valid even though the earlier high-moment paper stated its final exterior tail for a larger cap. TRACE-1312, equation (graph-localization-high), bounds the expectation of \(a_j^p\) by
\[
 C_p(1+j)^p N^{-p}\prod_{i<j}(e^{\varphi(F^i x)}+C N^{-\nu})^{2p}.
\]
Its positive cap is \(a_j=R^2\vartheta(|y-F^j x|_j^2/R^2)\), \(R=N^{-\nu}\), with \(\vartheta\) nondecreasing, linear near zero and positive when saturated, and uniformly equivalent physical/frozen norms. Choose \(\nu\) sufficiently small for this fixed \(p\) and \(R\gg r\). Outside radius \(r\), the same cap is bounded below by \(c r^2\), without differentiating a new small cutoff. For a fixed ceiling \(\Lambda_*>1\) on the factors above, Markov bounds the exterior mass by \(C_p(1+T)^pN^{-2p(\eta-a\log\Lambda_*)}\). Take \(a\log\Lambda_*<\eta/3\), then choose \(p\) sufficiently large and finally a fixed cap exponent \(\nu\) small enough for this order, with \(\nu<1/2-\eta\). The moment order is not allowed to grow with \(N\). Constants can depend on \(B,\eta,p\), not on the centers. The actual Gaussian product/Husimi resolution now implies \(|\langle\phi,\psi\rangle|=O(N^{-B/2})\) if their centers at possibly different dates are more than \(3r\) apart: use Cauchy--Schwarz in the common positive frame on the ball of the first center and its complement.

We next show there are at least \(c/[r^2(T+2)^2]\) grid starts whose \((T+1)\)-date segments are pairwise separated by \(>4r\), also between different dates of the same segment. Write \(gF=L g\) for the actual bi-Hölder conjugacy; let positive Hölder exponents be \(\beta,\beta'\). For any lag \(1\le d\le T+1\), \(d(F^d x,x)\le16r\) implies \((L^d-I)g(x)\) is within \(C r^\beta\) of zero on the torus. The matrix \(L^d-I\) has real inverse norm uniformly bounded in \(d\) (its two eigenvalues are \(\lambda^{\pm d}-1\) in a fixed eigenbasis) and its torus covering degree is \(|\det(L^d-I)|\le C\lambda^d\). Pulling the small ball back and then applying \(g^{-1}\) gives a union of at most \(C\lambda^d\) balls of physical radii \(C r^{\beta\beta'}\). Their total physical area is at most \(C\lambda^d r^{2\beta\beta'}\). Since physical area is \(F\)-invariant, the union of all forbidden self-returns among dates \(0,\ldots,T\) has area \(O((T+2)^2\lambda^{T+1}r^{2\beta\beta'})=o(1)\) after shortening \(a\).

Greedily choose continuous starts from that remaining set. Around each already chosen segment prohibit the new start whenever one of its dates falls within \(16r\) of one of the chosen dates. This costs area at most \(C(T+2)^2r^2\) per selected segment, using area preservation at each date, with **no** exponentially growing cost in this inter-orbit count. The admissible starting set has area \(1-o(1)\), so choosing the implied constant in the stated segment count sufficiently small leaves positive available area at each greedy step. Thus one may select that many starts. Round them to nearest grid starts only afterwards. For all dates through \(T\) the rounding drift is \(O(\operatorname{Lip}(F)^{T+1}/N)=o(r)\) on reducing \(a\); strict separation survives. Take precisely \(M\asymp r^{-2}/(T+2)^2\) such paths, keeping the small implied lower constant. Their \(M(T+1)<N\) for large \(N\). Put \(\phi_{\gamma,j}=U_N^j\psi_{x_\gamma}\), \(0\le j\le T\). By the common-frame estimate the entire Gram differs from identity in operator norm by \(O(M(T+1)N^{-B/2})\). Choose \(B\) high enough (say \(100k+100\)); polar normalization of synthesis gives actual **orthonormal** \(e_{\gamma,j}\) in the one-particle space, uniformly \(O(N^{-20})\) from \(\phi_{\gamma,j}\). Consequently \(\|U_Ne_{\gamma,j}-e_{\gamma,j+1}\|=O(N^{-20})\) for \(j<T\). Fill the rest of the physical space arbitrarily.

## 2. A homogeneous true winding bound and its uniform diagonal extension

Let \(P_x=|\psi_x\rangle\langle\psi_x|\) for an initial ordinary normalized Gaussian packet. At a fixed physical fibre the two axis Weyls \(T_1,T_2\) satisfy the actual homogeneous bound \(\|[W_l,T_i]\|\le C|l|N^{-b_\tau}\) (TRACE-1290 (21), as used in TRACE-1551). Telescoping their products, negative powers included, bounds the commutator with any centered Weyl \(T_w\) by \(C|w|_1|l|N^{-b_\tau}\). The normalized Gaussian ambiguity coefficients give
\[
 P_x=N^{-1}\sum_{w\bmod N}\langle\psi_x,T_w^*\psi_x\rangle T_w,
 \qquad
 N^{-1}\sum_{w\bmod N}|w|_1|\langle\psi_x,T_w^*\psi_x\rangle|
       \le C\sqrt N.                                                \tag{2}
\]
Changing Weyl sign convention changes only unit scalars. For the second bound, the periodized Gaussian Weyl overlaps are bounded by \(C\exp[-c(|w_1|^2+|w_2|^2)/N]\) in centered representatives, uniformly in the center. In a position representative this follows by completing the square in the two periodized Gaussians: an image displacement \(w_1+mN\) costs \(e^{-c(w_1+mN)^2/N}\), and Poisson summation of the remaining shifted Gaussian times its modulation gives image factors \(e^{-c(w_2+nN)^2/N}\); the normalization is bounded above and below by the corresponding centered zero-overlap size. Both one-dimensional image sums have the displayed Gaussian envelope up to absolute constants. Summing the centered two-dimensional Gaussian with weight \(|w|_1\) gives \(O(N^{3/2})\). This is only the *initial* Gaussian formula; no Gaussian shape is assumed at later dates.

Thus \(\|[W_l,P_x]\|\le C|l|N^{1/2-b_\tau}\), and its ordinary Hilbert--Schmidt norm costs at most an additional \(\sqrt2\), since the commutator has rank at most two. Exact loop covariance \(U^{-j}W_lU^j=W_{B^{-j}l}\) up to an irrelevant scalar in this adjoint action, with \(|B^{-j}l|\le C\lambda^j |l|\), transfers this to \(P_{\phi_{\gamma,j}}\). By the polar corrections, uniformly on selected rows,
\[
  \sup_{|l|\le N^\alpha,\ \gamma,j}
  \|[W_l,|e_{\gamma,j}\rangle\langle e_{\gamma,j}|]\|_{\rm HS}
       \le C(N^{\alpha+1/2-b_\tau}\lambda^{T+1}+N^{-20})
       =O(N^{-c}).                                                  \tag{3}
\]
Impose \(a\log\lambda<(b_\tau-\tfrac12-\alpha)/2\). The two fixed anchors may always be added at no extra asymptotic cost.

The following elementary diagonal bound avoids a large loss from summing many small row errors. If \(W\) is unitary in a complete ON basis and on selected sites \(i\) its diagonal deficit \(1-|W_{ii}|^2\le d\), then for every diagonal \(A=\operatorname{diag}(c_i)\) supported on these sites,
\[
 \|[W,A]\|_{\rm HS}^2
     =\sum_{ij}|W_{ij}|^2|c_i-c_j|^2
     \le 4d\sum_i|c_i|^2.                                          \tag{4}
\]
Use \(|c_i-c_j|^2\le2(|c_i|^2+|c_j|^2)\) for \(i\ne j\), and both the off-diagonal row sum and column sum at \(i\) equal \(1-|W_{ii}|^2\). Equation (3) is exactly the square root of twice this deficit. For \(W^{\otimes k}\) the corresponding selected product-basis diagonal deficit is at most \(kd\) since the diagonal entries multiply. Thus (4) proves polynomially small **operator norm on the whole Hilbert--Schmidt diagonal subspace**, uniformly over every winding in the polynomial library. No expense proportional to the number of paths, degrees of the diagonal operators, or number of windings occurs.

## 3. Sine tapes, exact Haar orthogonality and dimension

Partition paths into \(k\) disjoint color classes and pair them disjointly within each class, discarding at most \(O_k(1)\) paths. In copy \(i\) choose a unit phase \(\zeta_i\) with \(\prod_i\zeta_i=\zeta\) (the first can carry all the phase). For a path set
\[
 A_{\gamma,i}=\sum_{j=0}^{T-1}
      b_j\zeta_i^{-j}|e_{\gamma,j}\rangle\langle e_{\gamma,j}|,
 \qquad b_j=\sqrt{2/(T+1)}\sin(\pi(j+1)/(T+1)).
\]
For each pair \(s=(\gamma,\gamma')\) in the appropriate class define \(B_{s,i}=(A_{\gamma,i}-A_{\gamma',i})/\sqrt2\). These have ordinary Hilbert--Schmidt norm one, trace exactly zero, and disjoint diagonal supports within each class. Their products \(X_{\boldsymbol s}=\bigotimes_i B_{s_i,i}\) form an orthonormal product basis for \(E\). Simultaneously exchange the two paths at every date in every pair of the first class by an auxiliary one-body permutation, fixing all other classes. Its balanced \(k\)-copy action is exactly \(-I\) on \(E\); every true Haar invariant is fixed by that same collective unitary, hence \(E\perp\Pi_k\) exactly. No stationary spectral or generic-nondegeneracy assumption is used.

Extend \(e_{\gamma,j}\mapsto e_{\gamma,j+1}\) to an exact one-body permutation \(M_0\) by cycling the last row \(e_{\gamma,T}\) to the first of each path, and fixing completion sites. The sine columns have coefficient zero at date \(T\): only the well-transported inputs \(j<T\) occur. The exact residual for a single column under \(\operatorname{Ad} M_0-\zeta_i\) is \(\sqrt{2-2\cos(\pi/(T+1))}\), independently of \(\zeta_i\): the coefficient overlap after the phase is removed is \(\sum_{j=0}^{T-2}b_jb_{j+1}=\cos(\pi/(T+1))\), by the Dirichlet sine recurrence with both exterior coefficients zero. This also follows by computing the nearest-date overlap, with no phase wrap contribution through the zero row. Since the shifted columns stay on their own disjoint path supports, the bound is uniform on the entire single-copy linear span, not just its individual columns. Tensor telescoping of the independent \(k\) actions costs at most \(k\) times this bound on the full tensor subspace.

For the comparison \(\operatorname{Ad}(U_N^{\otimes k})-\operatorname{Ad}(M_0^{\otimes k})\) on \(E\), every vector is a linear combination of diagonal matrix units supported on the selected inputs with \(j<T\) in every leg. Its one-leg density in vector form is diagonal with nonnegative weights summing to one on these inputs (trace out the other copies and the paired conjugate leg). For a one-leg difference its squared norm is the weighted mean of \(\|(U_N-M_0)e_{\gamma,j}\|^2\), hence \(O(N^{-40})\) uniformly. Tensor telescope, with the other legs unitary, gives \(O_k(N^{-20})\) on \(E\). This proves the temporal part of (1). The winding part follows from (3),(4) because all of \(E\) consists of selected diagonal operators. Each copy has at least \(c_k M\) independent pairs and \(\dim E\ge(c_k M)^k\gtrsim_k N^{k(1-2\eta)}/(T+2)^{2k}\ge N^{k-\epsilon}\) eventually, by the chosen strict margin in \(\eta\).

## 4. True broad-aperture range and boundaries

For each of the two fixed physical axis Weyl characters \(T_\beta\), the corresponding physical scalar \(e_\beta(F^jx_\gamma)\) approximates its action on the selected \(e_{\gamma,j}\) in vector norm by \(O(r+N^{-c'})\). Indeed anti-Wick quantization of the fixed harmonic is \(O(N^{-1})\) in operator norm from the actual physical Weyl (up to the fixed Fourier chart convention); its difference from its value at the center on \(\phi_{\gamma,j}\) is bounded by the \(L^2\) variation under the positive coherent analysis, using the \(r\)-ball Lipschitz bound and \(O(N^{-B})\) exterior probability. The polar correction is negligible. Hence \(1-|\langle e_{\gamma,j},T_\beta e_{\gamma,j}\rangle|^2=O(N^{-c'})\) uniformly. Apply (4) with these two Weyl operators in place of \(W_l\).

On the exact ordinary total-label decomposition of the balanced degree-two Hilbert space, the two collective axis Weyl conjugations act diagonally by the two coordinate characters of that total label, up to fixed signed coordinate interchange. Outside the actual broad zero-centered aperture, at least one of the two coordinate distances from zero modulo \(N\) is \(\ge c_G N\) for a fixed \(c_G>0\) at the literal coupling. Consequently for every vector
\[
 \|(I-P)X\|^2\le C_G\sum_{\beta\in\{\mathrm{axis\ Weyls}\}}
           \|(\operatorname{Ad}(T_\beta^{\otimes2})-I)X\|^2.
\]
Together with (4) this is a genuine polynomially small operator bound on the entire \(E\). It does not confuse nonlinear conjugated holonomies with physical ordinary Weyl labels. Since both Haar permutation lines lie in \(P\), the polar restriction of \(P\) maps \(E\) isometrically into the true hard Haar complement with norm difference \(O(N^{-c})\) from inclusion. The temporal and winding bounds therefore persist there, and contraction of \(P\) gives the claimed bounds for \(D-\zeta\). At \(k>2\) no new literal monitored operator is asserted.

**Prior scope.** TRACE-1312 supplied capped packet moments; TRACE-1274 and related nonrecurrence results motivated the bi-Hölder counting; TRACE-1290/1522/1551 supply homogeneous winding commutators and actual covariance. TRACE-1286 and the later colored edge work gave different all-phase broad pseudospectra (nonpair or unrestricted, not this high-dimensional fixed-Schmidt/physical-polynomial-winding structure). TRACE-1551 gave a matching joint upper at phase one via a positive Fejér seed. The new conclusions are the uniform logarithmic upper at *every prescribed phase* on an almost \(N^k\)-dimensional subspace of these diagonals, an actual orthonormal product basis, and simultaneous polynomially accurate genuine winding and ordinary aperture tests. Norms of this representation are Hilbert--Schmidt Hilbert norms; none of the assertions is an unmonitored form factor or an algebraic resonance estimate.
