# Native mixed kicks exclude commuting arithmetic cocycles and admit exact projectively free words

**Stable claim:** BGS-TRACE-1161.

**Scope and distinction.** The separate fixed nonlinear odd-skew comparison theorem preserves a rational position Lagrangian fibration and an exact finite multiplier algebra: the underlying permutation cycles are inversion-symmetric and an odd diagonal multiplier is an exact finite-grid coboundary. Its weighted monomial quantum operator is isospectral to its unweighted permutation for every modulus in the arithmetic tower. For the actual two-dimensional BGS map below, neither a rational classical linear polarization nor the corresponding exact quantum Weyl multiplier algebra can be preserved. These are rigorous exclusions of that specialized mechanism, not a proof of generic BGS or of the canonical \(V_N\).

Use the unchanged FM-001 notation
\[
 U_N(t)=e^{itA_N}M_N,\quad t=N10^{-80},\quad
 S=\begin{pmatrix}3&4\\2&3\end{pmatrix},\quad
 F_\tau=\Phi_g^{-\kappa}\circ S^{-1},\quad \kappa=\tau/(2\pi),\quad \tau=10^{-80},
\]
where the actual ordinary-half symbol \(g\) is the one in *Fixed frozen model: exact Weyl dictionary, trivial C1 centralizer, and no C1 reversor* (FM-001 §1, formula (1)). Its Hessian at the critical fixed origin is \(\operatorname{diag}(b,0)\), \(b/\pi^2=-19606/125\ne0\) (FM-001 §3.2); its flow generator is \(X_g=(g_p,-g_q)\).

## A1. Classical exclusion of a constant polarization and a rational circle factor

There is no nonzero fixed line \(E\subset\mathbb R^2\) with \(DF_\tau(x)E=E\) at every torus point x, even permitting irrational slope. Indeed a lift has form \(S^{-1}x+v(x)\), v periodic smooth (the lifted Hamiltonian flow is an identity lift plus periodic displacement). Therefore \(\int_{\mathbb T^2} DF_\tau=S^{-1}\). If \(DF_\tau(x)E\subset E\) everywhere, averaging yields \(S^{-1}E\subset E\); by invertibility E is an eigendirection. At the fixed origin the Hamiltonian variational generator \(J\operatorname{Hess}g(0)=\left(\begin{smallmatrix}0&0\\-b&0\end{smallmatrix}\right)\) squares to zero. Hence the actual derivative is exactly
\[
 DF_\tau(0)=\begin{pmatrix}1&0\\\kappa b&1\end{pmatrix}S^{-1}.
\]
If E were an eigendirection of \(S^{-1}\) preserved by \(DF_\tau(0)\), it would be preserved by the nontrivial shear on the right of the displayed action, namely the first matrix. Its unique invariant line is the vertical coordinate axis; but \(S^{-1}(0,1)^T=(-4,3)^T\) is not vertical. Contradiction.

More generally, there is no circle semiconjugacy \(\pi:\mathbb T^2\to\mathbb T\) with nonzero induced integral cohomology class \(\ell\in H^1(\mathbb T^2;\mathbb Z)\) and continuous circle map \(f\) satisfying \(\pi\circ F_\tau=f\circ\pi\). Such an identity would imply \(S^{-T}\ell=(\deg f)\ell\), impossible since both eigenvalues \(3\pm2\sqrt2\) are irrational. This includes every nonconstant rational linear angle factor. No general arbitrary nonlinear null-homotopic factor assertion is included.

## A2. Exact finite quantum exclusion of any nontrivial commutative Weyl subgroup

Use raw modular Weyls \(D_h\) with \(h\in(\mathbb Z/N)^2\); their conjugation relation is \(D_vD_hD_v^{-1}=e_N(\omega(v,h))D_h\), and they form an orthonormal basis in normalized Hilbert--Schmidt inner product. Let \(H\) be any isotropic additive subgroup of the modular label plane and \(\mathcal D_H=\mathrm{span}_{\mathbb C}\{D_h:h\in H\}\), a unital commutative finite-dimensional *-algebra. No cyclicity or maximality hypothesis. For every odd \(N\ge11\) and every nonzero real algebraic \(t\), the actual \(U_N(t)\) cannot normalize \(\mathcal D_H\) unless \(H=0\).

To prove, assume \(U_N(t)\mathcal D_H U_N(t)^{-1}=\mathcal D_H\). For every \(h\in H,w\notin H\),
\[
 \operatorname{tr}_N(D_w^*e^{itA_N}M_ND_hM_N^{-1}e^{-itA_N})=0.
\]
All entries of \(A_N,M_N,D_h,D_w\) are algebraic (a common metaplectic scalar cancels). The distinct real eigenvalues \(a_j\) of \(A_N\) and their spectral projectors are algebraic even with multiplicities, using interpolation on the distinct eigenvalues. Consequently each displayed scalar is a finite exponential polynomial in the real parameter with algebraic coefficients and frequencies \(a_j-a_k\). Collect equal frequencies. The same Lindemann--Weierstrass application as in FM-008 and TRACE-782 makes vanishing at nonzero algebraic t equivalent to identically vanishing. Thus \(U_N(s)\) normalizes \(\mathcal D_H\) for every real s, dimension preserving inclusion being equality. At \(s=0\), \(M_N\) normalizes it. It follows that \(e^{isA_N}=U_N(s)M_N^{-1}\) normalizes it for every real s. The automorphism group of a finite-dimensional commutative unital *-algebra acts by a finite permutation of its minimal projections; a continuous path from the identity must act trivially. Thus \([A_N,D_h]=0\) for every \(h\in H\).

