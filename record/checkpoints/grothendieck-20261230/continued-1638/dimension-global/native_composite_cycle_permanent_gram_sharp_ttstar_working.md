# Sharp averaged composite-cycle permanent Gram at Heisenberg vertex count (working proof)

**Actual scope.** Let V=U_N tensor conjugate(U_N), d=N², with the original actual all-odd U_N and literal tau. Fixed one-step flatness gives max |V_ab|≤C/sqrt(d). The proof in §§1–3 uses only unitarity and this true flatness; it does not pretend to distinguish all native phases from flat unitary comparators. It strengthens the aggregate bound of `native_composite_two_edge_injective_cluster_average_working.md` (SHA256 935642a629940072a821d8048e040687cc86e4d716bcccd6c9a2614e472d1424) for the concrete alternating-cycle successor assignment, by a sharp tensor second moment at L∼N, without any spread condition or endpoint-by-endpoint absolute bound. The final global signed sum of giant cycles is still not evaluated.

## 1. An exact unitary two-edge isotropic frame and independent permanent moments

Define T_{(a,b),c}=V_{a,c}V_{c,b}. Then T*T=I exactly (sum over a and b separately by unitarity). For independent uniform a,b in {1,...,d}, let r_{(a,b)} be the conjugated row of T, a column vector, and u=sqrt(d)r. Thus E uu*=I/d and ||u||²≤C_0 uniformly: indeed sum_c |V_ac|² |V_cb|²≤(C²/d)sum_c |V_cb|²=C²/d. These identities are exact for the finite physical V; the expectation is a combinatorial sum over endpoint labels, not a phase or spectral ensemble.

For h independent copies u_i, let G_u be their Gram. We prove

\[
 \mathbb E\operatorname{per}(G_u)^2\le C_A^h\qquad (1\le h\le A\sqrt d),\tag{1}
\]

for each fixed A. This is true uniformly for any bounded isotropic frame of the stated normalization. The ordinary complex-Gaussian moment identity is

\[
 \operatorname{per}(G_u)=\mathbb E_g\prod_{i=1}^h|\langle u_i,g\rangle|^2
\]

for g a standard complex Gaussian vector (E gg*=I); it follows by Gaussian pairings, including repeated coordinates. With independent standard Gaussians g,w, the square and then the independent u_i average give exactly

\[
 \mathbb E_u\operatorname{per}(G_u)^2
 =\mathbb E_{g,w} F(g,w)^h,
 \quad F(g,w)=\mathbb E_u |\langle u,g\rangle|^2|\langle u,w\rangle|^2
 =w^*M_gw,
 \quad M_g=\mathbb E_u |\langle u,g\rangle|^2uu^*.
\]

All quantities here are nonnegative, so interchanging the finite frame averages and Gaussian integrals is valid. We now bound its hth moment without independent phases of the entries.

Define the linear map Q_g:C^d→L²(mu) on the finite frame measure by Q_g w(u)=<u,g><u,w>, inner product linear in the second argument. Then M_g=Q_g*Q_g, and Q_g=sum_j g_j Q_j, Q_j w(u)=conj(u_j)<u,w>. Exactly

\[
 \left\|\sum_j Q_j^*Q_j\right\|=\|\mathbb E\|u\|^2 uu^*\|\le C_0/d.
\]

The other variance sum sum_j Q_j Q_j* has kernel <u,v>² on the frame measure, i.e. the Gram of u tensor u. Its norm is the norm of the corresponding frame covariance E[(uu*) tensor (uu*)], bounded by C_0/d since uu*≤C_0 I pointwise and E uu*=I/d. The range of Q_g is contained in the span of the at most d² quadratic coordinate functions. Thus both variance sums have norm ≤C_0/d and the common domain plus relevant output dimension is at most D=d+d².

For explicit completeness, the needed Gaussian matrix-series bound follows from an elementary moment recursion. For real standard independent normal gamma_j and Hermitian A_j, write X=sum gamma_j A_j, sigma²=||sum A_j²||. Gaussian integration by parts gives

\[
 \mathbb E\operatorname{Tr} X^{2p}=\sum_{j,k=0}^{2p-2}\mathbb E\operatorname{Tr}(A_jX^k A_j X^{2p-2-k}),
\]

