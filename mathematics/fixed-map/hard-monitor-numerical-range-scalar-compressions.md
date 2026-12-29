# Directional Hermitian edge, deletion-resistant numerical range and exact scalar compressions of the hard monitor

**Registry:** BGS-TRACE-1839. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Theorem and transfer principle.** Let \(D=PQP\) be the actual broad four-endpoint hard monitor of TRACE-1603 on the fixed tower \(N=41^n\), \(\tau=10^{-80}\), with full ambient dimension \(d=N^4\), and set \(c=(\log(3+2\sqrt2))D_2/2>0\). For a unit phase \(\zeta\), define the Hermitian matrix and its counting function
\[
 H_\zeta=(\bar\zeta D+\zeta D^*)/2,\qquad
 n_\zeta(y)=\#\{j:\lambda_j(H_\zeta)\ge y\}.
\]
Eigenvalues here are the ordinary real eigenvalues of the Hermitian part, not the generally nonreal algebraic eigenvalues of \(D\), and not the singular values of \(D-zI\). Write \(h_T=\cos(\pi/(T+1))\). There exist \(a>0,T_0,N_0\) and constants independent of the phases and admissible clocks such that
\[
               n_\zeta(h_T)\asymp d e^{-cT}
       \qquad(T_0\le T\le a\log N,\quad N\ge N_0,\quad |\zeta|=1).
                                                        \tag{1}
\]
This holds on the actual retained space and after removing the reducing rank-two permutation block. For every fixed \(b>0\) satisfying \(\pi/\sqrt{2b}<a\), uniformly for all phases,
\[
  n_\zeta(1-b/(\log N)^2)
        \asymp_b N^{\,4-\pi c/\sqrt{2b}}.               \tag{2}
\]
The same orders govern a different phenomenon: the maximum possible rank of an **exact scalar compression** of \(D\) to any specified boundary value \(w=h_T\zeta\), or \(w=(1-b/(\log N)^2)\zeta\). Every point of the entire closed disk of that radius is attainable by a compression of at least the indicated order, even after an adversary removes a sufficiently small fixed multiple of this many dimensions. A scalar compression means \(SDS=wS\) for an orthogonal projector \(S\); neither \(DS=wS\) nor invariance of its range is asserted.

## 1. A phase-uniform finite transfer for any complex contraction

Let \(D\) for now be **any** contraction on a finite-dimensional complex Hilbert space. Put \(F=(I-D^*D)^{1/2}\), and define the observation \(O_m x=(F D^j x)_{0\le j<m}\). If a rank-\(q\) matrix approximates \(D^m\) with operator error \(\epsilon\), then
\[
        \lambda_{q+1}(H_\zeta)\le h_m+\epsilon+\epsilon^2,        \tag{3}
\]
whenever the index exists, for every phase. This is a robust codimension bound; no nilpotency, normality or common eigenbasis is required.

Indeed \(O_m^*O_m=I-(D^m)^*D^m\) by telescoping, so \(O_m\) is contractive. On the kernel of the approximate matrix one has \(\|D^m x\|\le\epsilon\|x\|\) and \(\|D^{m+1}x\|\le\epsilon\|x\|\). The exact intertwining
\[
 O_m D x=(J_m^*\otimes I)O_mx
       +(0,\ldots,0,F D^m x)
\]
uses the backward shift on the date register. Also
\[
 x^*D x=(O_mx)^* O_m D x + (D^m x)^*D^{m+1}x.
\]
The Hermitian part of \(\bar\zeta J_m^*\) is unitarily gauge-equivalent to the real tridiagonal matrix with zero diagonal and off-diagonals \(1/2\); its eigenvectors have entries \(\sin((j+1)k\pi/(m+1))\), \(1\le k\le m\), with zero boundary values at \(j=-1,m\) and eigenvalues \(\cos(k\pi/(m+1))\). The largest value is \(h_m\), also with an arbitrary finite tensor multiplicity. Therefore the real expectation on the kernel is at most \(h_m\|O_mx\|^2+(\epsilon+\epsilon^2)\|x\|^2\). Since \(h_m\ge0\) and \(O_m\) is contractive, the same bound holds with \(\|x\|^2\) in place of \(\|O_mx\|^2\). The kernel subspace has codimension at most \(q\), so Hermitian min--max gives (3). These are **two Dirichlet endpoints**; the mixed boundary for the smallest shifted singular value is not the appropriate finite constant.