The actual raw Weyl coefficients at the two coordinate labels \((1,0),(0,1)\) are nonzero for every odd \(N\ge11\), explicitly documented and checked in TRACE-782 §4 (scaled by 4000 they are \(200-20i\) and \(-12-16i\) in that note's label convention). Weyl conjugation multiplies these coefficients by the corresponding symplectic characters. Commutation with \(D_h\) therefore forces both \(\omega(h,(1,0))\equiv0\) and \(\omega(h,(0,1))\equiv0\bmod N\), hence \(h=0\). This excludes exact normalization even when the modular polarization varies with N, unlike just the fixed-real-line statement, and includes every cyclic primitive Weyl diagonal algebra. It does not give a quantitative uniform gap for such moving choices.

A complementary all-power exclusion on the native \(N=41^n\) follows immediately from prior TRACE-782 §§1–2, which already proves that an invertible algebraic-entry matrix commuting with any nonzero power of \(U_N(t)\) must be scalar. Suppose \(U_N(t)^m\) with integer \(m\ne0\) normalizes a nontrivial finite commutative unital *-algebra whose minimal orthogonal projections have algebraic entries. Its action permutes finitely many minimal projections, so some positive permutation order k makes \(U_N(t)^{mk}\) commute with every such projection \(P\). For a proper nonzero P the matrix \(I+P\) is invertible algebraic and nonscalar, contradicting TRACE-782. Thus no such algebraic polarization exists for **any nonzero power**, including algebraic basis changes depending arbitrarily on N. This all-power statement is explicitly a corollary of the prior theorem, not a new independence proof.

## A3. Quantitative fixed rational polarization obstruction in normalized Hilbert--Schmidt norm

Fix a primitive nonzero integer Fourier frequency \(\ell\in\mathbb Z^2\) independently of N. Let \(W_\ell\) be its ordinary-midpoint Weyl quantization and let \(\mathcal D_{\ell,N}\) be the span of its modular Weyl powers (ordinary signs do not alter the span). Label convention from FM-001 maps frequency \((k,\ell_p)\) to shift/modulation label \((\ell_p,k)\); one may use the same fixed swap throughout. Write \(\mathcal E_{\ell,N}\) for the normalized-HS orthogonal projection onto that algebra, and \(E_\ell\) for the \(L^2(\mathbb T^2)\) projection onto Fourier support \(\mathbb Z\ell\). Then for the exact literal pin,
\[
 \lim_{N=41^n\to\infty}
 \|(I-\mathcal E_{\ell,N})U_N^*W_\ell U_N\|_{2,N}
      =d_\ell:=\|(I-E_\ell)e^{2\pi i\ell\cdot F_\tau}\|_{L^2}>0. \tag{A}
\]
Here fixed-time ordinary-symbol Egorov gives \(U_N^*W_\ell U_N=\operatorname{Op}_N(e_\ell\circ F_\tau)+o_{\rm op}(1)\), using the unchanged FM-001 dictionary. For any fixed smooth symbol, first finitely truncate its absolutely summable Fourier expansion. Those finitely many frequencies are alias-free eventually; every fixed integer frequency u outside \(\mathbb Z\ell\) has nonzero integer determinant with primitive \(\ell\), so its modular reduction cannot lie in the cyclic line generated by \(\ell\) for all sufficiently large N. Conversely each integer multiple of \(\ell\) always lies there. Orthogonality gives equality of the finite-truncated quantum and classical projected norms eventually. The Fourier \(\ell^1\) tails bound both errors uniformly (and operator norm bounds normalized HS norm), giving (A).

For strict positivity, \(e_\ell\circ F_\tau\) is a smooth everywhere unit-modulus circle-valued function of winding cohomology \(S^{-T}\ell\); this follows from the lift in §1. If its Fourier support lay in \(\mathbb Z\ell\), its absolutely convergent expansion would factor as a smooth circle-valued function of \(\ell\cdot x\). Its winding vector would then be an integer multiple of \(\ell\), impossible. This proves \(d_\ell>0\) for each fixed primitive \(\ell\). In particular for any unitary \(V_N\) normalizing \(\mathcal D_{\ell,N}\), the unitary telescope
\[
 \|U_N^*W_\ell U_N-V_N^*W_\ell V_N\|_{2,N}
       \le2\|U_N-V_N\|_{2,N}
\]
and the vanishing second leakage give \(\liminf\|U_N-V_N\|_{2,N}\ge d_\ell/2>0\), uniformly over such normalizers for this fixed \(\ell\). For small fixed \(\ell\), the \(O(\tau)\) classical displacement from \(S^{-1}\) yields \(d_\ell\ge1-C\tau|\ell|\) by comparison with the bare frequency \(S^{-T}\ell\) lying outside \(\mathbb Z\ell\). No uniformity over growing \(\ell_N\) follows by this argument.

## A4. Exact nontrivial permutation cycle spectrum exclusion, and boundaries

FM-008 §4 already proves for the native tower simple spectrum of \(U_N(t)\) at nonzero algebraic t, and that no ratio of distinct eigenvalues is algebraic (in particular no ratio is a root of unity). The same property holds for all nonzero powers: a nontrivial algebraic ratio of powered eigenvalues would imply the original ratio is algebraic. Equivalently simplicity of all powers follows at once. Any weighted monomial unitary having a permutation cycle of length \(d\ge2\) carries on that cycle the d roots of its phase product; their ratios contain a nontrivial d-th root of unity. Thus the literal \(U_N(t)\), or a nonzero power, cannot be isospectral to any monomial unitary with a nontrivial permutation cycle, regardless of conjugating basis or algebraicity, even up to scalar phase. The diagonal (identity-permutation) representative in an arbitrary eigenbasis is of course always possible; this is not an exclusion of arbitrary diagonal representations or arbitrary moving MASAs.

More precisely any invariant finite commutative algebra has its minimal projection ranges permuted by the unitary. A cycle of length \(d\ge2\) among those equal-dimensional orthogonal ranges gives a nonzero reducing block on which multiplication of alternating ranges by powers of a primitive d-th root projectively conjugates the compressed unitary to that scalar multiple, forcing root-of-unity eigenvalue ratios. Thus on the actual tower every such invariant commutative algebra is fixed **pointwise**, and an invariant MASA must be the spectral one (simple spectrum). Its nontrivial projections cannot be algebraic by §2's all-power corollary. Arbitrary algebraic bases can approximate a spectral basis, so no uniform gap over all algebraically chosen MASAs is asserted; (A) concerns only the fixed physically specified Weyl polarization.

The odd-skew comparator mechanism uses nontrivial permutation cycles, a rational invariant classical fibration, and an exact commuting multiplier coboundary, each crucial to its exact arithmetic isospectrality; the literal pin is excluded from this mechanism by the results above. Exact algebraic exclusion gives no lower bound on *approximate* root-of-unity spectral clustering, and (A) gives no Heisenberg-time full trace bound. The canonical \(8/3\) problem remains open. Prior art: TRACE-455 concerns coordinate monomial symmetries of intensity matrices, not normalization of every modular Weyl subgroup; TRACE-782 all-power algebraic commutant and FM-008 spectral simplicity/nonresonance are stated antecedents; the new content here is the explicit classical/quantum polarization comparison and the fixed-frequency semiclassical leakage limit, not a claim of independent new spectral simplicity.

## B. Exact half-Pell root and noncommuting algebraic kick words

**Scope.** Original odd \(N=41^n,\ n\ge1\), zero character, literal \(A_N,M_N\), coupling \(t_N=N10^{-80}\). Raw modular Weyls \(D_{q,p}f(x)=e_N(q(x+p/2))f(x+p)\), \(e_N(v)=e^{2\pi i v/N}\). The exact bare label covariance matrix is \(C=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), in this label orientation, i.e. \(M_N D_v M_N^{-1}=D_{Cv}\) up to the fixed harmless Weyl/metaplectic phase convention. Put \(T=5N/41\), the odd exact order of \(C\bmod N\). Conclusions below concern actual generator and exact noncommuting kick relations, not any asymptotic canonical form factor.

### B1. The nontrivial arithmetic half-root

Choose the compatible \(41\)-adic root \(s^2=2,\ s\equiv17\pmod{41}\). Let \(s_n\) be its image modulo \(N\) and \(k_n\in\{0,\ldots,N-1\}\) the representative of \(s_n^{-1}\). The exact half-Pell label root is
\[
 R_n=C^{(T+1)/2}\equiv s_n^{-1}B\pmod N,\qquad
 B=\begin{pmatrix}2&1\\2&2\end{pmatrix}.                 \tag{1}
\]
Indeed \(B^2=2C\), \(\det B=2\), so the right side is symplectic and squares to \(C\). Modulo \(41\), \(C\) has eigenvalues \(3\pm2s=37,10\), both order five. In their shared eigenlines \(s^{-1}B\) has eigenvalues \(s+1,s-1=18,16\); they equal \(37^3,10^3\) modulo 41 and both have order five. Consequently \((s_n^{-1}B)^T\equiv I\pmod{41}\) and its square is \(C^T\equiv I\pmod N\). If \(Y^2=I\) and \(Y\equiv I\pmod{41}\), then \(Y+I\) is invertible modulo \(N\), hence \((Y-I)(Y+I)=0\) gives \(Y=I\). Thus \((s_n^{-1}B)^T=I\) too. Since \(T\) is odd, \((s_n^{-1}B)^{T+1}=s_n^{-1}B\), proving (1).

### B2. Exact finite-support generator commutator and quantitative limsup

Write \(A_N=\sum_{v\in\mathcal S}a_v D_v\), with the fixed physical raw Weyl Laurent coefficients. For \(N\ge41\) the support \(\mathcal S\subset\{(q,p): |q|\le9,\ |p|\le1\}\) has no aliases. The axis coefficient \(a_{(0,1)}=(-12-16i)/4000\) is nonzero from the literal raw symbol as explicitly checked in TRACE-782 §4; its modulus is \(20/4000=1/200\). The scalar coefficient is zero: the actual symbol is traceless (the \(\frac1{10} r\) constant coefficient cancels \(-1/10\), and the other terms have zero constant coefficient). In particular \(A_N\) is nonzero, traceless, and has positive maximum and negative minimum eigenvalues.

Let \(J=(T+1)/2\), \(A_R=M_N^J A_N M_N^{-J}\). In the exact raw Weyl normalization any fixed conjugation phase on \(D_{R_n w}\) has modulus one. In the standard zero-character normalization the phase is one, but the norm calculation below needs only its modulus. For all sufficiently large n the map \((v,w)\mapsto v+R_n w\) on \(\mathcal S^2\) is injective modulo \(N\). If this failed for infinitely many n, choose fixed distinct pairs by finiteness of the support. Passing through the compatible powers of 41 gives in \(\mathbb Q_{41}^2\)
\[
 v-v'=-s^{-1}B(w-w').
\]
If \(w\ne w'\), the integer vector \(B(w-w')\ne0\), and one coordinate of the equality would make \(s^{-1}\in\mathbb Q\), impossible because \(2(s^{-1})^2=1\). If \(w=w'\), the equality also forces \(v=v'\), a contradiction.

