# Signed occupation sectors from grouped phase averaging

**Scope.** These bounds concern exact deterministic sectors of the original path pair sum, or its explicitly damped variant. Averaging the auxiliary phases is an identity selecting those sectors, not a randomization assumption on the physical operator. The outside sector and the CUE constant remain unestimated.

Take any unitary \(U\) of dimension \(N\). Choose disjoint visible groups \(G_j\) of sizes \(b_j\), and leave the complement \(T\) unaveraged. Allow fixed arbitrary row phases on \(T\); for the physical sector set them to one. Let \(D\) multiply the rows of group \(G_j\) by a common phase with independent circular laws and probability densities bounded by \(L_j\) with respect to normalized Haar. Put \(W=DU\). If \(T\) is empty set \(a=1\). Otherwise assume \(\|U_{TT}\|\le d<1\) and set \(a=(1-d)/2\). Set \(A_1=\sum_j L_j b_j\) and \(B_2=\sum_j b_j^2\). Then for integer \(M\ge1\),
\[
 \sum_{m=1}^M\mathbf E|\operatorname{Tr}W^m|^2
 \le\frac{\pi^2}8
 \left[\frac{2M B_2}a+\left(\frac{A_1}{aN}-1\right)N^2\right].
 \tag{1}
\]
Haar laws impose equality of the total visits on each visible group. If \(T=\varnothing\), (1) then reduces to \(\pi^2 M\sum_j b_j^2/4\). It includes \(M=2N\) and a pairing of all coordinates (plus one singleton in odd dimension), with bound \(\pi^2N^2\). If the visible groups are singletons and the unaveraged block has \(\|U_{TT}\|<1/2\), (1) gives at most \(7\pi^2N^2/8\) at \(M=2N\). In either Haar case the interior equal-edge contribution is \(B_{N,m}\); the interior different-edge contribution is exactly \(V_m-B_{N,m}\), where \(V_m=\mathbf E|\operatorname{Tr}W^m|^2\ge0\). Thus the signed cancellation inside the selected sector has a nonnegative remainder with summable \(O(N^2)\) mass over this band; this is not a bound for omitted path pairs.

## Proof of the hybrid bound

For an arc of normalized length \(\ell\), write \(X\) for the phase count and \(X_j=\operatorname{Tr}(P_{G_j}{\bf1}_I(W))\). Each \(X_j\) is nonnegative. At fixed other phases the Haar average of \(X_j\) is \(b_j\ell\). Indeed, for \(v\in G_j\) every positive power entry \((W^h)_{vv}\) contains a positive group-phase power, since its first row is \(v\), and negative powers are given by conjugation. Thus the Haar averaged spectral measure at \(v\) has all nonzero Fourier coefficients zero, and is Haar. The nonuniform law then has conditional expectation of \(X_j\) at most \(L_j b_j\ell\).

Every eigenvector \(\psi\) of \(W\) has visible mass at least \(a\|\psi\|^2\). For nonzero \(P_T\psi\) write its unit direction \(v\) and \(b=|\langle v,W_{TT}v\rangle|\le d\). Unitarity gives \(\|W_{TS}^*v\|^2=1-\|W_{TT}^*v\|^2\le1-b^2\), with \(S=T^c\). The eigenvector equation yields \((1-b)\|P_T\psi\|\le\sqrt{1-b^2}\|P_S\psi\|\); hence \(\|P_S\psi\|^2\ge(1-b)\|\psi\|^2/2\). Summing over the eigenvectors in the arc gives \(aX\le\sum_j X_j\), including multiplicities.

