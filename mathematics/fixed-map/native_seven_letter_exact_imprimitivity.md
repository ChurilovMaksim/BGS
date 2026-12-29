# The native seven-letter two-observation group is imprimitive at every kick strength

**Registry:** BGS-TRACE-2029. The analytic proof and finite constituent verification are distinct.

**Statement.** Let \(N=7h\) be odd, \(Z=T_N(0,1)\), \(U(s)=e^{isA_N}M_N\) the raw physical propagator, \(b\) any integer, and \(s\) **any real number**, in particular \(s=N10^{-80}\). Take the two chronological observations
\[
  D=Z^h,\qquad E=(U(s)Z^b)^*Z^h(U(s)Z^b).
\]
There are seven mutually orthogonal subspaces of dimension \(h\) permuted in a single cycle by \(D\) and preserved individually by \(E\). Their normalizer inside \(SU(N)\) is a proper closed subgroup. In every balanced degree \(r\ge1\), for each nonzero first residue and zero second residue, the common affine eigenspace has dimension at least \(7^{r-1}\), wholly outside the \(SU(N)\)-invariant tensors. At both residues zero, the common eigenspace has at least \(7^{r-1}-1\) independent invariant-complement directions. These are assertions about the actual first **two** observations, not the group with more observations, not an obstruction to BGS, and not a statement on the \(41\)-power tower.

## 1. The invariant block system