Use \(\omega(v,u)=q p'-p q'\) (reversing the overall sign convention leaves the formulas below unchanged). Raw Weyl multiplication gives \([D_v,D_u]=(e_N(\omega(v,u)/2)-e_N(-\omega(v,u)/2))D_{v+u}\), where the halves are modular; the modulus squared of the scalar is \(4\sin^2(\pi\omega(v,u)/N)\) regardless of the lift for \(\omega\). Orthogonality of distinct Weyls in normalized HS and the injectivity just proved give the **exact** finite support identity for every sufficiently large n,
\[
 \|[A_N,A_R]\|_{2,N}^{\,2}
 =4\sum_{v,w\in\mathcal S}|a_v|^2|a_w|^2
       \sin^2\!\left(\frac{\pi k_n\,\omega(v,Bw)}N\right).     \tag{2}
\]
For \(v=w=(0,1)\), \(Bw=(1,2)\), so \(|\omega(v,Bw)|=1\). Consequently
\[
 \|[A_N,A_R]\|_{2,N}^{\,2}\ge4(1/200)^4\sin^2(\pi k_n/N)>0                 \tag{3}
\]
for every sufficiently large n. This is exact noncommutation, not a finite truncation of the product of kicks.

There is an explicit uniform limsup lower bound. Put \(x_n=k_n/41^n\); compatibility of \(41\)-adic digits gives \(x_{n+1}=(x_n+d_n)/41\) with integer \(d_n\in\{0,\ldots,40\}\). We claim
\[
 \limsup_n \operatorname{dist}(x_n,\mathbb Z)\ge1/42.                    \tag{4}
\]
Otherwise for some \(\delta<1/42\), eventually all \(x_n\) belong to \([0,\delta]\cup[1-\delta,1]\). A transition from the first component to the second is impossible because \((\delta+40)/41<1-\delta\). A transition from the second component to the first is impossible because \((1-\delta)/41>\delta\). Thus the sequence eventually stays in one component. In the first, any digit \(d_n\ge1\) gives \(x_{n+1}\ge1/41>\delta\), impossible; all tail digits must be zero. In the second, \(d_n\le39\) gives \(x_{n+1}\le40/41<1-\delta\), impossible; all tail digits must be 40. Either case makes the \(41\)-adic number \(s^{-1}\) an ordinary integer (a negative integer for an all-40 tail), contradicting \(2(s^{-1})^2=1\). This proves (4) and then
\[
 \boxed{\limsup_n\|[A_N,A_R]\|_{2,N}^{\,2}
              \ge 4(1/200)^4\sin^2(\pi/42)>0.}                       \tag{5}
\]
In fact (2) and the finiteness of its fixed integer frequencies show that \(\|[A_N,A_R]\|_{2,N}\to0\) on any subsequence if and only if \(\operatorname{dist}(x_n,\mathbb Z)\to0\) on that subsequence. No general statement about distribution of \(41\)-adic digits, nor a lower bound at every n independent of n, is made.

