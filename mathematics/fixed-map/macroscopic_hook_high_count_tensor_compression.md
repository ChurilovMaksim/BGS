# Macroscopic W6 unmatched coefficient bridge to high-count tensor Weyl compression

**Stable claim:** BGS-TRACE-1231

**Scope.** Literal \(U_N\), zero characteristic, \(N=41^n\), \(\tau=10^{-80}\); exact physical W6 triangular direct/reflected determinant ratio and its separately evaluated matched contribution TRACE-1210. This gives a coefficientwise superexponentially accurate high-count tensor reduction of **all actual raw ratio coefficients which enter the full canonical window**, for tensor orders proportional to \(N\). It does not assert smallness of the unmatched macroscopic trace or of the final wedge sums. In particular, it neither changes primitive phases nor identifies a state-phase occupation projection with the W6 primitive-marker projection.

## 1. Paired-hook representation of raw physical ratio coefficients

Let \(D(z)=\det(I-zU_N)\), and write \(D(uT)/D(u)=\sum_{p\ge0}u^pF_p(T)\). The elementary hook symmetric-function identity, from Jacobi–Trudi (or multiplication of elementary and complete generating series), is
\[
 F_0(T)=1,\qquad
 F_p(T)=(1-T)\sum_{j=0}^{\min(p,N)-1}(-T)^j s_{(p-j,1^j)}(U_N),\quad p>0.
\]
For clarity it follows by expanding \(F_p(T)=\sum_{r=0}^{\min(p,N)}(-T)^r e_r h_{p-r}\) and using the hook recurrence \(s_{(a,1^j)}=\sum_{i=0}^j(-1)^i h_{a+i}e_{j-i}\). The cancellation of the coefficient at \(T^0\) through \(T^{\min(p,N)}\) is exact (at the last coefficient use \(e_r=0\) for \(r>N\) and \(\sum_{r=0}^p(-1)^r e_r h_{p-r}=0\) for \(p>0\)). Thus each coefficient of the physical centered ratio
\[
 Z_{\mathrm{actual}}(x,T,T')=\sum_{p\ge0} x^p F_p(T)\overline{F_p}(T')
\]
is a sum of at most four paired Schur hook characters, with signs; the bar conjugates coefficients only.

For \(\lambda=(p-j,1^j)\) whose length is at most \(N\), take an orthogonal projection \(\Pi_\lambda\) onto a single irreducible copy of that Schur representation in \((\mathbb C^N)^{\otimes p}\), using the unitary Schur–Weyl decomposition. It commutes with \(U_N^{\otimes p}\), and
\(\operatorname{Tr}(\Pi_\lambda U_N^{\otimes p})=s_\lambda(U_N)\).
Pieri multiplication of \(\operatorname{Sym}^{p-j}\mathbb C^N\) and \(\bigwedge^j\mathbb C^N\) contains this hook (for \(j=0\) it is the symmetric power itself). Therefore for any fixed upper scale \(B\) and \(p\le BN\),
\[
 d_\lambda:=\operatorname{rank}\Pi_\lambda
 \le \binom{N+p-j-1}{p-j}\binom Nj\le e^{C_B N}.
\]
Use the normalized HS vectorization in which the identity on \(\mathbb C^{N^p}\) has norm one. Paired plus/minus tensors, reordered to pair the corresponding tensor factors, give exactly \(Q_p=Q^{\otimes p}\), \(Q=\operatorname{Ad}U_N\), and the orthogonal projector \(J_{\lambda,\mu}=\Pi_\lambda\otimes\overline{\Pi_\mu}\) in this ordering. Hence
\[
 s_\lambda(U_N)\overline{s_\mu(U_N)}
 =\operatorname{Tr}(J_{\lambda,\mu}Q_p).
\]

## 2. Uniform superexponentially small overlap with low-count product Weyl tensors

