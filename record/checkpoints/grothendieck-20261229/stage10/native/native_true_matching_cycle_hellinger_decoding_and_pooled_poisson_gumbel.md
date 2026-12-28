# The true W6 matching resolution has an intrinsically decodable permutation and a pooled Poisson activation law

Use the original deterministic W6 map, true full root amplitudes \(b_X=|\beta_{N,m}(\mathfrak h X)|\) on \(G_m\), all odd levels, \(N<m<2N\), physical nonnegative Hölder sensor \(V\) vanishing precisely at coincident roots (not assumed symmetric), and notation of AH 72296cfe2e2250f121ecce1785c3ffd3446923efa96690e53c9dd07f718ce614 and the actual permutation theorem 1543a088100cb922b16d08f14e0c2128ebdac0f1dcfd41c7fa14d54204556cec (PM). In particular
\[
 W_s=e^{-K E_m(X,L^sY-X)},\quad U=1-\prod_{s=0}^{m-1}(1-W_s),\quad
 T_\sigma=\prod_{i=1}^r U(X_i,Y_{\sigma(i)}),\quad
 U_r=1-\prod_{\sigma\in S_r}(1-T_\sigma).
\]
Here \(D_m=\sum b_X^2,\ A_m=\sum_{[X]=[Y]} b_Xb_Y,\ Z=Z_m(K)=\sum b_Xb_YW_0\),
\(P=\sum b_Xb_YU\), \(P_r=\sum \prod_ib_{X_i}b_{Y_i}U_r\). Write \(M_{m,r}\) for the *once-counted* hard positive-negative multiset equality mass of PM. The normalized measure with density \(U_r\) relative to \(\prod_i b_{X_i}b_{Y_i}\) is denoted by \(\nu^B_{m,r}\). Randomness here only describes a positive measurement of true orbit terms; it is not phase randomization or a new evolution.