Here is a matching finite lower mechanism. Suppose a subspace \(E_m\) of dimension \(\ell\) obeys, for all \(x\in E_m\),
\[
 \begin{split}
 \big|\|D^p x\|^2-\|x\|^2\big|&\le\eta\|x\|^2
                         &&(0\le p<m),\\
 |(D^p x)^*D^j x|&\le\eta\|x\|^2
                         &&(0\le p<m,\ 0\le j\le m,\ p\ne j).
 \end{split}                                                       \tag{4}
\]
The last date \(j=m\) is needed but its norm need not be small. For \(m\ge2\) and \(m\eta\le1/4\), we claim
\[
            \lambda_{\ell}(H_\zeta)\ge h_m-8m\eta .                \tag{5}
\]
Take the two-ended sine taper \(u_j=\sin((j+1)\pi/(m+1))\), \(0\le j<m\), and
\[
 A_\zeta x=\sum_{j=0}^{m-1}\zeta^{-j}u_jD^j x,\qquad
 B=\sum_{j<m}u_j^2=(m+1)/2.
\]
The elementary recurrence yields \(\sum_{j=0}^{m-2}u_ju_{j+1}=h_m B\). On \(E_m\), the expansion of \(\|A_\zeta x\|^2\) differs from \(B\|x\|^2\) by at most \(m^2\eta\|x\|^2\). In \(\bar\zeta(A_\zeta x)^*D A_\zeta x\), the term indexed by \(p,j\) is \(\zeta^{p-j-1}u_pu_j(D^px)^*D^{j+1}x\). Only \(p=j+1\) contributes to the main term, and its phase factor is exactly one. The remaining matrix elements, including the last date \(j+1=m\) against every earlier test, are covered by (4). Since \(|u_j|\le1\), its real part differs from \(h_m B\|x\|^2\) by at most \(m^2\eta\|x\|^2\). The first bound makes \(A_\zeta\) injective on the entire subspace, since \(B-m^2\eta\ge m/4+1/2>0\). Using \(0\le h_m\le1\), the quotient differs from \(h_m\) by at most \(2m^2\eta/(B-m^2\eta)\le8m\eta\). Min--max on the image gives (5). This is a uniform quadratic-form bound on a linear space, not a count of individual nearly orthogonal packets or just an averaged trace.

## 2. Transfer to the literal retained quantum matrix

The previously verified smooth-stopped short-clock upper (TRACE-1825) and the colored native time-subspace result are the two geometric inputs. In a sufficiently short fixed logarithmic corridor, at every **even** date \(m\) the true power \(D^m\) has an operator approximation of rank at most \(C d e^{-cm}\) with error \(O_A(N^{-A})\) for each fixed \(A\). This is the short-uniform branch with \(m=2h\), not a claim at arbitrary supercritical times. Equivalently it is the short survival upper used in TRACE-1834 and TRACE-1835, with exponent \(c\) in the full clock.

The colored result gives, for every admissible large enough integer \(m\), a subspace of dimension \(\ge c_0 d e^{-cm}\) with (4) and \(\eta=O(N^{-\kappa})\) for a fixed \(\kappa>0\). Its native statement supplies the two-time estimates for early tests \(p<m\) and all \(j<m+M\) of lag at most \(m+1\), with fixed exit delay \(M\ge1\). Thus every pair in (4), including \(j=m\), is supplied even when \(M=1\). No late--late overlaps, terminal free propagation or equality of actual pointwise orbit vectors are presumed. These inputs already include hard/soft pinching, native fixed-coupling packet propagation and pressure for the chosen aperture. The abstract finite transfer alone says nothing about a particular native matrix.

For (1)'s upper take the even integer \(m=T-1\) or \(T-2\). For its lower take \(m=T+1\). The increasing calibration satisfies
\[
    h_{j+1}-h_j\asymp (j+1)^{-3}\quad(j\ge2)
\]
by the mean value theorem for cosine or the sine product formula. Choose \(T_0\) above the native finite exceptions, reduce \(a\) once so these neighboring dates fit, and take \(N_0\) large enough for strict comparison. Uniformly for those clocks, \(\epsilon+\epsilon^2\) and \(8m\eta\) are both smaller than the adjacent gap; when \(T\) stays bounded the same follows by enlarging \(N_0\). Hence (3) bounds the inclusive count at \(h_T\) from above and (5) bounds it from below, with the integer shifts costing only constant factors in \(e^{-cT}\). The exterior zero block contributes no eigenvalue of \(H_\zeta\) above a positive threshold. The reducing rank-two block changes any count by at most two; take \(a\) small enough that \(d e^{-ca\log N}\) grows by a positive power. This proves (1) on the stated spaces and for moving phases.