Let \(P_0\) project on physical centered Weyl labels of norm less than \(N^\beta\), with fixed \(0<\beta<1/2\), rank \(r_0=O(N^{2\beta})\). Choose fixed \(\alpha>0\) so \(a=2\beta+2(1-\beta)\alpha<1\). In the product Weyl basis of \(Q_p\), let \(P_{\rm cut}\) be the orthogonal projection onto vectors with at most \(\alpha p\) factors outside \(P_0\); write \(R_{\rm hi}=I-P_{\rm cut}\). The cut includes low-count patterns, not merely all-low:
\[
 \operatorname{rank}P_{\rm cut}
 \le \sum_{j\le\alpha p}\binom pj (C N^{2\beta})^{p-j}(N^2)^j
 \le (C+1)^p N^{ap}.
\]
Every normalized product Weyl basis vector is the vectorization of a unitary matrix \(X=W_{u_1}\otimes\cdots\otimes W_{u_p}\), divided by \(\sqrt{N^p}\) in ordinary Euclidean vectorization. Its squared overlap with the paired hook subspace is
\[
 \langle X,J_{\lambda,\mu}X\rangle_{2,N^p}
 =N^{-p}\|\Pi_\lambda X\Pi_\mu\|_F^2
 \le N^{-p}\min\{d_\lambda,d_\mu\}
\]
since multiplication and projection preserve norm bounds and the product has rank no greater than either projected rank. This uses the maximally entangled nature of each product Weyl vector, not an assumed random orientation. Summing over the cut basis yields
\[
 \operatorname{Tr}(J_{\lambda,\mu}P_{\rm cut})
 \le e^{C'_B N}N^{-(1-a)p}.
\]
Consequently, uniformly \(cN\le p\le BN\) for fixed \(c>0\),
\[
 \begin{split}
 &\big|\operatorname{Tr}(J_{\lambda,\mu}Q_p)
 -\operatorname{Tr}(J_{\lambda,\mu}R_{\rm hi}Q_p R_{\rm hi})\big|\\
 &\qquad\le2\|J_{\lambda,\mu}P_{\rm cut}\|_1
 \le2\sqrt{d_\lambda d_\mu}\sqrt{\operatorname{Tr}(J_{\lambda,\mu}P_{\rm cut})}
 \le e^{-c_1 N\log N}.
 \end{split}
\]
For the first inequality expand the operator difference \(Q_p-R_{\rm hi}Q_pR_{\rm hi}=P_{\rm cut}Q_p+R_{\rm hi}Q_pP_{\rm cut}\), cyclicity, and use the trace-norm/operator-norm product bound. No commutation between Young projections and the aperture needed.

## 3. High-count affine graph contraction at macroscopic tensor order

For each split vector color \(\mathbf s\in(\mathbb Z/N)^p\), its full projection is \(P_{\mathbf s}=\bigotimes_i P_{s_i}\); it commutes with \(R_{\rm hi}\). Decompose retained input \(R_{\rm hi}P_{\mathbf s}\) into orthogonal exact patterns of high vs low physical Weyl factors (there are at most \(2^p\)). Each pattern has \(>\alpha p\) high factors, and \(Q_p=Q^{\otimes p}\) between vector colors is an exact tensor product of one-particle affine blocks. TRACE-1188(A) bounds every high-input one-particle block by \(N^{-\kappa}\) for sufficiently large \(N\), uniform in color; other blocks contractions. Projection of the output to \(R_{\rm hi}\) is a contraction. Hence for arbitrary vector colors
\[
 \|P_{\mathbf t}R_{\rm hi}Q_pR_{\rm hi}P_{\mathbf s}\|
 \le 2^pN^{-\kappa\alpha p}\le N^{-c_2 p}
\]
for some \(c_2>0\) and all sufficiently large \(N\). The exponentially growing tensor count is absorbed by the logarithmic exponent; no growing-lag semiclassical estimate or fixed-tensor-order constant is extrapolated. For any affine vector permutation graph \(\mathbf t=A\mathbf s+\mathbf b\), \(A\) invertible mod \(N\), the sum over \(\mathbf s\) of these blocks has the same norm bound by orthogonal inputs/outputs.

These estimates also hold for each one-particle factor \(D_\phi Q\), i.e. a split-state diagonal phase adjoint operator applied AFTER \(Q\), with independent or common phases across factors: it preserves full output affine colors, so the input-high estimate applies before the output-side projection, no commutation with the high aperture needed. If the convention instead uses \(Q D_\phi\) (phase applied BEFORE \(Q\)), decompose retained OUTPUT patterns by high factors and use the high-output analogue of the native polynomial affine block theorem (TRACE-1188 appended high-output estimate). This avoids assuming a state-phase operator preserves high physical Weyl labels. The overlap estimate of §2 depends only on the Young projections and Weyl basis, not on the phase mark. This does not transfer a primitive-marker projection into a state-phase projection.

## 4. Exact applicability to the canonical unmatched residual

In the actual raw triangular representation of TRACE-1210 a monomial \(x^pT^rT'^s\) contributes only to clock \(p\) directly (if \(r+s\le N\)) and to clock \(p+N-r-s\) after reflection (if \(r+s<N\)). Both clocks are \(\ge p\) and \(\le N+p\). The canonical weight vanishes outside \((5N/4,7N/4)\), including endpoints. Thus raw coefficients of \(p\le N/4\) and \(p\ge7N/4\) make zero contribution, independent of their size. All remaining physical coefficients are paired-hook combinations from §1 precisely in the macroscopic range of §2. Their triangular Euler derivative weights are at most \(N^2\) (direct \(rs\), reflected \((N-r)(N-s)\)), and the number of contributing original monomials is polynomial in \(N\). Therefore replacing every physical raw coefficient entering the normalized canonical functional by its high-count tensor compressed expression changes the full \(V_N\) by at most \(e^{-c_3 N\log N}\). Subtracting the independently evaluated exact represented W6 primitive-matched value gives the same coefficientwise-accurate representation of the unmatched residual. No assertion that each primitive-marker diagonal sector separately equals a tensor phase projection is required.

**Remaining obstacle.** The compressed Young-projector trace is not restricted to one affine graph. Separate permutations of the plus and minus tensor factors in Young projections impose linear cycle-sum constraints rather than one vector permutation of displacement colors. For permutation pair \((\sigma,\tau)\), the Weyl matrix coefficient is a product of ordinary traces over cycles of \(\sigma\tau^{-1}\), hence if nonzero has absolute value \(N^{c(\sigma\tau^{-1})-p}\) with corresponding cycle-sum closure conditions. Its color support can contain \(N^{p-c(\sigma\tau^{-1})}\) different permutation-graph offsets. For generic permutations \(c(\sigma\tau^{-1})=o(p)\); simply multiplying this count by \(N^{-c_2p}\) does not prove cancellation. The low-rank Young projector has rank only \(e^{O(N)}\), but an absolute decomposition into these color graph masks can lose that advantage. Thus this bridge brings genuine polynomial/exponential native affine contraction into macroscopic raw coefficient tensors, yet does not sum the many incompatible color-graph phases. One must control the Young-projector/graph overlaps with their signs or another global mechanism to conclude that the unmatched residual tends to zero.
