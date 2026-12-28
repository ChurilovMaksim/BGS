# Stable recovery of the complete fixed native spectrum at channel–time product of order the dimension

**BGS-TRACE-2035.** Choose any prescribed scale \(H=H_N\to\infty\) with \(H\le L=\lfloor c_*\log N\rfloor\), on all sufficiently large odd dimensions. The entire spectrum of the literal fixed-coupling, zero-characteristic native unitary \(U_N\), with multiplicity, can be recovered **exactly** from the full cross-return matrices of \(r=\lceil C_*N/H\rceil\) independent physical four-phase coordinate states and \(M=O(H)\) consecutive unmarked observation clocks, with failure probability at most \(C(N+1)e^{-c r}\). No spectral spacing, microscopic count restriction, or unknown flag is assumed. The reconstruction remains stable with inverse-polynomial block errors. One may take \(H\) to grow arbitrarily slowly (in particular \(o(\log N)\)), or take \(H=L\) for \(O(N^2/\log N)\) complex numbers in the block record. The passive dynamics is never randomized. This does **not** evaluate the block data, prove Sine-two or compute the signed canonical limiting value.

## 1. Data and finite deterministic principle

For each \(N\), prepare independent columns \(v_j=N^{-1/2}(\xi_{ij})_{1\le i\le N}\) in the physical coordinate basis, with every coordinate of every column an independent uniform fourth root of unity. Freeze these columns in \(V=[v_1,\ldots,v_r]\). Given the actual \(G_k=V^*U_N^k V\) for \(0\le k\le M\) (including all complex cross-channel entries), fill negative clocks by adjoints. \(G_0\) is the actual Gram, **not** the identity. If the measured blocks have operator errors at most \(\varepsilon\), Hermitize the zeroth block. The following construction, using only these data and the known dimension, returns a unitary matrix with the true spectrum for noiseless data. When \(\delta=(N/r)\varepsilon\) is sufficiently small, the reconstructed matrix is within \(C\delta\) in operator norm of a unitary conjugate of \(U_N\). In unfolded coordinates on the circle of length \(N\) its eigenangles have a multiplicity-preserving matching with worst error at most \(C N^{3/2}\delta\). In particular \(\varepsilon\le rN^{-(T+3)}\) suffices for error \(\le N^{-T}/2\) for every fixed \(T>0\) and all sufficiently large \(N\). The clocks and frame event are independent of \(T\).

The proof uses the following **deterministic** principle. For a finite unitary \(U\) with arbitrary multiplicities, write \(P_I\) for its spectral projection onto an angular arc \(I\); express \(W=\sqrt{N/r}\,V\) in the Hilbert space of \(U\). Suppose for every arc of radius \(\Delta=1/H\) one has
\[
 \lambda\|z\|^2\le \|W^*z\|^2\le\Lambda\|z\|^2
       \quad(z\in\operatorname{ran}P_I),\qquad 0<\lambda\le\Lambda<\infty.       \tag{1}
\]
The same inequalities hold on every subset of such an arc. Then for fixed constants depending only on \(\lambda,\Lambda\), a block Krylov matrix of \(O(H)\) translates of \(W\) is a frame on the **entire** physical Hilbert space, with upper and lower squared singular values of order \(H\). Its rank is exactly \(N\). Local upper bounds are crucial to control coherent cancellation from remote arcs: a local lower bound alone is not being inserted into a global sum. The deterministic principle does not assert (1) for a single frozen native closure history, or even for every set of independently prepared columns; here (1) is established probabilistically for the specified phase states.

## 2. Two-sided frames on all native coarse spectral arcs

The all-odd short-trace bound of TRACE-433 and its positive Fejér consequence in TRACE-1914 imply that every angular arc of radius \(1/L\) contains at most \(C N/L\) native eigenlabels, counting repeats; see [TRACE-2033, §1](native_polylog_cross_block_all_spectrum_recovery.md) for the calculation and exact earlier sources. Covering an arc of radius \(1/H\) by \(O(L/H)\) of those arcs shows that each space in (1) has dimension \(q\le C N/H\). With the fixed passive eigenbasis there are at most \(4N+1\) different index sets, taking both the boundary points and the complementary open intervals in the center variable. All these subspaces are deterministic before drawing the probes.

