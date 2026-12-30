# Individual, simultaneous charge-band rigidity of the unheated physical map, and uniform microscopic Planck mass

Use \(p=41,N=p^n,T=5N/41\), the actual bare \(M\), physical \(U=e^{isA}M\), \(s=Nt\), and their conjugations \(Q_0,Q\) on Hilbert--Schmidt space. \(B\) denotes the actual same-level positive Planck Gram of b74c239b/055ff251. Angles here are in **radians**. None of the following comparisons changes the physical eigenvectors, refreshes the map, or discards small exceptional subspaces.

**General result.** Put \(u=N^2|t|\). Uniformly whenever
\[
 u(1+n)^{1/4}\log(2N)=o(N^{1/4}),                                      \tag{1}
\]
every one-body bare tooth retains *exactly* its own original multiplicity in its \(O(1/[N\log(2N)])\)-neighborhood, and these neighborhoods exhaust the spectrum. The identical simultaneous multiplicity statement holds on every tooth of the full unheated charge map \(Q\). Moreover, writing \(E_k,E_k^0\) for the corresponding full charge-band and bare-tooth projectors,
\[
 \max_{0\le k<T}|\operatorname{Tr}B(E_k-E_k^0)|=o(1),\qquad
 \max_{|I|=1/N}\operatorname{Tr}(B\,\mathbf1_I(Q))\longrightarrow 8.9 .   \tag{2}
\]
Here the maxima concern all genuine angular positions, not just most labels or a fixed tooth. The norm and trace comparisons below are uniform for every intermediate coupling between 0 and \(s\). The previously stronger windows for many *averaged unweighted* factorial observables, e.g. TRACE2009, are not improved by (1).

**Original fixed \(t=10^{-80}\), finite unheated result.** For all literal \(1\le n\le27\) and every radian arc of length at most \(1/N\),
\[
 \operatorname{Tr}(B\,\mathbf1_I(Q))<9.85
 \quad\text{(in fact \(<9.2\) for \(n\le26\)).}                          \tag{3}
\]
Every actual one-body phase stays within \(4.1\cdot10^{-6}/N\) radians of its corresponding bare tooth, with all original multiplicities present, if \(n\le26\); the bound is \(0.0041/N\) if \(n=27\). Thus the number of ALL original unordered distinct-label pairs of gap \(\le d/N\) is **exactly** \(37(N-1)/10\), simultaneously for \(10^{-5}\le d\le1\) at all \(n\le26\), and for \(0.009\le d\le1\) at \(n=27\). No claim that these cutoffs or the endpoints are sharp. The earlier finite affine-action bound 055ff251 alone stopped at \(n=25\). Neither (1) nor this finite theorem asserts the infinite fixed-\(t\) BGS limit, the location of levels \(n\ge28\), or individual matching of eigenvectors *inside* a multiple bare tooth.

## 1. Uniform operator norm of every true temporal harmonic

Write the actual centered kick as a sum of primitive split Weyls of coefficient absolute sum \(a<1.151\) (TRACE813, TRACE1998 §1). For a single physical Weyl in that sum, conjugating by \(M^h\) produces, with at worst unit phases, the \(T\) Weyls at \((x_h,c/x_h)\) in split coordinates. Here \(c,x_0\) are units, \(x_h=x_0\lambda^h\), and \(\lambda\bmod p\) has order five, order \(5p^{j-1}\bmod p^j\). Consequently any sum \(x_h+x_b\) is a unit. The additive energy (number of ordered equal-sum quadruples of these vectors) is at most \(K_n T^2,\ K_n=2+16\lfloor n/2\rfloor\). This is the flat-weight specialization of the physical rail method in TRACE1002, level28_physical_power_comparison §1, here on all levels; we recall the short proof.

Fix a represented two-vector sum. Its first coordinate is a unit, and its second is \(c(x_h+x_b)/(x_h x_b)\), also a unit. Thus both the sum and the product of its two first coordinates are fixed modulo N. For a represented pair, the number of ordered pairs in the fiber is at most \(2p^{\min(v_p(x_h-x_b),\lfloor n/2\rfloor)}\): double-root squaring gives at most \(2p^v\) when the valuation \(v<n/2\), and at most \(p^{\lfloor n/2\rfloor}\) in the zero-discriminant case, including equal coordinates. The layer \(p^j\mid x_h-x_b\) contains exactly \(T^2/(5p^{j-1})\) ordered input pairs, by the true multiplicative-order formula. Summing the valuation layers gives \(2[1+\sum_{j=1}^{\lfloor n/2\rfloor}(p^j-p^{j-1})/(5p^{j-1})]=K_n\). This is only elementary counting on the actual finite quantum Weyl orbit.

