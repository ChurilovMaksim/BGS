# Negative control: exponential-kernel DPP has no such overcrowding halo

**Companion to BGS-TRACE-1885.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


This is a non-bandlimited DPP, not the physical map. Let \(K(x,z)=a e^{-\beta|x-z|}\) with \(a>0,\ \beta\ge2a\). It is a Hermitian translation-invariant contraction since its Fourier symbol \(2a\beta/(\beta^2+4\pi^2u^2)\) lies in [0,1] and is not compactly supported. It is locally trace class and has intensity a. For arbitrary distinct \(k\) points \(x_i\) in \(I=[0,b]\), write \(x_*=\max_i x_i\). For any \(z>x_*\),
\[
 K(z,x_i)=e^{-\beta(z-x_*)}K(x_*,x_i).
\]
The row vector is a scalar times the corresponding row of the Gram matrix. Its Gram is strictly positive by the positive spectral symbol. Exact Schur complementation therefore gives reduced-Palm diagonal \(K_x^!(z,z)=a(1-e^{-2\beta(z-x_*)})\). For all \(z\in J=[b+1,b+2]\),
\[
 K_x^!(z,z)\ge a(1-e^{-2\beta}).
\]
The Palm kernel is a positive locally trace-class contraction. Its void probability on J is at most \(\exp[-a(1-e^{-2\beta})]\). Imposing the further condition that there be no extra point in I cannot increase that probability: the Fredholm determinant of a positive contraction on the disjoint union \(I\cup J\) satisfies the block Fischer upper bound \(\det(1-K_{I\cup J}^!)\le\det(1-K_I^!)\det(1-K_J^!)\). Integrate the exact Janossy densities (equivalently the Schur-complement inclusion-exclusion identities in the main note) and divide by \(\Pr(C_I=k)>0\). For every \(\beta\ge2a\), the bounded-window compression has norm strictly below one: its Fourier multiplier is strictly less than one almost everywhere (even when \(\beta=2a\), equality holds only at frequency zero). Thus every nonzero zero-extended vector has a strictly smaller quadratic form than its squared norm, and compactness rules out norm one. The Gram matrix is strictly positive, the reduced-Palm compression is dominated by the same strict contraction, and the Janossy density is positive for every finite k. It follows for every k that
\[
 \Pr(C_J>0\mid C_I=k)\ge1-\exp[-a(1-e^{-2\beta})]>0 .
\]
Thus even an actual negatively associated determinantal process need not have an empty region of a fixed length to one side of an overcrowded block; the expanding empty halo proved for bandlimited DPP cannot be generalized to all DPP by negative association alone.

**Explicit interpolation proof detail** (from the companion positive proof): for distinct real nodes \(t_0,\ldots,t_k\), integrate \(f^{(k)}(t_0+\sum_{j=1}^k\alpha_j(t_j-t_0))\) over the simplex \(\alpha_j\ge0,\ \sum\alpha_j\le1\). Multiplying by \(t_k-t_0\) and integrating first in \(\alpha_k\) is the fundamental theorem of calculus. The two boundary integrals are the order-(k−1) simplex integrals on the nodes \(t_1,\ldots,t_k\) and \(t_0,\ldots,t_{k-1}\), respectively. Induction from the zero-dimensional integral \(f(t_0)\) proves exactly the divided-difference recursion with simplex volume \(1/k!\). For the complex exponential, the derivative bound on the real hull is purely a modulus bound; it neither assumes a complex mean-value theorem nor suffers cancellation from nearly coincident nodes.