At \(y=1-b/L^2\), \(L=\log N\), the real threshold clock is
\[
       \frac{\pi}{\arccos(1-b/L^2)}-1
         =\frac{\pi L}{\sqrt{2b}}-1+O_b(L^{-1}).
\]
Its two adjacent integers bracket the count by monotonicity of the threshold, including equality. Their weights differ by a fixed factor. Both lie in the time corridor whenever \(\pi/\sqrt{2b}<a\), proving (2). The bounded, rather than merely sublinear, clock error is what gives comparison up to constants.

## 3. Classical numerical geometry gives exact, robust scalar compressions

For any finite complex matrix and any \(y>0\) (in the contraction application \(y<1\)), set \(K=\min_{|\zeta|=1}n_\zeta(y)\). For a subspace \(G\) of codimension \(g<K\), every directional Hermitian spectral subspace at level \(y\) intersects \(G\) nontrivially. The support function of its compressed numerical range
\[
      W_G(D)=\{x^*Dx:x\in G,\ \|x\|=1\}
\]
is thus at least \(y\) in every direction. This compact set is convex: for any two unit vectors restrict to their complex span. In dimension two, after expressing a matrix in the Pauli basis, its pure-state expectations are an affine real-linear image of the unit sphere in three real dimensions (the Bloch coordinates of a unit vector are \((2\Re(\bar x_1x_2),2\Im(\bar x_1x_2),|x_1|^2-|x_2|^2)\), and every point of the sphere occurs). The map to the complex plane has a nonzero real kernel, so its sphere image equals its ball image by extending a minimum-norm lift in a kernel direction. The segment joining the two expectations therefore belongs to the numerical range; the one-dimensional case is immediate. Finite-dimensional separation now gives the entire closed disk \(|w|\le y\) inside \(W_G(D)\). This argument is also valid for each proper compression, which need not be invariant.

More strongly, given \(|w|\le y\), an integer \(k\ge1\), and
\[
                           g+3(k-1)<K,                             \tag{6}
\]
there is a rank-\(k\) orthogonal projection \(S\) with range in \(G\) satisfying \(SDS=wS\). Inductively choose a unit vector of expectation \(w\) in \(G\) orthogonal to the span of every earlier \(x_i,Dx_i,D^*x_i\). At step \(j\) the excluded codimension is at most \(g+3(j-1)<K\), so the entire disk is still available. The selected vectors are orthonormal, both off-diagonal matrix elements between any pair vanish, and all diagonal entries equal \(w\). This proves the exact identity, not merely a small residual. The chosen subspace may depend on \(w,G\); a single nonzero projection is not asserted to realize different scalar values.

There is also an upper rank obstruction, and a sharp directional erasure statement, when \(w=y\zeta\): any such subspace has constant \(H_\zeta\) Rayleigh quotient \(y\), so its rank cannot exceed \(n_\zeta(y)\). Conversely, deleting the full \(H_\zeta\) spectral subspace for \([y,\infty)\), of exactly that codimension, leaves a strict support value below \(y\) in the given direction (or the zero space), and destroys that boundary point. Thus (1) and (2) give the asserted order for the worst-direction deletion scale and for the largest exact scalar-compression rank at **each** boundary phase, not just for an averaged phase. For example, for \(0\le g<K\) choose \(k=\lceil(K-g)/3\rceil\), because \(3(k-1)<K-g\). Even with \(g\le K/4\), this is a fixed positive multiple of \(K\). This elementary construction gives the correct order, not a sharp rank constant or exact equality at every boundary direction. An exact identity \(SDS=wS\) can coexist with a nonzero off-range block \((I-S)DS\); the nilpotent shift itself illustrates why no nonzero complex eigenvalue of \(D\) follows.

## Exact scalar rank under subspace deletion (classical characterization)

