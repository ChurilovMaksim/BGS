# Independent reciprocal audit: sharp Hilbert–Schmidt constant, sharp order squeeze, and exact native defect geometry

**Scope and precedence.** The frozen parent proof [40d67d8d352ca44dd23daa6976f47e775276186132debb388555e2563c348707] already proves the no-benchmark additive and multiplicative bounded-sensor transfers and native critical-rank phase-frame deletion, building on [72e1e984] and Dirac [abe71f74]. Independent audit PASS. New here are the optimal rectangular additive constant, the best consequence of the bare order squeeze and a genuinely super-additive witness, plus identification of the **exact native rank \(N-1\)** and of the erasure budget with the eigenbasis intensity excess. None determines the remaining joint traces or the cold pair law.

## 1. Sharp stability of every rectangular inverse Gram

For any two maps \(A,B:\mathbb C^n\to\mathbb C^m\) and fixed \(a>0\), set \(R_A=(I+aA^*A)^{-1}\). Then
\[
 \|R_A-R_B\|_{\rm HS}\le \sqrt{a/2}\|A-B\|_{\rm HS},\qquad
 \|R_A-R_B\|_1\le \sqrt{an/2}\|A-B\|_{\rm HS}.
\]
The dimension-free constants are sharp (for the first inequality \(m,n\ge2\) is enough; for the second simultaneous sharpness holds in every even \(n\), with \(m\ge n\)). For a map to a smaller codomain pad it, and its perturbation, by zero rows until \(m\ge n\); this changes neither norm nor the one-shore resolvent. For a taller map include all null singular directions and discard only tangent *rows* orthogonal to the \(n\) active output coordinate slots: they do not occur in \(A^*E+E^*A\) in singular coordinates and discarding them does not increase the input norm.

Indeed, at any fixed $A$ take left and right singular bases and write \(\sigma_i\ge0\), \(r_i=(1+a\sigma_i^2)^{-1}\). The real directional derivative in a complex perturbation \(E\) is
\[
 (DR_A[E])_{ij}=-a r_i r_j(\sigma_i E_{ij}+\sigma_j\overline{E_{ji}}).
\]
For \(i\ne j\) the two Hermitian-conjugate output entries associated to this unordered pair have total squared norm at most
\[
  \frac{2a(x+y)}{(1+x)^2(1+y)^2} (|E_{ij}|^2+|E_{ji}|^2)
  \le(a/2)(|E_{ij}|^2+|E_{ji}|^2),
  \qquad x=a\sigma_i^2,\quad y=a\sigma_j^2,
\]
because \((1+x)^2(1+y)^2\ge(1+x+y)^2\ge4(x+y)\). This remains valid with either or both singular values zero. The squared diagonal coefficient \(4a x/(1+x)^4\le a/2\) follows from the same scalar inequality with \(x=y\); the imaginary part of a diagonal input does not contribute. Orthogonally sum, then integrate the derivative along the line segment; no differentiability of any choice of singular vectors is needed. Schatten comparison gives the second inequality. At \(A=\operatorname{diag}(a^{-1/2},0)\), \(E=e_{12}\), the derivative has both off-diagonal entries \(-\sqrt a/2\): the first ratio attains \(\sqrt{a/2}\). Direct sums of identical two-dimensional blocks make all output singular values equal and so also attain the derivative of the \(\sqrt n\) trace inequality. This is a global optimal universal constant, not an assertion that the physical sequence saturates it.

The ordering in [40d67d8d] is exact even before differentiation, since \(B^*B-A^*A=(B-A)^*B+A^*(B-A)\). Stacking an exterior frame applied to each fixed second-shore basis vector, after zero extension, preserves the Hilbert–Schmidt distance exactly. Applying the estimates to the stack and telescoping fixed products requires no control of any raw Gram trace.

## 2. Optimal reciprocal bound from the multiplicative order squeeze

