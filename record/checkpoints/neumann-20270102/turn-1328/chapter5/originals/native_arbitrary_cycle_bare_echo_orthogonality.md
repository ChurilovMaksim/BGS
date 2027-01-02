# Density-one Bloch-orbit *uniform* bare-echo escape, including adversarial invariant sheet laws

Fix FM-001 literally, \(N=41^n\), \(\tau=10^{-80}\), \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(H=L^{-T}\), \(G=S\circ\Phi_g^{\tau/(2\pi)}\), \(S=L^{-1}\). Let \(\mathcal X_m=\ker(H^m-I)\), \(B_{m,\chi}\) the bare unitary return and \(F_{m,\chi}\) the full actual unitary return on the same fibre; let \(F_{r,\chi},M_{r,\chi}:\chi\to H^r\chi\) be the actual and bare short paths, **not** short return monodromies except when the sheet returns. Put \(b_{m,\chi}=|\operatorname{tr}_N(B_{m,\chi}^*F_{m,\chi})|^2\). Our clock set is the integers in \([5N/4,7N/4]\).

**Theorem.** There exist subsets \(\mathcal C_N\) of relative cardinality tending to one and integers \(s_N\to\infty\) such that
\[
 \sup_{m\in\mathcal C_N}\ \max_{\chi\in\mathcal X_m}
 \sum_{t=0}^{s_N-1}b_{m,H^t\chi}\le 1+o(1).
\]
Consequently \(\sup_{m\in\mathcal C_N}\sup_{\nu:\ H_*\nu=\nu}\int b_{m,\chi}\,d\nu(\chi)\to0\), even for **a single adversarially chosen returning orbit** with its uniform measure. On every bounded-period sheet, the fidelity goes to zero uniformly at those clocks. There is no comparable pointwise inference for sheets whose period diverges. No explicit growth rate of \(s_N\) is asserted.

This is complementary to the all-clocks result for the **uniform whole-sheet ensemble** in `native_all_twist_bare_relative_fidelity_vanishes.md`, exact source `e4a9f70c`; that result need not control a small selected orbit. At the individual zero twist, maintained TRACE1513 actually has a *stronger* quantitative density-one estimate \(O((\log N)^{-1})\) for squared same-clock echoes and stronger all-clock readout. It is not a new zero-twist result, an unreferenced trace estimate, or a proof of cold BGS. In particular this proof never substitutes a twist sample or the bare dynamics for the unmodified spectral law.

### 1. Exact native mechanism and short-time classical non-affinity

We work in the normalized Hilbert–Schmidt geometry on each genuine comb. Let \(D_{r,\zeta}=F_{r,\chi}M_{r,\chi}^*\), \(\zeta=H^r\chi\). Flat-comb Weyl labels are those in `fixed_map_path_model.md` and the corrected `native_full_heisenberg_return_transcendence_and_one_common_pure_probe_checked.md` (`69d059e8`, §2). In these coordinates the bare adjoint at \(m\) maps \(W_0(v)\) to \(W_0(L^m v)\) times a unit scalar, including the actual deck and ordinary-midpoint phases. The unit scalar is never assumed independent across terms. All estimates below are uniform over those scalars and the genuine sheets. Integer translation labels may differ by a fixed sign or coordinate change when passing to torus displacements; absorb that fixed unimodular map into the integer test direction below. No new quantization is made.

At each fixed \(r\ge1\), \(D_{r,\zeta}\) has uniform fixed-time Egorov on every fixed smooth symbol for an analytic area-preserving map \(R_r\) of degree the identity: the relative classical map of \(G^r\) and \(S^r\). The choice of operator conjugation fixes the composition order; either is nontranslation iff \(G^r\) is not affine. For completeness, on the lifted flat square every fixed physical Fourier mode differs from the zero-gauge representative by \(e(\langle v,\tilde\zeta\rangle/N)\). The ordinary Weyl product on fixed smooth families has uniform operator error \(O(1/N)\) by absolute Fourier summability. Differentiating a fixed-time transported symbol against the finite physical generator and using the sine commutator gives fixed-time Egorov by Duhamel; conjugating by fixed-length bare paths uses exact metaplectic covariance. All twist lifts can be chosen in the bounded fundamental square; no error is multiplied by \(m\), and no numerical estimate at diverging \(r\) is used. Conjugation by a moving Weyl mode exactly translates each fixed test symbol.

