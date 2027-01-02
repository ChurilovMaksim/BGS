# Extensive actual geometric Planck negative directions by a classical two-ended leaf overlap bound

This strengthens e448a07e, native_geometric_Planck_weighted_negative_mass_away_identity.md (independently reviewed), for the same actual proportional-clock geometric comparator \(D^{geo}\), smooth compact nonnegative weight \(w\) away the identity, and true signed distinct-geometric covariance \(R^{geo}=ll^*-D^{geo}\). We prove
\[
 \boxed{\quad \|D^{geo}\|_{HS}^2\le C_w N,\qquad
  \#\{\lambda(R^{geo})\le-c_w\}\ge c'_w N .\quad}\tag{1}
\]
Together with \(\operatorname{Tr}D^{geo}=N\int w+o(N)\) and the negative-mass lower \(\operatorname{Tr}(R^{geo})_-\ge N\int w+o(N)\) of the cited source, these are extensively many genuine **geometric** negative directions, separated from zero, all in a nonidentity Planck Weyl band. The only new ingredient is a classical two-ended Fourier HS bound derived from local unstable leaf distortion. No scalar unmarked value or upper bound on the positive exceptional direction is inferred.

## 1. Uniform classical two-time near-set bound from unstable leaf growth

Let \(F\) be the actual fixed smooth area-preserving Anosov diffeomorphism. Its stable/unstable direction fields have the uniform \(C^1\) bounds and cone separation already used in TRACE1524. In particular compact local unstable flow boxes have \(C^1\) coordinate Jacobians bounded above and below, and a sufficiently small physical ball of radius \(\delta_1\) can be covered in such a chart by an unstable-segment product rectangle: transversal width \(O(\delta_1)\), each unstable leaf segment of length \(O(\delta_1)\), bounded area densities in these coordinates. For the actual map one can use a fixed direction transverse to its uniformly near-linear unstable cone for the transversal; compactness gives uniform radius and constants. These are standard local \(C^1\) flow-box facts for the verified \(C^1\) line field; no derivative of the structural conjugacy is used.

There exist fixed \(\delta_0>0,\lambda_*>1\) and \(C\) such that uniformly for all \(d\ge1\), centers \(x,z\), and \(0<\delta_1,\delta_2\le\delta_0\),
\[
 \operatorname{Area}\{y:\operatorname{dist}(x,y)\le\delta_1,
                    \operatorname{dist}(F^d y,z)\le\delta_2\}
      \le C\big(\delta_1^2\delta_2+
                       \delta_1\delta_2\lambda_*^{-d}\big).
\tag{2}
\]
To prove this fix an unstable segment \(I\) in the initial product rectangle. Its arclength is at most \(C\delta_1\). The image \(F^d I\) is a single immersed unstable arc, which can be partitioned **by arclength in chronological leaf order** into full arcs of a fixed small length \(\ell_0\) and at most one incomplete final arc (allowing two endpoints also suffices). Each arc of length \(\le\ell_0\) admits an injectivity-radius lift; by the uniform unstable cone its projection along a fixed axis through the cone is strictly monotone with derivative bounded below with respect to arclength. Thus its intersection with a physical ball of radius \(\delta_2\le\delta_0\) has arclength at most \(C\delta_2\), including if the ball meets it in several disconnected pieces. Choose \(\ell_0,\delta_0\) small enough that there is at most one relevant lattice lift (a fixed finitely many would also suffice).

On any such image arc the inverse unstable Jacobian of \(F^d\) has bounded distortion independently of \(d\): two points on this arc pull back after \(h\) inverse iterates to points in the same unstable leaf at arclength distance \(\le C\lambda_*^{-h}\ell_0\) by uniform unstable expansion. The fixed Hölder regularity of the one-step unstable log multiplier \(\varphi=\log J^u F\) bounds the difference of the summed log multipliers by \(C\sum_{h\ge1}(\lambda_*^{-h}\ell_0)^\alpha<\infty\). Hence for a full image arc of length \(\ell_0\), the preimage length of its target-ball portion is at most \(C\delta_2\) times the complete preimage arc length. Summing these over the disjoint pieces of the original segment costs at most \(C\delta_1\delta_2\). For the possible incomplete endpoint arc instead use the pointwise lower expansion of \(F^d\): the preimage length of the target-ball portion is at most \(C\delta_2 \lambda_*^{-d}\). Integrate in the bounded-density initial flow box over transversal width \(O(\delta_1)\). This proves (2). The bound is uniform even after arbitrarily many windings of the image leaf; the full image-arc count never enters separately, as their preimages disjointly partition the original segment.

This estimate does not require \(z=F^d x\); in particular it applies for every starting \(x\) to \(z=F^d x\) and can then average \(x\).

## 2. Two-ended classical low Fourier transfer, all clocks

Let \(T_d h=h\circ F^d\) be the unitary area Koopman operator and \(P_R\) the orthogonal projection onto ordinary Fourier modes \(|k_i|\le C_0 R\), \(R\ge2\), for any fixed \(C_0\). Then
\[
 \boxed{\quad \|P_R T_d P_R\|_{HS}^2
       \le C_{C_0}\big(R+R^2\lambda_*^{-d}\big),
       \qquad d\ge1.\quad}\tag{3}
\]
For \(d=0\) the trivial bound is \(O(R^2)\).

To prove (3) majorize the Fourier cutoff by a fixed multiple of \(q_R(k)=e^{-\pi|k|^2/R^2}\) on its support, and use the exact nonnegative identity
\[
 \sum_{k,l}q_R(k)q_R(l)|\langle e_k,T_d e_l\rangle|^2
   =\iint_{\mathbb T^2\times\mathbb T^2}
       g_R(x-y)g_R(F^d x-F^d y)\,dx\,dy,
\]
where \(g_R(v)=\sum_kq_R(k)e^{2\pi ik\cdot v}
           =R^2\sum_{\ell}e^{-\pi R^2|v-\ell|^2}\).
The equality follows by absolute Fourier expansion, orthogonality of characters and the even weights (a sign in \(k\) is immaterial); the second expression is ordinary Gaussian Poisson summation. The positive kernel satisfies
\[
 g_R(v)\le C R^2\sum_{j\ge0}e^{-c4^j}{\bf1}_{\{\mathrm{dist}(v,\mathbb Z^2)\le2^j/R\}}.
\]
A direct nearest-lift Gaussian envelope proves this, adjusting the absolute constants for the zeroth shell and the exponentially small further images. In the product sum over \(j,k\), when both radii \(2^j/R,2^k/R\le\delta_0\), apply (2) with \(z=F^d x\) for each fixed \(x\). The resulting bound is
\[
 C R^4\sum_{j,k\ge0}e^{-c(4^j+4^k)}
       \left[\frac{2^{2j+k}}{R^3}+
                   \frac{2^{j+k}}{R^2}\lambda_*^{-d}\right]
     \le C(R+R^2\lambda_*^{-d}).
\]
Terms with either radius larger than \(\delta_0\) contribute \(O(R^4 e^{-c'R^2})\) by the trivial probability-one bound, uniformly in \(d\). This proves (3). It is deliberately weaker at long \(d\) than a mixing product law; its purpose is a uniform \(o(R^2)\) HS mass bound already at logarithmic clocks without requiring Heisenberg-time Egorov. It is an estimate on a **classical** two-ended Fourier operator, not on the native unmarked pair energy or on the quantum Ad transfer.

## 3. Resolve the early-time geometric Gram HS budget on the Planck band

Use the area synthesis \(A_\epsilon^w\) of the leading terminal marks \(\sqrt{w(\epsilon k)}\,\phi_k(x)\), \(\epsilon=N^{-1/2}\). Its operator norm is bounded by the translation synthesis argument of e6254c3e. Put \(R=\sqrt N\) and take a larger Fourier projection \(P_R\) containing the entire selected Planck band with a margin \(cR\). Each column is a character at \(k\) times a function \(a(x,\epsilon k)\) with uniformly bounded physical \(H^1\) norm by the actual \(C^1\) field \(Q(x)\) (and the fixed compact \(\xi\) support). Its mass beyond the enlarged Fourier projection is at most \(C/R^2\) in squared \(L^2\): the Fourier label of the coefficient function must have size at least \(cR\), and apply derivative Parseval. The selected number of columns is \(O(R^2)\). Therefore
\[
 \|(I-P_R)A_\epsilon^w\|_{HS}\le C .
\tag{4}
\]
This handles the phase-dependent chirp without a false frequency truncation assumption. For any unitary \(T_d\), (4) and the operator bounds give
\[
 \|(A_\epsilon^w)^*T_d A_\epsilon^w\|_{HS}
 \le C\|P_R T_d P_R\|_{HS}+C
 \le C\big(N^{1/4}+\sqrt N\lambda_*^{-d/2}+1\big),\quad d\ge1.
\tag{5}
\]
Indeed insert \(P_R+(I-P_R)\) and telescope the two synthesis factors, charging every omitted factor in HS and the other in op norm. The bound for \(d=0\) is \(O(\sqrt N)\).

The actual halo-corrected area synthesis \(\widetilde A_\epsilon^w\) in e448a07e differs from the leading synthesis by an operator of norm \(O(\epsilon)\) and hence HS norm \(O(\epsilon\sqrt M)=O(1)\), since the index dimension \(M=O(N)\). Thus (5), using another bounded-op/HS telescope, holds for the full halo-corrected area synthesis, uniformly through all early shifts.

For \(0\le d\le C_0\log N\), the actual periodic Gram entries of the halo marks are ordinary one-point tests \(f(y)=\widetilde F_{m,k}(y)\overline{\widetilde F_{m,l}(F^d y)}\) times the bounded index weights. Their fixed Hölder norms are polynomial in \(N\) by the finite halo coefficient derivative bound in e448a07e §2 and the fixed-map bound \(\|DF^d\|\le e^{Cd}\). The actual positive weighted periodic theorem (T) therefore transfers area entries with error \(O(e^{-cm}N^C)\), also after summing all squared HS entries (there are \(O(N^2)\)). In the positive stability measure the shift by \(m-d\) is the adjoint matrix to shift \(d\), by exact cyclic invariance. Consequently the sum of the **early** contribution's HS norms is bounded by
\[
 C\sqrt N+C\sum_{1\le d\le C_0\log N}
     \big(N^{1/4}+\sqrt N\lambda_*^{-d/2}+1\big)
       =O(\sqrt N).
\tag{6}
\]
We used \(N^{1/4}\log N=o(\sqrt N)\); no extrapolation of a finite-time quantum Egorov estimate was needed.

## 4. Middle shifts, exact root corrections and negative directions

For the middle cyclic times use e448a07e §3 with its already verified area mean vector \(\|\mu\|_2=o(N^{-1/2})\), including first-order halo coefficient convergence. Each matrix is \(\mu\mu^*+O(N^{-J})\) entrywise by the separated cyclic two-window Gibbs law. The HS norm of the mean rank-one term is \(\|\mu\|^2=o(1/N)\), so its entire sum has HS norm \(o(1)\). The summed entrywise error costs \(O(N^{2-J})=o(1)\). Restoring the exact full root terminal marks (rather than halo) uses their synthesis discrepancy \(O(N^{-3/2})\) in HS, via the \(O(\epsilon^4)\) pointwise remainder and exponential halo error, and the bounded operator norm of the two synthesis maps. Thus each cyclic Gram changes in HS by \(O(N^{-3/2})\), and the complete \(O(N)\) shifts by \(o(1)\).

In exact positive stability weights the full cyclic Gram sum is positive, as in e448a07e. It dominates the geometric comparator by positive removal of the extra \(m/p\)-fold copies on each proper-period orbit. If \(0\le A\le B\), then \(\|A\|_{HS}\le\|B\|_{HS}\) by eigenvalue monotonicity (equivalently \(\operatorname{Tr}(B^2-A^2)=\operatorname{Tr}[(B-A)(B+A)]\ge0\)). The actual squared weights are cyclic invariant with the relative positive comparison used in the prior geometric source, hence the actual geometric comparator is at most \(1+o(1)\) times its stability-weight counterpart in Loewner order. Using (6) and the middle/correction estimates thus gives \(\|D^{geo}\|_{HS}\le C_w\sqrt N\).

Finally write its nonnegative eigenvalues \(\lambda_i\). The trace asymptotic e448a07e gives \(\sum\lambda_i\ge c_0 N\) for large \(N\). The number of indices is at most \(C_w'N\). Set \(\eta=c_0/(2C_w')>0\). Eigenvalues below \(\eta\) sum to at most \(c_0N/2\), so the others sum to at least \(c_0N/2\). By Cauchy--Schwarz,
\[
 \#\{i:\lambda_i\ge\eta\}\ \sum_i\lambda_i^2
       \ge(c_0N/2)^2.
\]
The HS bound proves there are at least \(c_w''N\) such eigenvalues. In \(R^{geo}=ll^*-D^{geo}\), a rank-one positive addition can remove at most one negative eigenvalue below \(-\eta\) by interlacing (or restrict the corresponding eigenspace to \(l^\perp\)). Decrease the fixed constants to get (1).

This is a full geometric signed-covariance structural result on nonidentity marks, and supplies extensive negative spectrum rather than just negative mass or \(N/\log N\) directions. Its proof uses actual same-orbit phases but does not estimate the remaining exceptional positive direction \(l\), the scalar unmarked trace, or their limiting native distributions.
