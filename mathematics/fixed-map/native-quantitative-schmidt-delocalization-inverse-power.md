# Quantitative operator-Schmidt delocalization of actual inverse-power common near-modes

**Registry:** BGS-TRACE-1814. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Actual fixed physical literal \(\tau\); not a full higher-copy gap.** Strengthen the qualitative divergence of the operator-Schmidt rank of TRACE1302 and the fixed-rank finite-character stability in native-bounded-schmidt-collective-joint-gap.md (SHA a50e2a310ef3ca7af417a3e3743676887d4c5ee77efd6f9041c6a7b22e208cc6) and its periodic-cycle companion. We keep all finite-subspace-size constants explicit up to fixed powers and an exponential in that size. The key sharper cycle modulus trace test is the same true one-copy mechanism as the audited dyadic sublattice theorem, but here the character centers may have any bounded or slowly growing finite periods. No generated full polynomial one-design, dimension-dependent Floquet phase separation, or rate of quantum realization is assumed.

Let \(Q=\operatorname{Ad} U_0\), \(R_l=\operatorname{Ad} W_l(0)\), and let \(K_0\) be the actual traceless one-copy HS Hilbert space. On \(K_0\otimes\mathcal E_N\), where the spectator may have arbitrary finite dimension and arbitrary unitary operators \(V_Q,V_{l_1},V_{l_2}\), consider a unit vector X. Its product joint defect is
\[
 D=\|(Q\otimes V_Q-z)X\|
       +\sum_{l=l_1,l_2}\|(R_l\otimes V_l-I)X\|,\quad
          |z|=1,\quad l_1=(7,0),\ l_2=(0,1).
\]
Write \(\rho=\operatorname{Tr}_{\mathcal E_N}|X\rangle\langle X|\) (ordinary unit-vector partial trace on the operator Hilbert factor), \(\sigma=\|\sqrt\rho\|_{\rm op}\in(0,1]\), and \(K=\lceil4/\sigma^2\rceil\). Write \(\lambda=3+2\sqrt2\), the expanding eigenvalue of the native hyperbolic linear map. There are fixed constants \(c,\gamma>0\), independent of K, the spectator, z and N, such that for all sufficiently large N
\[
 \boxed{\quad K^{3/2}D+N^{-\gamma}
      \ \ge\ {c\over K^7\lambda^{10K}(\log N)^2}\ .\quad}     \tag{1}
\]
In particular, for any fixed \(a>0,C>0\), if \(D\le C N^{-a}\), then
\[
                   \lambda_{\max}(\rho)=\sigma^2
                         \le {C_a'\over \log N}.           \tag{2}
\]
The constant may depend on \(a,C\) and the literal map. This holds for arbitrary actual two-copy complementary common near-modes with inverse-power primitive/anchor and common-clock defects, after harmless removal of scalar-factor sectors; both opposite-sign pairings are covered. In that case no common polynomial frame defect is necessary. It is a logarithmic lower bound on effective operator Schmidt rank and entropy, not a contradiction to large-rank entangled near-modes.

## 1. Quantitative extraction from arbitrary Schmidt spectrum

Let \(B=\sqrt{\rho}\). It has ordinary HS norm one and largest eigenvalue \(\sigma\). As in the exact rectangular modulus identity used in the bounded-rank draft and the survivor marginal theorem, viewing X as a matrix from spectator to first factor gives, for \(T=Q,R_{l_1},R_{l_2}\),
\[
 \|TBT^*-B\|_{\rm HS}\le\sqrt2 D .
\]
This follows from the selfadjoint dilation proof of the HS modulus Lipschitz bound: under a product unitary the left absolute value transforms only by conjugation by T, regardless of spectator unitary and scalar phase.

At most \(4/\sigma^2\le K\) eigenvalues of B are at least \(\sigma/2\), counting multiplicity. Partition the interval \([\sigma/2,\sigma]\) by its distinct eigenvalues, including the endpoints. Some open interval between successive points has length at least \(\sigma/(2(K+1))\). Choose its midpoint threshold and let P be the spectral projection above it. Its rank k obeys \(1\le k\le K\); the gap between spectra in and outside P is at least \(c K^{-3/2}\), since \(\sigma\ge2/\sqrt K\). In the B-eigenbasis the off-block entries of \([B,T]\) are the corresponding T entries times those eigenvalue gaps. Hence with J the isometric inclusion of \(S=\operatorname{ran}P\) into \(K_0\),
\[
 \|(I-P)TJ\|_{\rm op},\ \|PT(I-P)\|_{\rm op}
                     \le C K^{3/2}D .
\]
The first bound alone gives singular values of \(J^*TJ\) between \(\sqrt{1-C^2K^3D^2}\) and 1. If \(K^{3/2}D\) already exceeds a sufficiently small fixed constant, (1) is immediate. Otherwise polar-normalize to a true unitary \(T_S\) on S; its compression change is \(O(K^3 D^2)\), so
\[
                   \|TJ-JT_S\|\le C K^{3/2}D .
\]
The same intertwining defect holds for \(T^{-1}\) and \(T_S^*\) by unitary conjugation. This argument used a threshold gap, not any assumption that the largest individual Schmidt vector is simple.

Using the native fixed-label multiplication/inverse error TRACE1297 and exact covariance \(Q R_l Q^*=R_{Bl}\), \(B=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), express the primitive \(e_1=l_1-3Bl_2+9l_2,\ e_2=l_2\) by fixed words in the anchors and Q. Intertwining these finitely many words and the exact covariance gives true unitaries \(U,V_1,V_2\) on S with
\[
 \|QJ-JU\|,\quad\|R_{e_i}J-JV_i\|,\quad
 \|V_1V_2-V_2V_1\|,\quad
 \|UV_1U^*-V_1^3 V_2^4\|,\quad
 \|UV_2U^*-V_1^2 V_2^3\|\le \epsilon,                     \tag{3}
\]
where \(\epsilon=C(K^{3/2}D+N^{-\gamma})\) with fixed C,\(\gamma>0\), independent of K. Word lengths and winding labels in these comparisons are fixed; the holonomy multiplication defect in op norm is independent of the dimension of S. Exact covariance holds in the adjoint, so scalar gauge does not affect (3).

## 2. Finite-character stabilization with explicit exponential size cost

We track the bounded-rank proof quantitatively. If any of the small-error conditions below fails because \(C K^3\lambda^{4K}\sqrt\epsilon\) exceeds a sufficiently small fixed constant, inequality (1) already holds; hence assume this expression is sufficiently small.

Diagonalize \(V_1\). Join eigenphases at chord distance at most \(\sqrt\epsilon\), merging connected components. Each component has diameter at most \((k-1)\sqrt\epsilon\), and distinct components are separated by \(>\sqrt\epsilon\). Replace each component by one representative unit phase to obtain \(C_1\), with error at most \(K\sqrt\epsilon\). The commutator in (3) bounds each off-component entry of \(V_2\) by \(\epsilon/\sqrt\epsilon\). Delete these entries, changing op norm by at most \(K\sqrt\epsilon\), and polar-normalize each block. This gives true commuting unitaries \(C_1,C_2\) within \(C K\sqrt\epsilon\) of \(V_1,V_2\). The polar correction uses singular values within \(C K\sqrt\epsilon\) of one, as guaranteed by the assumed small-error condition.

In their common eigenbasis write the two characters of slot i as \(e((x_i)_1),e((x_i)_2)\), \(x_i\in\mathbb T^2\), \(e(t)=e^{2\pi i t}\). Replacing the matrices in (3) gives
\[
 \|UC_1-C_1^3C_2^4 U\|,\quad
 \|UC_2-C_1^2C_2^3 U\|\le C K\sqrt\epsilon .               \tag{4}
\]
A permutation \(\pi\) of the k columns onto rows exists with \(|U_{\pi(j),j}|\ge1/(2k)\). Proof: if some set of columns has fewer such neighboring rows than its size, the squared mass in those rows is at most their number by unitarity, and the remaining squared entries for these columns sum to at most \(k^2/(2k)^2=1/4\), contradicting total mass equal to the column count. Hall's finite matching criterion proves the claim. This polynomial threshold avoids a spurious factorial constant.

Divide the two entry estimates (4) by that threshold, convert chord to circle distance, and use the fixed integral map \(L=B^{-T}\). We obtain
\[
       \mathrm{dist}_{\mathbb T^2}(x_{\pi(j)},Lx_j)
                                      \le C K^2\sqrt\epsilon .
\]
The actual hyperbolic matrix has \(\|L^{\pm m}\|\le C\lambda^m\) in the fixed physical chart. For any cycle of \(\pi\) of length \(p\le k\le K\), iterating this inequality bounds \(\mathrm{dist}((L^p-I)x_j,0)\le C K^2\lambda^K\sqrt\epsilon\). The inverse \((L^p-I)^{-1}\) has norm bounded independently of positive p, from its two eigenvalues \(\lambda^p-1,\lambda^{-p}-1\) and the fixed diagonalization. Take an integer nearest to a real lift of \((L^p-I)x_j\) and invert to obtain \(y_j\in\operatorname{Fix}(L^p)\) at distance \(\le C K^2\lambda^K\sqrt\epsilon\). Along the rest of the cycle assign \(y_{\pi(j)}=L y_j\). After at most K bounded growth dates, all original slots are within
\[
                   C K^2\lambda^{2K}\sqrt\epsilon
\]
of their assigned true periodic characters.

Each such periodic point is rational with denominator dividing \(|\det(L^p-I)|=\lambda^p+\lambda^{-p}-2\le C\lambda^K\). Thus the union of all periodic points of periods at most K has distance between distinct elements at least \(c\lambda^{-2K}\), by the product of their integer denominators and cyclic coordinate distance. A nonzero point in any one periodic grid has at least one primitive coordinate character differing from one by at least \(c\lambda^{-K}\). These constants do not grow with K except for the explicit exponential. Replace \(C_i\) by the diagonal unitaries \(\widehat C_{e_i}=\operatorname{diag}(e((y_j)_i))\). Their change is bounded by the preceding rounding error. Then the updated (4) errors are at most \(C K^2\lambda^{2K}\sqrt\epsilon\). For any pair of slots \(i,j\) not satisfying \(y_i=L y_j\), the two exact phase relations have at least one mismatch of magnitude \(\ge c\lambda^{-2K}\): the vectors \(B^T y_i\) and \(y_j\) lie in the same finite periodic set and are distinct. Hence the corresponding entry \(U_{ij}\) is at most \(C K^2\lambda^{4K}\sqrt\epsilon\). Deleting all such entries changes op norm by at most \(C K^3\lambda^{4K}\sqrt\epsilon\). The remaining blocks map \(S_y\) to \(S_{Ly}\), where \(S_y\) is the space of slots assigned the same character y; these blocks are square because the exact permutation \(\pi\) has that property. They are near-isometries under the small-error assumption, and polar-normalizing each gives an exact \(U'\) permuting the character spaces accordingly. In particular with
\[
                    \delta_*=C K^3\lambda^{4K}\sqrt\epsilon
\]
(enlarge the absolute fixed constant if needed) we have
\[
  \|QJ-JU'\|\le\delta_*,\qquad
  \|R_{e_i}J-J\widehat C_{e_i}\|\le\delta_* .                \tag{5}
\]
There is no deterioration from the unknown Floquet eigenbasis of the actual one-copy Q; all these constructions occurred in the extracted k-dimensional S.

## 3. Exact model cycle, fixed-mean phase test, and the lower bound

Choose a nonzero character space \(S_y\), with true period \(p\le K\) for y. (Here “nonzero” means a nonempty subspace; y may be the zero character.) Since \(U'^p\) acts unitarily on \(S_y\), choose a unit vector v there that is an eigenvector of that return, with eigenphase \(\xi\). Set \(F_t=J(U')^t v\in K_0\). Its norm is one, \(F_{t+p}=\xi F_t\), and (5) gives for every date t
\[
 \|QF_t-F_{t+1}\|\le\delta_*,
 \qquad
 \|(R_{e_i}-e(e_i\cdot L^t y))F_t\|\le\delta_* .
\]
The fixed native anchor \(l_1=(7,0)\) is a bounded word of primitive e1 and \(l_2=e_2\). Their phased defects are also \(\le C\delta_*+O(N^{-\gamma'})\) by the true fixed multiplication law. Decrease \(\gamma\) in (3) once to absorb all such errors, and enlarge C in \(\delta_*\). There is no growing-word approximation from the size p.

If \(y=0\) then \(p=1\), and the actual traceless one-copy phase-uniform joint gap TRACE1551 applied to \(F_0\) gives \(\delta_*\ge c/\log N\).

Otherwise put \(G_t=(I-P_{\rm sc})|F_t|\) and \(G'_t=(I-P_{\rm sc})|F_t^*|\) as one-copy physical matrices. Both sequences are exactly p-periodic because the global phase \(\xi\) disappears. Modulus Hilbert--Schmidt Lipschitz gives true temporal residuals \(\|QG_t-G_{t+1}\|,\|QG'_t-G'_{t+1}\|\le C\delta_*\), and removes the anchor phases, leaving unphased defects \(\le C\delta_*\). The normalized cyclic DFT, as in the actual dyadic-sublattice proof, sends each temporal residual to \(Q-\omega\) on its own unit Fourier phase \(\omega^p=1\). Apply squared TRACE1551 and cyclic Parseval; thus
\[
  \sum_{t=0}^{p-1}\big(\|G_t\|^2+\|G'_t\|^2\big)
                  \le C p(\log N)^2\delta_*^2 .
\]
In particular the two moduli at t=0 differ from their projected scalar parts in HS norm at most \(C\sqrt K\log N\,\delta_*\). Their HS norms are one and scalar coefficients nonnegative. Replace both by \(I/\sqrt N\) with the same bound up to factor two; Schatten Hölder then gives both \(F_0 F_0^*\) and \(F_0^*F_0\) trace norm distance from \(I/N\) at most \(C\sqrt K\log N\,\delta_*\).

Since y has denominator at most \(C\lambda^K\), a primitive e_i has phase \(\alpha=e(e_i\cdot y)\) with \(|1-\alpha|\ge c\lambda^{-K}\). Use the actual primitive holonomy \(W_{e_i}\), whose normalized trace magnitude is bounded below by the fixed nonzero constant of TRACE1613 §2 at literal \(\tau\). Its true phased defect on \(F_0\) is \(\le\delta_*\) from (5). The exact trace identity
\[
 \operatorname{Tr}(W F_0F_0^*)-\alpha\operatorname{Tr}(W F_0^*F_0)
             =\operatorname{Tr}((W F_0-\alpha F_0 W)F_0^*)
\]
and the two preceding scalar replacements prove
\[
             c\lambda^{-K}\le C\sqrt K\log N\,\delta_* .
\]
Combining with the bound in (5) (the zero-character case is stronger) gives
\[
       C K^3\lambda^{4K}\sqrt\epsilon
                 \ge {c\lambda^{-K}\over\sqrt K\log N},
 \qquad
       \epsilon\ge {c\over K^7\lambda^{10K}(\log N)^2}.
\]
Absorb the fixed constant in (3). The cases in which initial polar normalization or final block-smallness failed already have stronger lower bounds, since the assumed smallness would follow from the strict negation of the displayed final inequality with a sufficiently small constant c. This proves (1), with constants indeed independent of K. The proof uses fixed native holonomy words, exact finite cyclic model evolution of length p, and exact phase-uniform gap/trace inequalities; none of the actual long-time Egorov or moving-tube constants enter as K grows.

For \(D\le C_0N^{-a}\), put \(a_0=\min(a,\gamma)>0\). If \(\sigma^2\ge C'_a/\log N\) for a sufficiently large fixed \(C'_a\), then \(K\le c_a\log N\) for large N with \(10 c_a\log\lambda<a_0/2\). The left side of (1) is \(O((\log N)^{3/2}N^{-a_0})\); its right side is at least \(c_a'(\log N)^{-9}N^{-a_0/2}\). These are incompatible eventually. This establishes (2).

## 4. True two-copy common near-modes in either opposite-sign pairing

For actual two-copy X use the grouping \(K_1\otimes K_1\) into either ordered or crossed opposite-sign adjoint pairs. Suppose X unit and orthogonal to the two Haar/permutation lines, with total common-clock phase defect and the two fixed collective anchor defects bounded by \(C_0N^{-a}\). The scalar×scalar component in either pairing is exactly zero. The scalar×traceless and traceless×scalar projections have norms \(O(\log N\,D)\): each reduces all product tests, and their projected defects reduce to the actual one-copy phase-uniform gap with the same unit phase. Thus after projecting to \(K_0\otimes K_0\) and normalizing, the vector changes in norm by \(O(\log N\,D)\), and the tested defects are still \(O(D)\) because the sector projection commutes all tests and normalization tends to one. Apply (2) to this vector with the other physical operator factor as the spectator. The original reduced density differs in trace norm by \(O(\log N\,D)=o(1/\log N)\), by pure-state trace distance and partial trace contraction. Consequently each selected first-factor operator-Schmidt density, and by exchanging the two factors each second-factor one, has maximal eigenvalue \(O_a(1/\log N)\), in both pairings. Their von Neumann entropies are at least \(\log\log N-O_a(1)\) since total mass is one; any exact Schmidt rank must be at least \(c_a\log N\). No full polynomial one-design defect assumption was required. This is an actual quantitative restriction on arbitrary near-charge entangled states at inverse-power residuals, not an assumption that they lie in a bounded-rank regime.

This theorem makes the earlier periodic-cycle log^−2 estimate quantitative in the effective cutoff K, and strengthens the previously qualitative operator-Schmidt delocalization TRACE1302. For fixed K it does not improve the sharp log^−1 bound of the quadratic-compression companion to TRACE1813. It permits slowly growing K through the explicit exponential loss. It does **not** preclude dense high-rank common near-charge states, give a broad monitored half-gap on the full high sector, or imply any pinned BGS limit. The Hall matching, periodic rational grid separation and modulus trace argument are finite elementary stability steps combined with the actual fixed primitive holonomy multiplicativity, nonzero primitive trace means, and sharp one-copy joint phase gap.