**Theorem 1 (uniform in strength and subexponential order).** There exist \(K_0,c,C>0\) independent of \(m,N,r\), such that for every \(K\ge K_0\), along any sequence \(\log r=o(m)\),
\[
 {P_r\over r!(mZ)^r}=1+O(e^{-c m+o(m)}),\qquad
 {M_{m,r}\over P_r}=(D_m/Z)^r(1+O(e^{-c m+o(m)})).                   \tag{1}
\]
The following *full joint total-variation* assertion is stronger than these partition estimates. For each observable true tuple, choose the permutation \(\hat\sigma\) maximizing \(T_\sigma\), and then choose \(\hat s_i\) maximizing \(W_s(X_i,Y_{\hat\sigma(i)})\), breaking ties by any fixed deterministic rule. Append these decoded labels to \(\nu^B_{m,r}\). Up to total variation \(O(e^{-cm+o(m)})\), the resulting joint law is obtained as follows. Draw a uniform permutation \(\sigma\), \(r\) independent uniform relative dates \(s_i\), and \(r\) independent **genuine** aligned weighted pairs \((X_i,Y'_i)\) of law \(b_Xb_Y W_0/Z\). Output \(Y_{\sigma(i)}=L^{-s_i}Y'_i\), with the original \(X_i\), and append these latent \(\sigma,s_i\). All statements are about the full distribution, so tests may read the entire tuple and the reconstructed assignment, not only its count statistics. No hidden event or choice of roots is communicated to the decoding rule.

**Theorem 2 (all-order critical law).** Let \(a(K)=\sum_{u\in\mathcal G}\int e^{B_u-KA_u}\,d\mu\) be the actual finite-ground-shape activity of the single-alignment critical gas, source ab159e0cdfd7dd0e2ce56dfa4c0b0d9590e98b256963a7f7d3f579be94c22f6d (CG). If \(m r a(K)\to\Lambda\) with \(0<\Lambda<\infty\) and \(\log r=o(m)\), then
\[
    \frac{P_r}{M_{m,r}}\longrightarrow e^\Lambda,\qquad
    \nu^B_{m,r}(\mathcal M)\longrightarrow e^{-\Lambda},\qquad
    \frac{E_{m,r}}{r!m^r}\longrightarrow e^\Lambda-1,                  \tag{2}
\]
where \(\mathcal M\) is the true hard multiset match and \(E_{m,r}=P_r-M_{m,r}\) is PM's weighted TV error. In particular with the unique center \(mr a(K_{m,r})=1\) and \(K=K_{m,r}+s/\Delta\), the matching probability tends to \(\exp(-e^{-s})\). The leading center is \(\Delta^{-1}[\log(mr)+O(\log\log(mr))]\); it is not replaced by a bare log center at a non-atomic base minimizer.

With probability \(1-o(1)\), every deviation in its deterministically decoded pairs, after rotating by the decoded lags, is a genuine separated ground homoclinic cluster gas as in CG. Pool its starts \(t/m\) on the time circle across all positive shore indices. The limiting process is homogeneous Poisson of intensity \(\Lambda\). If along a subsequence \(a_u(K)/a(K)\to p_u\), retain also the shape mark \(u\); it is an independent mark of law \(p\). If \(r\to\infty\), the positive shore number \(i/r\) may additionally be retained as a mark in \([0,1]\): the joint intensity is \(\Lambda\,dy\,dt\,p(du)\). If \(r=r_0\) is fixed, use instead the uniform measure on its \(r_0\) positive shore labels. Unmarked circle convergence needs no species subsequence and no limit for \(r\). No signed Poisson approximation for the surviving microscopic energy follows from this positive measurement.

## 1. Hellinger bounds on actual matching cycles

All estimates below are finite and uniform even when \(K\) grows without a prescribed upper bound. Let
\[
 B_{XY}=(b_X b_Y U(X,Y))^{1/2},\qquad \|B\|_{\rm HS}^2=P .
\]
It is a matrix on *counting* Hilbert spaces, not a purported unitary or necessarily symmetric kernel. For fixed \(X\) each offset gives a bijection \(Y\leftrightarrow L^sY-X\in G_m\). Since \(\sqrt U\le\sum_s\sqrt{W_s}\), the true nonzero centered-carry witness \(E_m(X,v)\ge v_0 j(v)\) at \(j(v)\) letters, together with the injection into all rooted carry words, gives
\[
 \sup_X\sum_Y\sqrt{U(X,Y)}
        \le m(1+M e^{-K v_0/2})^m.                                    \tag{3}
\]
The same estimate holds in columns: at a fixed \(Y\), \(X\leftrightarrow L^sY-X\) is still a bijection and the cost per carry is uniform in \(X\). This does **not** require \(V(X,Y)=V(Y,X)\). As \(b_X\le C5^{-m/2}\), Schur's test bounds \(\|B\|_{\rm op}\le C m5^{-m/2}(1+M e^{-K v_0/2})^m\le e^{-c_1m}\) for large \(m\) and a sufficiently large fixed \(K_0\). Also \(P\ge A_m\asymp m\).

Consider the Hellinger cross-term for two permutations \(\sigma,\pi\):
\[
 H(\sigma,\pi)=\sum_{\mathbf X,\mathbf Y}\prod_i b_{X_i}b_{Y_i}
                                    \sqrt{T_\sigma T_\pi}.
\]
Relabeling negative indices, the union of the two perfect matchings decomposes into alternating even cycles indexed by cycles of the relative permutation. A relative cycle of length \(\ell\) contributes exactly \(\operatorname{Tr}[(B^*B)^\ell]\), including \(\ell=1\), where the factor is \(P\). Indeed each of the \(2\ell\) incidence factors supplies the corresponding entry \(B_{XY}\), each positive/negative root occurs twice, and indices of different cycles are independent in this unrestricted sum. By positivity of \(B^*B\) its trace power is at most \(P\|B\|_{\rm op}^{2(\ell-1)}\). Consequently with \(\tau=\|B\|_{\rm op}^2/P\) one has \(H(\sigma,\pi)/P^r\le\tau^{r-\#\mathrm{cycles}(\sigma^{-1}\pi)}\). Inserting the last symbol into a permutation either makes its own cycle or chooses any of the preceding \(r-1\) positions in existing cycles. Iteration gives the exact enumerator
\[
 \sum_{\pi\in S_r}\tau^{r-\#\mathrm{cycles}(\pi)}
       =\prod_{j=0}^{r-1}(1+j\tau).
\]
Hence the normalized sum over all unordered distinct permutation pairs of \(H\) is at most
\[
 \frac{\sum_{\sigma<\pi}H(\sigma,\pi)}{r!P^r}\le
          \tfrac12\big[\exp(\tbinom r2\tau)-1\big]=O(e^{-cm+o(m)}).     \tag{4}
\]
The cycle decomposition and Schur estimate were suggested independently in the carry analysis; the square-root kernel here controls *decoding*, which does not follow merely from tiny products of competing weights.

For every tuple, with \(S_T=\sum_\sigma T_\sigma\) and \(T_*=\max_\sigma T_\sigma\), we have \(T_*\le U_r\le S_T\), and
\[
 S_T-T_*\le\sum_{\sigma<\pi}\min(T_\sigma,T_\pi)
                     \le\sum_{\sigma<\pi}\sqrt{T_\sigma T_\pi}.         \tag{5}
\]
Thus the normalized Boolean law differs from its \(S_T\)-size-biased mixture by \(O(e^{-cm+o(m)})\) in TV; integrating \(S_T\) costs \(r!P^r\). Under that last law, the joint model choosing the latent permutation proportional to \(T_\sigma\) gives the decoded maximizer with probability \(1-O(e^{-cm+o(m)})\), including arbitrary tie-breaking, since its error numerator is exactly the integrated \(S_T-T_*\). Each fixed latent permutation is uniform by the equal, factorized total \(P^r\), and conditional on it the \(r\) paired draws are independent with true one-pair Boolean law \(b_Xb_YU/P\).

To resolve their lags apply the same pointwise argument to \(W_s\) and its maximizer. For two distinct offsets the Hellinger term is \(W_s(K/2)W_t(K/2)\); PM (4) therefore bounds its \(b_Xb_Y\)-weighted integral by \(Ce^{-cm}\), once \(K_0\) has been at least doubled relative to that statement. By cyclicity every one-lag mass is \(Z\), the sum of all has mass \(mZ\ge mD_m\asymp m\), and the associated latent lag is uniform. Lifting the estimate to \(r\) independent pairs costs only \(O(rm e^{-cm})\) in total variation by a product coupling. Rotating the negative member by this lag gives exactly the independent aligned law with mark \(W_0\). This proves the intrinsic joint decoding assertion. From \(A_m=mD_m(1+O(e^{-cm}))\), the positive occupancy estimate \(M_{m,r}/(r!A_m^r)=1+O(r^2m5^{-m})\) of PM, and the two normalization estimates \(P/(mZ)=1+O(m e^{-cm})\), \(P_r/(r!P^r)=1+O(e^{-cm+o(m)})\), formula (1) follows.

## 2. Passing from physical aligned root pairs to the intrinsic critical process

We record precisely the one-pair inputs in using (1). For bounded \(r\), pass to a constant \(r_0\) subsequence. CG gives \(Z/D_m\to\exp(\Lambda/r_0)\), and a Poisson law with that intensity on one true aligned pair. This general activity form follows from CG's proof with \(ma(K)\to\Lambda/r_0\); equivalently use \(a(K+t)/a(K)\to e^{-\Delta t}\), monotonicity and its centered result. The deterministic label coupling and independent superposition at \(r_0\) now prove (2) and the marked law for fixed order.

For \(r\to\infty\) the needed **relative**, not just absolute, one-alignment input is the following. At \(mra(K)\to\Lambda\), \(\log r=o(m)\),
\[
 Z/D_m=1+m a(K)(1+o(1)),\quad
 \Pr(\text{two or more clusters, or any nonground/dense word})=o(1/r).  \tag{6}
\]
For a single ground pulse the normalized time is uniform and its type law has weights \(a_u(K)/a(K)+o(1)\) after division by the one-pulse probability. For definiteness it is enough that each fixed time arc and species have unconditional one-pulse mass \(m|I|a_u(K)+o(1/r)\). The relative sparse one-pair extension of CG, native_w6_ultrarare_relative_marked_homoclinic_gas.md SHA256 2834eef9bdaf488940b4327710c11e2c07ec615f7e216b62e8aaac1de83f6287 (2)–(3), proves these statements; here are also the loss checks identifying precisely how the required precision enters.

By CG §1 we have \(K=\Delta^{-1}(\log(mr)+O(\log\log(mr)))=o(m)\), \(z=e^{-K\Delta}\), \(m r z=O(K^p)\). With the same ground finite library set \(F=\sum_u e^{B_u-K(A_u-\Delta)}\) and \(T=z\sum_t F(L^t X)\). The positive, \(O(K)\)-Hölder one-site test in CG (4) has \(\mu F\ge c K^{-p}\); hence comparing the true periodic base by its exponentially accurate stability estimate and uniform relative \(1+O(1/N)\) gives \(\mathbb E_{\mu_m}T=m a(K)(1+o(1))\). For each species the absolute error is \(o(1/r)\) after summing dates even if it is rarer than the total activity: its test norm has the same bound, and the relative base factor on a positive expectation is compared to the total one. Exact cyclic invariance makes a fixed time arc contribute its true discrete fraction of dates, with endpoint error \(O(z\mu_m F)=O(1/(mr))\); a bare \(O(z)\) error would not by itself be enough throughout the allowed order range. Thus arc sums have the required precision without treating the full-volume positive partition as a signed probability sum.

For distinct sites the entire product contribution with at least two ground pulses is bounded by \(C\int T^2 e^{2T}\,d\mu_m\). If \(r>K^{2p+2}\), then \(\|T\|_\infty\le C m z=O(K^p/r)=o(1)\), so this is \(o(1/r)\) by its just-proved mean. Otherwise \(r\le K^{2p+2}\) and \(K=O(\log m)\); for \(T'=rT\) repeat CG §2's sliding \(\sqrt m\) block and disjoint-cylinder proof of exponential integrability, replacing \(z\) there by \(rz\). Its exact requirements are \(m r z=O((\log m)^p)\), \(m r z\,\mu F=mra(K)=O(1)\), \(K=O(\log m)\); all hold. It gives \(\int e^{c T'}d\mu_m=O_c(1)\), whence the two-pulse bound is \(O(1/r^2)\). Take now \(R=C\log(2+K)=o(K)\) in the cluster proof, so \((1+K)\varepsilon_R=o(1)\) and \(R=o(m)\). The total bad-cluster mass is at most \(Cm e^{-K(\Delta+g/2)}\int e^{2T}\,d\mu_m=o(1/r)\); no-long-gap words give \(e^{Cm-Kv_0m/R}=o(1/r)\). Every single ground schedule is valid by separation from its periodic copies. The relative per-cell loss \(e^{\pm O((1+K)\varepsilon_R)}\) is \(1+o(1)\), and the uniform physical modulus correction \(1+O(1/N)\) is paid **only on nonempty schedules**; the empty mass is exactly \(D_m\). It follows that all nonempty mass is one-pulse mass to \(o(1/r)\), and yields (6) and its arc and shape versions. These checks do not infer (6) from a merely additive \(o(1)\) zero-temperature partition estimate.

Raise the first formula (6) to its actual power \(r\) in (1). The quadratic log error is \(O(r[m a(K)]^2)=o(1)\), so \(P_r/M_{m,r}\to e^\Lambda\). Since \(U_r=1\) on all of \(\mathcal M\), its probability is exactly \(M_{m,r}/P_r\) and its weighted positive discrepancy is exactly \(P_r-M_{m,r}\). Use \(M_{m,r}/(r!m^r)\to1\) from PM. For intrinsic marked convergence after decoding, the probability of any exceptional pair is \(r\,o(1/r)=o(1)\). Independence of the true aligned reference pairs and (6) give the law of small numbers on normalized time and type. For example, for nonnegative step penalties \(f(i/r,t,u)\) on finitely many shore and time intervals the Laplace transform is the product over \(i\) of
\[
 1+\sum_{I,u}|I|\,m a_u(K)
       \big(e^{-f(i/r,I,u)}-1\big)+o(1/r).
\]
The error is uniform across the fixed finite test pieces since the aligned law is identical at all positive shores. Taking logs, Riemann sums in \(i/r\) yield the stated marked Poisson functional; continuous nonnegative tests follow by compactness, step squeezing and positivity. The TV kernel of Theorem 1 transfers this limiting law to the *deterministically decoded actual true tuple*. This positive critical law is compatible with PM's entirely different assertion that the full signed unmatched sector is negative at sufficiently high order; it neither proves such a sign for order one nor determines the original ramp.
