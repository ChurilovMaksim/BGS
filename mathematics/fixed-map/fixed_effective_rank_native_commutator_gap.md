# Constant native Hamiltonian commutator gap at bounded effective spectral rank

**Claim:** `BGS-TRACE-1103`.

Use the original zero-boundary \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\). The actual \(U_N\) is simple by FM-008. Use the already audited finite observation map \(H=(g\circ F^j)_{j\in\mathcal J}\) with finite fibers at the literal pin, and positive lower KS entropy of every actual eigenstate semiclassical measure, as specified in the [finite observation theorem](actual_hamiltonian_delay_finite_exceptions.md) and [polynomial commutant theorem](native_polynomial_commutant_gap.md). No uniform quantitative entropy remainder or rate in the rank below is asserted.

**Theorem.** For each fixed \(\delta>0\) there is a constant \(c_\delta>0\) such that, for all sufficiently large native \(N\),
\[
 [X,U_N]=0,\qquad \|X\|_{2,N}=1,\qquad
 \|X\|_{\rm op}\ge\delta\sqrt N
       \quad\Longrightarrow\quad
 \|[A_N,X]\|_{2,N}\ge c_\delta .
\]
There is no trace centering assumption and \(X\) may have arbitrary complex eigenvalues. In particular any fixed rank bound \(k\) permits \(\delta=k^{-1/2}\), and more generally the effective operator rank \(\|X\|_{\mathrm{HS}}^2/\|X\|_{\rm op}^2\) can be bounded even when the ordinary rank grows. A bounded normalized trace-norm product \(\sqrt N\|X\|_{1,N}\) also suffices by \(\|X\|_{2,N}^2\le\|X\|_{\rm op}\|X\|_{1,N}\).

## Proof

Otherwise pass to a sequence with \(e_N=\|[A_N,X]\|_{2,N}\to0\) but \(\|X\|_{\rm op}\ge\delta\sqrt N\). Simplicity of the actual unitary makes its full commutant diagonal in the orthonormal eigenbasis; thus a possibly nonselfadjoint \(X\) is nonetheless normal. Write its diagonal values \(\sqrt N\,z_a\) with \(\sum_a|z_a|^2=1\). There are at most \(16/\delta^2\) values with \(|z_a|\ge\delta/4\). Along a subsequence fix their count, label them arbitrarily with one largest value first, and extract their finite list of limits. At least one limiting value \(z_*\) has modulus \(\ge\delta\). All the limiting list values equal to \(z_*\) form a cluster of constant size \(1\le \ell\le16/\delta^2\); it is separated from every other limiting list value and from the disk of radius \(\delta/4\). Let \(Q_N\) be the spectral projector of X onto this cluster. It also commutes U, has rank \(\ell\), and for all large N every scaled difference across the cluster boundary has modulus at least a fixed \(a_*>0\) along the sequence.

In the actual eigenbasis the normalized HS square of \([A,X]\) is exactly \(\sum_{a,b}|A_{ab}|^2|z_a-z_b|^2\): the \(\sqrt N\) from X cancels normalized trace. The **ordinary** HS square of \([A,Q]\) is the same sum over crossing pairs with weight 1. Hence
\[
            \|[A_N,Q_N]\|_{\rm HS}\le a_*^{-1}e_N\to0.
\]
For each fixed \(j\in\mathcal J\) the exact delay \(A_{j,N}=U_N^{-j}A_NU_N^j\) satisfies the same bound because \(Q_N\) commutes \(U_N\). Choose isometries \(J_N:\mathbb C^\ell\to \operatorname{ran}Q_N\) whose columns are actual native eigenvectors. The compressed Hermitian matrices \(C_{j,N}=J_N^*A_{j,N}J_N\) are uniformly bounded. They asymptotically commute since
\[
 [C_{j,N},C_{l,N}]
   =J_N^*[A_{j,N},A_{l,N}]J_N
    -J_N^*A_{j,N}(I-Q_N)A_{l,N}J_N
    +J_N^*A_{l,N}(I-Q_N)A_{j,N}J_N.
\]
The two leakage terms are \(O(e_N^2)\); the first is \(O(N^{-1})\) in operator norm by fixed-time Egorov and smooth Weyl composition, as both fixed classical symbols are scalar. Extracting a finite-dimensional subsequence gives a commuting Hermitian limit tuple \(C_j^\infty\).