### B3. Exact noncommutation of the *exponential* kicks at every literal algebraic pin

Let \(K_0(t)=e^{itA_N}\), \(K_J(t)=e^{itA_R}\). If \(K_0(t)K_J(t)=cK_J(t)K_0(t)\) at any nonzero real algebraic \(t\), the determinant implies \(c^N=1\), so c is algebraic. Every entry of both sides as a function of complex \(z\) is a finite exponential sum with algebraic coefficients and algebraic exponents of the form \(i a\) with \(a\) a sum of eigenvalues of \(A_N\). Lindemann–Weierstrass after grouping equal exponents implies the identity holds for all \(z\), precisely as in TRACE-782 §1. At \(z=0\) it forces \(c=1\), and its second Taylor coefficient then forces \([A_N,A_R]=0\), contradictory to (3). Hence the actual half-period pair of kick matrices does not even commute projectively at the literal \(t_N\), for all sufficiently large n. The limsup lower bound (5) is only a bound on the **generator** commutator; an analytic identity transfer is not a quantitative estimate of the exponential commutator at \(t_N\).

### B4. Stronger exact word obstruction for all conjugated kicks with consecutive residues distinct modulo five

We give an exact finite-dimensional result stronger than fixed-word asymptotic freeness. Use \(K_j(z)=M_N^j e^{izA_N} M_N^{-j}=e^{izA_j}\), \(A_j=M_N^j A_N M_N^{-j}\). All these matrices have algebraic exponential-polynomial entries in \(z\).

**Cross-eigenline input.** For every integer \(d\) with \(5\nmid d\), all matrix entries of \(M_N^d\) in an eigenbasis of \(A_N\) are nonzero. To establish it, \(C^d\bmod41\) has a nonzero symplectic offdiagonal entry because it is diagonalizable with eigenvalues \(37^d,10^d\), and those eigenvalues can coincide only if \(5\mid d\). Both offdiagonal entries are then units modulo \(N=41^n\). The exact finite Weil kernel for a symplectic matrix with this invertible offdiagonal is, up to common scalar, \(N^{-1/2}u_x w_y e_N(\kappa xy)\) with \(u_x,w_y\) roots of unity and \(\kappa\) a unit modulo \(N\). This kernel formula also follows directly by solving the two intertwining recurrences for the basic modulation and translation (the invertible offdiagonal gives the primitive bilinear coefficient); only the constant \(5\)-adic valuations of entries are needed here. In the same raw convention, for \(G=\begin{pmatrix}a&b\\c&d\end{pmatrix}\), \(c\) a unit, the intertwining equations give \(V_{x+c,y}=e_N(y-a(x+c/2))V_{xy}\), then \(V_{0,y-1}=V_{0,y}e_N(dy/c-d/(2c))\), since \(ad-bc=1\). Solving both yields \(V_{xy}=C_0e_N(-ax^2/(2c)+xy/c-dy^2/(2c))\), with \(|C_0|=N^{-1/2}\) by unitarity. Thus the kernel and flat valuation used here follow directly, with modular division throughout. Choose the common phase algebraic, which is immaterial to nonzero matrix entries. Since \(5\nmid N\), all these entries have the same \(5\)-adic valuation (zero in this normalization).