None of the \(R_r\) is a translation. Indeed the lift of the single physical kick is \(x\mapsto x+d(x)\). Its field at Fourier mode \((1,0)\) is nonzero: \(\Re c_{10}=1/20\), and \(\|d-\tau X_g/(2\pi)\|_\infty\le (\tau/(2\pi))^2(400)(3000)/2\). Thus the corresponding Fourier coefficient of its displacement is nonzero at the literal coupling, so \(G\) is not affine. If \(G^r=T\) were affine with linear part \(S^r\), commutation of \(G\) with \(T\) in lift coordinates would give \(h(Tx)-S^rh(x)=c\) for the periodic nonlinear part \(h\) of \(G\) and a constant vector \(c\). Subtraction of the mean gives \(h_0(Tx)=S^r h_0(x)\); forward and backward iteration are both bounded, so hyperbolicity implies \(h_0=0\), contrary to non-affinity.

For fixed \(r\), write \(R_r(x)=x+d_r(x)\) in lift coordinates. Some nonzero integer frequency \(k_r\) has \(\widehat d_r(k_r)\ne0\). If \(R_rT_\delta R_r^{-1}\) agrees with a translation \(T_\epsilon\) on a set of positive area then real analyticity makes it a global equality. The identity \(R_r(x+\delta)=R_r(x)+\epsilon\) implies \(d_r(x+\delta)-d_r(x)\) is constant (modulo a continuous integer correction), zero by integration. Hence \(k_r\cdot\delta\in\mathbb Z\). No classification of the full translation-symmetry group is required, and no small-perturbation assumption on the iterated \(G^r\) is made.

