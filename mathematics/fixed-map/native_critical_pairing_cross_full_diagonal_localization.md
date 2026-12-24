# Exact hard pairing cross transitions are microlocalized at the actual full diagonal

**Registry:** BGS-TRACE-1275.

Let \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\) be the literal native tensor map, \(P_A=P_{N,r}\otimes P_{N,r}\) the individual two-chord hard aperture in the adapted centered norm of native_critical_pairing_hard_chord_monitors_exact_trace, and \(P_B=\mathcal S_R P_A\mathcal S_R\) its exact right-swap pairing. Let \(r\le N^{2/3-\delta}\) for fixed \(\delta>0\) (or any \(r=o(N)\) with \((1+r)^{1/2}(1+r+\log N)/N\to0\)). Choose a fixed smooth symmetric physical full-diagonal symbol \(0\le a\le1\), equal to one in a small diagonal neighborhood and supported inside the negative-pressure tube of native_full_diagonal_monitored_pressure_contraction. For example \(a(Z)=\prod_{j=2}^4 \rho(z_j-z_1)\) with a fixed even real smooth small torus bump \(\rho=1\) near zero; this is invariant under the right-Swap endpoint permutation. Set the exact positive contraction \(H_N=\operatorname{Op}_N(a)^2/(1+C/N)^2\) as in that theorem. Then, with
\[
 \epsilon_{N,r}=C_a\left[\frac{(1+r)^{1/2}(1+r+\log N)}N+
                            \frac{1+r}{N}\right]+O(N^{-10}),
\]
all actual hard cross blocks \(X=P_AQ_N^\pm P_B,\ P_BQ_N^\pm P_A,\ P_AP_B,\ P_BP_A\) satisfy
\[
                  \|(I-H_N)X\|+\|X(I-H_N)\|\le \epsilon_{N,r}. \tag{1}
\]
This controls coherent switches precisely at both ends and includes the critical \(r\asymp\sqrt N\) scale where the static cross norm need not tend to zero. In particular for \(r\le c\sqrt N\) with a sufficiently small fixed c, put \(P_U\) for the exact orthogonal projection onto the span of the two pairing ranges. Then
\[
         \|(I-H_N)(P_U-P_A-P_B)\|
           +\|(P_U-P_A-P_B)(I-H_N)\|=O(\epsilon_{N,r}).       \tag{2}
\]
Thus both the individual switch blocks and the actual union's nonorthogonal correction are localized with an ordinary operator error \(O(N^{-1/4})\) at critical radii. This is a one-step/localization result, not a bound on arbitrary sequences of switches, because the error does not telescope through order N unconditionally. It supplies a precise connection of hard cross operators to the genuine soft full-diagonal HDE monitor.

## 1. Finite fixed-total Fourier boundary estimate

In integral relative and total labels \(u=v_1,\ w=v_1+v_2\), the A range at fixed w is the set
\[
       D_{r,w}=\{u: |u|_*\le r,\ |w-u|\le_* r\}
\]
with ordinary centered lifts if nonempty, since \(r=o(N)\); all such w have \(|w|_*\le2r\). Write \(E_{r,w}\) for this diagonal projection on the finite relative space \(\ell^2((\mathbb Z/N)^2)\). For an ordinary lattice translation \(T_l\) on this relative variable, the commutator \([E_{r,w},T_l]\) is a signed partial shift supported on the symmetric difference between the set and its translate. Its cardinality is bounded uniformly in w by
\[
 \#(D_{r,w}\triangle(D_{r,w}+l))
                      \le C[(1+r)(1+|l|)+(1+|l|)^2].      \tag{3}
\]
Indeed for either single fixed norm ball the symmetric difference lies within distance \(O(|l|)\) of its boundary. In this fixed adapted norm one can use finitely many boundary straight-line segments of the adapted sup ball, or bounded-perimeter ellipse if the norm is Euclidean; the union of unit lattice squares meeting that neighborhood has area \(O((1+r)(1+|l|)+(1+|l|)^2)\). For the intersection of two balls the symmetric difference lies in the union of their two corresponding differences. Use the centered shift l, or the above bound before reduction (which only increases the bound), including large shifts by the trivial \(2|D|\) bound.