For completeness apply the r=1 pivot proof of FM-008, §§1 and 3, in its actual ordered Jacobi path coordinates. The algebraic scaling of \(A_N\) by a diagonal \(D\) with strictly increasing \(5\)-adic entry valuations gives a scalar multiple \(\widetilde A=\sigma D^{-1}(1000 A_N)D\) whose integral reduction is the upper nilpotent Jordan block \(J_0\) with ones above the diagonal. Its eigenvalues reduce to zero; the real \(A_N\) spectrum is simple by FM-008. Normalize arbitrary left and right algebraic eigenvectors of \(\widetilde A\) to primitive integral vectors (some coordinate a unit). They reduce, respectively, to nonzero multiples of \(e_{N-1}^{\mathsf T}\) and \(e_0\), since these are the one-dimensional left and right kernels of \(J_0\). The entries of \(D^{-1} M_N^d D\) have exactly the row/column valuation shifts from \(D\) added to one common valuation. Thus its unique least-valuation entry is \((N-1,0)\); after dividing by that entry the reduction is \(E_{N-1,0}\). The contraction of any primitive left and right eigenvectors through this rescaled operator is a nonzero residue. Undoing the scaling gives the nonzero contraction of the corresponding left and right \(A_N\)-eigenvectors through \(M_N^d\). Since \(A_N\) is Hermitian with simple spectrum, its left eigenvector is proportional to the Hermitian adjoint of its corresponding right eigenvector. This proves the cross-eigenline assertion without needing a quantitative lower bound on the contraction.

Consider a finite word written in nonzero integer blocks
\[
 W(z)=K_{j_1}(z)^{m_1}\cdots K_{j_\ell}(z)^{m_\ell},\qquad
 \ell\ge1,\ m_i\ne0,\qquad 5\nmid(j_{i+1}-j_i)\ (1\le i<\ell).
\]
At any nonzero real algebraic \(t\), an equation \(W(t)=cI\) is impossible. To prove this, \(\det K_j(z)=1\) by \(\operatorname{Tr}A_N=0\), hence \(c^N=1\). Lindemann–Weierstrass transfers the matrix identity to all complex \(z\), forcing \(c=1\) at \(z=0\). Set \(z=is\) with \(s\to+\infty\). Let \(a_{\min}<0<a_{\max}\) be the simple extrema of \(A_N\). In a positive block \(m_i>0\) the leading term of \(e^{-s m_i A_{j_i}}\) is \(e^{s m_i(-a_{\min})}P_{j_i,\min}\); in a negative block \(m_i<0\) it is \(e^{s|m_i| a_{\max}}P_{j_i,\max}\). These are norm limits after removal of the displayed exponential, for each fixed \(N\) and word. Thus after removal of a strictly growing factor \(e^{s\Lambda}\), \(\Lambda=\sum_{m_i>0}m_i(-a_{\min})+\sum_{m_i<0}|m_i|a_{\max}>0\), the word converges in norm to the product of these rank-one projections. Each consecutive inner product between their eigenlines is nonzero by the cross-eigenline input for \(M_N^{j_{i+1}-j_i}\), so their product is a nonzero rank-one operator. Therefore \(\|W(is)\|\) grows exponentially, contradicting \(W(z)\equiv I\).

In particular any set of indices \(j\) with pairwise distinct residues modulo 5 (up to five indices) gives **exact projective freeness** of the corresponding kicks at each fixed \(N=41^n\), at every nonzero real algebraic \(t\): every nontrivial reduced word after combining consecutive powers has the above adjacent-displacement property. The literal half-kick indices \(0,J\) are such a pair since \(J\equiv3\pmod5\). This conclusion is independent of word length for a fixed \(N\), unlike previously established fixed-word asymptotic Haar freeness.

If also \(5\nmid(j_1-j_\ell)\) in a word with \(\ell\ge2\), its trace at the literal pin is transcendental: after analytic transfer of any putative algebraic trace value, the imaginary-time leading product has nonzero trace because the last-to-first extreme-line contraction is nonzero as well. The same holds for a single nonzero block by its unique dominant eigenspace. Thus all nontrivial cyclically reduced words in the above pairwise-distinct-residue generators have transcendental trace. Reduction by cyclic conjugacy gives this trace assertion for arbitrary nontrivial words in that free subset. The exact physical full Pell interaction word \(\prod_{j=0}^{T-1}K_j(t)\), with indices taken in its interaction-picture order (up to reversal depending on covariance convention), has consecutive differences \(\pm1\) and cyclic seam \(\pm(T-1)\), all nonzero mod5. Many half-paired reorderings likewise satisfy this neighboring-residue test. No relation with adjacent differences divisible by five is asserted here.

**Boundary.** Equations (1)–(5) reveal a literal noncommuting half-Pell arithmetic mechanism, with an explicit generator-commutator limsup lower bound. Exact projective freeness excludes exact cancellations between the corresponding exponential kick words at the algebraic physical time. It cannot be substituted for approximate noncommutation or an estimate on the full noncommuting product's trace. Neither the actual critical gap mass, the complete signed Heisenberg statistic, nor \(V_N\to8/3\) is resolved.

**Antecedents:** [FM-001](fixed_model_symmetry_theorem.md), [FM-008](frozen_algebraic_spectral_simplicity.md), [TRACE-782](physical_native_all_power_weyl_stabilizer.md), and the [odd-skew comparison theorem](fixed_nonlinear_odd_skew_exact_isospectral.md). The Lindemann–Weierstrass input is the same established theorem used in FM-008; no quantitative exponential-polynomial estimate is imported.

## C. Chronological direction asymmetry of squared traces

**Scope.** Actual \(N=41^n\), \(n\ge1\), literal fixed \(A=A_N\), raw zero-character \(M=M_N\), \(t_N=N10^{-80}\), \(T=5N/41\) odd, all algebraic nonzero real t including the pin. Put \(K_j(z)=M^j e^{izA} M^{-j}\) and compare the complete ordered interaction products, with no selected clocks or omitted kicks,
\[
 P_+(z)=K_0(z)K_1(z)\cdots K_{T-1}(z),\qquad
 P_-(z)=K_0(z)K_{T-1}(z)\cdots K_1(z).
\]
These are the forward cyclic Pell word and its reversed cyclic order. Scalar normalizations of M cancel from every \(K_j\). The actual prescribed \(U_N^T\) differs from \(P_+(t_N)\) by the bare scalar \(M^T\). The reverse is a comparison retaining the same factors with the opposite order, not a changed coupling. We prove exact trace and trace-square inequivalence at the physical time, not a quantitative lower bound on their difference.