Use \(v_N=2^{-1}\pmod N\), with \(h=N/7\) distinct in notation from \(v_N\). Set \(P=M_NZ^b\). In the common frame obtained by conjugation by \(P\),
\[
 D'=PDP^*=M_N Z^h M_N^*=T_N(4h,3h),\qquad
 E'=PEP^*=e^{-isA_N} Z^h e^{isA_N}.
\]
The raw covariance in the odd trace/algebraic rigidity proof (10.1) is exact; an overall rephasing would not affect the block permutation. In the raw convention \((T_N(a,d)u)(x)=e_N(d(x+v_N a))u(x+a)\), the image of the basis vector with index \(x\) under \(D'\) has index \(x-4h\), with a nonzero phase. The preceding offset \(b\) has cancelled, not been averaged.

The only off-diagonal entries of \(A_N\) join nearest neighbors and
\[
 (A_N)_{x,x+1}=\frac{e^{-i\alpha}}{200}r((x+v_N)/N),\qquad
 r(q)=(1-\cos 14\pi q)(1+\cos 2\pi q).
\]
This is the actual raw midpoint formula from [FM-005, §1](frozen_kick_rank_boundary.md). On the odd grid the second factor is positive. The first is zero exactly when \(7(x+v_N)=0\bmod N\), or \(x+v_N=0\bmod h\). Consequently all seven cuts are equally spaced: if \(c=-v_N\bmod N\), the sets
\[
    I_j=\{c+jh+t\bmod N:1\le t\le h\},\quad
    H_j=\operatorname{span}\{e_x:x\in I_j\},\qquad j\in\mathbb Z/7,
\]
partition the full position basis. They are the path components, including singleton components when \(h=1\). Their orthogonal projections \(P_j\) commute with \(A_N\), with \(e^{\pm isA_N}\), and with the diagonal \(Z^h\). Thus \(E'\) preserves each \(H_j\). Conversely \(D'\) sends \(H_j\) to \(H_{j-4}\). Undo the common conjugation to obtain the claimed block system in the original chronological frame.

A group permuting a fixed set of seven distinct subspaces is closed (it is a finite union of closed sets indexed by permutations). It is proper: a special unitary plane rotation through an angle strictly between 0 and \(\pi/2\) mixing one basis vector from each of two blocks does not permute the blocks. As \(N\) is odd, \(\det D=\det E=1\).

## 2. A whole family of affine survivors away from the Haar invariants

In the endomorphism realization of balanced tensors, let \(\omega=e^{2\pi i/7}\), \(r\ge1\), and \(\mathbf d=(d_2,\ldots,d_r)\in(\mathbb Z/7)^{r-1}\). Put
\[
 Q_{\mathbf d,j}=P_j\otimes P_{j+d_2}\otimes\cdots\otimes P_{j+d_r},
 \qquad
 F_{\mathbf d,m}=\sum_{j=0}^6\omega^{mj}Q_{\mathbf d,j}
 \qquad(m\in\mathbb Z/7).
\]
These \(7^r\) nonzero \(Q\)'s are disjoint orthogonal projections summing to the identity; their parametrization is bijective by subtracting the first letter. The \(F\)'s are their invertible discrete Fourier transform in \(j\). Conjugation by \(E'^{\otimes r}\) fixes each \(Q\); conjugation by \(D'^{\otimes r}\) shifts \(j\) to \(j-4\). Thus the first character on \(F_{\mathbf d,m}\) is \(\omega^{4m}\), and the second is 1. For each of the six nonzero first residues one obtains \(7^{r-1}\) independent vectors perpendicular to the Haar invariants by distinct-eigenvalue orthogonality for a unitary. This includes six explicit non-scalar adjoint survivors at \(r=1\).

At \(m=0\) the \(7^{r-1}\) independent orbit sums are diagonal in the product position basis. Their span intersects the commutant of the whole \(SU(N)\) only in scalar matrices. Indeed, suppose a diagonal matrix with coefficients \(f(i_1,\ldots,i_r)\) commutes with every \(V^{\otimes r}\), \(V\in SU(N)\). By differentiation and complexification it commutes with
\[
       \sum_{a=1}^r I^{\otimes(a-1)}\otimes E_{uv}\otimes I^{\otimes(r-a)}
       \quad (u\ne v).
\]
Here \(E_{uv}\) is elementary and belongs to \(\mathfrak{sl}_N(\mathbb C)\). For words differing only by replacement of \(v\) by \(u\) at a single site, the matrix entry of this sum is exactly 1: even if other sites contain \(v\), changing any of them gives a different output word. The commutator forces the two coefficients of \(f\) equal. Changing coordinates one at a time connects all words, so \(f\) is constant. Conversely the sum of all the orbit sums is the identity. Subtracting the Hilbert–Schmidt projection onto the whole Haar commutant therefore has rank \(7^{r-1}-1\) on this span and stays in the joint zero-phase eigenspace. These are exact nonpermutation modes even when \(r>N\); no independence assumption on the permutation tensors was used.

## 3. An explicit two-tensor size certificate

In degree two take \(P_\Delta=\sum_j P_j\otimes P_j\). With the normalized Hilbert–Schmidt product \(N^{-2}\operatorname{Tr}(X^*Y)\), it has norm squared \(1/7\); its pairings with the identity \(I\) and swap \(S\) are \(1/7\) and \(1/N\), respectively. Indeed \(\operatorname{Tr}((C\otimes C)S)=\operatorname{Tr}C^2\), and \(\sum_j\operatorname{Tr}P_j=N\). The Gram matrix of \(I,S\) has diagonal 1 and off-diagonal \(1/N\). Solving its two equations, the orthogonal projection is
\[
 \frac{N^2-7}{7(N^2-1)}I+\frac{6N}{7(N^2-1)}S.
\]
Thus the explicit unnormalized-in-amplitude but normalized-in-trace witness has
\[
 \operatorname{dist}_{HS,\mathrm{norm}}(P_\Delta,\operatorname{span}\{I,S\})^2
       =\frac{6(N^2-7)}{49(N^2-1)}\ \ge\ \frac{3}{28}>0,
\]
with equality at \(N=7\). Equivalently, on distinct blocks \(P_\Delta\) kills \(u\otimes v\), forcing any representation as \(\alpha I+\beta S\) to have \(\alpha=\beta=0\); it does not kill \(u\otimes u\). These witnesses show that the two-observer large-alphabet conclusions actually fail here, not merely their Fourier isolation argument.

## 4. Boundaries

The seven-cut decomposition of the **kick** is known in FM-005; the new assertion combines its geometry with the **actual two chronological conjugates** at seven letters and produces explicit lossless tensor subspaces at every degree. No claim follows for a third shifted conjugate, for a word of diverging length, or for the fixed-map microscopic point process. For \(7\mid N\) but \(K\ne7\), a displacement \(4N/K\) need not permute the seven chains; that different case is not inferred here.

The exact finite raw-wire regression independently builds the nearest-neighbor bonds from their Fourier coefficients at the modular midpoint, builds \(D'\) from the unrephased metaplectic kernel, and checks block support and the tensor witnesses. The Lean kernel checks finite algebraic ingredients under its displayed hypotheses. Neither regression substitutes for the all-\(N\) analytic argument or establishes any rate on the primary tower.