It follows that, when \(\operatorname{dist}(k_r\cdot v/N,\mathbb Z)\ge\epsilon>0\),
\[
 \sup_{w,\zeta}\left|\operatorname{tr}_N\big(W_0(w)^*D_{r,\zeta}W_0(v)D_{r,\zeta}^*\big)\right|=o_{r,\epsilon}(1)
\]
uniformly over the indicated \(v\) as \(N\to\infty\). All label limits are taken on the compact torus of displacements. Along a convergent subsequence of \((v/N,w/N)\) the corresponding relative Egorov map has null fixed set by analyticity and the preceding paragraph, irrespective of the changing sheets. Its implementing unitary has normalized trace tending to zero: cover its closed fixed set by an open set of arbitrarily small area and the complement by neighborhoods disjoint from their images; apply a smooth real square partition of unity. Disjoint terms are \(o(1)\) by Egorov and products; the sum of small-neighborhood terms is bounded by the area's limsup using normalized HS Cauchy–Schwarz. This is the standard microlocal trace asymptotic mechanism (Marklof–O'Keefe, Nonlinearity 18 (2005), Prop. 5.1, [original paper](https://arxiv.org/abs/nlin/0404038), [DOI](https://doi.org/10.1088/0951-7715/18/1/015)); its use here is along uniformly quantized moving-character sequences. The test only invokes fixed smooth seminorms, not an operator-norm symbol estimate on the moving character itself.

### 2. Pell-conic strips without randomizing a single clock

Fix nonzero integer labels \(u\) and \(k=(A,B)\). For \(v=(x,y)=L^m u\pmod N\), put \(t=Ax+By\), \(z=Bx+2Ay\). Then
\[
 z^2-2t^2=\Delta Q(u)\pmod N,\quad \Delta=B^2-2A^2,\quad Q(u)=u_1^2-2u_2^2.
\]
Both fixed integers \(\Delta,Q(u)\) are nonzero. The map \((x,y)\mapsto (t,z)\) has at most \(|\Delta|\) preimages mod \(N\) at every pair, by integer Smith normal form. Each possible orbit point occurs only \(O_u(1)\) times in the macroscopic clock band. To see the period, remove \(41^s\) from the two fixed coordinates simultaneously. Over \(\mathbb Z_{41}\), 2 is a square with distinct opposite roots, so \(L\) diagonalizes with two reciprocal eigenunits. Modulo 41 they have exact order 5 and \(L^5=I+41D\) with \(D\) invertible modulo 41 (equivalently, one valuation-one eigen-difference forces the reciprocal to have the same valuation). Lifting binomially gives primitive-vector orbit period \(5\,41^{n-s-1}\) for \(n>s\): at least one eigencomponent of the reduced vector is a unit. The same holds for \(L^{-m}\).

For every interval \(I\) of residues modulo \(p^n=N\), \(p=41\), with \(\ell\) consecutive elements, the number of such clocks with \(t\in I\) is \(O_{u,k}(\ell+\sqrt N)\), with a cyclic interval split across its seam if necessary. Indeed if \(v_p(2t^2+C)=e\), \(C=\Delta Q(u)\ne0\), the number of square roots \(z\) mod \(p^n\) is at most \(2p^{\min(e,n)/2}\), also when \(e\ge n\). At level \(j\le n\), the number of solutions of \(2t^2+C=0\bmod p^j\) is bounded by a constant depending on \(C\), independently of \(j\). For \(j>v_p(C)\) either there are no roots or \(t=p^d t'\) with \(2d=v_p(C)\); the remaining unit congruence has at most two solutions mod \(p^{j-2d}\), each giving at most \(p^d\) lifts of \(t\bmod p^j\). Smaller \(j\) form a finite list. Therefore \(\#\{t\in I:v_p(2t^2+C)\ge j\}\le C'(\ell/p^j+1)\). Summing the root bounds over these tails gives \(O(\ell+\sqrt N)\). Combining with the preceding multiplicity bounds proves the strip estimate.

Thus for every finite list of fixed nonzero \(u\)'s and \(r\)'s, the relative fraction of clocks for which any \(k_r\cdot L^m u/N\) is within \(\epsilon\) of an integer is \(O(\epsilon+N^{-1/2})\), with constants depending on the list. This single estimate controls arbitrary finite trigonometric tests and any finite time lag. Relative-density-one conclusions below use a diagonal schedule; they do not hold for *all* clocks.

### 3. Spectral masks need not be invariant under the short path

For fixed \(r\), abbreviate \(D=D_{r,\zeta}\), \(B=B_{m,\zeta}\) and \(W=BDB^*\). For any fixed smooth \(a,b\), expanded first into fixed trigonometric polynomials, the trace
\[
  \operatorname{tr}_N\{B\operatorname{Op}(b)B^* D\, B\operatorname{Op}(a)B^*D^*\}
                \longrightarrow \int b\,\int a
\]
uniformly in sheet outside the strip-exceptional clocks of §2 (with subsequent Fourier approximation). The constant pair gives precisely its product, the constant/nonconstant terms vanish by invertible Weyl-label permutation and trace orthogonality, and each other term is the moving-character trace from §1, up to scalar phases. Weyl Fourier tails are bounded in operator norm by the absolute coefficient sums. For fixed tolerances, choose first all smooth masks and their truncations, next a fixed strip width, then the threshold in \(N\). In particular one may choose \(b\) to be the principal transported symbol of \(D\operatorname{Op}(a)D^*\), whose integral equals \(\int a\).

Split the original flat position basis into \(k\) equal coordinate intervals \(I_i\) and let \(P_i^0\) be their exact mutually orthogonal position projectors (rank \(N/k+O(1)\)). Across fibres use the same flat-grid bins. The Hilbert–Schmidt approximation of \(P_i^0\) by smooth fixed position cutoffs is uniform in twist: frequencies \(l=0\) are diagonal and sample the smooth function on a mesh shifted by \(O(1/N)\), hence the normalized squared error is its Riemann integral in the limit. The approximants may be chosen between 0 and 1, equal to the indicator off arbitrarily narrow boundary intervals. Their actual transports by \(B,D\) are contractions with the same HS approximation errors; errors in any pairing trace are therefore uniform by Cauchy–Schwarz. Apply the mixing identity with \(b\) the actual transported cutoff from the preceding paragraph. For
\[
 P_i=B P_i^0 B^*,\qquad P_i'=B D P_i^0 D^* B^*=W P_i W^*
\]
one gets \(\operatorname{tr}_N(P_i'D P_iD^*)\to k^{-2}\) outside a vanishing fraction of clocks, uniformly over twists, for fixed \(k,r\). More explicitly for any tolerance and any target bound on the exceptional fraction, narrow the smooth boundaries and truncate at fixed degree for that tolerance; then take the strip width small for those finitely many labels and let \(N\) grow. This gives convergence in clock density, uniform in twists.

Exactly, including noncommuting and varying \(P_i'\),
\[
 |\operatorname{tr}_N(W^*D)|\le
 \sum_i\sqrt{\operatorname{tr}_N P_i}\,
            \sqrt{\operatorname{tr}_N(P_i'D P_iD^*)}.
\]
Indeed \(WP_i=P_i'WP_i\); insert these two projectors when pairing with \(D\) and use Hilbert–Schmidt Cauchy–Schwarz for each summand. Thus the limsup is at most \(k^{-1/2}\) in density, uniformly in the chosen sheet. Let \(k\to\infty\). The result is a genuinely adaptive conjugacy comparison: \(D\) need not commute with the original projectors, since the *different*, transported \(P_i'\) have been used. It would be wrong to replace them by \(P_i\) without such commutation.

### 4. A nearly orthonormal family on each individual orbit

In the original \(\chi\)-fibre use the unit Hilbert–Schmidt vectors
\[
 Z_j=F_{j,\chi}^*\,B_{m,H^j\chi}\,F_{j,\chi},\quad j=0,\ldots,s-1.
\]
The exact cyclic relations for both bare and perturbed returns give \(|\langle Z_j,F_{m,\chi}\rangle|^2=b_{m,H^j\chi}\). For a pair of dates \(i<j\), transport the inner product to the later fibre. By bare chronology \(M_{j-i,H^i\chi}B_{m,H^i\chi}M_{j-i,H^i\chi}^*=B_{m,H^j\chi}\). Therefore its modulus is exactly \(|\operatorname{tr}_N((BDB^*)^*D)|\) or its complex conjugate, with \(r=j-i\), \(\zeta=H^j\chi\), as in §3 (cyclically rotate the four factors). Hence for fixed \(s\), the Gram matrix has operator distance \(o(1)\) from the identity on a density-one set of clocks, uniformly over all sheets. A Gram bound, applied to the single unit vector \(F_{m,\chi}\), gives \(\sum_{j<s} b_{m,H^j\chi}\le 1+o(1)\).

To make quantifiers explicit, for every integer \(s\ge2\) the bad fraction where any of its \(s-1\) lags has supremum at least \(s^{-3}\) tends to zero. Pick increasing thresholds so that this fraction is at most \(s^{-1}\) thereafter. Choose \(s_N\) piecewise constant between successive thresholds; the uniform off-diagonal row sum on the remaining clock set is at most \(s_N^{-2}\). Averaging the resulting inequality against **any** \(H\)-invariant probability gives a bound \((1+s_N^{-2})/s_N\), since the averaging identity for adjacent labels is exact even at proper periods. No positive lower bound on the mass of a particular orbit inside the entire group is needed. This completes the proof.