### C1. Leading imaginary-time trace and cyclic seam

Let \(\xi I=M^T\) (Metaplectic bare covariance and irreducibility give a scalar of modulus one). Let \(v_\mathrm{lo},v_\mathrm{hi}\) be normalized eigenvectors for the simple extreme eigenvalues \(a_\mathrm{lo}<0<a_\mathrm{hi}\) of the actual traceless \(A\), simple by FM-008 (and \(7\nmid N\)). For either extreme, define \(d_\pm(v)=\langle v,M^{\pm1}v\rangle\neq0\) by FM-008 or the r=1 5-adic pivot already proved. At \(z=is\) as \(s\to+\infty\) select the lowest line; the leading trace of each ordered product is respectively
\[
 \operatorname{Tr}P_\pm(is)=e^{-sT a_\mathrm{lo}}
           \alpha_\pm(v_\mathrm{lo})(1+o(1)),
 \quad \alpha_+(v)=\xi^{-1}d_+(v)^T,\quad
       \alpha_-(v)=\xi d_-(v)^T .                           \tag{1}
\]
Indeed the trace of the product of the leading rank-one projections onto \(M^jv\) is the product of consecutive inner products, with cyclic seam \(M^{-(T-1)}=\xi^{-1}M\) in the forward order and \(M^{T-1}=\xi M^{-1}\) in the reverse order. Every factor is nonzero. The analogous \(z=-is\) leading trace selects the highest line, with factor \(e^{sT a_\mathrm{hi}}\alpha_\pm(v_\mathrm{hi})\). All limits are at fixed N and T; no uniform estimate in n is assumed.

For the trace ratio we can fix M to the actual raw unitary kernel
\[
 M_{xy}=N^{-1/2}e_N(-(3x^2-2xy+3y^2)/8),\quad
    e_N(b)=e^{2\pi i b/N},
\]
fractions modular. It is symmetric, so \(M^{-1}=\overline M\) entrywise. Its trace is a fourth root of unity: indeed \(\operatorname{Tr}M=N^{-1/2}\sum_x e_N(-x^2/2)\), an elementary normalized Gauss sum for odd prime power 41. Splitting \(x=r+41^{n-1}k\) gives the recurrence \(G(a;41^n)=41G(a;41^{n-2})\) for \(n\ge2\), multiplying the k-sum orthogonality enforcing \(41\mid r\) (unit coefficient a). At \(n=1\) additive orthogonality gives \(|G|=\sqrt{41}\); it is real because \(-1\) is a square modulo 41 (\(9^2=-1\bmod41\)). Thus for this normalization the Gauss value is actually \(\pm1\).

