# Sharp rank-two invisible observables and exact algebraic pure-state exceptions at the single third native clock

Keep the literal $N=41^n$ map and any nonzero algebraic real t in the same family. Let $E_i$ be the original algebraic kick eigenprojectors of $A_N$. By the one-clock observable kernel theorem 70316034, a nonzero algebraic observable C of rank at most two can satisfy $\operatorname{Tr}(CU^3)=0$ **if and only if**

$$C=c\,(M^{-1}E_iM-E_i)\quad\text{for one kick label }i\text{ and some }c\in\overline{\mathbb Q}^{\times}.$$ 

Every such matrix has rank exactly two. This completely describes the lowest-rank invisible channels, not only their dimension. In particular for two distinct algebraic normalized pure states x,y up to phase with equal complex third-clock echo $\langle x,U^3x\rangle=\langle y,U^3y\rangle$, their projector difference is a nonzero real algebraic scalar multiple of one of these N explicit coboundaries, and both vectors belong to the same exceptional two-dimensional plane $\operatorname{span}\{e_i,M^{-1}e_i\}$, where $e_i$ is a normalized algebraic eigenvector of A. Outside the union of those N planes the single complex third-clock amplitude is injective on algebraic pure rays. This is exact algebraic pure-state observability, not continuous injectivity of the unit sphere or stable numerical tomography.

## Proof

Write the exact invisible observable kernel $C=M^{-1}HM-H$ with H algebraic diagonal in the A basis. Thus rank C equals rank of the commutator $[H',B]$, where $H'=\operatorname{diag}(h_1,\ldots,h_N)$ and $B=R^*MR$. In this basis commutator entries are $(h_i-h_j)B_{ij}$ and the diagonal is zero. If all h_i equal then C=0.

Suppose H' has at least three distinct h-values. Select i,j,k with pairwise distinct values. The corresponding principal $3\times3$ minor of the commutator is the determinant of its zero-diagonal block, namely

$$ (h_i-h_j)(h_j-h_k)(h_k-h_i)(B_{ij}B_{jk}B_{ki}-B_{ik}B_{kj}B_{ji}),$$

which is nonzero by the exact native all-triangle orientation theorem c88a2712. Hence rank≥3, ruling out the asserted rank≤2. If H' has exactly two distinct values with multiplicity groups I,J of sizes s,N−s, the commutator in that split is a nonzero scalar times

$$\begin{pmatrix}0 & B_{I,J}\\ -B_{J,I} &0\end{pmatrix}.$$

Every square minor of B is nonzero by FM-008; in particular each cross block has rank $\min(s,N-s)$. Their images lie in disjoint coordinate blocks, so rank C is exactly $2\min(s,N-s)$. Rank≤2 forces one group to be a singleton, whence $H'=\alpha I+c E_{ii}$ and $C=c(M^{-1}E_iM-E_i)$. Conversely this matrix is in the kernel identically at every clock and rank exactly two by the same cross-block calculation, since N≥41 and all entries of B are nonzero. No nonzero rank-one kernel is possible.

For pure algebraic x,y, $C=xx^*-yy^*$ is Hermitian algebraic and traceless, rank at most two; if the rays differ C is nonzero. Equality of the third-clock echoes is exactly $\operatorname{Tr}(CU^3)=0$. The coefficient c in the above classification must be real because the nonzero coboundary is Hermitian. If x,y are not parallel, the range of their projector difference is precisely $\operatorname{span}\{x,y\}$ (on that plane its two eigenvalues are $\pm\sqrt{1-|\langle x,y\rangle|^2}$). The range of the coboundary is precisely $\operatorname{span}\{e_i,M^{-1}e_i\}$ by the same argument: these vectors are nonparallel since B has no zero entries. Thus the planes and scalar-exception characterization follow. Conversely any pair of distinct pure rays with this projector-difference form is indeed indistinguishable by this echo (and every integer clock), so the condition is exact. There is no uniform bound separating the remaining pure-state echoes, and no spectral BGS conclusion.