The independent-column lower estimate in [TRACE-2033, §2](native_polylog_cross_block_all_spectrum_recovery.md) gives the left side of (1) on one such space with failure \(e^{-c r}\) whenever \(r\ge C_0 q\). It uses the actual directional second and fourth moments of \(\sqrt N v_j\). For the upper side fix one deterministic unit vector \(u\) in the subspace and set \(Z_j=\langle \sqrt N v_j,u\rangle\). Both \(\operatorname{Re} Z_j\) and \(\operatorname{Im} Z_j\) have exponential moments at real parameter \(t\) bounded by \(e^{t^2/2}\): each real summand is centered and lies in \([-|u_i|,|u_i|]\), so by convexity its exponential moment is at most \(\cosh(t|u_i|)\le e^{t^2|u_i|^2/2}\), and the coordinates are independent. Thus \(\Pr(|Z_j|>s)\le4e^{-s^2/4}\). Integrating this tail gives \(E e^{|Z_j|^2/8}\le5\); for independent columns Markov gives
\[
       \Pr\{r^{-1}\textstyle\sum_j |Z_j|^2>64\}\le(5e^{-8})^r.
\]
A \(1/4\)-net in the unit sphere of the real \(2q\)-dimensional space has at most \(9^{2q}\) elements, by disjoint-ball volume. For a positive form, approximation of a maximizing unit vector by a net point changes its value by at most twice the net radius times the operator norm. Thus after large fixed oversampling the upper bound \(\Lambda=128\) fails with probability at most \(e^{-c r}\), also on subspaces not aligned with the preparation coordinates. A union bound proves (1) simultaneously, with \(\lambda>0\) from the lower estimate. These probabilities are summable over all odd dimensions for the indicated \(H\); no independence between dimensions is needed for an almost-sure eventual event. This argument uses coordinate independence for its exponential upper tail, not merely a bounded fourth moment.

## 3. From local frames to a well-conditioned global Krylov frame

Use normalized Lebesgue measure \(dy/(2\pi)\) on angular centers. Choose a large fixed \(A\ge2\), \(m=\lceil A H\rceil\), \(d=2(m-1)\), \(M=d+1\). Define the analytic, not absolute-squared, bump
\[
 B_y(\theta)=\left(m^{-1}\sum_{a=0}^{m-1}e^{ia(\theta-y)}\right)^2
       =\sum_{t=0}^{d} b_t e^{it(\theta-y)}.
\]
The coefficients \(b_t\) are the convolution of two consecutive uniform probability vectors: \(0\le b_t\le1/m\), \(\sum b_t=1\). For any vector \(u\), decompose \(W^*B_y(U)u\) into the near part \(|\theta-y|\le\Delta\) and the two families of signed far shells \(j\Delta<|\theta-y|\le(j+1)\Delta\), \(j\ge1\), cut off at circular distance \(\pi\); endpoint choices do not affect the integral. Here a function of \(\theta\) acts through spectral calculus at \(e^{i\theta}\).

On \(|\theta-y|\le1/m\), each geometric summand has real part at least \(\cos(1)\), and hence \(|B_y|\ge\cos^2(1)\). By (1), and integrating the squared norm of the near part in the orthogonal spectral decomposition, its \(L^2_y\) norm is at least
\[
         \frac{\sqrt\lambda\cos^2(1)}{\sqrt{\pi m}}\|u\|.
\]
Each one-sided far shell has angular length at most \(\Delta\) and fits in a single coarse arc. For \(0<|t|\le\pi\), \(|\sin(t/2)|\ge |t|/\pi\); in the shell \(|B_y|\le (\pi/(m j\Delta))^2\). For each eigenangle the normalized measure of centers placing it in that one-sided shell is at most \(\Delta/(2\pi)\). Apply the local **upper** bound pointwise, then sum the orthogonal squared amplitudes before integrating. The resulting \(L^2_y\) norm on one shell is bounded by
\[
       \sqrt{\Lambda\Delta/(2\pi)}\,\bigl(\pi/(mj\Delta)\bigr)^2\|u\| .
\]
Minkowski summed over both signs and \(j\) bounds the far total by \(C\sqrt\Lambda\,m^{-1/2}(m\Delta)^{-3/2}\|u\|\), with absolute \(C=2\pi^2(\sum_{j\ge1}j^{-2})/\sqrt{2\pi}\). Choose the constant \(A\) so this is at most half the near lower bound. Thus Parseval in \(y\) gives
\[
      \sum_{t=0}^d b_t^2\|W^*U^t u\|^2
        =\int\|W^*B_y(U)u\|^2\,\frac{dy}{2\pi}
        \ge \frac{c}{m}\|u\|^2.
\]
Since \(b_t^2\le m^{-2}\), this proves \(\sum_{t=0}^d\|W^*U^t u\|^2\ge c m\|u\|^2\). Integrating in a dummy filter center is an exact deterministic Parseval identity, not a randomization of the pinned map or replacement of its local statistics by a phase-space average.