Also \(\xi\) is a fourth root of unity. To verify without choosing a convention for a linear finite Weil representation, choose \(c\in\mathbb S^1\) with \(c^T=\xi\) and put \(W=c^{-1}M\). The eigenvalues of \(W\) are \(T\)-th roots of unity. Its trace \(B\) is an algebraic integer in \(\mathbb Q(\zeta_T)\). For each automorphism of that cyclotomic field, \(\sigma_k(B)=\operatorname{Tr}W^k\) for \(k\) coprime to T, hence has modulus one: the exact bare Weyl covariance gives \(|\operatorname{Tr}M^k|^2=\#\ker(C^k-I\bmod N)=1\), since \(5\nmid k\) and the two eigenvalues of C modulo 41 have order 5. In particular \(B\ne0\). By the elementary Kronecker algebraic-integer theorem (all algebraic conjugates have modulus one), \(B\) is a root of unity. Such a root in \(\mathbb Q(\zeta_T)\) has order dividing \(2T\) for odd T: if its order is d then the compositum has primitive root of order \(\operatorname{lcm}(d,T)\), and equality of cyclotomic fields implies equality of Euler totients. Adding any prime or increasing an exponent strictly increases that totient except adjoining a single factor 2 to odd T. Thus \(B^T=\pm1\). Since \(c=\operatorname{Tr}M/B\) and the numerator is a fourth root of unity, \(\xi=c^T\) is one as claimed.

In the 5-adic Jacobi pivot of FM-008 the ordered path starts at \(x_0=h\), ends at \(x_{N-1}=-h\bmod N\), \(h=2^{-1}\bmod N\), by the unique missing link. For either extreme eigenline the ratio \(d_+(v)/d_-(v)\) is a 5-adic unit and its reduction equals the ratio of the corresponding bare corner entries of \(M,M^{-1}\): after \(D\)-scaling and dividing each by its minimum-valuation corner both reduce to \(E_{N-1,0}\), and the same primitive left/right eigenvectors contract to the same nonzero scalar. This reduction of the ratio is \( \bar\zeta_N^{-2h^2}\) by the exact raw kernel at row \(-h\), column \(h\). The overbar here denotes 5-adic reduction, not conjugation. Formula (1) implies
\[
 \overline{\alpha_+(v)/\alpha_-(v)}
       =\overline{\xi}^{-2}\bar\zeta_N^{-2T h^2}\ne1.             \tag{2}
\]
The second factor has exact order 41 since \(T=5N/41\) and \(2h^2\) is a 41-unit, whereas the first factor has order dividing two. Thus the leading imaginary-time trace coefficients differ for either extreme.

At an algebraic nonzero t both physical traces are nonzero by the exact cyclic word theorem (consecutive transitions and cyclic seams all nonzero mod5). A hypothetical algebraic trace ratio would give \(\operatorname{Tr}P_+(t)=c\operatorname{Tr}P_-(t)\) with algebraic c. Both entire trace families are finite exponential polynomials with algebraic coefficients and real algebraic frequencies. Group equal exponents and apply Lindemann–Weierstrass to transfer the relation to every complex z. At z=0 both traces are N, so c=1. Equation (2) contradicts equality of their leading trace coefficients at \(is\). Hence the chronological trace ratio is transcendental.

### C2. Sharper valuation: the bare diagonal contraction ratio distinguishes all generator eigenlines

We now prove a trace-*square* obstruction at the actual full Pell clock. This improves the preceding trace statement without using the root-of-unity phase calculation for \(\xi\).

Use \(B'=\sigma D^{-1}(1000 A)D\) from the 5-adic pivot, with ordered path as above. Its upper offdiagonal entries are exactly one, its diagonal entries \(d_r'\) have valuation \(\ge1/4\), lower entries valuation \(\ge1/2\); the diagonal D valuations increase by exactly \(3/4\) since \(5\nmid N\) and the raw nonzero r bond factors are valuation units. Every eigenvalue \(\beta\) of \(B'\) has \(v_5(\beta)\ge1/4\): a further diagonal rescaling with successive entries multiplied by an algebraic scalar of valuation \(1/4\) makes each matrix entry of valuation at least \(1/4\), then divide the whole matrix by that scalar and use integrality of the roots of its monic characteristic polynomial over the valuation ring.

Normalize the right primitive eigenvector components to \(\phi_j(\beta)\), \(0\le j<N\), with \(\phi_0=1\) (first coordinate nonzero by the irreducible tridiagonal recurrence). Its successive polynomials satisfy \(\phi_1(\beta)=\beta-d'_0\), and \(\phi_{j+1}=(\beta-d'_j)\phi_j-\ell'_{j-1}\phi_{j-1}\) with \(v_5(\ell')\ge1/2\). Normalize the left eigenvector in reverse order to \(\psi_s(\beta)\) (\(\psi_0=1,\ \psi_1=\beta-d'_{N-1}\)), with the identical reversed type recurrence, because reversing \(B'^{\mathsf T}\) again gives upper entries one and lower entries of valuation \(\ge1/2\). For all \(v_5(\beta),v_5(\beta')\ge1/4\), the recurrences imply
\[
 v_5(\phi_j(\beta)),\ v_5(\psi_j(\beta))\ge j/4,\qquad
 v_5\!\left(\frac{\phi_j(\beta)-\phi_j(\beta')}{\beta-\beta'}\right),
 \ v_5\!\left(\frac{\psi_j(\beta)-\psi_j(\beta')}{\beta-\beta'}\right)
 \ge (j-1)/4 \quad(j\ge1,\ \beta\ne\beta').                     \tag{3}
\]
Indeed the first bounds follow by induction using the displayed valuations of coefficients. For the divided difference of \(\phi_{j+1}\) use \((\beta-d'_j)\Delta\phi_j+\phi_j(\beta')-\ell'_{j-1}\Delta\phi_{j-1}\), all of valuation \(\ge j/4\), and similarly for \(\psi\); the base \(\Delta\phi_1=\Delta\psi_1=1\).

Define normalized contraction polynomials
\[
 S_\pm(\beta)=\sum_{r,c=0}^{N-1}\psi_{N-1-r}(\beta)\phi_c(\beta)
   \frac{(D^{-1}M^{\pm1}D)_{rc}}{(D^{-1}M^{\pm1}D)_{N-1,0}}.
\]
For an eigenvalue \(\beta\), these are the actual left/right contractions up to the same nonzero scaling of eigenvectors and the respective bare corner. In particular their ratio times the ratio of bare corner entries gives the physical contraction ratio \(\mathscr R(\beta)=d_+(v_\beta)/d_-(v_\beta)\). For each term put \(u=N-1-r+c\). Its coefficient has valuation exactly \(3u/4\) by the constant magnitude of all raw metaplectic entries in the 5-adic valuation and the exact successive increments of D. Thus (3) gives valuation at least \(u\) for that term, and at least \(u-1/4\) for its divided difference over distinct \(\beta,\beta'\) in this ball (use the product divided difference; constant components have zero derivative). The leading \(u=0\) term is exactly 1. All \(u\ge2\) terms therefore have valuation \(\ge2\), with divided difference \(\ge7/4\).

Set \(d=D_1/D_0=D_{N-1}/D_{N-2}=1/(\sigma b_0)\), where equality follows from the exact mirror symmetry of the ordered path endpoint bonds. Its valuation is \(3/4\). The two \(u=1\) terms are explicit:
\[
 S_\pm(\beta)=1+
     d\,e_N(\mp7/8)\big[(\beta-d'_0)+(\beta-d'_{N-1})\big]
        +E_\pm(\beta),                                      \tag{4}
\]
where \(v_5(E_\pm)\ge2\), \(v_5(\Delta E_\pm)\ge7/4\) on that ball. For the coefficient phase, the raw corner is at \(x=-h,y=h\) with \(2h=1\); incrementing \(y\) by 1 changes the quadratic exponent by \(-(-2x+6y+3)/8=-7/8\) modulo N. Decrementing x by 1 at fixed y gives the same increment by symmetry and simultaneous reflection of the quadratic. The inverse kernel conjugates those phases. These are exactly the two adjacent row/column offsets in (4).

It follows that \(S_\pm=1+O_5(\text{valuation}\ge1)\) and each is a unit on the ball. In the divided difference of \(S_+/S_-\) over \(\beta,\beta'\), the numerator is \((\Delta S_+)S_-(\beta')-S_+(\beta')(\Delta S_-)\), denominator a unit. Its unique lowest-valuation term is
\[
                         2d\,[e_N(-7/8)-e_N(7/8)]
\]
of valuation exactly \(3/4\): the phase difference is a unit, because the root \(e_N(1)\) remains primitive of order N modulo 5 and \(N=41^n\) is odd and prime to 7. All other contributions have valuation \(\ge7/4\) by (3)–(4), including the cross products from multiplying by \(S_\pm-1\). Thus for any distinct generator eigenvalues \(\beta,\beta'\)
\[
 v_5\!\left(\frac{\mathscr R(\beta)}{\mathscr R(\beta')}-1\right)
     =\frac34+v_5(\beta-\beta')\ \ge1,\qquad
             \mathscr R(\beta)/\mathscr R(\beta')\ne1.         \tag{5}
\]
Indeed the common bare corner ratio is a valuation unit and cancels from this quotient; the nonzero divided difference just established gives exact equality of valuations. In particular \(\mathscr R(\beta)^T\ne\mathscr R(\beta')^T\). Otherwise their quotient would be a T-th root of unity congruent to one modulo the valuation ideal. As \(T=5\cdot41^{n-1}\), the prime-to-5 factor of such a root reduces faithfully and must be trivial. Any nontrivial remaining primitive fifth root has valuation of its difference from one exactly \(1/4\), incompatible with (5). The identity root itself is excluded there.

### C3. Exact asymmetry of complete forward/reverse squared trace

Define the holomorphic squared-trace continuation \(Q_\pm(z)=\operatorname{Tr}P_\pm(z)\ \overline{\operatorname{Tr}P_\pm(\bar z)}\); at real t this equals the actual complete trace square. It is a finite exponential polynomial with algebraic coefficients and real algebraic frequencies. At \(z=is\) its leading growth is \(e^{sT(a_\mathrm{hi}-a_\mathrm{lo})}\), with respective coefficients
\(\alpha_\pm(v_\mathrm{lo})\,\overline{\alpha_\pm(v_\mathrm{hi})}\) by (1) and its high-line counterpart at \(-is\). They are nonzero. Their quotient is
\[
 \frac{\alpha_+(v_\mathrm{lo})\overline{\alpha_+(v_\mathrm{hi})}}
 {\alpha_-(v_\mathrm{lo})\overline{\alpha_-(v_\mathrm{hi})}}
         =\frac{\mathscr R(\beta_\mathrm{lo})^T}
                {\mathscr R(\beta_\mathrm{hi})^T}\ \ne1 .      \tag{6}
\]
Here \(\alpha_+(v)/\alpha_-(v)=\xi^{-2}\mathscr R(\beta)^T\) has ordinary complex modulus one since \(d_-=\overline{d_+}\), so complex conjugation inverts it, canceling \(\xi\). The unequal extreme eigenvalues remain distinct after scaling, and (5) proves the inequality.

If \(Q_+(t)-Q_-(t)\) were algebraic at a nonzero real algebraic t, Lindemann–Weierstrass applied to the grouped finite exponential sum of the difference minus that algebraic constant would force the difference to be that same constant identically in z. At z=0 both squares are \(N^2\), so the constant is zero. Equation (6) contradicts identity of leading imaginary-time coefficients. Thus
\[
       \boxed{\quad
       |\operatorname{Tr}P_+(N10^{-80})|^2-
       |\operatorname{Tr}P_-(N10^{-80})|^2
                 \text{ is a nonzero transcendental real number}
                 \quad(N=41^n,\ n\ge1).\quad}
\]
This is a strict exact chronological distinction of the **complete** Pell trace-square including every factor at the actual fixed coupling. Its sign and physical magnitude have not been determined. The \(5\)-adic valuations of analytic leading coefficients do not imply any real lower bound on the value of the exponential polynomial at the algebraic pin; no asymptotic canonical trace-sign or \(8/3\) conclusion is made.

### C4. All positive powers and the complete canonical weighted difference

The quotient in (5) is not any root of unity: a root of unity reducing to one at five has pure five-power order, and any nontrivial primitive order \(5^a\) has valuation \(v_5(\zeta-1)=1/(4\cdot5^{a-1})\le1/4\). This contradicts the finite valuation at least one in (5). Thus the ratio of the two extreme contraction ratios has no nonzero power equal to one. The same imaginary-time rank-one product argument compares every repeated full Pell word \(P_+^k\) and \(P_-^k\), for each positive integer \(k\); its leading squared-trace coefficient ratio is the extreme ratio to power \(kT\), unequal to one. In particular at the four canonical Pell clocks \(m=kT\), \(k=11,12,13,14\), the actual full squared traces of forward and backward cyclic orders differ exactly. The weighted four-clock subtotal difference is transcendental: the unique largest \(k\) among nonzero rational weights dominates imaginary-time growth; at zero the difference vanishes, and Lindemann--Weierstrass rules out an algebraic value at the literal coupling.

More generally define the distinct comparison maps \(U_+(z)=e^{izA}M\), the original, and \(U_-(z)=e^{izA}M^{-1}\), which retains the same literal Hamiltonian but reverses the bare linear propagator; this is not the inverse of \(U_+\). For each \(m\ge1\) their holomorphic trace-square continuations have at \(z=is\) leading exponential \(e^{sm(a_{\rm hi}-a_{\rm lo})}\), with ratio of leading coefficients \((\mathscr R(\beta_{\rm lo})/\mathscr R(\beta_{\rm hi}))^m\ne1\). This follows by the same rank-one limit of the product \((e^{-sA}M^{\pm1})^m\) and its high-line counterpart; all contractions are nonzero. Put
\[
 D_m(t)=|\operatorname{Tr}U_+(t)^m|^2-|\operatorname{Tr}U_-(t)^m|^2.
\]
At every nonzero real algebraic \(t\), the family \(\{1,D_m(t):m\ge1\}\) is linearly independent over algebraic numbers. Indeed any purported finite algebraic relation gives a finite exponential polynomial with algebraic frequencies and coefficients. Its unique largest positive clock has nonzero leading difference and strictly largest growth rate. The polynomial cannot vanish identically, hence cannot vanish at the stated algebraic \(t\). This proves, in particular, that the difference of the **complete** weighted canonical \(V_N(U_+)-V_N(U_-)\) is a nonzero transcendental real, for every native \(N\). Both bare values at \(z=0\) are the same strictly positive number by the bare Weyl fixed-point trace formula; therefore the ratio of the weighted positive values at the literal pin is also transcendental (an algebraic ratio would transfer identically and equal one at zero, contradicting the difference). No sign, useful metric lower bound or asymptotic separation is implied. This is a distinction of finite exact bare-direction reversal, not a proof of the canonical limit for either map.