Independently resample the phase of a single group \(j\) and let \(X'_j\) be the new count. Changing one diagonal row phase makes the spectra interlace on the cyclic subspace of that coordinate; on its orthogonal complement the eigenvalues are unchanged. One elementary proof expands the rank-one determinant ratio: for nontrivial phase change the equation for moved eigenphases has the form of a positive-weight sum of cotangents of half-angle differences equalling a fixed real constant. That sum decreases from positive to negative infinity on each consecutive spectral gap. Thus any half-open arc count changes by at most one for one row; iterating over a group gives \(X\le X'_j+b_j\). With the old and new phase conditionally independent and averaging also over the uniform arc center \(u\),
\[
 a\mathbf E X^2\le\sum_j\mathbf E X_jX'_j+\sum_j b_j\mathbf E X_j
 \le N\ell^2\sum_j L_j b_j+\ell\sum_j b_j^2.
\]
Here \(\mathbf E_u X'_j=N\ell\) and \(\mathbf E_u X_j=b_j\ell\) for every realized spectrum, with no stationary ensemble assumption. The phase-density factor is used only on the mixed resampling term, not on the separate linear correction. Subtract the squared mean. Parseval for the center of the arc gives the exact variance
\[
 2\sum_{m\ge1}\left(\frac{\sin(\pi m\ell)}{\pi m}\right)^2
 \mathbf E|\operatorname{Tr}W^m|^2 .
\]
For \(\ell=1/(2M)\), the coefficient for \(1\le m\le M\) has modulus at least \(2\ell/\pi\); rearrangement proves (1).

The small compression exists at positive density whenever \(\max_v|U_{vv}|\le1/20\): the zero-diagonal contraction \(H=(U-\operatorname{diag}U)/(1+\delta)\), \(\delta=\max_v|U_{vv}|\), gives four zero-diagonal Hermitian contractions \(\pm\Re H,\pm\Im H\). Apply [Ravichandran–Srivastava, Theorem 1](https://arxiv.org/abs/1706.03737) with four matrices and tolerance \(1/5\). Some common block \(T\) has \(|T|\ge N/1800\), both Hermitian parts compress to norm at most \(1/5\), and \(\|U_{TT}\|\le \delta+2(1+\delta)/5<1/2\). This verifies both the density and the fixed band constant.

## Exact once-counted unions of deterministic sectors

Suppose a finite list of certified visible-group partitions selects sectors \(E_i\) via their group-visit equalities, with individual band bounds \(C_i\) from (1). For a nonempty index set \(I\), impose every equality from each partition in \(I\). This intersection is an exact auxiliary average using one independent Haar diagonal phase mask per partition, and has nonnegative coefficients in time \(V_m(I)\). After conditioning on all masks except any \(i\in I\), the deterministic background is changed only by fixed row phases. Every compression norm relevant to that partition is therefore identical. Its proof of (1) applies to the conditional average, and
\[
  \sum_{m\le M} V_m(I)\le\min_{i\in I} C_i.
\]
Exact inclusion--exclusion counts each physical pair in \(\bigcup_i E_i\) only once. If \(V_m^\cup\) is the corresponding original signed sum, then
\[
 \sum_{m\le M}|V_m^\cup|\le\sum_{\varnothing
e I}\min_{i\in I}C_i.
\]
This stays \(O(N^2)\) for any fixed number of certified sectors with \(C_i=O(N^2)\). The union need not have a nonnegative remainder. For an exact example use time \(m=2\) and the orthogonal matrix
\[
 U=2550^{-1}
 \begin{pmatrix}1618&-1900&-524\\1460&700&1970\\-1324&-1550&1532\end{pmatrix}.
\]
Select respectively equality of the visits to the first coordinate, and equality of the total visits to the first two. Each rule is equivalent to a two-block partition of all coordinates. After multiplying by \(2550^4\), the two individual sums are \(34855596671056\) and \(33735681967056\), and their intersection is \(82603201279056\). Their once-counted union is consequently \(-14011922640944/2550^4\). The replay independently computes these integers from all rooted paths. The bound makes no assertion for a growing list with uniform constants, or for the uncontrolled complement.

## All-pairs damping and the fixed-map limitation

With all groups singleton, take independent Poisson kernels of parameter \(0<r<1\), so \(L_j=(1+r)/(1-r)\). The exact Fourier selector multiplies each path pair by \(r^{\|v(x)-v(y)\|_1}\) for its visit vectors \(v\). Denote the signed result by \(K_m(r)\). Each positive-degree monomial of \(\operatorname{Tr}W^m\) has total degree \(m\), giving \(\mathbf E\operatorname{Tr}W^m=r^m\operatorname{Tr}U^m\). Jensen and (1) yield
\[
 r^{2m}|\operatorname{Tr}U^m|^2\le K_m(r),\qquad
 \sum_{m\le M}K_m(r)\le\frac{\pi^2}8\left[2NM+\frac{2r}{1-r}N^2\right].
\]
There is an exact positive-coefficient expansion. Encode \(v\) by the set \(E(v)=\{(j,l):1\le l\le v_j\}\). Then \(2|E(v)\cap E(w)|=2m-\|v-w\|_1\). Expanding the binomial theorem in this intersection gives
\[
 K_m(r)=\sum_{q=0}^{m}r^{2(m-q)}(1-r^2)^q
       \sum_{|B|=q}\left|\sum_{x:\,B\subseteq E(v(x))}a(x)\right|^2.
\]
At \(r=1\) this equals the unchanged trace squared, but keeping \(r^{2m}\) bounded below on the Heisenberg band needs \(1-r=O(1/N)\). The upper bound then is not \(O(N^2)\). Positivity in the intersection expansion does not justify removing the damping.

**Audit scope.** The Haar and Poisson endpoint arguments are adapted from §§5.1–5.4 of the submitted 1 December 2026 edge-interference note (SHA-256 872d92c821a0ff8047218227a7f1dde90db02b076ea0cd167017ce9425fe94aa); (1) combines its cases into one bound for unequal visible groups, bounded phase densities, and a contractive unaveraged compression. See the [exact finite damping replay](../../computations/verification/replay_edge_occupation_addition_20261201.py). The analytic inequality and the paving dependency are separate from that replay.