Let \(\Pi_b\) be a relative finite Fourier-band projection in a ball of integer-frequency radius \(C(1+\widetilde r)\), with any center, where \(\widetilde r=O(1+r+\log N)=o(N)\). Its rank is at most \(C'(1+\widetilde r)^2\). In the position basis its diagonal is exactly its rank divided by \(N^2\), because the normalized relative Fourier entries have modulus \(1/N\). Consequently the Hilbert–Schmidt bound applied to the exact partial shift gives
\[
 \|[E_{r,w},T_l]\Pi_b\|
 \le C\frac{1+\widetilde r}{N}
            \big[(1+r)(1+|l|)+(1+|l|)^2\big]^{1/2}.        \tag{4}
\]
The shift does not change the Fourier band. For any fixed smooth relative-center function d of the physical relative dual variable b, its exact Fourier multiplier \(d(\widehat b)\) has absolutely summable ordinary Fourier shift coefficients with every fixed polynomial moment, including all finite aliases. Thus (4) and absolute summation give
\[
  \|[E_{r,w},d(\widehat b)]\Pi_b\|
       \le C_d(1+\widetilde r)(1+r)^{1/2}/N.              \tag{5}
\]
If d equals one on that band, (5) bounds \((I-d(\widehat b))E_{r,w}\Pi_b\). This is a boundary-size estimate rather than bounding the hard collar commutator in unrestricted operator norm.

## 2. Actual swap-band localization, including ordinary Weyl signs

Use the exact right-swap formula in native_relative_tensor_double_near_pair_rescaled_escape §6:
\[
  S_w=J_w M_w^*\mathcal F_J M_w J_w,\qquad
  M_w f(u)=e([w,u]/(2N)) f(u),
\]
with \(J_w=1\) whenever \(u,w-u\) are in the same ordinary centered lifts and \(\mathcal F_J\) the unitary finite relative symplectic Fourier of entry modulus \(1/N\). On the two apertures \(E_{r,w}\) and \(E_{\widetilde r,w}\), the two seam signs are exactly one for all sufficiently large N. In \(E_{r,w}M_w^*\) round the ordinary half-frequency to the nearest grid modulation \(\overline M_w^*\); the op norm error on its retained support is \(O((1+r)/N)\) because the two frequencies differ by \(O(1/N)\). The vector \(\overline M_w^*\mathcal F_J M_w E_{\widetilde r,w}v\) lies in an exact relative Fourier band of radius \(C(1+\widetilde r)\) whose center is shifted by \(O(|w|)\), hence centered within \(C'(1+\widetilde r)\) (recall \(|w|\le2r\) in the left aperture). In particular any fixed smooth d(b) equal to one near b=0 equals one on that band eventually. Here conjugating the fixed symplectic rotation in \(\mathcal F_J\) only rotates the centered band. Apply (5) and the rounding error, obtaining on every w
\[
 \|(I-d(\widehat b))E_{r,w}S_w E_{\widetilde r,w}\|
      \le C_d\frac{(1+r)^{1/2}(1+\widetilde r)}N
                                       +O((1+r)/N).      \tag{6}
\]
There is no sum over total w in operator norm; all three operators are block-separated. Right multiply by the exact S to obtain (6) with \(P_A P_{B,\widetilde r}\).

The exact actual one-step aperture-enlargement from native_critical_pairing_hard_chord_monitors_exact_trace §4.1 holds in both time directions, with an enlargement \(\widetilde r=C_*(1+r)+C_{**}\log N\) for fixed large constants:
\[
 \|(I-P_{A,\widetilde r})Q_N^{\pm1}P_A\|\le N^{-10},
\]
and equally for B by S commutation. For the inverse orientation this uses the same actual absolute Dyson tail for the kick with minus time followed by the fixed bare inverse lattice permutation, so the constants C_* may be enlarged. No change of finite Weyl phase assumptions is made; absolute sine norms bound wrapped lift paths exactly as in that proof. Insert this enlargement before \(P_AQ_N^\pm P_B\). Together with (6), it gives
\[
 \|(I-d(\widehat b))P_AQ_N^\pm P_B\|
 +\|(I-d(\widehat b))P_AP_B\|=O(\epsilon_{N,r}).            \tag{7}
\]
The d multiplier here is in the ordinary relative coordinate with physical b=\(\theta_1-\theta_2\) or its fixed symplectic equivalent, not the modular-half coordinate; the preceding central signs and modulation rounding ensure the correct physical chart.

## 3. True physical full-diagonal monitor and actual union correction

For the chosen translation-invariant symmetric four-endpoint symbol a, its restriction to the collapsed A pairing is
\[
          a(\theta_1,\theta_1,\theta_2,\theta_2)
                      =d(\theta_1-\theta_2)
\]
where \(d=\rho^2\) for the concrete product above, fixed smooth equal to one near zero. The ordinary finite Weyl product identity gives the following estimate in the actual chord basis:
\[
       \|(\operatorname{Op}_N(a)-d(\widehat b))P_A\|
                                      \le C_a(1+r)/N.    \tag{8}
\]
For clarity, one physical harmonic of the fourfold symbol acts, in each doubled chord label v, as simultaneous left \(W_k\) and right \(W_l\) multiplication in the physical endpoint convention (negative legs are reflected in the positive symplectic quantization of the fourfold space). The exact ordinary centered product in the no-seam range is
\[
    W_k W_v W_l=e_N(([k-l,v]+[k,l])/2)W_{v+k+l}.
\]
For \(|v|_*\le r\) the scalar phase differs from one by at most \(C[(|k|+|l|)r+|k||l|]/N\). The phase-free shift by k+l is exactly the Fourier harmonic of that leg's collapsed center. The two doubled legs give the same product estimate. For finitely small ordinary harmonics relative to N the output labels remain central because \(r=o(N)\). All larger harmonics are discarded at arbitrary inverse powers of N by the fixed smooth Fourier moments of a; the actual finite Weyl harmonic and the ordinary phase-free finite shift both have norm one even for these aliases. Summing the phase errors against the fixed Fourier moments proves (8), with the collapsed symbol's ordinarily exact finite Fourier aliases included. A fixed sign/rotation convention for the physical endpoints maps the harmonics on both sides together and does not change the operator estimate; d is the actual collapsed even difference bump.

Now all X in (7) have left range in P_A. Equations (7),(8) give \(\|(I-\operatorname{Op}(a))X\|\le O(\epsilon_{N,r})\). Since \(\|\operatorname{Op}(a)\|\le1+C/N\), the identity
\[
 I-\operatorname{Op}(a)^2=(I+\operatorname{Op}(a))(I-\operatorname{Op}(a))
\]
and the normalization error \(O(N^{-1})\) prove \(\|(I-H_N)X\|\le O(\epsilon_{N,r})\). The chosen symmetric symbol a is invariant under exchanging the two negative endpoints, whose actual quantized operation is the exact right place swap S in vectorization. Fourier covariance of the true Weyl quantization under factor permutation therefore makes \(H_N S= S H_N\) exactly. Conjugate by S to handle the cross blocks with left range P_B; take adjoints and use the proved inverse orientation for the right errors. This establishes (1).

Finally for \(r\le c\sqrt N\) with c sufficiently small, the exact static cross norm bound from the coherent union theorem is \(\|P_AP_B\|\le C(1+r)^2/N<1/2\) eventually. On the external direct sum of the two ranges let \(\mathcal E(x,y)=x+y\) and \(G=\mathcal E^*\mathcal E\). Thus \(G-I\) consists of the two cross projection restrictions, \(G^{-1}\) exists uniformly bounded and \(P_U=\mathcal E G^{-1}\mathcal E^*\), while \(P_A+P_B=\mathcal E\mathcal E^*\). Consequently
\[
 (I-H_N)(P_U-P_A-P_B)
        =-(I-H_N)\mathcal E(G-I)G^{-1}\mathcal E^* .
\]
The first three factors \((I-H_N)\mathcal E(G-I)\) consist of the two localized static cross projection restrictions from (1), so the uniform boundedness of the remaining factors gives the first claim in (2). Selfadjointness of the union correction gives the other error by adjoint. At \(r=O(\sqrt N)\) the displayed rate is \(O(N^{-1/4})\).

No comparison of the true hard monitored union with an incoherent sum of the two pairing traces is implied, and arbitrary frequent switching need not yet satisfy the entire high-density full-diagonal monitor. The exact HDE of the earlier note concerns repeated H_N factors; (1) and (2) only permit inserting those factors at the individual cross transitions/correction, in ordinary norm with the specified errors. A next argument would need control beyond those individual insertions, without multiplying their errors by Heisenberg time.



## 4. Uniform Gram invertibility at every fixed critical radius

The small constant c in (2) can in fact be replaced by **any fixed \(C_0<\infty\)** in \(r\le C_0\sqrt N\); constants then depend on \(C_0\). Here the crude Hilbert–Schmidt static norm estimate need not be below one, but the fixed-total Fourier overlap has a uniform strict norm bound by a compact Euclidean time-frequency operator.

Indeed because \(E_{r,w}\) is diagonal and supported in a fixed adapted ball of radius r, its support lies in the ordinary square \(B_{N,C}=\{|u|_\infty\le C\sqrt N\}\) with fixed C depending only on the norm and \(C_0\). For both ends in E the exact seam and modulation factors in S commute with the diagonal projections, hence are irrelevant to its operator norm. Therefore
\[
   \|P_AP_B\|=\sup_w\|E_{r,w}S_wE_{r,w}\|
       \le \|P_{B_{N,C}}\mathcal F_J P_{B_{N,C}}\|.
\]
Embed each discrete square vector isometrically into \(L^2(\mathbb R^2)\) by its piecewise constant value divided by the grid side \(N^{-1/2}\) on the square cells of that side centered at \(u/\sqrt N\). The operator above in these embeddings has integral kernel equal on the pairs of cells to \(e([u,u']/N)\), exactly: the Euclidean cell area \(1/N\) cancels the finite Fourier normalization \(1/N\). Outside the embedded square the kernel is zero. As N→∞ these kernels converge in Hilbert–Schmidt norm to
\[
      1_{[-C,C]^2}(x)\,e([y,x])\,1_{[-C,C]^2}(y),
\]
by pointwise convergence off boundaries, boundedness by one, and fixed compact dominating support. This is the compressed unitary Euclidean symplectic Fourier transform \(P_C\mathcal F_{\mathbb R,J}P_C\), a compact operator. Its norm is strictly less than one: if norm one, compactness supplies a unit extremizer supported in the input square whose full Fourier transform is supported in the output square (equality for the orthogonal projection). The compact support makes its Fourier transform a real-analytic function on \(\mathbb R^2\) by the convergent exponential power series under the finite-support \(L^1\) integral. Vanishing outside the bounded square implies it vanishes identically, a contradiction by Fourier unitarity. Thus \(\sup_w\|E_{r,w}S_wE_{r,w}\|\le\theta_C<1\) for all sufficiently large N, independently of w and all r in this range. In particular \(G\) and \(G^{-1}\) are uniformly bounded and \(P_U\) has the same exact graph/synthesis representation. The proof of (2) therefore extends unchanged to every fixed critical radius \(r=O(\sqrt N)\). The constant need not be uniform as \(C_0\to\infty\).

## 5. Whole critical-union near-unit spectral count, without normality

At every such fixed critical radius the same hard union has a substantial near-unit spectral reduction even when the ordinary cross-block norm does not go to zero. For fixed \(0<a<1\), let \(M_N(a)\) count algebraic eigenvalues of \(D_U=P_UQ_NP_U\) on its exact union range with \(|z|\ge1-N^{-a}\). Then with \(L=O(\log^2(2+r))\),
\[
 M_N(a)\le C_{C_0,a}
    \left[1+L^2\frac{(1+r)^4(1+r+\log N)^2}{N^2}\right].
                                                               \tag{9}
\]
At \(r=O(\sqrt N)\) this is \(O(N\log^4N)\), rather than the rank bound \(O(N^2)\). Thus the full monitored union trace throughout any fixed \(m\asymp N\) satisfies \( |\operatorname{Tr}D_U^m|\le O(N\log^4N)+N^4 e^{-cN^{1-a}}\). This does not evaluate the canonical trace two at the critical radius.

Here is the proof. In the earlier exact fixed-w static overlap and enlarged one-step cross argument, retain Hilbert–Schmidt norms rather than just the operator bound. The mixed-size overlap of A and B apertures with respective radii r and \(\widetilde r=O(1+r+\log N)\) has squared Hilbert–Schmidt norm at most
\[
          \sum_{|w|\le C r}
                \frac{\#D_{r,w}\#D_{\widetilde r,w}}{N^2}
             \le C \frac{(1+r)^4(1+\widetilde r)^2}{N^2},
\]
directly from the finite Fourier entry modulus \(1/N\) and the number \(O((1+r)^2)\) of w blocks in the smaller aperture. Right/left multiplication by contractions (including the other projection and Q) does not increase this HS bound. The outside-enlargement error \(O(N^{-10})\) in ordinary norm is \(O(N^{-8})\) in HS norm by the entire dimension \(N^4\), so the identical bound up to this negligible error holds for both cross blocks \(P_A Q_NP_B,P_BQ_NP_A\). It also bounds the static Gram error \(\|G-I\|_{\rm HS}\).

Write \(Z=G^{-1/2}\mathcal E^*Q_N\mathcal E G^{-1/2}\) for the orthogonally synthesized true union compression and \(D_0=\operatorname{diag}(P_A Q_N P_A,P_B Q_N P_B)\) for the external orthogonal pairing blocks. By §4 the spectra of G stay in a fixed compact subinterval of \((0,\infty)\); scalar functional calculus in an orthonormal eigenbasis gives \(\|G^{-1/2}-I\|_{\rm HS}\le C_{C_0}\|G-I\|_{\rm HS}\). The preceding mixed-size HS bounds, ideal property and uniform ordinary bound on G and on \(\mathcal E^*Q_N\mathcal E\) then give
\[
                   \|Z-D_0\|_{\rm HS}\le
            C_{C_0}\frac{(1+r)^2(1+r+\log N)}N+O(N^{-8}).
\]
Both Z and D_0 are ordinary Hilbert contractions, hence their Lth-power difference is bounded in HS norm by L times the right side.

The scalar classical-mixing compressed comparison and exact projection loss telescope in native_critical_pairing_hard_chord_monitors_exact_trace §5.1–2 actually apply also at every \(r\le C_0\sqrt N\): the one-step error is \(O((1+r)^3/N^2)=O(N^{-1/2})\) uniformly there, and the logarithmic-square time L makes it o(1). Thus the *two diagonal blocks separately*, with no use of a small cross perturbation, contract on their scalar/swap invariant complement by norm ≤1/3 after \(L=O(\log^2(2+r))\). The orthogonal direct-sum invariant projector \(P_E\) onto the two invariant vectors has HS norm \(\sqrt2\).

Let P denote orthogonal projection onto the generalized spectral subspace of Z of eigenvalues with moduli ≥\(1-N^{-a}\), counting algebraic multiplicity M. This subspace is invariant but need not reduce Z. Schur triangularization on it gives
\[
 (1-N^{-a})^L\sqrt M
    \le \| Z^L P\|_{\rm HS}
    \le \sqrt2+\tfrac13\sqrt M+\|Z^L-D_0^L\|_{\rm HS}.
\]
The first inequality holds because the diagonal of the Lth power of the Schur triangularization consists of the corresponding eigenvalue powers. The second uses \(\|P_E P\|_{\rm HS}\le\sqrt2\) and \(\|D_0^L(I-P_E)P\|_{\rm HS}\le\sqrt M/3\). Since \(L N^{-a}=o(1)\), rearrange, square and absorb the negligible tail, proving (9). The trace estimate follows exactly by summing eigenvalue powers with algebraic multiplicity and bounding the other eigenvalues by \((1-N^{-a})^m\). This is a genuine critical-coherent-union estimate at all fixed radii, with no operator-spectrum approximation from a nonnormal HS perturbation.

## Part II: shrinking diagonal localization and free logarithmic bridge

**Theorem.** Use the exact hard pairing monitors \(P_A,P_B\) and actual right-swap operation of native_critical_pairing_cross_full_diagonal_localization (§§1–4). Let \(r\le C_0\sqrt N\) for any fixed \(C_0\), and let \(\epsilon\in(0,1/2)\) be fixed. Put \(s=N^{-\epsilon}\). There is an actual positive contraction \(H_{s,N}\) of the smooth full-diagonal tube, with symbol equal to one near its center and supported in physical distances \(O(s)\), such that every actual hard cross block
\[
     X\in\{P_AQ_N^{\pm1}P_B,\ P_BQ_N^{\pm1}P_A,\
                P_AP_B,\ P_BP_A,\ P_U-P_A-P_B\}
\]
satisfies
\[
      \|(I-H_{s,N})X\|+\|X(I-H_{s,N})\|
                      \le C N^{-(1/2-\epsilon)/2}.        \tag{1}
\]
Here \(P_U\) is the exact orthogonal projection onto the span of the two hard pairing ranges, with uniformly invertible Gram at every fixed critical radius as already proved. Constants may depend on \(C_0,\epsilon\) and fixed smooth bump choices.

Moreover fix **any** small fixed diagonal monitor \(H_D\) of the audited negative-pressure HDE theorem, chosen equal to one at the symbol level in a fixed inner tube. For any
\[
                0<\gamma<\epsilon/\log(\lambda+10^{-25})
\]
there is \(c>0\) such that for every integer \(|j|\le\gamma\log N\), all these cross blocks obey
\[
       \|(I-H_D)Q_N^jX\|+\|XQ_N^j(I-H_D)\|
                               \le C N^{-c}.              \tag{2}
\]
Thus genuine free bridges between two such switches, of length at most \(2\gamma\log N\), can have their entire chronological **free** interior replaced by full-diagonal soft monitored evolution with norm error \(O((\log N)N^{-c})\). This is not permission to insert extra hard pairing or total projections, nor a proof of contraction of arbitrary Heisenberg switch histories. It enlarges one-step localization to nearly the half-Ehrenfest scale before and after the actual cross.

### 1. Uniform shrinking support in the exact finite Fourier boundary estimate

Choose a fixed smooth even real torus bump \(0\le\rho\le1\), written in a local centered real chart near zero and compactly supported there, \(\rho=1\) near zero. Let
\[
       a_s(Z)=\prod_{j=2}^4\rho((z_j-z_1)/s),
       \qquad d_s(b)=\rho(b/s)^2 .
\]
The functions are extended periodically in the difference coordinates with their compact support near zero. They are invariant under the right-swap of the two negative endpoints. The exact collapsed A-pair symbol is \(d_s(b)\) for physical \(b=\theta_1-\theta_2\) up to the fixed harmless rotation. The absolute ordinary Fourier coefficient sums of \(d_s\) with weight \((1+|l|)^t\) are \(O_t(s^{-t})\) for every fixed \(t\ge0\): use the rescaled smooth Fourier transform \(s²\widehat d(s l)\), its Schwartz tails and the scaled Riemann sum. Likewise the coefficients of \(a_s\) have absolute Fourier moments \(O_t(s^{-t})\) in the full eight coordinates. Indeed change variables to \(z_1,z_2-z_1,z_3-z_1,z_4-z_1\) by the fixed unimodular torus map; the function is independent of \(z_1\) and a product of three such scaled two-dimensional bumps, so the absolute weighted sums follow by a fixed linear norm comparison. These estimates include real noninteger t by direct Schwartz summation.

Use the **unsummed** finite fixed-total boundary estimate (4) of the prior cross localization proof, with \(\widetilde r=O(1+r+\log N)\):
\[
     \|[E_{r,w},T_l]\Pi_b\|
           \le C(1+\widetilde r)N^{-1}
            [ (1+r)(1+|l|)+(1+|l|)^2]^{1/2}.
\]
It was proved by the exact finite Fourier projection diagonal rank/N² on the symmetric difference of the hard relative sets. Sum it against the centered Fourier shift coefficients of \(d_s(\widehat b)\), using the above half-power and first moments (or ordinary coefficients before modular reduction, which only give an upper bound). This yields
\[
        \|[E_{r,w},d_s(\widehat b)]\Pi_b\|
         \le C\frac{1+\widetilde r}{N}
                [(1+r)^{1/2}s^{-1/2}+s^{-1}].
\]
The exact relative swap Fourier band from the prior (6) has radius \(O((1+\widetilde r)/N)\) in physical b, including the grid modulation shift depending on w. It is in the region where \(d_s=1\) for large N because \(\widetilde r/N=O(N^{-1/2})=o(s)\). The same centered ordinary half-frequency rounding costs \(O((1+r)/N)\). There is no sum over w in ordinary operator norm. Inserting the previously audited actual aperture enlargement in both time directions gives, for the cross blocks with left range P_A,
\[
     \|(I-d_s(\widehat b))X\|
       \le C\left\{\frac{1+\widetilde r}{N}
                [(1+r)^{1/2}s^{-1/2}+s^{-1}]
                       +\frac{1+r}{N}\right\}+O(N^{-10}).
                                                               \tag{3}
\]
The exact static case is identical. This bound is uniform down to bounded r.

The **unsummed** ordinary physical harmonic estimate of the prior (8) similarly gives
\[
       \|(\operatorname{Op}(a_s)-d_s(\widehat b))P_A\|
                 \le C[(1+r)N^{-1}s^{-1}+N^{-1}s^{-2}]
                                                   +O_A(N^{-A}).
                                                               \tag{4}
\]
Indeed each finite centered left/right Weyl harmonic has phase error \(O(((|k|+|l|)r+|k||l|)/N)\) relative to its exact collapsed shift, and the just-proved first/second absolute Fourier moments give the stated bound. Ordinary harmonics with index beyond a fixed fraction of N have total coefficient sum \(O_A(N^{-A})\) for any A by these same scaled Schwartz moments, because \(sN=N^{1-\epsilon}\to\infty\); for these aliases both actual finite and collapsed shifts have norm one. The fixed centered no-seam region used for all other harmonics is valid for r=O(\sqrt N), as in that proof. No growth of dimension occurs in (3),(4).

Since \(r\le C_0\sqrt N\), the dominant orders in (3),(4) are
\[
     N^{-1/4+\epsilon/2}+N^{-1/2+\epsilon}
                                   +N^{-1+2\epsilon};
\]
all are \(O(N^{-(1/2-\epsilon)/2})\) for the stated fixed ε. The constants are uniform over r in range (the harmless \(\log N\) lies below a fixed \(\sqrt N\) bound eventually). Hence \(I-\operatorname{Op}(a_s)\) acting from the left on these crosses is of that order.

For the positive monitor, use the exact Gaussian anti-Wick heat comparison for symbols \(S_\epsilon^0\) in the independently reviewed native_complete_green_nearunit_count_trapped_tube_egorov §1. Its proof gives \(\|\operatorname{Op}(a_s)-\operatorname{AW}(a_s)\|\le C h^{1-2\epsilon}\), \(h=(2\pi N)^{-1}\). Positivity of the frame gives \(\|\operatorname{AW}(a_s)\|\le1\), so \(\|\operatorname{Op}(a_s)\|\le1+C h^{1-2\epsilon}\). Define the exact \(H_{s,N}=\operatorname{Op}(a_s)^2/(1+C h^{1-2\epsilon})²\). It is a positive contraction, with normalization error \(O(h^{1-2\epsilon})\). The factorization \(I-\operatorname{Op}(a_s)^2=(I+\operatorname{Op}(a_s))(I-\operatorname{Op}(a_s))\), (3),(4) prove the left error in (1) for X with left range P_A. As before physical factor-permutation covariance gives exact \(H_{s,N}S=SH_{s,N}\); adjoints and inverse time cover all indicated left/right cases. The uniformly bounded inverse Gram at \(C_0\sqrt N\) was proved in the prior §4, so its exact algebraic union-correction identity proves (1) also for \(P_U-P_A-P_B\), without assuming this correction's range is a single pairing.

### 2. Actual propagation of the shrinking tube for signed logarithmic free times

For the literal native physical graph G and its inverse, use \(\|D G^{\pm1}\|\le\Lambda=\lambda+10^{-25}\) in the fixed adapted norm and the higher derivative exponential bounds already verified in the full Green trapped-tube theorem §1. The full four-endpoint diagonal is invariant under \(G^{\times4}\). An actual point whose distances to its first endpoint are \(O(s)\) therefore has these distances \(\le C\Lambda^{|j|}s=o(1)\) for every signed \(|j|\le\gamma\log N\), by the strict \(\gamma\log\Lambda<\epsilon\). Fix the broad HDE monitor \(H_D=\operatorname{Op}(a_D)^2/(1+C/N)²\) of its negative-pressure tube, with \(a_D=1\) in a fixed inner neighborhood. The function \(b_j=(1-a_D²)\circ G^{j,\times4}\) is exactly zero on supp \(a_s\) for all these j and large N. Its derivatives satisfy \(C_k h^{-\nu k}\) with \(\nu=\gamma\log\Lambda<\epsilon\).

The independently verified actual finite signed log-time Egorov estimate in native_complete_green_nearunit_count_trapped_tube_egorov gives
\[
       Q_N^{-j}(I-H_D)Q_N^j
                =\operatorname{Op}_N(b_j)
                     +O(N^{-1}+(\log N)h^{2-3\nu})
\]
uniformly on the stated j-range. Here we have used the fixed smooth symbol square-composition remainder \(O(N^{-1})\) for \(H_D\); its positive normalization is also \(O(N^{-1})\). Both \(b_j\) and \(a_s\) are bounded \(S_\epsilon^0\) symbol families. The ordinary exotic finite torus Weyl composition estimate is applicable: for fixed \(\epsilon<1/2\), \(\operatorname{Op}_N(b_j)\operatorname{Op}_N(a_s)=\operatorname{Op}_N(b_j a_s)+O(h^{1-2\epsilon})\) in op norm on this compact torus class. This is the standard first remainder in the Weyl product for \(S_\epsilon^0\) (each of the two symplectic derivatives costs \(h^{-\epsilon}\)); the actual torus quantization and uniform operator comparison with the plane class are in Nonnenmacher, *Entropy of chaotic eigenstates*, arXiv:1004.4964v1, §5.1 Proposition 5.2 and surrounding pseudodifferential calculus, the same class used in the already audited long-time Egorov and AW estimate. Equivalently the product expansion in scaled local Weyl coordinates has effective parameter \(h^{1-2\epsilon}\); fixed-chart periodic localization and the torus norm comparison give the stated op remainder. No claim of error at the borderline ε=1/2 is used. The exact principal product \(b_j a_s\) vanishes, hence
\[
                      \|(I-H_D)Q_N^j H_{s,N}\|
                 \le C(h^{1-2\epsilon}
                     +(\log N)h^{2-3\nu}+N^{-1})
\]
by the extra uniformly bounded \(\operatorname{Op}(a_s)\) factor in \(H_{s,N}\). Combine this with (1), contractivity and unitarity, to obtain the left estimate (2) for every X. Adjoints, including both signs of j and X, give the right estimate. Each exponent in this result is strictly positive; decrease c to absorb the fixed logarithm.

### 3. Exact replacement on a free chronological bridge between switches

Let \(X_1,X_2\) be any of the cross blocks listed in the theorem, each uniformly norm bounded (the union correction is at most a fixed constant). Let \(m_0\le2\gamma\log N\), split \(m_0=t_1+t_2\) with \(t_\nu\le\gamma\log N\), using rounded integer lengths and reducing γ by a harmless fixed margin if necessary. The left estimate (2) and a true telescope from the first switch give
\[
             \| (H_D Q_N)^{t_1}X_1
                             -Q_N^{t_1}X_1\|
                                  \le C t_1 N^{-c} .
\]
To check, expand the difference at each time with the earlier *free* evolved vector \(Q_N^j X_1\) and later contractive monitored factors; each inserted \((I-H_D)\) costs the known left estimate (2). The same right estimate from the other switch gives
\[
             \|X_2(Q_N H_D)^{t_2}
                              -X_2 Q_N^{t_2}\|
                                   \le C t_2 N^{-c}.
\]
The chronological right telescope uses \(X_2 Q_N^j (I-H_D)\) at the signed free dates j, as in (2). Combining by the triangle inequality between bounded factors yields
\[
    \|X_2 Q_N^{m_0} X_1
             -X_2(Q_NH_D)^{t_2}(H_DQ_N)^{t_1}X_1\|
                               \le C m_0 N^{-c}.
\]
The middle date can contain two copies of \(H_D\); this is an actual positive soft chronological insertion, not an identification with the uninterrupted HDE block word. The literal \(m_0\) may grow nearly the full Ehrenfest fraction \((\log N)/\log\Lambda\) by choosing ε and γ appropriately below their upper margins. No arbitrary other projections may be inserted in the free bridge using this argument, and no Heisenberg-length telescoping or full switch-sum estimate follows from these polynomial errors alone. In particular the audited HDE contraction is at a possibly larger fixed logarithmic multiple, so (2) is not claimed to suppress each individual cross-to-cross bridge. The exact near-diagonal localization of both ends and this entire free interval is the rigorous bridge input.


**Primary source rechecked for the composition remainder:** Nonnenmacher author PDF https://www.imo.universite-paris-saclay.fr/~stephane.nonnenmacher/publis/Nonnen2010%28CRM%29.pdf , page 10 (PDF index 9), discussion of exotic classes and the Weyl expansion (2.4) with order increase (2j\nu) at j-th term; page 36 (PDF index 35), Proposition 5.2 and immediately following paragraph, transfers the exact periodic product and its remainder bounds from plane operators to the finite torus restriction. The specific remainder order (h^{1-2\epsilon}) is thus covered by combining these two stated parts, as well as the source's explicit subsequent use for products of exotic symbols around (3.19). No unverified external symbol calculus is needed.

## Part III: free residence spectral obstruction

Let Q be the literal native four-copy tensor unitary, P the exact orthogonal union P_U of the A and right-swap B hard pairing apertures, with r <= C0 sqrt(N) for fixed C0. Use the independently verified critical cross localization §§4–5. In particular let J be the isometry from the external orthogonal sum of the A and B ranges onto ran(P), Z=J*QJ and D0 the block diagonal pair of individual monitored maps. For L=O(log²(2+r)), both Z and D0 contract, D0 has two exact orthogonal invariant directions E0 in the external sum, ||D0^L (I-E0)||<=1/3, and

  ||Z^L-D0^L||_HS <= S := C L (1+r)²(1+r+log N)/N + O(N^-8 L).

The same literal quantum map and same physical radius are used in every occurrence below.

### 1. Exact free residence operator and its high spectral count

Define the positive contraction

  A_L = (1/(L+1)) sum_{j=0}^L Q^{-j} P Q^j

on the entire tensor space. This observable measures free—not monitored—quantum residence. Fix c0=1/100 and let F be its orthogonal spectral projector for eigenvalues >=1-c0/(L+1). Then

  rank F <= C [1+ S²].                                           (1)

Thus at every fixed critical r<=C0 sqrt(N) the genuinely free high-residence subspace has rank O(N log^4 N), rather than the rank O(N²) of the static critical union. No spectral assumption on Q, including no eigenphase degeneracy hypothesis, is needed.

Proof. The following elementary noncommuting projection inequality is included to track the actual free-to-monitored implication. Given orthogonal projections R_0,...,R_L and a unit vector f, write v_{-1}=f, v_j=R_j v_{j-1}, e_j=(I-R_j)v_{j-1}. Exact Pythagoras gives Delta=sum_j ||e_j||²=1-||v_L||² and f-v_L=sum e_j. Since e_j belongs to ran(I-R_j),

  1-||v_L|| <= Re <f,f-v_L>
             = sum_j Re <(I-R_j) f,e_j>
             <= [sum_j ||(I-R_j)f||²]^{1/2} Delta^{1/2}.

The left side is >=Delta/2. Hence Delta<=4 sum_j ||(I-R_j) f||², including trivially Delta=0. Apply to R_j=Q^{-j}P Q^j. For every unit f in ran(F) the free individual losses sum to <=c0 by the exact spectral threshold. Therefore ||v_L||>=sqrt(1-4c0). Multiplication by Q^L gives exactly Q^L v_L=(PQP)^L P f=J Z^L J* P f. Let k=rank F and sum this lower bound in Hilbert–Schmidt norm over an orthonormal basis of ran(F). The map J*PF is a contraction of rank at most k. Thus

  sqrt(1-4c0) sqrt(k) <= ||Z^L J*PF||_HS
    <= sqrt(2) + sqrt(k)/3 + S.

The first term bounds the two invariant directions, the second the remaining block contractions, and the third the actual critical mixed HS comparison. Rearranging proves (1).

### 2. Consequence for a full Green almost-invariant spectral subspace

Let P_G be the literal full low-total Green aperture (an unrelated projection to P), D_G=P_G Q P_G and E be the orthogonal projector onto any generalized invariant spectral subspace of D_G on ran(P_G) all of whose eigenvalues have modulus >=1-epsilon. It need not reduce D_G or Q. Put M=rank E and 0<epsilon<1. Then

  Tr[E(I-P)] >= c0/(L+1) (M-rank F) - C L sqrt(epsilon) M.        (2)

Proof. Invariance of ran(E) under D_G and E<=P_G imply E Q E restricted to E is the same as D_G restricted to E. Schur triangularization gives ||E Q E||_HS² >=(1-epsilon)² M. Since Q is unitary,

  ||(I-E) Q E||_HS <= sqrt(2 epsilon M).

Induction from (I-E)Q^j E=(I-E)Q E E Q^{j-1}E+(I-E)Q(I-E) Q^{j-1}E and the contraction ideal property gives ||(I-E)Q^j E||_HS<=j sqrt(2 epsilon M). The difference Q^j E Q^{-j}-E has rank at most 2M and squared HS norm exactly 2||(I-E)Q^j E||_HS², by expanding both projections. Therefore its trace norm is at most C j sqrt(epsilon) M. Since P is an orthogonal projection, averaging yields

  |Tr(E A_L)-Tr(EP)| <= C L sqrt(epsilon) M.

The exact definition of F yields I-A_L >= c0/(L+1)(I-F), and Tr(EF)<=rank F. These give (2).

In particular for epsilon=N^{-a}, fixed a>0, the final error is o(M/(L+1)). If a macroscopic almost-peripheral full Green spectral subspace has dimension M >> N log^4 N, its normalized trace mass outside the actual critical pairing union is at least c/log²N. More generally the bound holds with M-rank F in the stated formula; if M is already much greater than rank P then the elementary static rank bound is stronger and should be used.

This is a constraint on the entire nonnormal full Green near-peripheral spectral subspace and on freely evolved quantum residence. It does NOT assert that all Green near-unit modes are pairing-localized, nor that free trajectories independently encounter selected monitor or escape regions. Controlling the residual outside both critical pairings, including coherent repeated switches, remains unresolved. No implication to V_N or the BGS limit is asserted.

Input: native_critical_pairing_cross_full_diagonal_localization §§4–5 (independently audited).  Independent audit requested.