where the j sum is over the series indices and k over the displayed integers. For each k, diagonalize X. Taking absolute values of its eigenvalue powers and using weighted arithmetic-geometric means, the sum of absolute contributions over the two matrix indices is ≤Tr(A_j² |X|^{2p-2}); this uses |(A_j)_{ab}|² symmetric in a,b. Hence the right side is at most (2p−1)sigma² E Tr |X|^{2p-2}. Recursing from Tr I=D gives E||X||^{2p}≤D(2p−1)!! sigma^{2p}. For Q_g take the self-adjoint dilation on domain plus output of Q_j and iQ_j, with factor 1/sqrt2 for the real and imaginary standard normals; the variance is exactly the block diagonal of the two variance sums above. Its operator norm is ||Q_g||. Choose integer p≥max(h,log D,1), of that order, and use monotonicity of Lp norms. It follows

\[
 \big\|\,\|M_g\|\,\big\|_{L^h(g)}\le C\frac{h+\log(2d)}d .\tag{2}
\]

Also Tr M_g≤C_0||g||²/d by isotropy, so its L^h norm is ≤C(1+h/d), from the elementary gamma distribution of ||g||² (or its exponential moment).

For fixed M_g≥0, diagonalize it; w*M_gw is a weighted sum of independent mean-one exponentials. Its conditional L^h norm is at most 2Tr M_g+C h ||M_g||: if norm>0, take the exponential moment at 1/(2||M_g||), use -log(1−x)≤2x for x∈[0,1/2], and integrate the resulting tail P(w*M_gw≥2Tr M_g+2||M_g|| t)≤e^-t. Norm-zero case is immediate. Taking L^h in g, Minkowski and (2) give

\[
 \|F\|_{L^h(g,w)}\le C\left[1+\frac hd+\frac{h(h+\log(2d))}d\right]\le C_A
\]

for h≤A sqrt(d). This proves (1), with a complete elementary Gaussian-moment derivation rather than an unproved high-order design assumption. Rescaling u=sqrt(d)r shows that for independent physical edge rows,

\[
 \mathbb E\operatorname{per}(G_r)^2\le C_A^h d^{-2h}.\tag{3}
\]

## 2. Alternating-cycle matching decomposition removes predecessor configuration cost

Take L independent uniform composite labels a_1,...,a_L and directed cycle edges e_i=(a_i,a_{i+1}), cyclic index. For L≥3 even, split these edges into the even and odd matchings; each matching uses disjoint endpoint-variable positions and therefore consists of independent uniform edge rows r. Cross-matching dependence is retained. For odd L≥3, remove one edge and split the remaining path into two matchings, using the removed row's deterministic norm²≤C/d as a third singleton. Cases L=1,2 may be bounded directly by flatness; the application is c sqrt(d)≤L≤A sqrt(d).

For two disjoint row lists I,J, the permanent of the combined Gram obeys

\[
 \operatorname{per}G_{I\cup J}\le\binom{|I|+|J|}{|I|}\operatorname{per}G_I\operatorname{per}G_J.
\]

Indeed per(G_I)/|I|! is exactly squared norm of the fully symmetrized tensor product of the rows. First symmetrize within I and J, then apply the full orthogonal symmetric projector (a contraction); this equals direct full symmetrization. Multiply by the full factorial. Apply again for the odd singleton. This argument retains full complex phases and requires no entrywise inequality between projected Grams.

Using the two matchings, Cauchy-Schwarz for their possibly dependent Gram permanents and (3) yields the sharp averaged bound

\[
 \boxed{\mathbb E_{a_1,...,a_L}\operatorname{per}\!left[(T T^*)_{e_i,e_j}\right]_{i,j=1}^L
 \le C_A^L d^{-L},\qquad 3\le L\le A\sqrt d.}\tag{4}
\]

All random labels in this equality are just uniform summation variables for the original graph assignments. In the actual alternating graph, require all a_i distinct; the Gram permanent is nonnegative, so its sum over these distinct tuples is at most the unrestricted sum, namely C_A^L. This is a true aggregate control even on arbitrarily clustered tuples and reuses the full isometry identity, not just individually bounded row configurations. The numerical exponent is sharp in its dimensional power: the diagonal permanent term itself is nonnegative and may have that order (e.g. flat unitary frames with equal norms).

