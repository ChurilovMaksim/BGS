# A simultaneous all-degree logarithmic digit Lie frame from the Haar logarithm and finite trace sparsification

**Registry:** BGS-TRACE-1605.


**Classification.** An unconditional theorem for additive collective Lie observations of the true finite Weyl matrices. It is not a theorem that the native kick exposes these observations. The matrices are deterministic, the normalized gap and cardinality constants are absolute even as the degree increases, the number of short cat digits per direction is logarithmic, and the same panel works for every degree up to the specified cutoff. No Haar or iid assumption about the physical system is made.

Let \(N=41^n\), \(V=(\mathbb Z/N)^2\); \(T_w\) are the symmetric modular-half Weyl matrices. For \(s\ge1\) set \(\mathcal K_s=\operatorname{End}((\mathbb C^N)^{\otimes s})\) with normalized HS norm, \(J_H^{(s)}=\sum_{i=1}^{s}H^{[i]}\), and \(\mathcal L_H^{(s)}X=[J_H^{(s)},X]\). Let \(C_s\) be the subspace fixed by every conjugation \(X\mapsto U^{\otimes s}X(U^{\otimes s})^*\); equivalently, the span of the place permutations by ordinary Schur--Weyl duality (no independence when \(s>N\) is required).

**Theorem.** For every integer \(r\ge1\) there is one deterministically selectable symmetric set \(D_{N,r}\subset V\setminus\{0\}\) of at most \(\min(N^2-1,C r^3\log(2N))\) distinct labels such that simultaneously for all \(1\le s\le r\),
\[
 \frac1{|D_{N,r}|}\sum_{w\in D_{N,r}}\|\mathcal L_{T_w}^{(s)}X\|_2^2
       \ \ge\ \frac1{32}\|X-P_{C_s}X\|_2^2. \tag{1}
\]
Every label has an integer representative obtained exactly from \(O(\log N)\) cat terms \(dA^j e_i,\ |d|\le5,\ |j|\le\log_\lambda N+O(1)\), with total size \(O(N)\). For fixed \(r\ge2\), the logarithmic order in \(N\) cannot be improved even if the estimate is required only on its high (nontrivial, non-adjoint) components. We do not assert optimal dependence on \(r\).

### 1. A representation-uniform bound for the full Lie average

First consider the uniform average over **all** \(N^2\) Weyl labels. Because \(T_w/\sqrt N\) is an orthonormal complex basis for the ordinary matrix inner product \(\operatorname{Tr}(B^*A)\), and a Hermitian trace-orthonormal real basis \(H_0=I/\sqrt N,H_1,\ldots,H_{N^2-1}\) is also a complex basis,
\[
 N^{-2}\sum_w\|\mathcal L_{T_w}^{(s)}X\|^2
       =N^{-1}\sum_{\alpha=1}^{N^2-1}\|\mathcal L_{H_\alpha}^{(s)}X\|^2. \tag{2}
\]
The scalar generator vanishes. All HS norms of \(X\) below use the original normalized tensor-space metric.

Take an auxiliary Haar unitary \(U\), its measurable equivariant spectral logarithm \(U=e^{iH}\), \(\|H\|_{\rm op}\le\pi\), and \(H'=H-\operatorname{Tr}(H)I/N\). Its law is conjugation invariant; the real second-moment operator of its Hermitian traceless coordinates is scalar, of trace \(\mathbb E\operatorname{Tr}((H')^2)\le N\pi^2\). For completeness, if any nonzero real subspace of traceless Hermitians is invariant under every unitary conjugation then it contains a non-scalar diagonal matrix; subtracting a transposition of unequal entries gives a diagonal difference. Permutations give all such differences, and real and imaginary two-coordinate rotations of them give every off-diagonal Hermitian basis element. Thus the representation on this real space is irreducible; a real symmetric commuting second-moment operator has invariant eigenspaces and so is scalar. This argument does not assume the law of the eigenvalues is Gaussian or that the logarithm is continuous everywhere.

