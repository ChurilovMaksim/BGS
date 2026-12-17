# Operator certificate for signed Weyl-fold compensation

This supports the [fixed-map compensation theorem](physical_native_signed_weyl_fold_compensation.md). Hilbert–Schmidt norms of vectors on the wire spaces are normalized by the matrix dimension; the operator trace of the transfer is the ordinary trace on that Hilbert space. In every case the lower-only right permutation produces a reordering of the lower word, whereas conjugation by the simultaneous cyclic permutation sews both original traces. These are distinct operations.

## 1. Native one-kick purity and its quantified version

In the orthonormal Weyl basis \(K_N=\sum_{v\in(\mathbb Z/N)^2}\kappa_v W_v\), put \(p_v=|\kappa_v|^2\), \(p_*=\max_v p_v\), \(a=\kappa_0\), \(p_0=|a|^2\), and \(e_N=\sum_v p_v^2\). Then
\[
  p_*,p_0 \ll_\tau {\log(2+N)\over N},\qquad N e_N\longrightarrow0.       \tag{P}
\]
The first bound is immediate from the horizontal column maximum in [TRACE-728](physical_native_weyl_column_morse.md). The improvement on purity uses its full sorted column law together with an analytic one-kick symbol. Indeed, writing \(p^{\rm col}(k)=\sum_\ell |\kappa(k,\ell)|^2\), that law says the \(s\)-th largest column is at most \(C(s+N\tau)^{-1}\log(2+N\tau/s)\). Consequently
\(\sum_k p^{\rm col}(k)^3\ll_\tau N^{-2}\): for \(s\le N\tau\) use the integrable cube of \(\log(3/x)\) after scaling \(s/(N\tau)\); for \(s>N\tau\) use the convergent cubic power tail.

The native one-kick WKB \(e^{iNS}(B_0+O(N^{-1}))\) and its normalized-HS control follow from the exact symbol characteristics of [TRACE-659, §G3](physical_native_raw_uniform_chord_gap.md) with just a single positive segment. The solution and principal amplitude are real-analytic/smooth respectively on the torus, with bounded fixed-order derivatives and \(\|B_0\|_\infty\ll1\). That same explicit characteristic margin gives \(\|S-\tau g\|_{C^2}<10^{40}\tau^2\), \(\|\nabla S\|_\infty<.001\). For completeness the input symbol equation is \( \dot u=iN\sum_k g_k e(k\cdot z)u(z-Jk/(2N))\); substitution gives the eikonal and transport in G3, bounded initial graph \(S=0,B_0=1\). The uniform analytic small-time inversion and HS Duhamel of G3 specialize directly; retaining only \(B_0\) gives normalized HS error \(O_\tau(N^{-1})\). For any centered \((k,\ell)\) the nonzero aliases have frequencies at distance \(\gtrsim N(1+|u|)\) from zero, so \(\|\nabla S\|_\infty<.001\) permits arbitrary fixed nonstationary integrations by parts in them, uniformly even after fixed smooth cutoffs. The summed alias error is \(O_{\chi,A}(N^{-A})\) per coefficient for any fixed \(A\). The actual HS remainder has coefficient \(\ell^2\) norm \(O(N^{-1})\), and may be placed with the bad part below; no pointwise \(N^{-1}\) WKB remainder estimate is required.