## 3. Exact consequence for the alternating simple-cycle inner injection

For an actual alternating composite cycle of length 2L with fixed even labels a_i, let the odd labels c_i run injectively through an arbitrary available set J(a), in particular the complement of the even labels. Set

\[
 S(\mathbf a)=\sum_{c_i\in J(\mathbf a)\ {\rm distinct}}\prod_{i=1}^L V_{a_i c_i}V_{c_i a_{i+1}}.
\]

The exact symmetric-tensor Gram inequality of the cluster-average proof gives |S(a)|²≤binom(d,L) per(G_cycle(a)). The available set may depend on the complete predecessor tuple, since the Gram is taken on all columns before restricting the occupation-vector pairing. From (4),

\[
 \sum_{\mathbf a\ {\rm distinct}} |S(\mathbf a)|^2\le C_A^L\binom dL,
 \qquad \sum_{\mathbf a\ {\rm distinct}} |S(\mathbf a)|\le C_A^{L/2}\sqrt{(d)_L\binom dL}\le C_A^{L/2}d^L/\sqrt{L!} .\tag{5}
\]

At actual Heisenberg L∼N=√d, this is a gain N^{−L/2} exp(O(L)) relative to the d^L predecessor count, stronger than the finite-type cluster exponent in the earlier working result for this cycle. No spread, local collision entropy approximation, or independent endpoint configuration bound is used in (4). It is a sharp-dimension aggregate bound on the already signed inner injections in the genuine simple-cycle component.

## 4. Why this is not yet a full signed simple-cycle/J2 estimate

For a fixed unordered even support A, let |a> be the sorted squarefree tensor word, let J=A complement, and K=V^{tensor L} P_{sq,J} V^{tensor L}. It is a contraction and commutes all S_L permutations; the middle projector is onto distinct odd tuples from J. The signed sum over all cyclic successor assignments on A is sum_{pi an L-cycle}<a|K|pi a>. By elementary symmetric group character orthogonality the class indicator of L-cycles is (1/L) sum_{r=0}^{L-1} (−1)^r chi_{(L-r,1^r)}(pi) (the hook character value at an L-cycle by the standard Murnaghan–Nakayama rule). If P_lambda is the symmetry-type projection and f_lambda its symmetric-group dimension, the corresponding exact sum is

\[
 L^{-1}\sum_{r=0}^{L-1}(-1)^r (L!/f_\lambda)\langle a|K P_\lambda|a\rangle.
\]

Since |a> has distinct symbols, ||P_lambda a||²=f_lambda²/L!, so the absolute value of this whole cycle-class sum on fixed support is at most 2^(L−1)/L using the hook dimensions binom(L−1,r). This cancels the factorial endpoint-ordering count exactly, but the binom(d,L) distinct even supports are still enormous. The aggregate (5) controls a different L² norm of injection coefficients, and multiplying these two bounds would be unjustified. The native phases of the surviving hook traces across supports are not controlled.

For comparison even the entire distinct composite-cycle sum of any unitary has the direct algebraic moment-filter bound d·2^(2L): assign independent diagonal variables X=2e^{i theta}, theta density (1+cos theta)/(2π), so E X=1 and E X^k=0 for k≥2. The exact expectation of Tr[(D_X V)^(2L)] is the distinct-cycle sum (all repeated labels killed by their marginal moments); norm of D_X V is 2. This removes graph entropy, but the remaining exponential in Heisenberg time is not a useful microscopic polynomial bound. It is not a surrogate phase model for the original trace. Neither this coefficient extraction, the exact hook cancellation, nor (4) supplies the remaining order-one signed canonical pair value.

Thus the result is a genuine aggregate injection gain for the actual alternating-cycle component, not a proof of cancellation of its weighted full trace; no J2 or BGS claim follows. Its core estimates use elementary Gaussian integration by parts and symmetric tensors, whose steps are supplied above. The standard hook class identity is used only to state the exact limitation, not in the proof of (1)–(5).