For every harmonic \(q\) let \(A_q=T^{-1}\sum_{h=0}^{T-1}e_T(-qh)M^h A M^{-h}\). Expanding the unnormalized positive Schatten fourth power of one such Weyl harmonic, its trace is zero except on an equal pair-sum quadruple, and each surviving trace has magnitude \(N\); all weights have modulus \(1/T\). Thus, by the Schatten triangle for the true kick and \(\|X\|\le\|X\|_{S_4}\),
\[
 \max_q \|A_q\|\le\kappa_n N^{-1/4},\qquad
 \kappa_n=a\sqrt{41/5}\,K_n^{1/4}.                                      \tag{4}
\]
For \(P_k\) the one-body bare tooth projectors, \(P_i A P_j=P_i A_{i-j}P_j\) with the compatible indexing. This is a joint block-operator bound including all internal multiplicities, not a phase-blind bound on the individual matrix entries followed by a dimension factor.

## 2. Two-shore form estimate on an entire true Riesz contour

It suffices to consider the two cases \(S_0=M,\ S=U,\ G=A,\ b=1\), or \(S_0=Q_0,\ S=Q,\ G=\operatorname{ad}A,\ b=2\). Thus \(S=e^{isG}S_0,\ \|G\|\le ba\). Write \(\zeta_j\) for the bare equally spaced teeth, including their common scalar in the one-body case. Fix \(0<x\le1,\ h=x/N\); on the complex circle \(|z-\zeta_k|=h\) let \(D=|z-S_0|\) and
\[
 L=\sum_{j=0}^{T-1}|z-\zeta_j|^{-1}
 \le N\,l_n(x),\qquad
 l_n(x)=x^{-1}+\frac{2(5/41)}{4-x(5/41)}(1+\log(T/2)).                \tag{5}
\]
Indeed at cyclic distance \(j=1,\ldots,(T-1)/2\) the other teeth have chord \(\ge4j/T\), so their distances from \(z\) are at least \([4-hT]j/T\). In particular \(\min_j|z-\zeta_j|=h\).

For the first shore, Cauchy in the bare blocks bounds a matrix element of \(D^{-1/2} A D^{-1/2}\) in absolute value by
\(\kappa_n N^{-1/4}(\sum_j d_j^{-1/2}\|P_jv\|)(\sum_i d_i^{-1/2}\|P_iw\|)\le\kappa_n N^{-1/4}L\|v\|\|w\|\)
where \(d_j=|z-\zeta_j|\). For the two-shore operator, write \(G=A\otimes I-I\otimes\bar A\) in the physical vectorized representation. For the left term fix a **right** bare tooth, including its whole spectator multiplicity. On that block the denominators are just the cyclic permutation of the one-body weights \(|z-\zeta_i/\zeta_j|\) over all \(i\) at fixed \(j\). The bound is still \(\kappa_n N^{-1/4}L\) by the same Cauchy estimate, with spectator identity. The direct sum over spectator factors takes a maximum, not a sum. The second term follows with shores reversed. \(D\) commutes with \(S_0\). The scalar unitary Taylor bound \(|e^{iy}-1-iy|\le y^2/2\) gives the advertised full form error
\[
 \|D^{-1/2}(S-S_0)D^{-1/2}\|
 \le \delta_b(x):=b\kappa_n |s|N^{3/4}l_n(x)
                   +\frac{(b a s)^2 N}{2x}.                              \tag{6}
\]
In particular the physical exponential is not replaced just by its linearization. This estimate also holds for every real intermediate \(s'\) with \(|s'|\le|s|\).

If \(\delta_b(x)<1\), factor \(z-S_0=D^{1/2}J D^{1/2}\) with \(J\) unitary. By the Neumann series the full \(z-S\) is invertible on **every** indicated contour, throughout the homotopy. The ranks of its Riesz projections equal the corresponding bare ranks, and these circles are disjoint. Since the bare ranks exhaust the dimension, there are no eigenvalues outside their disks. At the final real physical strength the matrices are normal, so these are orthogonal spectral projectors.

