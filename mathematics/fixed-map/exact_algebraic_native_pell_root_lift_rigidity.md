# Exact pinned Pell root-lift rigidity inside the algebraic Hamiltonian class

**Claim:** `BGS-TRACE-1092`.

Let \(N=41^n\), \(T=5N/41\), \(t_0=N\tau\) with the fixed \(\tau=10^{-80}\), and use the original \(U=e^{it_0 A}M\) with the same unitary metaplectic matrix \(M\) in both families below. Its entries and the actual Hermitian generator \(A\)'s entries are algebraic. The proof uses the existing simplicity of every nonzero power of the literal \(U\) (FM-008, applicable since \(7\nmid N\)). Neither choice of Weyl convention nor scalar metaplectic phase affects the argument.

**Theorem.** For every Hermitian algebraic-entry matrix \(A'\) at that dimension, if
\[
  (e^{it_0 A'}M)^T=U^T
\]
as matrices, not merely as equal characteristic polynomials, then \(A'=A\). No centering constraint on \(A'\) is required for this exact algebraic result. In particular it applies within the finite Weyl symbol, Jacobi, and fixed real-algebraic coefficient classes. It is not a quantitative statement about nearly equal echoes or about arbitrary rounded unitary roots.

**Proof.** Write \(U(s)=e^{is A}M,\ V(s)=e^{is A'}M\). At \(s=t_0\), \(V\) commutes with its own power \(V^T=U^T\). The latter has simple spectrum, so its commutant is diagonal in its orthonormal eigenbasis and therefore commutative. Since \(U\) is in this commutant, \([V(t_0),U(t_0)]=0\).

The eigenvalues of each Hermitian algebraic-entry matrix \(A,A'\) are real algebraic. For each distinct eigenvalue its full spectral projector is a product of the other eigenvalue factors of the same matrix divided by their nonzero algebraic differences; thus all those projectors have algebraic entries, regardless of multiplicities. Expanding each matrix exponential using these full projectors, every entry of \([V(s),U(s)]\) and of \(V(s)^T-U(s)^T\) is a finite sum \(\sum_\lambda c_\lambda e^{is\lambda}\) with algebraic coefficients and real algebraic frequencies. Group identical \(\lambda\)'s before invoking Lindemann--Weierstrass. At the nonzero algebraic pin \(t_0\), the exponents \(it_0\lambda\) for distinct \(\lambda\)'s are still distinct algebraic numbers. Each sum vanishes at the pin, hence all its grouped coefficients vanish. Both matrix identities therefore hold for every real or complex \(s\), with the same fixed \(M\) in each family.

Set \(\Delta=A'-A\). Differentiating \([V(s),U(s)]=0\) at zero, with \(V(0)=U(0)=M\), gives
\[
   i(\Delta-\operatorname{Ad}M(\Delta))M^2=0.
\]
Thus \(\Delta\) commutes with \(M\). On the other hand, differentiating \(V(s)^T-U(s)^T=0\) gives
\[
  i\left(\sum_{j=0}^{T-1}\operatorname{Ad}(M^j)(\Delta)\right)M^T=0.
\]
The invertible right factor could be removed regardless of its scalar character. Since every summand equals \(\Delta\), this says \(T\Delta=0\), proving \(A'=A\).

This rules out exact alternative roots produced by changing an algebraic Hamiltonian with the bare factor held fixed. The simplicity input is used for the actual \(U^T\) only; equality of echoes does not require simplicity of the auxiliary generator's spectrum. Equality only of eigenvalue multisets is not covered, nor is a comparison unitary whose kick logarithm does not lie in the stated generator class. The qualitative transcendence argument gives no useful uniform separation rate at growing dimension, and does not by itself control the literal trace statistics.