There is also a matching upper bound. Let \(a=1/(d+1)\) and \(\phi(\theta)=\mathbf1_{|\theta|\le a}\), supported inside a coarse arc. Its Fourier coefficients are \(a/\pi\) at zero and \(\sin(ta)/(\pi t)\) at nonzero integers. In particular \(|\widehat\phi(t)|\ge 2a/\pi^2\) for \(0\le t\le d\). Apply (1) to \(\phi(\theta-y)u\) and integrate in \(y\). The pointwise restriction followed by orthogonality costs only \(\Lambda a/\pi\) in the integrated squared norm. Fourier expansion in \(L^2(dy)\) (there are only finitely many spectral labels) then bounds \(\sum_{t=0}^d\|W^*U^tu\|^2\le C_1\Lambda(d+1)\|u\|^2\le C_2 m\|u\|^2\). Altogether the synthesis matrix
\[
       S=[W,U^{-1}W,\ldots,U^{-d}W],\qquad c m I_N\preceq S S^*\preceq C m I_N       \tag{2}
\]
has rank \(N\) and a bounded condition number on its nonzero singular values, with no minimum eigenangle separation. Its size is \(N\) by \(r(d+1)\).

## 4. Inversion and noise without an eigengap of the passive unitary

Let \(A_0=S^*S\), \(A_1=S^*U S\). Their \((t,s)\)-blocks, \(0\le t,s\le d\), are \((N/r)G_{t-s}\) and \((N/r)G_{t+1-s}\), respectively, so all are known up to the supplied errors; this uses the one additional final passive clock. Write \(\widetilde A_i\) for the assembled matrices. Each satisfies \(\|\widetilde A_i-A_i\|\le(d+1)(N/r)\varepsilon=(d+1)\delta\): the block row norm bound follows by Cauchy--Schwarz on the list of input block norms. The first is Hermitian.

Take an isometry \(E\) whose columns span the \(N\) top eigenvectors of \(\widetilde A_0\), and \(R=(E^*\widetilde A_0 E)^{-1/2}\). By (2) and min--max, its smallest selected eigenvalue is at least \(cm/2\) if \(\delta\) is sufficiently small. Hence \(\|R\|^2\le C/m\). Define the **computable** \(N\)-square matrix \(K=R E^*\widetilde A_1 E R\). For the proof only, put \(D=S E R\). Then \(\|D^*D-I\|\le C\delta\) and \(\|K-D^*U D\|\le C\delta\). The square \(D\) has an exactly unitary polar factor \(P\) with \(\|D-P\|\le C\delta\), by its singular values. Thus \(\|K-P^*U P\|\le C\delta\). Its computable unitary polar factor \(\widehat U\) also satisfies \(\|\widehat U-P^*U P\|\le C\delta\), since the singular values of \(K\) lie within \(C\delta\) of one. At zero error this is an **exact unitary equivalence**, not merely control of finitely many polynomial moments. It recovers the conjugacy class, not the physical eigenbasis.

For clarity, the spectral matching bound follows by the finite Hoffman--Wielandt argument. For two unitary matrices with orthonormal eigenbases \((a_i),(b_j)\), their squared Hilbert--Schmidt distance is \(\sum_{ij}|\lambda_i-\mu_j|^2 |\langle a_i,b_j\rangle|^2\). The squared overlaps are doubly stochastic, hence a convex combination of permutation matrices; one permutation has total squared chord cost at most this distance. One can obtain the convex decomposition by taking a positive permutation (Hall's condition follows from the unit row and column sums), subtracting its smallest entry times that permutation, and iterating on the rescaled doubly stochastic remainder; each step removes a positive entry. Bounding Hilbert--Schmidt by \(\sqrt N\) times the operator norm, and circular arc distance by \(\pi/2\) times chord distance, proves the claimed unfolded bound. It holds for arbitrary multiplicities and does not divide by an unknown spacing.

## 5. Scope, data size, and a necessary rank count for this realization

There are \((M+1)r^2=O(N^2/H)\) complex record entries and \(rM=O(N)\) space-time columns. Necessarily \(rM\ge N\) for the rank-\(N\) realization (2). This dimension count is **not** a general lower bound for every random-probe invertibility problem. The deterministic adversary in [TRACE-2026, §5](native_subheisenberg_block_inertia_local_law.md) also cannot be reinterpreted as a lower bound against independent probes for one separately fixed spectrum. Cross-channel observations cannot be replaced in the argument by separate diagonal traces; copies of a single input need not yield (1). The dimension, isometric rank and raw precision are not claims about fast runtime, finite-sample laboratory feasibility, or priority for the known idea of multichannel harmonic inversion. For precedent see Main, Weibert, Mandelshtam and Wunner, *Phys. Rev. E* **60** (1999), 1639–1642, [doi:10.1103/PhysRevE.60.1639](https://doi.org/10.1103/PhysRevE.60.1639).

The data representation is at the actual fixed coupling on every odd dimension where the native coarse trace bound holds, using external coordinate-phase preparations only. Such preparations do not change the passive unitary; once frozen they add no randomness to its common-origin law. At exact precision the readout immediately determines every local or signed spectral statistic of the original spectrum; at polynomial precision one uses the matched estimates of [TRACE-2033, §3](native_polylog_cross_block_all_spectrum_recovery.md) with the appropriate fixed \(T\). No theorem here evaluates the data in the limit, derives the BGS law, identifies a typical origin with a distinguished one, or grants the two-sided local frame to a different preparation without proof.