The exact group displacement satisfies
\[
 \|U^{\otimes s}X(U^{\otimes s})^*-X\|_2\le\|\mathcal L_H^{(s)}X\|_2=\|\mathcal L_{H'}^{(s)}X\|_2,
\]
by integrating the unitary one-parameter group. Its Haar-averaged square is \(2\|X-P_{C_s}X\|_2^2\), since Haar averaging is the orthogonal projection. The scalar covariance and (2) give
\[
 N^{-2}\sum_w\|\mathcal L_{T_w}^{(s)}X\|_2^2
 \ge \frac{2(1-N^{-2})}{\pi^2}\|X-P_{C_s}X\|_2^2
 \ge \frac18\|X-P_{C_s}X\|_2^2. \tag{3}
\]
This bound needs no highest-weight classification and is independent of \(s\).

### 2. One sparse uniform measure for all degrees, without repeated labels

On \(\bigoplus_{s=1}^r C_s^\perp\) let
\[
  B_w=\bigoplus_{s=1}^r(\mathcal L_{T_w}^{(s)})^*\mathcal L_{T_w}^{(s)},\qquad 0\le B_w\le R I,\quad R=4r^2.
\]
The subspaces reduce these positive operators: the permutation directions are annihilated, hence their orthogonal complement is invariant. The dimension \(d\) is bounded by \(\sum_{s=1}^r N^{2s}\le2N^{2r}\). Since \(T_{-w}=T_w^*\), the normality of \(J_{T_w}^{(s)}\) gives \(B_w=B_{-w}\): sums of the commuting tensor-slot normal matrices are normal, and the commutator with a normal operator is itself normal in HS. The single zero label contributes zero. The uniform mean on the \((N^2-1)/2\) nonzero sign pairs thus satisfies \(\mathbb E B_w\succeq I/8\) by (3).

For \(m\) independent uniformly sampled sign pairs put \(S_m=\sum_{j=1}^m B_j\). Convexity of the scalar exponential on \([0,R]\) gives \(e^{-B_j/R}\preceq I-(1-e^{-1})B_j/R\), so its expectation is at most \((1-\eta)I\) for \(\eta=(1-e^{-1})/(8R)\). For independent draws the classical [Golden--Thompson trace inequality, Thompson (1965)](https://doi.org/10.1063/1.1704727) and conditional averaging give
\[
  \mathbb E\operatorname{Tr}e^{-S_m/R}
  \le (1-\eta)\,\mathbb E\operatorname{Tr}e^{-S_{m-1}/R}
  \le d e^{-\eta m}. \tag{4}
\]
No false operator inequality \(e^{H+K}\preceq e^H e^K\) is used.

The same trace bound applies to \(m\) samples **without** replacement when \(m\) does not exceed the population. Here is the full coupling. First draw \(m\) distinct population members \(Y_1,\ldots,Y_m\) uniformly in order. Independently sample the coincidence partition of \(m\) iid uniform draws from the population. If its ordered blocks have sizes \(n_1,\ldots,n_\ell\), assign the blocks to \(\ell\) distinct uniform positions \(j_1,\ldots,j_\ell\) in \(\{1,\ldots,m\}\). Assign \(Y_{j_b}\) to every occurrence in block \(b\). Unconditionally this is an iid sequence: conditional on the coincidence pattern, its distinct assigned values are uniform in order without replacement. Conditional on the original \(Y\)'s and the partition, the expectation of the sum of the assigned matrices is \(\sum_iY_i\), since \(\sum_b n_b=m\). Convexity of \(S\mapsto\operatorname{Tr}e^{-S/R}\) and Jensen give an expectation on distinct samples no greater than the iid expectation (4). The trace convexity follows, for example, by differentiating twice along a Hermitian line: the second derivative is an integral of nonnegative terms \(\operatorname{Tr}(K e^{tH}K e^{(1-t)H})\), each the squared HS norm of \(e^{tH/2}K e^{(1-t)H/2}\).

Choose \(m=\lceil32R\log(4N^{2r})\rceil\). If it exceeds the number of pairs, take every pair and use (3). Otherwise some uniform distinct sample has \(\operatorname{Tr}e^{-S_m/R}\le d e^{-\eta m}\). From \(e^{-\lambda_{\min}(S_m)/R}\le\operatorname{Tr}e^{-S_m/R}\) infer
\[
 \lambda_{\min}(S_m)/m\ \ge\ R\eta-R\log(d)/m
 \ \ge\ (1-e^{-1})/8-1/32\ >\ 1/32 .
\]
Returning both signs gives a symmetric set of \(2m=O(r^3\log(2N))\) entries whose uniform mean is exactly \(S_m/m\). The construction can be made unambiguously deterministic by selecting the lexicographically first size-\(m\) subset whose averaged direct-sum defect is at least \(1/32\); the existence proof just given guarantees termination. This is a finite comparison over algebraic matrices (compute the invariant space as the joint kernel of all Weyl Lie defects, which is \(C_s\) by (3), or from permutation tensors); no efficient search complexity is claimed.

### 3. Digit cost, lower bound and physical scope

For \(A=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), the identity \(A^j+A^{-j}=c_j I\) has \(c_j=\lambda^j+\lambda^{-j}\); the coin sequence \(1,6,34,198,\ldots\) grows with ratio at most six. Greedy expansion of the absolute centered coordinates of *any* residue uses digits at most five; restore signs and substitute paired cat powers at each date. Geometric summation bounds the total unreduced norm by \(O(N)\) and the clock date by \(\log_\lambda N+O(1)\).

For completeness, the lower bound is not a parameter count. For any proposed \(k\)-label panel, \(q^k<N^2\) implies by cubical pigeonhole that some \(a\ne0\) has \(\|[w,a]/N\|_{\mathbb R/\mathbb Z}<1/q\) on the entire panel. In degree two set \(Y=T_a\otimes T_a^*\) and remove its permutation projection. The remainder \(X\) has squared norm \(1-1/(N^2-1)\) since in the neutral Weyl basis the permutations span the origin delta and the constant on the punctured group. Total-zero is Weyl-conjugation fixed and no adjoint copy has nonzero Weyl-fixed traceless matrices; hence \(X\) is high. For \(w\ne0\) the two commutator summands for \(Y\) are orthogonal Weyl tensors, each of scalar modulus \(2|\sin(\pi[w,a]/N)|\). Thus the squared defect of \(X\) is at most \(8\pi^2/q^2\) for every \(w\). The isometry \(X\mapsto X\otimes I^{\otimes(s-2)}\) for \(s\ge2\) is an exact collective intertwiner, so the same high-sector test embeds in each higher degree and has the same normalized defect. For a fixed gap choose \(q\) sufficiently large and obtain \(k\ge2\log N/\log q\) even with arbitrary probability weights.

**Limits and distinct uses.** No degree-independent alphabet, uniformity in all \(s\) for a single fixed panel, fixed nine-digit representation, or physical Lie extraction is asserted. The separate two-copy small-bias theorem gives a light scalar Fourier certificate in that degree; the present stronger simultaneous theorem uses the full matrix spectral certificate. In particular neither theorem estimates the remaining largest singular value of the native high-sector hard Green operator.


# Alternative optimal-cardinality degree-two construction

# An optimal logarithmic, digit-realizable, uniform Lie frame in balanced degree two

**Scope.** This is a deterministic statement about additive two-copy Lie observations. It gives a dimension-independent normalized gap on the entire non-permutation complement for only \(O(\log N)\) distinct matrices; that order of cardinality is necessary even if one tests only the high sector. Unlike the preceding nine-summand short-clock panel, a listed vector uses up to \(O(\log N)\) bounded digits, not a bounded number. Every date is logarithmic and the total size of the unreduced lift on a generator is \(O(N)\). These broad labels have *not* been extracted from the genuine physical kick or from actual long-tail loops. This is not a spectral-statistics statement. The construction works in ordinary native residues, not in an auxiliary extension.

## 1. Statement

Let \(N=41^n,n\ge1\), \(V=(\mathbb Z/N)^2\); use the symplectic pairing \([v,a]\), \(e(x)=e^{2\pi i x}\), and the symmetric modular-half Weyl matrices \(T_v\). On normalized Hilbert--Schmidt matrices \(X\in\operatorname{End}((\mathbb C^N)^{\otimes2})\) put \(J_v=T_v\otimes I+I\otimes T_v\). Let \(A=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\). There is a deterministically selectable symmetric family \(D_N\subset V\setminus\{0\}\) of cardinality at most \(C\log(2N)\) with
\[
 |D_N|^{-1}\sum_{w\in D_N}\|[J_w,X]\|_2^2\ge c\|X\|_2^2,
 \qquad X\perp\operatorname{span}\{I,\mathrm{Swap}\},
 \tag{1}
\]
where \(C,c>0\) are absolute. Each member has an exact centered integer representative expressible as a sum of at most \(4\log_\lambda(2N)+O(1)\) terms of the form \(dA^{j}e_i\), \(0<|d|\le5\), \(|j|\le\log_\lambda N+O(1)\), with sum of the sup norms of the terms \(O(N)\).

Conversely any family of distinct *arbitrary* Weyl directions with any probability weights and a fixed gap \(c_0>0\) in (1), even just on the orthogonal complement of the trivial and all adjoint isotypes, satisfies \(|D_N|\ge c'(c_0)\log N\). Dates, arithmetic distribution and cardinality lower bound are separate issues; the nine-term hypothesis of the previous result is not retained here.

## 2. A deterministically selectable small-bias panel and its exact cat digits

Fix \(\varepsilon=1/32\). There is a symmetric \(W\subset V^*=V\setminus\{0\}\), \(|W|\le C\log(2N)\), such that for every \(0\ne t\in V\),
\[
 \left||W|^{-1}\sum_{w\in W}e([w,t]/N)\right|\le\varepsilon .\tag{2}
\]
For a self-contained deterministic construction write \(P=N^2,\ \theta=\varepsilon/4, K=\lceil8\varepsilon^{-2}\log(2P)\rceil\). If \(P<5K/\theta^2\), take all of \(V^*\); its nontrivial bias is \(1/(P-1)\le1/32\), and its size is still \(O(\log(2N))\) under this branch. Otherwise choose \(w_1,\ldots,w_K\), excluding zero and both signs of all previous selections, greedily minimizing
\[
 H_j=\sum_{t\ne0}\sum_{s=\pm1}\prod_{i\le j}(1+s\theta\cos(2\pi[w_i,t]/N)).
\]
Any fixed residue order breaks ties; all scores are real algebraic. Each term is positive. Averaging the next candidate over all \(P\) elements gives \(H_j\) exactly by nontrivial character orthogonality; averaging only over the remaining \(P-2j-1\) elements increases this bound by at most \(P/(P-2j-1)\). Thus \(\log H_K\le\log(2P)+2K^2/P\), since \(-\log(1-y)\le2y\) on \(0\le y\le1/2\). For any single product use \(\log(1+y)\ge y-y^2\) for \(|y|\le1/2\). It follows that
\[
 K^{-1}\left|\sum_{i=1}^K\cos(2\pi[w_i,t]/N)\right|
 \le \log(2P)/(K\theta)+2K/(P\theta)+\theta\le\varepsilon .
\]
Take \(W=\{\pm w_i\}\); imaginary parts vanish. This construction needs only ordinary finite sums, no distribution hypothesis or unspecified physical randomization. Faster ways of finding and checking (2) do not change the theorem. Set \(D_N=W\cup2W\); doubling is injective and \(|W|\le |D_N|\le2|W|\).

In fact **all** residues have the claimed digit realization. Let \(c_j=\operatorname{tr}A^j=\lambda^j+\lambda^{-j}\); Cayley--Hamilton gives \(A^j+A^{-j}=c_j I\). The increasing coin sequence \(1,c_1=6,c_2=34,c_3=198,\ldots\) satisfies \(c_{j+1}=6c_j-c_{j-1}<6c_j\). Greedy division of the absolute value of either centered coordinate therefore uses digits \(0,\ldots,5\) (the final units digit is also at most five). Restore its sign, replace every \(c_j e_i\) by \(A^j e_i+A^{-j}e_i\), and keep the units digit only once. The largest used \(j\) satisfies \(\lambda^j\le c_j\le N/2\), and \(\sum_{|k|\le j}\|A^k\|_\infty=O(\lambda^j)\). This proves the claimed lift, including for the doubled generators *after centering them afresh*.

## 3. Nonzero total-label blocks

The orthonormal ordinary Weyl tensors \(T_a\otimes T_b\) have total label \(d=a+b\). Each \(\mathcal L_w=[J_w,\cdot]\) sends the \(d\)-block into \(d+w\), so squared costs add across total labels. For \(X\) in the \(d\)-block, exact conjugation gives
\[
 \|[T_w\otimes T_w,X]\|_2=|1-e([w,d]/N)|\,\|X\|_2 .
\]
Since \(2T_w\otimes T_w=J_w^2-J_{2w}\) and \(\|J_w\|_{op}\le2\), the left side is at most \(2\|\mathcal L_w X\|_2+\tfrac12\|\mathcal L_{2w}X\|_2\). When \(d\ne0\), its squared \(W\)-average is at least \(2(1-\varepsilon)\|X\|_2^2\) by (2). Also \(\sum_{w\in W}\|\mathcal L_{2w}X\|^2\le\sum_{z\in D_N}\|\mathcal L_zX\|^2\), with no multiplicity because \(N\) is odd. Cauchy and \(|D_N|\le2|W|\) give (1) on every nonzero total block.

## 4. Neutral weighted graph: average over all safe detours

Write \(X=\sum_a f(a)T_a\otimes T_{-a}\) in total zero. The two invariants correspond to \(\mathbf1_{a=0}\) and the constant vector (the swap is \(N^{-1}\sum T_a\otimes T_{-a}\)). Orthogonality to both gives \(f(0)=0\), \(\sum_{a\ne0}f(a)=0\). The exact commutator coefficient on \(T_{a+w}\otimes T_{-a}\) equals the Weyl commutator coefficient for \(w,a\) times \(f(a)-f(a+w)\): in the second tensor summand the partner coefficient for \(w,-a-w\) is its negative in the symmetric modular-half convention. Hence
\[
 \|\mathcal L_wX\|_2^2=4\sum_a \sin^2(\pi[w,a]/N)|f(a+w)-f(a)|^2.\tag{3}
\]
There is no positive weight incident on zero.

First, the usual Fourier identity and (2) give full-group sum variance at most \([2(1-\varepsilon)|W|]^{-1}\sum_{a\in V,\,v\in W}|g(a+v)-g(a)|^2\), where \(a\) ranges over all \(V\). On the punctured group use the same normalized bound up to an absolute factor: choose \(t_0\in W\), extend \(g(0)=f(t_0)\), \(g(a)=f(a)\) otherwise. Its full variance is at least \(\sum_{a\ne0}|f(a)|^2\). The zero-incident costs sum to \(2\sum_{t\in W}|f(t)-f(t_0)|^2\). For each \(t\ne-t_0\) take \(t_0\to t_0+t\to t\), omitting \(t=t_0\). The first directed edges across all \(t\) are pairwise distinct, and the second directed edges are pairwise distinct. For the sole exceptional \(t=-t_0\), use \(t_0\to t_0+u\to u\to u-t_0\to-t_0\), with \(u\in W\setminus\{\pm t_0\}\). All vertices are nonzero and the additional path has length four. Thus constant (not \(|W|\)) congestion and constant path length suffice for
\[
 \sum_{a\ne0}|f(a)|^2\le \frac{C}{|W|}\sum_{\substack{v\in W;\ a,a+v\ne0}} |f(a+v)-f(a)|^2.\tag{4}
\]

The crucial strengthening is positive **density** of safe detours. For \(K_4(x)=\tfrac14|1+e(x)+e(2x)+e(3x)|^2\) the sum of absolute nonconstant coefficients is three. For every fixed \(t\ne0\), the elements \(t,2t,3t\) are nonzero. Hence (2) gives \(\mathbb E_W K_4([w,t]/N)\le1+3\varepsilon\), whereas on \(\|x\|_{\mathbb R/\mathbb Z}\le1/40\) the four vectors have mid-arc angular deviation \(\le3\pi/40<\pi/10\), giving \(K_4(x)\ge4\cos^2(\pi/10)\). For *every* triple of nonzero labels \(a,b,v\) simultaneously, at least \(\alpha |W|\) choices \(w\) satisfy
\[
 \min_{t\in\{a,b,v\}}\|[w,t]/N\|\ge1/40,\qquad
 \alpha=1-3(1+3\varepsilon)/(4\cos^2(\pi/10))>0.
\]
This is a deterministic counting statement on the same panel, using the union bound.

For each legal edge \(a\to b=a+v\), \(v\in W\), retain it if \(\|[v,a]/N\|\ge1/80\). Otherwise average *uniformly* over its at least \(\alpha |W|\) detours
\[
 a\longrightarrow a+w\longrightarrow b+w\longrightarrow b.
\]
All three steps lie in \(W\), and all three sine-squared weights in (3) are at least \(\sin^2(\pi/80)\), the middle one by \(\|[v,a+w]/N\|\ge\|[v,w]/N\|-\|[v,a]/N\|\). Thus no detour visits zero. A fixed directed target edge \((c,c+z)\) can arise at the first position for at most \(|W|\) choices of \(v\), each with probability at most \(1/(\alpha|W|)\), since \(a=c,w=z\). At the final position, \(b=c+z,w=-z\) and again there are at most \(|W|\) choices of \(v\). In the middle one must have \(v=z,a=c-w\), hence at most \(|W|\) choices of \(w\) with the same probability cap. Including direct edges gives total congestion at most \(1+3/\alpha\), independent of \(N\). Cauchy on each length-three path, followed by (3) and (4), proves \(\sum_a|f(a)|^2\le C|W|^{-1}\sum_{w\in W}\|\mathcal L_wX\|_2^2\). This proves (1).

## 5. Cardinality lower bound even on the genuine high sector

If \(|D|=k\) and \(q^k<N^2\) for some integer \(q\ge2\), pigeonholing the \(N^2\) residue points by the \(k\) phase coordinates \(([w,t]/N\bmod 1)_{w\in D}\) into \(q^k\) equal half-open cubes gives \(a\ne0\) with all \(\|[w,a]/N\|<1/q\). Put \(Y=T_a\otimes T_{-a}\) and \(X=Y-P_{\rm perm}Y\). It has squared norm \(1-1/(N^2-1)\): the neutral permutation span is the orthogonal direct sum of the origin delta and the constant on the punctured group. It has *no* adjoint isotype component. Indeed each copy of the adjoint irreducible restricted to the collective finite Weyl conjugations has no common fixed vector, since a traceless matrix commuting with all Weyls is zero. The total-zero block is exactly their fixed space. Thus removing the trivial isotype from \(Y\) places \(X\) in the high sector. Permutation directions commute with \(J_w\). Formula (3) applied to \(Y\), whose coefficient is a single delta, yields \(\|\mathcal L_wX\|^2=8\sin^2(\pi[w,a]/N)\le 8\pi^2/q^2\) for \(w\ne0\); for \(w=0\) both sides are zero. This defeats any probability-weighted gap \(c_0\) if \(q\) is chosen sufficiently large in terms of \(c_0\), uniformly in \(N\). Consequently \(q^k\ge N^2\), proving \(k\ge2\log N/\log q\). This lower bound says nothing about the time to obtain one direction from physical dynamics.