Take the actual eigenvectors \(\psi_N=J_N e_1\) and a subsequential semiclassical measure \(\mu\). For any fixed noncommutative polynomial word in the exact delays, inserting \(Q_N\) between its finitely many factors incurs \(o(1)\) error in its \(\psi_N\) expectation (insert stepwise and use the offblock leakage and bounded norms). Thus each ordered polynomial moment converges to the corresponding \(e_1\) moment of the commuting limiting tuple. Fixed-time Egorov and product calculus identify the same moment with the integral of the commutative polynomial in \(H(x)\) against \(\mu\). Simultaneous diagonalization of the limiting tuple shows that the pushforward \(H_*\mu\) has support on at most \(\ell\) joint eigenvalue vectors; this follows from polynomial approximation on a fixed compact box, or by integrating the squared distance product to those vectors. Every actual H-fiber is finite, hence \(\mu\) is supported on a finite set. Eigenstate invariance then makes it supported on finitely many periodic orbits and its KS entropy vanishes. This contradicts the audited native entropy bound, proving a uniform \(c_\delta>0\).

## Uniform eigenstate variance and local eigenvector response

Taking \(X=\sqrt N P_a\) for the actual rank-one eigenprojector \(P_a=|\psi_a\rangle\langle\psi_a|\) gives
\[
  2\big(\langle\psi_a,A^2\psi_a\rangle-
                  |\langle\psi_a,A\psi_a\rangle|^2\big)
       =\|[A,P_a]\|_{\rm HS}^2\ge c_1^2 .
\]
Thus every actual eigenstate has literal Hamiltonian variance bounded below. For the physical real-coupling path \(U(t)=e^{iNtA}M\), simple eigenvectors near \(t=\tau\) can be differentiably chosen, with phases fixed by \(\langle\psi_a,\partial_t\psi_a\rangle=0\) at the pin. In the actual eigenbasis the off-diagonal differentiated eigenvector equation yields, for \(b\ne a\),
\[
  \langle\psi_b,\partial_t\psi_a\rangle
       =\frac{iN\lambda_a A_{ba}}{\lambda_a-\lambda_b}.
\]
As \(|\lambda_a-\lambda_b|\le2\), the variance bound implies
\[
   \|\partial_t\psi_a\|^2
       \ge \tfrac14N^2\,\operatorname{Var}_{\psi_a}(A)
       \ge cN^2 .
\]
Equivalently the ordinary HS norm of the differentiated eigenprojector is at least \(cN\); its normalized HS norm is at least \(c\sqrt N\). This only concerns the local eigenvector response, not the eigenphase speed \(\partial_t\theta_a=NA_{aa}\), and does not estimate an eigenvector at a separated parameter or yield any Floquet gap.

## Exact Pell lift consequence and rank-growth limitation

For any exact shared-power lift \(V^T=U^T\), native \(U^T\) simplicity implies \(D=U^*V\) commutes \(U\) and \(D^T=I\). Take any root \(\omega\) among its diagonal values and put \(Z=D-\omega I\). If at most \(k\) values differ from \(\omega\), and \(Z\ne0\), the theorem with normalization \(X=Z/\|Z\|_{2,N}\) gives
\[
 \|V^*AV-U^*AU\|_{2,N}
   =\|[A,D]\|_{2,N}
   \ge c_k\,\|Z\|_{2,N}
   \ge c_k \,2\sin(\pi/T)\sqrt{\operatorname{rank}Z/N}.
\]
Thus any bounded-count nonscalar root change has discrepancy at least a constant times \(N^{-3/2}\). The same first inequality holds if \(Z\) has only bounded effective operator rank, even with arbitrarily many nonzero entries. Equivalently a near-\(A\)-commuting norm-one native commuter cannot have a spectral spike of size comparable to \(\sqrt N\). This complements, not replaces, the audited all-rank polynomial and Schatten-sensitive coercivity.

The compactness argument yields no numerical uniform \(c_k\) as k grows. Even exact joint atomicity with a number of atoms tending to infinity is compatible with a positive-entropy weak limit; improving this method to a controlled growing-rank regime would require quantitative finite-scale entropy or other spectral localization unavailable here. No actual pin \(q_T\), microscopic angular energy, or BGS limit is inferred.


The individual variance lower bound also has a direct entropy proof independent of the finite-dimensional cluster argument. If a sequence of actual eigenvectors had \(\operatorname{Var}_{\psi_N}(A_N)\to0\), pass to a subsequence with mean converging to c and semiclassical measure \(\mu\). Fixed symbol calculus and positivity give \(\mu(\{g=c\})=1\). Eigenstate invariance then gives \(g(F^j x)=c\) almost surely for each of the finitely many signed dates in H. Its constant record fiber is finite, again contradicting the native positive entropy theorem. This direct proof singles out the one-eigenstate variance but does not replace the bounded-effective-rank theorem for an arbitrary small spectral cluster.
