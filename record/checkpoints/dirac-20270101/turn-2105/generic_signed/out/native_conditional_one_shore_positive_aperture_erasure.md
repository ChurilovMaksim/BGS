# Actual positive microscopic erasure for adaptive conditional one-shore blocks and sparse coherence masks

This extends the actual physical supercritical positive post-calculus erasure of abe71f74 to a substantially larger class of masks; all other distinctions from raw pre-calculus deletion and the open native weak-law limit remain unchanged. Let $B_\phi$ be its exact full microscopic positive reciprocal operator, with the original physical one-copy entry cap (TRACE433), and fixed a>0.

## 1. Conditional one-shore adaptive masks

Let $D$ be any positive contraction block diagonal in the original **second position basis**, $D=\sum_y D_y\otimes|y\rangle\langle y|$, where the first-shore blocks are arbitrary positive contractions (possibly chosen using the exact Floquet eigenvectors and the actual positive spectral data). Set $d=\operatorname{Tr}D$. For any first-shore contraction X the transported operator $D_X=(X\otimes I)D(X^*\otimes I)$ remains block diagonal in the second coordinate. In place of (5) of abe71f74 the exact trace is
\[
 \operatorname{Tr}(D_X W_N^m)=\sum_y \operatorname{Tr}(X D_y X^* U_N^m)\,\overline{(U_N^m)_{yy}}.
\]
Since the first trace has modulus at most $\operatorname{Tr}(X D_y X^*)\le\operatorname{Tr}D_y$, the same true short-power bound $|\operatorname{Tr}(D_X W_N^m)|\le d C^m/\sqrt N$ follows, and the zero-th trace bound is d. Thus the global shifted Fejér majorant of abe71f74 yields uniformly over X, D and the phase center
\[
               \operatorname{Tr}(D_X B_\phi)\le K_a d/\log N .                  \tag{1}
\]
In particular for each physical y and arbitrary one-body unit vector ψ use $D=|\psi\rangle\langle\psi|\otimes|y\rangle\langle y|$ to deduce the actual **block operator norm** bound
\[
          \big\|(I\otimes\langle y|)B_\phi(I\otimes|y\rangle)\big\|\le K_a/\log N . \tag{2}
\]
This is not merely smallness of a coordinate diagonal entry; the first-shore direction is arbitrary.

With $J=(I-D)^{1/2}$ and $P=I-J$, still block diagonal in the same second basis, $0\le P\le D$ and $\operatorname{Tr}P\le d$. Apply (1) to P and its X transports. The identical Hilbert–Schmidt dual argument (8) of abe71f74 gives $\|\operatorname{Tr}_2(P B_\phi)\|_1\le K_a d/\log N$, and positivity gives $\|\operatorname{Tr}_2(PB_\phi P)\|_1=\operatorname{Tr}(P^2 B_\phi)\le K_a d/\log N$. Therefore
\[
        \|\operatorname{Tr}_2(B_\phi-J B_\phi J)\|_1\le 3K_a d/\log N .            \tag{3}
\]
As before, all fixed bounded positive mixed reciprocal sensors change by at most $3aK_a(1+\sum k_i)d/(N\log N)$. In particular this covers arbitrary choices of first-shore subspace to be erased for each physical second coordinate, with total removed rank $o(N\log N)$ and no coordinate restriction on those first-shore subspaces. No specific stationary or resonant subspace is presumed to belong to this admissible class.

## 2. Sparse second-shore coherence extension

More generally for any physical pair PSD operator D with 0≤D≤I, write its second-position matrix blocks $D_{yz}$ (operators on the first shore), and define the block trace-norm coherence size $\Lambda(D)=\sum_{y,z}\|D_{yz}\|_1$. For any first-shore contraction X, $\Lambda((X\otimes I)D(X^*\otimes I))\le\Lambda(D)$. The exact trace expansion and true entry cap give
\[
         |\operatorname{Tr}(D_X W_N^m)|\le C^m\Lambda(D)/\sqrt N,\quad m\ge1.      \tag{4}
\]
If for fixed $0\le\delta<1/2$ we have $\Lambda(D)\le N^\delta d$, the same Fejér proof with $M=\lfloor(1/2-\delta)\log N/(2\log C)\rfloor$ yields (1), with constant depending also on δ, uniformly X and φ. This estimate itself allows arbitrary D satisfying the displayed block-coherence bound. For soft aperture erasure use it for the actual P=I−√(I−D), not infer that functional calculus preserves sparsity of D. In particular for hard projections D=P it applies directly. For a general soft D one may impose both $\Lambda(P)\le N^\delta d$ and $\Lambda(D)\le N^\delta d$, or simply the former (since the erasure proof only uses P, its trace is ≤d, and zero-th trace bound d). Then (3) and the bounded reciprocal stability follow verbatim.

For example a positive hard aperture P with at most k nonzero second-position blocks per row satisfies $\Lambda(P)\le k\operatorname{Tr}P$. To see this, positivity factorizes $P_{yz}=L_y^*L_z$ where $L_y=P^{1/2}(I\otimes|y\rangle)$, so $\|P_{yz}\|_1\le\sqrt{\operatorname{Tr}P_{yy}\operatorname{Tr}P_{zz}}$. Each nonzero block pairs a row and column of the symmetric sparsity pattern; AM–GM gives at most half the two diagonal trace terms, and each occurs at most k times in each position. Sum gives the stated bound. Thus hard sparse block masks with $k\le N^\delta$ retain the supercritical total rank scale $o(N\log N)$, even if they are not block diagonal. This is a genuine larger admissible class for the original post-calculus erasure, not a claim that arbitrary unstructured stationary projections have such sparse coherence. The rank(N) stationary sector itself is not erased by this theorem, and the native microscopic bulk positive law remains open.
