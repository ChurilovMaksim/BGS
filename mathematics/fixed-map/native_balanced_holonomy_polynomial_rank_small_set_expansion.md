# Polynomial-rank small-set expansion for the true balanced four-leg holonomy channel

At the literal native map and coupling, let \(N=41^n\), \(K=1+10^{-62}\), \(R=\lfloor b_*N^K\rfloor\) with the fixed sufficiently large constant in `d77a9a9c`, and take the **uniform ordinary integer winding square** \(Q_R\), at the actual distinguished fibre. Write \(W_l=W_l(0)\), \(V_l=W_l\otimes W_l\) on \(H_N^{\otimes2}\), and \(\Psi(A)=\mathbb E_l V_l A V_l^*\). The four legs of this channel are the genuine two-positive and two-negative balanced representation. Operator matrices on its two-positive space have dimension \(N^2\); HS below is the ordinary (unnormalized) Hilbert--Schmidt norm unless a normalized trace norm is expressly indicated.

**Theorem.** There are constants \(a,\eta>0\), independent of N, such that for every sufficiently large tower level, simultaneously for **all** equal-rank orthogonal projections \(P,P'\) on \(H_N^{\otimes2}\) of any rank \(1\le d\le D_N=\lfloor N^a\rfloor\),
\[
             d^{-1}\operatorname{Tr}(P'\Psi(P))\le 1-\eta.                          \tag{1}
\]
Source and target subspaces can be completely arbitrary, entangled and different. In particular every operator supported on a small subspace, even with its own chosen common target subspace, cannot retain almost all its squared mass. The deficit in (1) can be taken to be an absolute small constant once the one-copy contraction is at most \(1/8\); the exponent and onset can depend arbitrarily strongly on the fixed map. The proof does not divide a vanishing HS approximation by the dimension of an unknown low-rank source.

More strongly, let \(\|X\|_{\rm HS}=1\), \(|\alpha_l|\le1\), \(s=\|\mathbb E_l\alpha_l V_l X V_l^*\|_{\rm HS}\), and \(Y\) the HS-normalized output when nonzero. For every \(1\le k\le D_N\) its descending singular values obey
\[
  \sum_{i\le k}s_i(X)^2,\quad \sum_{i\le k}s_i(Y)^2
            \ \le\ C\eta^{-2}(1-s)+\frac{2k}{D_N+1}.                                 \tag{2}
\]
Thus every projective balanced near-unit singular input and its actual output have vanishing total Schmidt mass in the first \(N^{a/2}\) Schmidt coefficients across this two-positive/two-negative cut. In particular (for example) all unit-HS inputs of matrix rank at most \(D_N/8\) have a fixed uniform loss even with **no** target-rank restriction. For rank one, (1) gives a uniform projective two-positive gap by Cauchy--Schwarz, consistently with `62398fef`. 

The full (1)--(2) also hold for a **single unclustered library of \(O(\log N)\) distinct true winding labels**, all inside \(Q_R\), chosen with probability tending to one by uniform sampling without replacement; its constants can be weakened by an absolute factor. The same list can simultaneously have the one-copy HS expander property of `d77a9a9c`. Arbitrary deterministic physical unitary hops on either side of one of these tests merely rotate the subspaces or singular vectors. No independence of separate returns, full balanced gap off the two invariant pairings, or estimate of the fixed-winding canonical form factor is implied; high-rank modes are genuinely still possible.

## 1. Uniform small-ball law against every reflected translate

Write \(e(u)=e^{2\pi iu}\), \(hF=Lh\), \(B=L^{-T}\), \(\nu=h_*m_{\rm area}\), \(z_k=\int e(k\cdot x)d\nu(x)\). Put \(\mathcal K=Q_{32}\). By the literal Fourier facts of TRACE1878 §1 used in `62398fef`,
\[
  \inf_{t\in\mathbb T^2}\sum_{k\in\mathcal K}|D_k(t)|^2=:\Delta>0,\qquad
                   D_k(t)=z_k-e(k\cdot t)\overline{z_k}.                               \tag{3}
\]
Indeed if the sum vanished, \(z_{Bk}=z_k\ne0\) for \(k=e_2,7e_1,Be_2\) would force \(e(((B-I)k)\cdot t)=1\). These three k generate the full lattice, and \((B-I)^Tt\) integral forces t to be a half-grid point. At \(e_2\) this contradicts the actual nonvanishing of both the real and imaginary parts. Compactness yields (3).

For any subprobability joining \((x,y)\) with each marginal dominated by \(A\nu\), \(A\ge1\), no assumptions on their dependence, there exist fixed \(C,\sigma>0\) such that
\[
       \sup_{t\in\mathbb T^2}\Pr[d_\infty(x+y,t)\le r]\le C A r^\sigma
                         \qquad(0<r<1/2).                                               \tag{4}
\]
The supremum is outside the probability. In particular \(\nu\) and every reflected translate \((x\mapsto t-x)_*\nu\) are mutually singular: any common nonzero part, paired with its reflection, would contradict (4). In contrast to the mixed-row theorem in TRACE1878 §2, here there is just **one** reflected input and its Fourier modulus does not decay by squaring.

For a fixed t define
\[
 F_{T,t}(x)=T^{-1}\sum_{0\le j<T}\Re\sum_{k\in\mathcal K}
             \overline{D_k(L^jt)}e(k\cdot L^j x).
\]
Under \(\nu\) and under \((t-\mathrm{Id})_*\nu\) the two means, in that order, differ by at least \(\Delta\): use invariance only for \(\nu\), and write the reflected variable as \(t-y\) with \(y\sim\nu\). Each of the two centered observables has tails \(\le C e^{-cT}\) at threshold \(\Delta/4\), uniformly in t. Here are details of the deterministic modulation. On the true two-sided mixing Gibbs code for \(\nu\), the finitely many unit character observables and their conjugates have uniform exponentially good approximations on radius-h cylinders (TRACE1878 §2, TRACE1296 relative block estimate used there). The coefficients of every sum, also after replacing x by t−y, have bounded absolute values. Choose fixed h so the uniform errors of the centered sums are \(<\Delta/32\). Each centered cylinder sum has a uniform bound \(C_0\) and moment generating function at \(|u|\le1\) at most \(\exp(C_1u^2)\) by the Taylor series with its linear term zero. Choose \(u>0\) so that \(C_1u<\Delta/64\). Choose a fixed gap g so the positive relative Gibbs block factor \(1+C_2e^{-c_2g}\le e^{u\Delta/64}\). Partition dates into residue classes modulo \(p=2h+g+2\). In each class successive positive exponential factors have expectation bounded by the product of their individual expectations times \(\exp(u\Delta\#\mathrm{dates}/64)\), irrespective of the intervening deterministic coefficients. Hölder across the p classes bounds the expectation of the full exponential at parameter \(u/p\) by \(\exp[(C_1u^2+u\Delta/64)T/p]\); apply exponential Markov in both directions. All constants are independent of t and T. This proof never asserts that the reflected translate is invariant.

The Lipschitz bound in x for \(F_{T,t}\) is \(C_3\lambda^T\), \(\lambda=3+2\sqrt2\). Choose \(T=\lfloor\log(1/r)/(2\log\lambda)\rfloor\) when r is sufficiently small. On \(d_\infty(x,t-y)\le r\) the two values differ by \(<\Delta/4\), so either x or \(t-y\) is in one of the indicated tail sets. The probability under the joining is bounded by the corresponding two marginal probabilities, each at most \(A C e^{-cT}\). Larger radii are trivial by enlarging C. This proves (4). For discrete physical coordinates on **any** shifted native grid, with each marginal in structural coordinates dominated by A times the pushforward of its uniform physical mesh, the bound is \(C A(r+C' N^{-b})^\sigma\) with the true Hölder exponent \(b>1/2\) of h from TRACE1297. Indeed spread each mesh atom separately in the two coordinates to the corresponding equal-area physical cells. Both continuum marginals after h are then dominated by \(A\nu\); the sum coordinate moves by at most \(C'N^{-b}\). This uses no joint equidistribution.

## 2. Bring a whole polynomial window to one common fibre

Put \(\epsilon=1-d^{-1}\operatorname{Tr}(P'\Psi(P))\). For two isometries representing orthonormal bases of the source and target d-spaces, the closest unitary matching of bases has normalized squared HS defect at most twice the subspace loss: the singular values \(s_j\) of the d-by-d overlap are in \([0,1]\), and \(2\sum(1-s_j)\le 2\sum(1-s_j^2)\). Purify the normalized projection \(P/d\) by its isometry columns, i.e. \(x=d^{-1/2}\sum_i x_i\otimes e_i\), and similarly y for \(P'/d\). For each l there is a unitary ancilla correction \(A_l\) on \(\mathbb C^d\) with
\[
                \mathbb E_l\|(W_l\otimes W_l\otimes A_l)x-y\|^2\le2\epsilon.
\]
The one-body marginals \(\rho_i\) of \(P/d\), on either positive leg, therefore obey
\[
                         \|\rho_i-I/N\|_1\le C\sqrt\epsilon.                           \tag{5}
\]
Indeed reshape x across that one physical leg versus its other physical leg and the **whole ancilla**. For \(D_x=\sqrt{\rho_i}\), the rectangular Hermitian dilation modulus estimate of `62398fef` gives \(\mathbb E\|W_lD_xW_l^*-D_y\|_{\rm HS}^2\le4\epsilon\), independent of the ancillary dimensions. Both moduli have HS norm one. The scalar projection and one-copy contraction \(\rho\le1/8\) give \(\|D_x-I/\sqrt N\|_{\rm HS}^2\le C\epsilon\): use \(\langle \Phi D_x,D_y\rangle\ge1-2\epsilon\), then \(\|\Phi D_x\|^2\le |\operatorname{Tr}D_x/\sqrt N|^2+\rho^2(1-|\operatorname{Tr}D_x/\sqrt N|^2)\); the scalar coefficient is nonnegative. For large \(\epsilon\) enlarge C. Trace Cauchy--Schwarz for the difference of the squares proves (5).

Set \(S=\lfloor N^{1/3}\rfloor\). Use product triangular weights \(\omega_S(k)=\prod_{i=1}^2(S+1-|k_i|)_+/(S+1)^2\), supported on \(Q_S\) (the denominator belongs to each one-dimensional factor), of total mass one. For clarity write \(r_l=1-\operatorname{Tr}(P'V_l P V_l^*)/d\). There is a center \(c\in Q_{R-S}\) for which \(r_c+\sum_k\omega_S(k)r_{c+k}\le 4\epsilon\): every possible translated interior set lies inside the complete square, the summands are nonnegative, and the full-square/interior cardinality ratio tends to one. No bound on a maximum over the growing number of k is needed. By the exact two-leaf composition TRACE1253 (2) in `62398fef`, move the source to \(E=U_c^{\otimes2}P(U_c^*)^{\otimes2}\) and the target to \(E'=S_c^{\otimes2}P'(S_c^*)^{\otimes2}\) at \(\theta=b_c\), using the unstable and stable legs respectively. At k=0 the loop is the identity, so \(d^{-1}\|E-E'\|_{\rm HS}^2=2r_c\). At k the new squared defect to E' is \(2d r_{c+k}\). By the squared triangle inequality, for an isometric inclusion \(J:\mathbb C^d\to \mathrm{ran}(E)\) and \(V_k^\theta=W_k(\theta)^{\otimes2}\),
\[
             \sum_k\omega_S(k)\|J^*V_k^\theta J\|_{2,d}^2\ge1-C\epsilon,
              \qquad \|H\|_{2,d}^2=\operatorname{Tr}(H^*H)/d.                         \tag{6}
\]
The one-body marginals of \(E/d\) obey (5), since the transport is a product of the same physical unitary.

## 3. Trim the *one-body densities* before the Fejér test

Let \(G_i=\mathbf1_{[0,2/N]}(\rho_i)\) now use the marginals of \(E/d\), and \(G=G_1\otimes G_2\). The discarded mass \(\|(I-G)J\|_{2,d}^2\le C\sqrt\epsilon\), since on the upper tail \(u\le2(u-1/N)\). The **unnormalized** positive density \(G(E/d)G\) has each one-body marginal at most \(2I/N\): the partial trace after also compressing the other leg is bounded by the original marginal compressed on this leg, by positivity. This cutoff is essential. Bounding an arbitrary vector in the subspace by d times an untrimmed marginal could multiply the uncontrolled error by d.

Use the actual translated coherent anti-Wick positive operator valued measure at base \(\theta\): each physical mesh point z has effect \(N^{-1}|\psi_z^\theta\rangle\langle\psi_z^\theta|\), with total I. Take its product on the two legs and push forward by \((z,w)\mapsto h(z)+h(w)\); denote this operator valued measure by \(\mathcal P(dt)\). Define the finite positive d-by-d matrix measure \(M(dt)=J^*G\mathcal P(dt)GJ\), with \(M(\mathbb T^2)\le I_d\). Its normalized trace law is the structural sum measure of the above trimmed density. Both underlying one-body probabilities are dominated by twice the translated uniform meshes, because each trimmed marginal is \(\le2I/N\). Thus, uniformly in t,
\[
                    \operatorname{Tr} M(B_\infty(t,r))/d\le C (r+C' N^{-b})^\sigma.  \tag{7}
\]

The Fourier transform \(\widehat M(k)=\int e(k\cdot t)M(dt)\) uses exactly the tensor square of the positive anti-Wick symbol operator of \(e(k\cdot h)\), between the trimmed isometries. Uniformly at our moving fibre and all \(k\in Q_S\), TRACE1308 gives \(W_k(\theta)=p_k\mathcal A_N^\theta(e(k\cdot h))+D_k'\) with actual common \(|p_k|=1\), \(\|D_k'\|_{2,N}=O(N^{-\gamma})\) for fixed \(\gamma>0\); all the comparison factors are contractions. For example \(\|(D_k'\otimes W_k)GJ\|_{2,d}^2\le 2\|D_k'\|_{2,N}^2\) by the one-body density bound; the other telescoping term uses the other leg and contractivity. Removing G on either outside factor of the compression costs at most \(C\epsilon^{1/4}\) in \(\|\cdot\|_{2,d}\), by the discarded mass (use adjoints on the output side). The unit complex \(p_k^2\) disappears on squaring the norm. Consequently (6) implies
\[
                    \sum_k\omega_S(k)\|\widehat M(k)\|_{2,d}^2
                      \ge 1-C(\epsilon^{1/4}+\epsilon+N^{-\gamma}).                    \tag{8}
\]
All constants multiplying the deficit here can be made absolute; (5) uses the already fixed one-copy gap. There is no factor d in (8).

The Fourier transform of the normalized triangular weights is the nonnegative product \(F_S(s)=\prod_{i=1}^2|(S+1)^{-1}\sum_{j=0}^S e(js_i)|^2\), at most one everywhere and \(C/(Sr)^2\) if \(d_\infty(s,0)>r\). Exactly,
\[
 \sum_k\omega_S(k)\|\widehat M(k)\|_{2,d}^2
  =d^{-1}\iint F_S(t-u)\operatorname{Tr}(M(dt)M(du))
  \le C d(r+C' N^{-b})^\sigma+C/(Sr)^2 .                                            \tag{9}
\]
Indeed traces of products of two positive matrix atoms are nonnegative, with no commutation assumption. In the near ball use \(M(B(u,r))\le \operatorname{Tr}(M(B(u,r))) I\) and (7), then integrate the other factor with normalized total trace at most one. For the far part use \(\operatorname{Tr} M(\mathbb T^2)^2/d\le1\), **not d**. Put \(r=N^{-1/6}\) and \(a=\min(\sigma/12,1/8)>0\). For \(d\le N^a\) the right-hand side of (9) tends uniformly to zero. Comparing with (8) proves (1) with a fixed positive \(\eta\), not a rank-dependent gap. The onset need not be remotely observable at the literal tiny coupling.

## 4. Balanced singular mass and a genuinely sparse library

Take unit input X and nonzero normalized output Y in (2). For each l replace \(\alpha_l\) in the *defect test only* by a unit scalar phase aligning the HS inner product with Y. Its real part averaged is at least s. Hence the squared average defect to Y is at most \(2(1-s)\). Put \(A=(XX^*)^{1/2}, A'=(YY^*)^{1/2}\). The same Hermitian dilation estimate gives \(\mathbb E\|V_l A V_l^*-A'\|_{\rm HS}^2\le4(1-s)\). In descending eigenbases of A and A', with eigenvalues \(u_i,v_j\), set \(p_{ij}=\mathbb E|\langle e'_j,V_l e_i\rangle|^2\). This is a true bistochastic kernel and the last bound reads \(\sum p_{ij}(u_i-v_j)^2\le4(1-s)\).

For any two subsets of indices of sizes \(h,k\le D_N\), their mutual flow is at most \(\min(h,k,(1-\eta)\max(h,k))\), by enlarging the smaller exact spectral subspace before applying (1). Thus their crossing flow is at least \(\eta(h+k)/2\) (if \(h\le k\), minimize \(h+k-2\min(h,(1-\eta)k)\)). Take \(t_0=(D_N+1)^{-1/2}\). The positive parts \(x_i=(u_i-t_0)_+, y_j=(v_j-t_0)_+\) have at most \(D_N\) nonzero entries on either side. Integrate the crossing bound over the level sets of \(x_i^2,y_j^2\). With \(H=\sum x_i^2+\sum y_j^2\), Cauchy--Schwarz and bistochasticity give
\[
       (\eta/2)H\le\sum p_{ij}|x_i^2-y_j^2|
       \le (\sum p_{ij}(u_i-v_j)^2)^{1/2}(2H)^{1/2}.
\]
This proves (2), since \(\sum_{i\le k}u_i^2\le2\sum_i x_i^2+2k/(D_N+1)\), and identically on the output side. If \(s=0\) the input bound is trivial and no output is specified.

For sparsification sample the **entire unphased balanced superoperator** in HS operator norm about its own actual mean, which can still have norm one. Independent uniform draws \(l_j\in Q_R\) give centered mean-zero matrices of norm at most two on dimension \(N^4\); the Hermitian dilation singleton argument of `d77a9a9c` §2, with moment order \(p\asymp\log N\), gives \(\|s_N^{-1}\sum_j\operatorname{Ad} V_{l_j}-\Psi\|_{2\to2}\le\eta/2\) with probability tending to one for \(s_N=C_\eta\log N\). Explicitly the trace-moment estimate is at most \(2N^4(p+1)(4ep/s_N)^p\) for the normalized 2p-th moment (increasing the harmless constant 4 is also valid); divide by \((\eta/2)^{2p}\) and increase \(C_\eta\). Repeated original labels have probability \(O(s_N^2/|Q_R|)=o(1)\), and conditioning on their absence gives uniform sampling without replacement. Enlarge the sampling constant so the one-copy concentration holds simultaneously. Normalized testing against each pair of rank-d projections loses at most \((\eta/2)\|P'\|_{\rm HS}\|P\|_{\rm HS}/d=\eta/2\). Apply the same coarea argument to this unphased empirical channel even when the finally tested vector has arbitrary per-label phases. No growing cluster of good translates is asserted inside an arbitrary sparse sample.

**Independent dimension bound, not a gap on every vector.** For the full square, the sharp scalar estimate `6b1d2c85` (3) at fixed \(r=2\) gives \(\|\Psi\|_{\mathrm{HS}(\mathrm{HS})}^2=\mathbb E_{l,l'}|\operatorname{Tr}W_l^*W_{l'}|^4\le C N^{2-\delta'}\) for some \(\delta'>0\): fix the first winding as the unitary terminal mark for the second. Hence at most \(4C N^{2-\delta'}\) singular values of this four-leg superoperator exceed \(1/2\). The identity is exact by tracing the product of the two conjugation superoperators. With arbitrary per-label coefficients of modulus at most one, the same upper bound follows by the triangle inequality for the trace expansion. This dimension bound is separate from (1)--(2) (which do not use that scalar theorem); it also is not a claim that the remaining singular subspaces dissolve under a particular physical Heisenberg-time rotation. For example the normalized identity on \(H_N^{\otimes2}\) has Schmidt mass \(k/N^2\) on its first k entries and is an exact invariant. No high-rank pairing rigidity or literal BGS/Sine2 value has been inferred.
