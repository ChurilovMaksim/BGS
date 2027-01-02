# The invariant fast Poisson-bracket condition for nonseparable anisotropic uncertainty

The slow-block transversality in d5fac86f is exactly an invariant fast Poisson-bracket condition on a local canonical relation. This is not a requirement that the smooth phase be a product, nor a statement that all possible native fast labels match.

Let a canonical relation between two coordinate charts be locally represented by a nondegenerate type-I generating phase \(\Phi(x,y)\):
\[
        \xi=\partial_x\Phi,\qquad \eta=-\partial_y\Phi .
\]
Use the pulled-back symplectic convention \(\omega=\sum_i dx_i\wedge d\xi_i\); by symmetry of \(\Phi_{xx}\),
\[
         \omega=\sum_{i,j} A_{ij}\,dx_i\wedge dy_j,
                  \qquad A=\partial_x\partial_y\Phi .
\tag{1}
\]
On the \((x,y)\) chart, the corresponding antisymmetric matrix is
\(\begin{pmatrix}0&A\\-A^T&0\end{pmatrix}\).
Its inverse has offdiagonal blocks \(-A^{-T}\) and \(A^{-1}\); depending on the convention for defining the Hamiltonian field this gives
\[
             |\{x_i,y_j\}|=|(A^{-1})_{ji}|.
\tag{2}
\]
In particular the proposed FUP assumes for the two designated primary coordinate functions \(x_1,y_1\) exactly
\[
                   |\{x_1,y_1\}|\ge c>0 .
\tag{3}
\]
Indeed by the cofactor identity \((A^{-1})_{11}=\det B/\det A\), where \(B\) deletes their two indices. Under fixed upper derivative bounds and a uniform full mixed Hessian singular-value lower bound, (3) and uniform invertibility of the complementary slow block are quantitatively equivalent: its determinant stays bounded away from zero, its largest singular values are uniformly bounded, hence its smallest singular value stays bounded away from zero. The same proof applies to any choice of one primary coordinate on each shore, with permutations before taking the cofactor.

This characterization is invariant under invertible changes of complementary coordinates leaving the designated primary coordinate functions fixed, and under fixed nonzero bounded scalings of those functions. In particular it survives all the slow-coordinate shears in d5fac86f, without requiring the transformed phase to separate. The phase may carry genuine cross terms of all orders. For the standard Fourier dual chart, \(A=I\) (up to signs), so (3) is exactly agreement of the chosen fast labels. A fixed sufficiently small smooth mixed-Hessian perturbation of that canonical chart preserves its positive bracket for matched labels by continuity of the inverse matrix; it need not retain any product structure. More generally, if some coordinate pair in the two allowed primary-label lists satisfies (3) and each has the required anisotropic holes, choose those two labels: the general nonseparable proof applies without further product assumptions.

For the literal doubled native setting, the earlier common normal-chart stopped support statement TRACE1433 and its companion already use a genuinely common Fourier chart for matching fast legs. In that case the above criterion holds identically, and the previous flat FUP suffices. Where two different smooth canonical charts can only be related by a nonseparable generating function, (3) is the new sufficient check after verifying the stated support and porosity hypotheses. It is not automatically granted by nondegeneracy of the full symplectic map. In particular on a tensor-product Fourier chart with **incompatible** fast legs \(x_i,y_j\), \(i\ne j\), the bracket is exactly zero; the thin-strip counterexample in d5fac86f explains why anisotropic porosity alone then cannot close that component. A nontrivial coupling between the factors needs a genuine quantitative nonzero bracket, not merely a genericity assertion about the map. No such uniform actual native bracket for every remaining stratum, nor the required stopped microlocal support for an unspecified new chart, is inferred here. This is a geometric test, not an asymptotic BGS conclusion.