The determinant of \(D^2 S\) is not identically zero. In the actual ordinary-half symbol of [TRACE-728](physical_native_weyl_column_morse.md), at \(q=1/7,\ p=\alpha_0/(2\pi)\), write \(x=2\pi q,y=2\pi p-\alpha_0\). The coefficient \(a(x)=(1+\cos7x)(1-\cos x)/100\) of \(\cos y\) there is \(2(1-\cos(2\pi/7))/100\ge16/4900>.0032\) by the elementary chord sine bound; \(g_{yy}=-a(x)\), \(g_{xy}=0\). At the same point the dominant \(x\)-derivative is \(-49\cos7x=-49\). Using \(|r|\le4,|r'|\le16,|r''|\le114\) in \(x\), all other second derivatives in \(g_{xx}\) cost at most \(114/10+(114+32+4)/100+114/100<15\). Thus the Hessian is nonsingular with determinant \(>.1\) even in the scaled \(x,y\) coordinates, and the explicit \(O(10^{40}\tau^2)\) eikonal error preserves it. By analyticity, the degenerate Hessian set has measure zero.

Cut out a fixed smooth neighborhood of the degenerate Hessian set of area \(<\delta\). Split the physical coefficients into \(g_v+b_v\) where \(g_v\) is the eikonal symbol multiplied by the cutoff supported away from degeneracy, and \(b_v\) is the remainder including the small exact HS error. Uniform two-dimensional stationary phase on finitely many local inverse-gradient patches gives \(\max_v|g_v|\ll_{\tau,\delta}N^{-1}\): on each patch the Hessian has a nonzero lower bound and the gradient map is injective there, so insertion of an arbitrary centered \(v/N\) gives at most one nondegenerate stationary point, with the usual uniform localized integral bound; the no-stationary and alias terms are smaller. Parseval and the alias bound give \(\|b\|_{\ell^2}\ll\sqrt{\delta}+O(N^{-1})\). Write
\[
 \sum|\kappa|^4\le \|g\|_\infty\sum|\kappa|^3
          +\sum_k p^{\rm col}(k)^{3/2}
                         \big(\sum_\ell |b(k,\ell)|^2\big)^{1/2}.
\]
The first term is at most \(\|g\|_\infty\|\kappa\|_\infty\sum|\kappa|^2
=O_{\tau,\delta}(N^{-3/2}\sqrt{\log N})\). The second follows by using \(\max_\ell|\kappa(k,\ell)|^2\le p^{\rm col}(k)\) and Cauchy in \(\ell\), then is \(O_\tau(N^{-1})(\sqrt\delta+o(1))\) by Cauchy in \(k\) and the cubic column law. Send \(N\to\infty\) before \(\delta\downarrow0\). This proves (P) with no global rank-one Hessian assumption.

### Power purity for growing fold count

We use power purity, a quantitative strengthening of the preceding bound. There is \(\delta_\tau>0\) such that \(e_N=\sum_v|\kappa_v|^4\ll_\tau N^{-1-\delta_\tau}\). To verify, the one-segment native WKB and Hessian witness are unchanged. The nonconstant analytic \(J(x)=\det D^2 S(x)\) satisfies \(\mathrm{Leb}\{|J|\le3\varepsilon\}\ll_\tau\varepsilon^\beta\) for some \(\beta>0\): choose finite directional derivative-type patches on the compact torus and use the one-variable sublevel bound, integrating in the transverse coordinate. Use a smooth cutoff to \(|J|\ge\varepsilon\) equal to one for \(|J|\ge2\varepsilon\), with derivatives of order \(j\) bounded by \(C_{j,\tau}\varepsilon^{-j}\). On the good support, cover by \(O_\tau(\varepsilon^{-2})\) bounded-overlap balls of radius \(c_\tau\varepsilon\) whose partition satisfies the same derivative costs. On each the Hessian is close enough to its invertible center that the gradient map is injective, with determinant \(\gtrsim_\tau\varepsilon\), also after subtracting the Fourier linear phase. Split off \(|\nabla\phi|\le2N^{-1/2}\) (area \(O_\tau(\varepsilon^{-1}N^{-1})\) by this map). Integrate by parts once on the rest with vector \(\nabla\phi/(iN|\nabla\phi|^2)\); the change of variables to the gradient controls the integrals of \(1/|\nabla\phi|\) and \(1/|\nabla\phi|^2\) by \(C_\tau\varepsilon^{-1}\) and \(C_\tau\varepsilon^{-1}\log N\). The derivative of the \(N^{-1/2}\) threshold costs the same on its own annulus. Each ball therefore gives \(O_\tau(N^{-1}\varepsilon^{-2}\log N)\), and a uniform centered Fourier coefficient bound \(O_\tau(N^{-1}\varepsilon^{-4}\log N)\). For every noncentered alias \(v+Nu\), \(\nabla S\) is small uniformly and the phase derivative is \(\gtrsim |u|\); fixed-order integration by parts gives \(O_{A,\tau}(N^{-A}\varepsilon^{-A}\langle u\rangle^{-A})\). Sum aliases and retain the exact normalized HS remainder \(O_\tau(N^{-1})\) with the bad part. Its total coefficient \(\ell^2\) norm is \(O_\tau(\varepsilon^{\beta/2}+N^{-1}+N^{1-A}\varepsilon^{-A})\). Apply the sorted-column cubic norm estimate and the good/bad inequality in the preceding proof: with \(\varepsilon=N^{-1/40}\) the good contribution is \(O_\tau(N^{-7/5}(\log N)^{3/2})\), the bad one \(O_\tau(N^{-1-\beta/80}+N^{-2})\). Taking \(A=10\) pays the aliases. Thus e.g. some \(0<\delta_\tau<\min(1/4,\beta/80)\) works. This power proof needs only a nontrivial Hessian determinant somewhere, not an everywhere rank-one Hessian.

## 2. Uniform operator bounds at growing fold count

Use \(p_v=|\kappa_v|^2\), \(e_N=\sum p_v^2\ll_\tau N^{-1-\delta_\tau}\) from the preceding quantitative WKB/sublevel proof, \(p_0=|\operatorname{tr}_N K_N|^2\) and \(p_{\max}\ll_\tau\log(2+N)/N\) from [TRACE-728](physical_native_weyl_column_morse.md). In the exact Weyl basis, \(D=\sum_v p_v\mathrm{Ad}(W_v M)=P\mathrm{Ad}(M)\), with \(P\) diagonal, \(\sup_{v\ne0}|P_v|\le\rho_\tau<1\), \(|P_v|\le C_\tau(1+|v|_N)^{-1/21}\), as in the [full Weyl matrix](physical_full_deck_weyl_matrix_20261208.md) and the [Weyl dihedral theorem](physical_weyl_dihedral_ramp_20261208.md). These are one-step native inputs.

Let \({\cal V}=\mathrm{Ad}(U_N^{\otimes r})\), \(D_0=D^{\otimes r}\), \(v_\sigma=R_\sigma\) normalized-HS unit wire, and \(S_\sigma X=XR_\sigma\) lower reorder. The exact good-clock transfer \(C\) is
\[
 C=\sum_{\sigma\in{\cal H}_r} S_\sigma D_0 S_\sigma^* - E_{\mathrm{ties}},
 \qquad \|E_{\mathrm{ties}}\|\le r!\binom r2 e_N.                 \tag{G1}
\]
Here \(E_{\mathrm{ties}}\) removes every upper tuple with any repeated grade from each ordering; iid upper-grade probability of a tie is \(\le\binom r2 e_N\). Distinct grades ensure one actual lower ordering, not a sum over multiple permutation descriptions. All local weights for good clocks are native \(\prod p\); repeated-grade and other excluded terms retain their original complex weights in \({\cal V}-C\). The exact marked full transfer is
\[
                         T(z)=C+ z({\cal V}-C),                  \tag{G2}
\]
a polynomial marking defective folded clocks. Cyclic sewing converts the original signed contribution at a single shift into the coefficient of \(\operatorname{Tr}_{HS}[\Gamma T(z)^g]\). The seam is conjugation by the original simultaneous cyclic r-layer shift, with inverse convention giving the same traces. This is the finite identity \(\operatorname{Tr}[(B_1\otimes\cdots\otimes B_r)R_\gamma]=\operatorname{Tr}(B_1\cdots B_r)\) in both words. There is no auxiliary phase or matrix average.

### 2a. Gram and explicit wire entries

For \(\mathcal E=\mathrm{span}\{v_\sigma:\sigma\in{\cal H}_r\}\) the Gram is \(G_{\pi\sigma}=N^{-d(\pi,\sigma)}\) (Cayley transposition distance). The number of elements at distance \(j\) is at most \(\binom r2^j\), using all ordered sequences of \(j\) transpositions. Thus with the induced graph adjacency \(\mathcal A\),
\[
 \|G-I-N^{-1}\mathcal A\|\le C r^4/N^2,\qquad
 \|G-I\|\le Cr^2/N ,
\]
by row sums; these absolute bounds do not pay \(r!\). In particular all these wires remain independent and \(G^{-1/2}\) bounded. The seam acts on these orthonormalized wire coordinates as \(\Gamma\), since conjugation preserves Cayley distance and \({\cal H}_r\).

For every \(\sigma\ne e\), \(\|D_0 v_\sigma\|_2^2\le e_N\), also for its adjoint. Indeed it is an average of Weyl tensor labels \((v_i-v_{\sigma^{-1}(i)})_{i=1}^r\) times \(R_\sigma\) and unit phases: \(F_v F_w^*=W_v W_w^*\). Two tuples have the same tensor label only if their differences are constant on each cycle of \(\sigma\). Independently across vertices the difference law is \(p*p^\vee\), so coincidence probability is \(\prod_\text{cycles of size ℓ}\sum_d(p*p^\vee)(d)^\ell\le e_N\), since some \(\ell\ge2\) and convolution is \(\ell^2\)-contractive. The adjoint common metaplectic relabeling does not change it. The identity wire is fixed on both sides.

For \(\pi,\sigma\ne e\) there is the sharper **internal** estimate: \(\langle v_\pi,D_0v_\sigma\rangle\) is bounded by \(N^{-d(\pi,\sigma)}\) times the probability that the Weyl sums along cycles of the relative wire vanish. If distance \(\ge2\), take \(N^{-2}\); if zero, at least one nonidentity \(\sigma\)-cycle imposes a Weyl-grade tie giving cost \(\le e_N\). At distance one the relative permutation is a transposition; some singleton outside it must be moved by \(\sigma\), else \(\sigma\) would be that transposition itself and \(\pi=e\). The resulting singleton grade tie costs \(e_N/N\). For a wire equal to identity the entry is exactly the scalar projection entry. Hence every conjugated channel matches the compression of \(|v_\sigma\rangle\langle v_\sigma|\) with entry error \(O(e_N+N^{-2})\); compression to a subset of wires cannot increase these bounds.

In the Gram-orthonormalized wire coordinates, \(\sum_{\sigma\in{\cal H}_r}|v_\sigma\rangle\langle v_\sigma|\) is exactly \(G\). Using (G1) and summed absolute entry norms gives the retained block
\[
 P_{\cal E} C P_{\cal E}=I+N^{-1}\mathcal A+O\!\left(
      r^4/N^2+(r!)^2(e_N+N^{-2})\right),
\]
and the two offblock norms are at most \(C(r!)^{3/2}\sqrt{e_N}+r!\binom r2 e_N\). In particular retained-block error and offblock **squared** are \(O_\tau(N^{-1-\eta_0})\) for some fixed \(\eta_0>0\), since \(r!=N^{o(1)}\). These quantified bounds account for all permutation-wire multiplicities rather than pretending the wires are an orthogonal basis prior to the Gram correction.

### 2b. Uniform complementary norm gap

Let the domain of \(D_0\) be cut to r Weyl labels each with centered radius \(R_r=\lceil C_\tau'(r!)^{21}\rceil\), so every component channel has omitted norm \(\le(1-\rho_\tau)/(8r!)\). The output radius grows only by the fixed norm of the metaplectic lattice map, since the nontrivial diagonal weights \(P_v\) decay as \(|v|_N^{-1/21}\); equivalently a large domain chord remains large after the fixed integer symplectic permutation (use its inverse). Each such domain or output subspace has dimension at most \((C_M R_r)^{2r}\le N^{1/8}\) eventually, since its log is \(O_\tau(r)+42r\log(r!)\) and our explicit \(1/100\) scale is much smaller than needed. Right-permuted spaces for different permutations have every cross Weyl-basis entry \(\le N^{-1}\) by the same trace-by-cycles identity. Hence cross overlap norm \(\le N^{-7/8}\) and the concatenated domain/output Gram norm at most \(1+r!N^{-7/8}=1+o(1)\).

In \({\cal E}^\perp\) each channel kills its own scalar component after removing the corresponding \(v_\sigma\) from its truncated input/output; its remaining norm is \(\le\rho_\tau\). Sum squared input projections and combine outputs using the two Gram bounds. Add tails from at most \(r!\) terms and the tie error in (G1). This gives \(\|Q C Q\|\le\rho'<1\) uniformly eventually. This is near-orthogonality of explicitly truncated Weyl spaces, not a false sum of individual gaps.

### 2c. Full signed heat compression, absolute error

The unitary \({\cal V}\) fixes all \(v_\sigma\) on both sides and commutes with the seam, so \(T(z)\) has \(\mathcal E\) block \(I+(1-z)\mathcal A/N+O(N^{-1-\eta_0})\), offblocks \((1-z)\) times the above, and \(Q\) norm \(\le|1-z|\rho'+|z|\le\rho_0<1\) on a fixed disc \(|z|\le r_0>0\). Both \(\mathcal E\) and the actual transfer commute with \(\Gamma\), because the hard set is invariant. A fixed small circle about 1 separates the \(\mathcal E\) block from the complementary block; by resolvent perturbation its Riesz subspace is the graph of an offblock-size operator, and the graph-compressed matrix differs from the displayed \(\mathcal E\) block by at most the offblock square \(O(N^{-1-\eta_0})\). The seam on the graph is exactly the same \(\Gamma\) by using the Gram coordinates and the projection to \(\mathcal E\). On a fixed circle of radius \(<1\) containing only the complement, the resolvent is uniformly bounded (block diagonal inverse and small offblocks). Thus complementary trace is \(O(N^{2r}\rho_1^g)\) for some \(\rho_1<1\).

The graph power versus \(\exp[(1-z)(g/N)\mathcal A]\) costs at most
\[
 C r!\,g\big(N^{-1-\eta_0}+r^4/N^2\big)e^{C g r^2/N}=O_\tau(N^{-\eta})
\]
for some smaller fixed \(\eta>0\), since \(g\asymp N/r\) and \(r!\,e^{Cr}=N^{o(1)}\). This telescopes powers/one-step exponentials with \(\|\mathcal A\|\le\binom r2\); the complementary \(N^{2r}\rho_1^g\) is smaller. Consequently the heat-transfer approximation is in absolute signed scalar, uniformly throughout the fixed \(z\)-disc, even when the main term grows. These resolvent bounds also give \(\|T(z)^u\|\le e^{Cr}\), \(\|T(z)^u\|_1\le C r! e^{Cr}+C N^{2r}\rho_1^u\) for \(0\le u\le g\).

In particular, for the unmasked prescribed growing-fold shift, the signed scalar approximation is
\[
 \operatorname{Tr}_{HS}(\Gamma T(z)^g)
   =\operatorname{Tr}_{\mathcal E}\left[\Gamma e^{(1-z)(g/N)\mathcal A_{\mathcal H_r}}\right]
      +O_\tau(N^{-\eta}),\qquad |z|\le r_0.                 \tag{G3}
\]
The error is absolute. The restrictions on idle runs and rootings are handled in the heat and overlap certificate.

## 3. Fixed twofold and threefold marker blocks

The fixed-degree specializations use a second marker for the exchange fraction (twofold) or odd permutations (threefold), counted relative to all folded clocks, not only the good ones. The fixed-degree version of the same trace-by-cycles Gram calculation is as follows. In degree two the Gram off-diagonal is exactly 1/N, the identity wire is fixed by the direct channel, and the extra wire has expected Weyl-difference mass \(e_N\) at zero. In degree three the off-diagonal Gram entry is 1/N for transposition distance one and 1/N² for distance two. The retained good channel at a permutation \(\sigma\) is the corresponding rank-one wire projection up to the entry errors in §2a, so weighting that rank-one projection by the parity of \(\sigma\), then applying the inverse square-root of the common Gram, gives the symmetrized first-order term below. The operator norm gaps again follow by truncating the finitely many Weyl-product spaces and using the trace-by-cycles estimate on their cross inner products.

### Twofold

Use \(F_v=W_vM_N\), \(p_v=|\kappa_v|^2\), \(D=\sum_v p_v\operatorname{Ad}_{F_v}\), \(D_0=D^{\otimes2}\), \(E=\sum_v p_v^2\operatorname{Ad}_{F_v\otimes F_v}\). Denote tensor swap by \(R\), lower-only swap by \(S(X)=XR\), and simultaneous seam by \(\Gamma=\operatorname{Ad}_R\). For the true exchange marker \(w\) the exact good transfer for the tie-free twofold class is
\[
 C(w)=D_0-E+w(SD_0S-E).
\]
Both copies of \(E\) are necessary: a repeated upper grade is defective even with equal lower multiset. The unrestricted transfer is \({\cal V}=\operatorname{Ad}(U_N^{\otimes2})\); use
\[
             T(z,w)=C(w)+z({\cal V}-C(1)).                  \tag{T1}
\]
Every unrestricted upper/lower grade assignment has its original \(\kappa_{x_1}\kappa_{x_2}\bar\kappa_{y_1}\bar\kappa_{y_2}\) amplitude. The subtraction \(C(1)\) removes all and only good assignments with that same coefficient. Thus \([z^d w^h]\operatorname{Tr}_{HS}[\Gamma T(z,w)^g]\) is the original signed contribution at the prescribed relative shift, including the actual phases on defects. Independent cyclic recutting sets the chosen shift to zero. \((A\otimes B)\)-sewing with \(R\) on each side recovers exactly the two full \(2g\)-clock traces, not a tensor-decoupled approximation. All unforced transfers commute with \(\Gamma\).

Let \(P\) project onto the wire span \(\operatorname{span}(I,R)\), \(Q=I-P\); \({\cal V}\) is exactly identity on \(P\) and has no offblocks. By the same truncated Weyl-space argument, \(p_*,p_0\ll_\tau\log(2+N)/N\), \(\|QC(w)Q\|\le\rho'<1\) for \(|w|\le1\), and the offblock coefficients of \(C(w)\) and its adjoint have norm \(O_\tau(\sqrt{e_N})\), \(e_N=\sum p_v^2\). The preceding power-purity result gives \(e_N\ll_\tau N^{-1-\delta_\tau}\); this is an estimate on the same one-kick distribution, independent of \(r\). In the orthonormalized wire basis \((I,(R-N^{-1}I)/\sqrt{1-N^{-2}})\), the constant and linear \(w\) coefficients of \(PC(w)P\) differ by \(O_\tau(e_N+N^{-2})\) from \(\left(\begin{smallmatrix}1&w/N\\w/N&w\end{smallmatrix}\right)\), as the explicit twofold Gram entries show. It follows directly from (T1) that \(PT(z,w)P\) is within the same coefficient error of
\[
           B_N(z,w)=\begin{pmatrix}1&(w-z)/N\\(w-z)/N&w\end{pmatrix}.    \tag{T2}
\]
In particular the defect flip is \(-z/N\) on each off-diagonal; no sign is assigned by hand. The row maximum of entrywise sums of absolute \(w\)-coefficients of (T2) is at most \(1+(1+r_0)/N\).

Choose \(r_0\) so \(\rho'+r_0(1+\rho')=q_0<1\). On \(|z|\le r_0,\ |w|\le1\), \(QTQ\) has norm at most \(q_0\); its \(j\)-th power has \(w\)-coefficient norm at most \((j+1)q_0^j\) by Cauchy. The full cyclic trace splits into a pure-\(Q\) term bounded in coefficient norm by \(N^4(g+1)q_0^g\), a pure-\(P\) term, and terms with closed \(Q\)-excursions. Each excursion with \(j\) interior \(Q\) steps costs \(O_\tau(e_N)(j+1)q_0^j\), using both end offblocks. Choose its starts among the \(g\) labeled folded positions and sum all lengths independently; the overcount yields \(O_\tau(\exp(Cg e_N)-1)=O_\tau(g e_N)\). The rank-two seam is the identity on \(P\), and retained intervening steps have row norm \(1+O(1/N)\). Telescoping the \(P\) block adds \(O_\tau(g(e_N+N^{-2}))\). Hence the actual trace and \(\operatorname{Tr}B_N(z,w)^g\) differ by \(O_\tau(N^{-\eta})\) in \(w\)-coefficient total variation for some fixed \(\eta>0\), uniformly on the complex \(z\)-disc. This controls the complete signed folded coefficients, not absolute Weyl path weights.

### Threefold

The exact good channel is \(C_3(w)=\sum_{\sigma\in S_3}w^{\mathbf 1_{\sigma\,\mathrm{odd}}}(S_\sigma D^{\otimes 3}S_\sigma^*-E_{\mathrm{ties},\sigma})\), with the repeated-grade terms deleted in each indicated channel. The full marked operator is \(T_3(z,w)=C_3(w)+z(\operatorname{Ad}(U_N^{\otimes3})-C_3(1))\); the trace seam is simultaneous conjugation by the three-cycle. In this subsection \(C\) and \(T\) denote \(C_3\) and \(T_3\).

On \({\cal E}=\mathrm{span}\{R_\pi:\pi\in S_3\}\), \({\cal V}=I\) exactly on both sides; no \({\cal E}\)-to-\(Q\) block. For \(|w|\le1\) and sufficiently small fixed \(|z|\le r_0\), the complement has the uniform norm gap
\[
 \|Q T(z,w)Q\|\le \rho'+|z|(1+\rho')<1,
\]
with \(\rho'<1\) by the fixed-degree version of the complementary-space proof above. Each offblock coefficient in \(w\) is \(O_\tau(\sqrt{e_N})\), uniformly in \(z\). In the orthonormalized wire basis, the retained block is within coefficient error \(O_\tau(e_N+N^{-2})\) of
\[
 B_N(z,w)=Z(w)+N^{-1}\big([Z(w){\cal A}+{\cal A}Z(w)]/2-z{\cal A}\big),
 \qquad Z_{\sigma,\sigma}(w)=w^{1_{\sigma\ {\rm odd}}}.             \tag{T3}
\]
The \(-z{\cal A}/N\) is the exact first-order consequence of unrestricted \(I-C(1)\) on the wire span, not an inserted phase. As an entrywise \(w\)-coefficient row norm \(B_N\) has norm \(1+O(1/N)\) uniformly on the \(z\)-disc.

As for the twofold case, expand by closed \(Q\)-excursions. The \(w\)-coefficient sum for a \(j\)-th pure \(Q\) power is \((j+1)\rho_0^j\) by Cauchy on \(|w|=1\), \(\rho_0<1\). Each \(Q\)-excursion costs \(O_\tau(e_N)(j+1)\rho_0^j\); choose its cyclic starts among the \(g\) slots, sum lengths, and the total coefficient-TV error from all excursions is \(O_\tau(g e_N)\). The pure \(Q\) trace costs \(O(N^6(g+1)\rho_0^g)\). Telescoping the retained block error costs \(O_\tau(g(e_N+N^{-2}))\). Hence for every complex \(|z|\le r_0\) the total error in \(w\)-coefficient norm between the actual trace and \(\operatorname{Tr}_{\cal E}[\Gamma B_N(z,w)^g]\) is \(O_\tau(N^{-\delta_\tau})\), shrinking \(\delta_\tau\) if needed. No continuation of positive measures with unbounded signed TV is invoked.

The [heat and overlap certificate](physical_native_signed_weyl_fold_heat_and_overlap_certificate.md) converts these polynomial bounds to hard interval estimates, imposes actual rigidity and unique shifts, and evaluates the resulting signed sums.