[40d67d8d] already proves that the relative phase condition \(\|(B'-B)(I-iB)^{-1}\|=o(1)\) transfers the bounded sensor without a benchmark: \(K'_c-K_c=T_c K_c\), \(\|T_c\|\le\eta\), where \(\eta=2rM\|(B'-B)(I-iB)^{-1}\|/(1+r)\). Here \(B,B'\) are the Cayley coordinates. Hold the other blocks fixed, let \(M_0,M_1\) be the reduced positive Grams, and suppose \(\eta<1\). Positivity of the one-shore partial trace gives \((1-\eta)^2 M_0\le M_1\le(1+\eta)^2 M_0\), including the stationary block. The strongest universal implication of this squeeze is
\[
 \|(I+aM_1)^{-1}-(I+aM_0)^{-1}\|_{\rm op}\le \eta/(2-\eta).
\]
For any scalar scale \(c>0\), maximizing \(|(1+t)^{-1}-(1+c^2t)^{-1}|\) for \(t\ge0\) gives \(|c-1|/(c+1)\), at \(t=1/c\). Inverse order bounds the noncommuting middle reciprocal by the two commuting extrema; no simultaneous diagonalization of \(M_0,M_1\) is assumed. The lower dilation \(c=1-\eta\) attains the stated bound in dimension one for abstract Grams. This does not claim each physical Cayley perturbation attains it. Follow the multiplicative perturbation by the additive changes of \(D_0,L\) as in the parent, with cost at most \(\sqrt{a/(2N)}(\sqrt{s}\|\Delta D_0\|_{\rm HS}+\|\Delta L\|_{\rm HS})\) in normalized trace norm.

The relative topology is genuinely stronger than an additive \(o(\sqrt N)\) test in high-energy arrays. On \(N^2\) coordinates take scalar unitary contractions \(C=-(1+ib)/(1-ib)\) and its primed version, \(b=N,\ b'=N(1+N^{-1/4})\), center \(r=1-1/N\). Both have \(H=I,D_0=0\) and, by independent harmless scalar auxiliary alignments, \(L=L'=I\), without changing either Cayley scalar. Relative error is asymptotic to \(N^{-1/4}\). The derivative with respect to \(s=b/N\) of the limit profile \(-is/(2-is)\) at \(s=1\) has modulus \(2/5\); the explicit rational finite formula gives \(N^{1/4}|K(b')-K(b)|\to2/5\). Thus the actual full-rank phase frame changes in HS norm by \(\asymp N^{3/4}\), strictly beyond \(o(\sqrt N)\); the unnormalized reduced Gram has eigenvalue \(\asymp N\). Nonetheless reciprocal sensors converge to one another. This is not a native spectrum example.

## 3. Exact stationary rank and physical intensity excess

In Dirac [abe71f74b936054a38f59eb15bbad32ae9f3d151feaa2171652a5f5c4a10052b, §§1,3], \(P\) is the position-coincidence projection, \(Q=I-P\), and \(E\) is the native dimension-\(N\) fixed sector of \(W=U\otimes\bar U\). \(I_Q-H=QEQ|_Q\), \(F=\operatorname{supp}(QEQ)\). With the natural vectorization, \(E\cap P\) consists of physical diagonal matrices commuting with \(U\). At every native \(41^n\) pin each physical entry of \(U^2\) is nonzero by the exact rank-one corollary of [Dirac 70316034cd1bc9054a256cf810ff618f219265f960d358ec9256315aa3ca3ba6]. The physical basis vectors are algebraic; no requirement that a candidate commuting diagonal matrix be algebraic is needed. A commuting diagonal \(d\) commutes with \(U^2\), so \((d_x-d_y)(U^2)_{xy}=0\) forces it to be scalar. Consequently
\[
  \operatorname{rank}F=N-1,\qquad
  \operatorname{Tr}(FH)=\operatorname{rank}F-\operatorname{Tr}(QEQ)
    =\operatorname{Tr}(PE)-1
    =\sum_{x,j}\big(|\psi_j(x)|^2-1/N\big)^2 .
\]
Indeed \(QEQ=(QE)(QE)^*\) and \(\operatorname{rank}(QE)=N-\dim(E\cap P)\). The last identity uses normalized native eigenvectors: \(\operatorname{Tr}(PE)=\sum_{x,j}|\psi_j(x)|^4\) and each column sums to one. The finite squared phase-frame erasure budget from [40d67d8d] is therefore bounded by precisely this total squared intensity deviation. The prior physical short-entry estimate gives \(\operatorname{Tr}(PE)=O(N/\log N)\) via domination by the centered mask; it is not being inferred from point-process UI. Retain the stationary frame, or use the prior one-shore stationary replacement by its scalar after contact duality. In fact on \(F^\perp\), \(H=I\), so writing \(L=JH^{1/2}\) with unitary \(J\) at the transverse native input, \(L(I-F)=J(I-F)\) exactly. This is an erasure in the canonical phase frame, not arbitrary pre-compression of the raw contraction.

**Independent checks.** verify_reciprocal_peer.py covers rectangular real/complex tangents, nil and mixed singular directions, direct sum trace-norm sharpness, large-trace relative examples, ordered generic partial-trace stacks, and exact finite native-*type* intensity geometries with disconnected countercontrols. The moment-free physical asymptotic uses the cited native theorems, not these numerical samples.