For the full charge case set \(D_*=\max_j\operatorname{Tr}(B E_j^0)\) with \(E_j^0\) the bare charge tooth. By positivity, \(\operatorname{Tr}(BD^{-1})\le D_* L\), even though \(B\) need not commute with the bare matrix. The factored resolvent difference, between two \(D^{-1/2}\) factors, has central op norm at most \(\delta_2/(1-\delta_2)\). The positive trace ideal bound followed by contour integration of length \(2\pi h\) therefore gives
\[
 |\operatorname{Tr}B(E_k-E_k^0)|
 \le D_*\,x l_n(x)\,\frac{\delta_2(x)}{1-\delta_2(x)}
 \quad\text{for all }k.                                                  \tag{7}
\]
This retains individual mass even when the splitting inside a bare space is completely unresolved. Formula 055ff251 (5),(9) identifies the actual maximum exactly from the bare weighted cycles: \(D_*=b_N(0)+T^{-1}\sum_{d\ne0}41^{v(d)}b_N(d)\to 8.9\), \(D_*<9.18\) for all levels, and \(D_*<8.901\) for \(n\ge25\).

## 3. Uniform and literal endpoints

In (1) take \(x=1/\log(2N)\). Then \(l_n(x)=O(\log(2N))\) and \(x l_n(x)=O(1)\). Both \(\delta_b(x)=o(1)\), including the quadratic remainder \(O(u^2\log(2N)/N)\). Charge bands have angular diameter \(O(x/N)\), and successive centers are separated by \(2\pi/T>50/N\); any \(1/N\) arc meets at most one band and each full band fits a \(1/N\) arc eventually. Equations (7) and the true bare maximum prove (2), and the one-body contours give the stated uniform no-exception tooth confinement.

For the finite estimates one may use rational outward bounds: \(\kappa_n<12.55\) through \(n=27\), \(\log(T/2)<98\) for \(n\le27\), and \(\tau N^{7/4}<0.0001600\) through 27, \(<0.000000241\) through 26. The quadratic remainder in (6) is \(<10^{-20}\) for the choices \(x\ge 4\cdot10^{-6}\) here, since \(N s^2=\tau^2 N^3<10^{-29}\) through 27. For \(x=1/6\), (5) gives \(l_n(x)<12.1\) through 27. Thus \(\delta_2<0.04861\) through 27 and \(<0.000074\) through 26. All clusters fit within one \(1/N\) arc (their diameter \(\le4\arcsin(x/(2N))\)), and distinct clusters are separated by more than \(1/N\), as above. At \(n=27\), (7) gives \(8.901[1+(12.1/6)(0.04861)/(1-0.04861)]<9.85\). At \(n\le26\), use instead \(D_*<9.18,\delta_2<0.000074\) to obtain \(<9.2\). These computations refer directly to the positive physical \(B\).

For one-body radii take \(x=4\cdot10^{-6}\) through 26 and \(x=0.004\) at 27. Then \(l_n(x)<1/x+6.1\); (6) gives \(\delta_1<0.76\) and \(<0.52\), respectively. A circle of chord radius \(x/N\) cuts the unit circle at angular radius \(2\arcsin(x/(2N))<1.001x/N\). In both ranges this proves the claimed slightly relaxed bounds. Cross-tooth differences are \(>50/N\) initially and \(>49/N\) after displacement. A same-tooth pair thus either always lies below the respective upper cutoff or, for a finer unspecified cutoff, is not decided by this argument. Exact registered arithmetic gives \(\sum_j r_j(r_j-1)=37(N-1)/5\) (TRACE1013). Division by two, using the matching ranks and retaining all labels, proves the finite all-pair assertion.

**Sources and scope.** Native raw harmonic group and unit support TRACE1458/1998, true Wiener bound TRACE813, hyperbola-rail fourth-energy method TRACE1002 §1 of the linked level28 and level29 companions, literal bare pair count TRACE1013, actual B and weighted atom bound b74c239b/055ff251. No new external scientific theorem. The new step is the simultaneous sandwiched Riesz comparison on every original one-/two-shore tooth, a positive *marked trace* stability estimate, and the literal quantitative consequences. They are distinct from Cayley inertia aggregates, broad average factorial moment transfer, or a full unmarked fixed-nonzero-coupling asymptotic law.
