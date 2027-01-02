# The exact shortest-dual threshold for returning-twist / bare-character variation

This companion sharpens the necessity direction of the general physical Bloch fidelity input (7f038aea). It uses the actual flat integral boundary displacement, not a phase guess or a replacement of the true nonlinear monodromy. Purely finite group fact: take a nonsingular integer \(d\)-by-\(d\) matrix \(C\), integer \(N\ge2\), the entire toral kernel \(\Gamma=\ker C\), genuine lift \(x\in[0,1)^d\), and \(w=Cx\in\mathbb Z^d\), reduced modulo \(N\). Write \(R=\min_{0\ne q\in\mathbb Z^d}|C^Tq|\). The reference for the joint cell/residue tests is Haar on the torus times the uniform measure on \((\mathbb Z/N)^d\), not the product of two independently measured nonuniform empirical marginals.

**Exact converse.** Along \(N\to\infty\), convergence in variation to that reference for *every fixed finite partition into axis rectangles*, with all residues individually retained, holds if and only if \(R/N\to\infty\). In fact whenever \(R/N\le C_0\) along a subsequence one fixed coordinate cube \(J\) and sets of residues \(E_N\) give
\[
 P_\mathrm{actual}(J\times E_N)=0,\qquad
 P_\mathrm{ref}(J\times E_N)\ \ge\ |J|(7/8-1/N).
\]
There is no determinant/cardinality assumption and no claim that the actual physical fidelity fails to vanish when this criterion fails. This concerns the strong conditional-character test class, not the weak joint law at a fixed low character.

To prove necessity choose \(q\) attaining \(R\); it is primitive since dividing a nonprimitive \(q\) strictly reduces its image length. Hence \(r\mapsto q\cdot r\bmod N\) is onto \(\mathbb Z/N\), including composite \(N\) when *no individual coordinate* need be a unit. Each image has exactly \(N^{d-1}\) preimages, by translation of the finite kernel. For every actual pair \((x,r)\) we have the exact identity
\[
             (C^Tq/N)\cdot x \equiv (q\cdot r)/N\pmod 1 .
\]
Choose \(J\subset [0,1)^d\) with side \(1/[16\sqrt d\,\max(1,C_0)]\). The Euclidean linear image of \(J\) by this functional has diameter at most \(1/16\); its circle projection is in a single arc of length at most \(1/8\), including any wrap at zero. At most \(N/8+1\) of the grid phases fit in this arc. Let \(E_N\) consist of all residues with phase outside it. Then the two probabilities are as claimed, and a finite rectangle partition containing \(J\) detects the discrepancy. In fact the cube can be fixed in any chosen open region. The label \(q\) and the forbidden residues may vary with \(N\); dropping that freedom changes the conclusion. Sufficiency follows exactly from the dual-lattice smooth counting argument (7f038aea, §2): rescale \(y=x/N\), all allowed \(y\) on each fixed residue constitute a coset of the same kernel restricted to \(J/N\). Packing, smoothing at \((NR)^{-1/2}\) and summing the per-residue uniform \(N^{-d}o(1)\) error give the claimed partition variation.

**An actual hyperbolic symplectic degree with superabundant points yet failed variation.** In paired symplectic coordinates take \(B=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(H=B\oplus B^3\), \(m=2t\). Write \(\lambda^t=a_t+b_t\sqrt2\), \(\lambda=3+2\sqrt2\). Both blocks preserve the alternating area, and \(H\equiv I\bmod2\). Since \(B^{2t}-I=(B^t-B^{-t})B^t\) and \(B^t-B^{-t}=\left(\begin{smallmatrix}0&4b_t\\2b_t&0\end{smallmatrix}\right)\) commutes with \(B^t\), the image of the transposed block on the integer lattice has coordinate spacings \(2b_t,4b_t\). The fast block has the analogous \(2b_{3t},4b_{3t}\). For \(N_t=2b_t+1\) (genuine odd dimensions), \(R/N_t\to1\), but
\[
  |\ker(H^{2t}-I)|/N_t^4=64b_t^2 b_{3t}^2/(2b_t+1)^4\ \longrightarrow\infty.
\]
Thus even divergence of total returning sheets per joint character does not ensure the required test property. Fixed spectral formulas do not follow from these exact finite labels: there is no counterexample here to full fidelity loss or to cold BGS. The obstruction applies to the actual toral Bloch coordinate mechanism with any analytic non-affine Hamiltonian quantization satisfying the stated covariance, independently of its strength.