For a finite complex \(d\)-by-\(d\) matrix \(A\) and target \(w\), put
\[
k_A(w)=\min_{|\zeta|=1}\#\{j:\lambda_j(\operatorname{Re}(\bar\zeta(A-wI)))\ge0\}.
\]
The exact higher-rank numerical-range characterization of [Li and Sze (2008)](https://arxiv.org/abs/0706.1536), Theorem 2.2 (equivalently Theorem 3.1 applied to \(A-wI\)), identifies this integer with the maximal rank of a scalar compression at \(w\); zero rank is allowed by convention. This external theorem is used only in the following refinement; the preceding elementary construction and native Hermitian count do not depend on it. The minimum over phases is attained, since the nonempty set of possible integer counts is finite.

For a prescribed subspace \(G\) of codimension \(g\), write \(A_G=P_GA|_G\). Intersecting each nonnegative directional spectral space of \(\operatorname{Re}(\bar\zeta(A-wI))\) with \(G\) reduces its dimension by at most \(g\). Hermitian min--max and the characterization therefore give \(k_{A_G}(w)\ge\max(k_A(w)-g,0)\). This is sharp:
\[
\min_{\operatorname{codim}G=g} k_{A_G}(w)=\max(k_A(w)-g,0)
\qquad (0\le g\le d).
\]
Indeed choose a minimizing phase and let \(G\) be the complement of \(g\) orthonormal eigenvectors of that shifted directional matrix, taking its nonnegative eigenvectors first, then negative eigenvectors if necessary. The compressed directional count is exactly the right side, and the necessary direction of the characterization supplies the matching upper bound. The zero-dimensional case has compression rank zero.

For \(y>0\), set \(K_A(y)=\min_\zeta\#\{j:\lambda_j(\operatorname{Re}(\bar\zeta A))\ge y\}\). Every target with \(|w|\le y\) satisfies \(k_A(w)\ge K_A(y)\), because \(\operatorname{Re}(\bar\zeta w)\le y\). If \(\zeta_*\) minimizes this directional count, then \(w=y\zeta_*\) has \(k_A(w)=K_A(y)\). Thus the sharp rank guaranteed for every disk target and every codimension-\(g\) deletion is
\[
\min_{|w|\le y}\min_{\operatorname{codim}G=g} k_{A_G}(w)
   =\max(K_A(y)-g,0).
\]
A target-dependent projection of the guaranteed rank exists whenever that rank is positive: if a larger scalar compression exists, restrict it to a subspace of the required dimension. There is no common projection for all targets, and there is no assertion that the exact maximum at an arbitrary boundary phase is its single directional count. This corollary sharpens the finite scalar geometry but changes neither the native clock exponent nor the matrix-ball and unmonitored boundaries.

Allow also an additive matrix \(R\) of rank at most \(p\), with no norm constraint. The sharp simultaneous bound is
\[
\min_{\substack{\operatorname{codim}G=g\\ \operatorname{rank}R\le p}}
 k_{(A+R)_G}(w)=\max(k_A(w)-g-p,0).
\]
For the lower bound, intersect each nonnegative directional spectral space with \(G\cap\ker R\); the loss is at most \(g+p\), and the quadratic forms agree there. For equality, take the minimizing phase \(\zeta\) and the eigenvector deletion just constructed, then choose \(P\) as the projection onto up to \(p\) remaining nonnegative eigenvectors of the shifted Hermitian part. With \(R=-t\zeta P\) and sufficiently large \(t>0\), precisely those eigenvalues become negative and all others in \(G\) are unchanged. The same argument minimized over \(|w|\le y\) gives \(\max(K_A(y)-g-p,0)\). These are worst-case scalar ranks, not optimal matrix-ball multiplicities.

## Provenance and boundaries

Direct native sources are TRACE-1603 for the operator, TRACE-1307 and TRACE-1825/1834 for the short-time approximation with its pressure exponent, and the colored source SHA-256 `c309ddb4780d267cd5ab3770af613c68bde3f9319ba8ba8f960b7f8809a756fc` for the two-time subspaces. No Robin interpolation, exterior-floor limit or passage to an unbounded radius is used. The result is a directional **Hermitian eigenvalue count and scalar compression law** at finite levels; classical shift identities and numerical-range geometry are not claimed new. For context the finite nilpotent numerical-radius bound is classical (Haagerup and de la Harpe, [published article](https://doi.org/10.1090/S0002-9939-1992-1072339-6)), and the general higher-rank numerical range has a stronger exact half-plane characterization (Li and Sze, [original paper](https://arxiv.org/abs/0706.1536)). Neither characterization is imported into the self-contained proof above; the separate exact scalar rank refinement explicitly uses Li--Sze. No asymptotic prefactor, individual finite-level complex eigenvalue at the specified phase, common invariant eigenspace, or unmonitored form-factor law follows.
