# Uniform quantum exact-character gap outside the permutation sector, via sublinear Weyl-chord angular transport

**BGS-TRACE-2049, candidate complete proof for independent review.** Let \(U_N=e^{i\tau N A_N}M_N\) be the actual native map, zero characteristic, fixed algebraic \(\tau=10^{-80}\), with \(N\) tending to infinity through odd dimensions. In balanced tensor degree \(k\ge1\) identify
\[
 \mathcal H_{N,k}=(\mathbb C^N)^{\otimes k}\otimes(\overline{\mathbb C^N})^{\otimes k},\qquad
 Q_{N,k}= U_N^{\otimes k}\otimes\overline{U_N}^{\otimes k} .
\]
Let \(P_{w,N,k}\), \(w\in(\mathbb Z/N)^2\), be the exact total-character projections for the simultaneous balanced Weyl translations. Let \(\mathcal I_{N,k}\) be the span of the \(k!\) invariant vectors obtained by matching each positive factor to a negative factor and inserting the normalized identity tensor in each pair. The claim is that for every fixed \(k\) there exist \(\theta_k<1\) and \(N_0\) such that
\[
 \boxed{\quad\sup_{w,w'}\|P_{w',N,k}Q_{N,k}P_{w,N,k}|_{\mathcal I_{N,k}^{\perp}}\|\le\theta_k
       \quad (N\ge N_0,\ N\text{ odd}).\quad}                          \tag{1}
\]
All projections preserve the indicated complement since the matched tensors are invariant under every simultaneous balanced unitary. No uniformity over growing \(k\) is asserted. The gap is uniform even at the zero total character and for characters tending to zero at arbitrary rates. This is a true fixed free-step quantum compression, not the norm of an averaged propagator or the full coherent sum of its character blocks. In particular (1) would not evaluate Heisenberg trace statistics without a new control of that sum.

The proof uses the native all-degree translation-group configuration rigidity (source file linked below) for ordinary Husimi limits, the two nonzero literal Fourier anchors verified there, and an additional **one-pair sublinear Weyl-chord** argument that retains directions at every diverging scale below the ambient dimension. The exact commuting opposite-endpoint chord coordinate is crucial. A classical angular gap applied merely to ordinary semiclassical measures would not prove (1).

## 1. Approximate characters and the reduced opposite-sign pair state

Suppose (1) fails in a fixed degree. Choose odd \(N\to\infty\) and unit vectors \(\psi_N\in\operatorname{ran}P_{w,N,k}\cap\mathcal I_{N,k}^\perp\) with error \(\epsilon_N=\|(I-P_{w',N,k})Q_{N,k}\psi_N\|\to0\). For every simultaneous balanced finite-grid translation \(T_v\), \(v\in(\mathbb Z/N)^2\), the vector is an exact eigenvector of \(T_v\); it is an approximate eigenvector of \(Q^{-1}T_vQ\) with error at most \(2\epsilon_N\), since the projected output has exact character \(w'\). This holds uniformly over \(v\). A bounded-length word in these generators acts on \(\psi_N\) up to a scalar with error at most twice its length times \(\epsilon_N\) by unitary telescoping. For every fixed corresponding classical word in \(T_t,F^{-1}T_tF\), use the nearest finite torsion translations at each occurrence, with fixed word length. No estimate for a word of length growing with \(N\) is required.

Choose any positive and negative factor and take their reduced density matrix \(\rho_N\) (partial trace of \(|\psi_N\rangle\langle\psi_N|\) over all other endpoints). The simultaneous balanced action on the pair is the adjoint representation \(\rho\mapsto\operatorname{Ad}(U_N)\rho\) on vectors identified with matrices, i.e. the reduced density matrix is conjugated by that adjoint unitary on the normalized Hilbert--Schmidt space. Global scalar phases drop out. For each of the above exact quantum word unitaries \(G_N\) on the pair we have
\[
 \|G_N\rho_NG_N^*-\rho_N\|_1\le C_G\epsilon_N .                     \tag{2}
\]
This follows from the pure-state trace-distance bound \(\||u\rangle\langle u|-|v\rangle\langle v|\|_1\le2\|u-v\|\) after multiplication by the appropriate phase and trace-norm contraction of partial trace. In particular the reduced density commutes **exactly** with every pair translation.

Use the ordinary-half Weyls \(E_w=W_N(w)\), \(w\) in the centered integer square \(\Lambda_N\) representing \((\mathbb Z/N)^2\), as the orthonormal basis of the pair Hilbert space with scalar product \(N^{-1}\operatorname{Tr}(B^*C)\). The pair translates act diagonally on these labels by the distinct characters \(e(\det(v,w)/N)\); multiplication of both Weyls by their common metaplectic sign does not change this conjugation. Thus
\[
        \rho_N=\sum_{w\in\Lambda_N}p_N(w)|E_w\rangle\langle E_w|,
        \qquad p_N(w)\ge0,\quad\sum_w p_N(w)=1 .                     \tag{3}
\]
The label \(w=0\) is the exactly invariant normalized identity tensor. For clarity about collision detection, the physical signed difference of these two oppositely signed endpoints corresponds to the fixed invertible quarter-turn/relabeling of \(w/N\) in the native Weyl convention. For each integer Fourier mode of a smooth difference-only symbol, its Weyl quantization is exactly a simultaneous balanced Weyl translate: on \(E_w\) its eigenvalue is the corresponding character of that relabeled \(w/N\). Finite Fourier approximation, or the exact smooth Fourier series, therefore identifies the smooth difference-cutoff expectation with \(\sum_w p_N(w)\) times the cutoff at those labels. The actual fixed-symbol positive coherent/Weyl comparison is \(o(1)\) for these cutoffs (the same physical total-coordinate argument as TRACE-1287 §3). It follows that mass of a limiting ordinary physical Husimi measure on the equality diagonal of this opposite-sign pair is exactly the atom at zero in the corresponding weak limit of the chord probabilities \(w/N\). No joint localization at two noncommuting single-endpoint coordinates is used.

We prove the following central one-pair assertion: for any such sequence of reduced densities satisfying (2),(3), every limiting chord measure has zero collision mass except that accounted for by the exact \(w=0\) probability. Equivalently, on any subsequence on which both limits exist,
\[
    \lim_{\delta\downarrow0}\limsup_N
           \sum_{0<|w|\le\delta N}p_N(w)=0 .                         \tag{4}
\]
We treat bounded nonzero labels and unbounded sublinear labels separately. The latter is the essential new step.

## 2. Bounded label limit: only the constant classical component survives

Embed the centered Weyl basis isometrically in \(\ell^2(\mathbb Z^2)\) by its label, and extend every unitary involved by the identity on the orthogonal complement of this finite cube. Every fixed finite quantum word converges strongly there, together with its adjoint, to the corresponding classical Koopman word under the Fourier isometry \(E_w\leftrightarrow e(w\cdot y)\), where \(y\) are the fixed dual torus coordinates. Indeed the native fixed-symbol Egorov theorem for adjoint kick and bare (and their inverses) gives this first on each fixed Weyl mode: convergence in operator norm for the corresponding quantized fixed smooth symbol implies normalized Hilbert--Schmidt convergence, and the Fourier coefficient identification of a fixed smooth symbol with its finite array tends to its Fourier sequence in \(\ell^2\) by smooth Fourier tails. Translations by nearest torsion points give the same directly on modes. Density, isometry and finite products yield strong convergence for each fixed word. This step does not use a semiclassical approximation on any growing label.

After a diagonal subsequence the probabilities at every fixed \(w\) converge. By Fatou their sum is at most one, producing a positive diagonal trace-class operator \(\rho\) on \(\ell^2\). The embedded finite densities converge to it on all compact operator tests: finite matrix tests converge by the diagonal entries, and any compact test is uniformly approximated in operator norm by finite-rank cutoffs with the density trace bounded by one. For each fixed quantum word \(G_N\) converging strongly with adjoint to \(R(g)\), conjugation of a fixed finite-rank test converges in operator norm to its classical conjugate (write the test as finitely many outer products). The uniform trace norm estimate (2) then implies \(R(g)\rho R(g)^*=\rho\) for every word \(g\) of common translations and their conjugates. By strong continuity of pullback for a fixed \(L^2\) function under smooth volume-preserving convergence (approximate it by continuous functions), this extends to the smooth group closure. The literal two-frequency translation-group theorem supplies all smooth Hamiltonian flows in that closure. Since \(\rho\) is trace-class it is also Hilbert--Schmidt, with a square-integrable kernel on two copies of the dual torus. Its commutation is exactly invariance of that kernel under the common diagonal action. On the full distinct-point stratum the only invariant square-integrable functions are constants by the same local Hamiltonian-translation ergodicity proved in TRACE-2047 (and the collision diagonal is null for product area). Thus \(\rho\) is a nonnegative multiple of the projection onto the constant Fourier mode. Every fixed nonzero \(w\) has limiting weight zero. This argument allows the trace to escape to infinity; it does not pretend the weak-* limit is a probability.

## 3. Scaled exact Weyl calculus on a diverging sublinear annulus

We provide the estimates needed to retain angular directions of the escaping part. Write \(R\to\infty\), \(R/N\to0\), and set \(\delta=R/N\). Here \(R\) is a chord-label scale, not a physical time or charge. For a fixed smooth complex symbol \(b(y,\eta)\) on the dual torus times \(\mathbb R^2\), compactly supported in \(\eta\), write \(b=\sum_l b_l(\eta)e(l\cdot y)\). Define the finite lattice quantization
\[
 B_{R,N}(b)E_w=\sum_{l\in\mathbb Z^2} b_l(w/R)E_{\overline{w+l}},       \tag{5}
\]
where the overbar is the centered residue. This uses cyclic **index** shifts in the chosen orthonormal basis, not an assertion that the ordinary-half Weyl signs on wrapped labels vanish. The operator bound is \(\|B_{R,N}(b)\|\le\sum_l\sup_\eta|b_l(\eta)|\) by the unitary index shifts. Fourier smoothness makes all weighted sums of any fixed finite number of \(\eta\)-derivatives of the coefficients finite. Below every fixed symbol family has uniform such bounds and fixed compact support. We will apply (5) to direction tests supported away from zero in \(\eta\), and to their cotangent transports by fixed classical words, which preserve this property.

### 3.1 Exact kick commutator and Egorov at scale \(R\)

Write the actual centered finite Fourier kick \(A_N=\sum_{a\in\mathcal A}g_a W_N(a)\), with \(\mathcal A\) fixed and \(g_{-a}=\overline{g_a}\). In the dual coordinates its Fourier symbol has the same coefficients, with the fixed physical coordinate relabeling. Ordinary-half Weyl multiplication for integer labels is \(W_N(a)W_N(w)=e(\det(a,w)/(2N))W_N(a+w)\) in the convention of the actual position formula; reversing determinant convention reverses the corresponding vector field throughout. Therefore the exact skew-adjoint pair kick generator is
\[
  \mathcal L_NE_w=iN[A_N,E_w]
       =-2N\sum_{a\in\mathcal A}g_a\sin(\pi\det(a,w)/N)W_N(a+w).       \tag{6}
\]
When \(a+w\) is not centered, \(W_N(a+w)\) equals the centered basis vector times a scalar of modulus one. For centered sums there is no such scalar. On a fixed compact scaled chord set and every fixed bounded shift, all indices are far from the residue seam for large \(N\). In those indices (6) is the finite-Fourier generator \(R B_{R,N}(\ell_\delta)\) with coefficient
\[
 (\ell_\delta)_a(\eta)=-2g_a\delta^{-1}\sin(\pi\delta\det(a,\eta)),
 \qquad (\ell_0)_a(\eta)=-2\pi g_a\det(a,\eta).
\]
The \(\eta\)-derivatives of every fixed order of their difference are \(O(\delta^2)\) uniformly on every compact \(\eta\)-region. In particular all derivatives of the generators needed on such compact sets are uniform. Globally, the coefficient in (6) is bounded by \(C|w|\) for centered \(w\), even with wrap, since \(|\sin u|\le |u|\). This bound is what avoids a bare factor \(N\) in the large Fourier tails.

We claim the uniform operator estimate
\[
   \|[B_{R,N}(b),\mathcal L_N]-B_{R,N}(\mathcal D b)\|
                      \le C_b(R^{-1}+\delta^2),                     \tag{7}
\]
where \(\mathcal D\) is the cotangent-flow derivative of the classical kick (in the fixed dual coordinate convention). To prove it, split the l sum in (5) at \(|l|\le R^{1/2}\). For these shifts, at every matrix entry in either product with nonzero compact symbol coefficient, all intermediate indices have size \(O(R+R^{1/2})\), so all seam signs in (6) are absent. The exact coefficient of their commutator, at shift \(a+l\) and from label \(w\), with \(\eta=w/R\), is
\[
 R\big[(\ell_\delta)_a(\eta)b_l(\eta+a/R)
             -b_l(\eta)(\ell_\delta)_a(\eta+l/R)\big].
\]
Taylor on that fixed extended compact region gives the first term
\( (\ell_\delta)_a a\cdot\partial_\eta b_l-b_l l\cdot\partial_\eta(\ell_\delta)_a\), and a remainder bounded by \(C R^{-1}(1+|l|^2)\max_{j\le2}\sup|\partial_\eta^j b_l|\). Replacing \(\ell_\delta\) by \(\ell_0\) costs \(C\delta^2(1+|l|)\max_{j\le1}\sup|\partial_\eta^j b_l|\). Summing those scalar supremum bounds gives operator bounds via the unit index shifts. For the omitted large l, in \(\mathcal L_N B_{R,N}(b)\) the nonzero \(b_l\) starts at centered \(|w|\le C_bR\), and the subsequent generator coefficient is bounded by \(C(R+|l|)\): taking the centered residue can only decrease each coordinate's minimal integer magnitude. In \(B_{R,N}(b)\mathcal L_N\) the symbol is supported at the generator's fixed shift from the source; that source has magnitude \(O(R)\), so again the bound holds. Thus wrapped signs, whatever their values of modulus one, cost at most
\[
             C\sum_{|l|>R^{1/2}}(R+|l|)\sup|b_l|=O_b(R^{-1})
\]
by arbitrarily many fixed smooth Fourier derivatives. The tail of the first-order bracket symbol is bounded in the same way. This control is valid even if \(R\) diverges more slowly than every power of \(N\).

Writing \(\ell_0(y,\eta)=2\pi i V(y)\cdot\eta\), the first-order coefficient expression just derived is the derivative operator
\[
      \mathcal D b=-V\cdot\partial_y b+((DV)^T\eta)\cdot\partial_\eta b .
\]
Here \(V\cdot\partial_y\) is exactly the fixed-symbol adjoint kick generator, seen already by applying (6) at fixed \(w\); thus its sign and the dual relabeling agree with the classical Koopman convention in §2. The displayed derivative is that of the cotangent lift of the time flow of \(-V\), the classical map implemented by its Koopman pushforward. In general write \(\kappa_g(y,\eta)=(g(y),Dg(y)^{-T}\eta)\) for the cotangent lift of the corresponding classical map \(g\). In any fixed bounded time interval the transported compact annular symbols \(b\circ\kappa_g\) have uniformly bounded supports and derivatives. Apply (7) to the transported symbols in the fixed-time unitary Duhamel identity for \(e^{t\mathcal L_N}\), integrating the commutator error; this proves
\[
   G_N^*B_{R,N}(b)G_N=B_{R,N}(b\circ\kappa_g)+O_b(R^{-1}+\delta^2)    \tag{8}
\]
for the actual fixed kick time (and inverse). No operator-norm approximation of the propagator by its classical symbol exponential was used, so the possible divergent scale \(R\delta^2\) does not enter (8).

For the bare cat the exact metaplectic Weyl label relabeling is a fixed integral symplectic matrix. On compact scaled labels and \(|l|\le R^{1/2}\) it transports (5) exactly to its cotangent-pulled-back symbol; centered label wraps are absent. Conversely a label whose image is in this sublinear set has sublinear centered preimage by the fixed integral inverse, so there is no hidden alias contribution from the far complement. The large l tail costs \(O_b(R^{-1})\) as pure unitary shifts. For finite-grid common translations the phase multiplier \(e(\det(v,w)/N)\) translates the symbol's dual torus variable. Replacement of its nearest-grid parameter by a fixed real translation costs \(O_b(N^{-1})\) in the bound following (5); here any cyclic residue corrections on long l occur only in the same negligible tail, or cancel by character periodicity. Finite products give (8) for every fixed word of the original/conjugated translations (including the fixed actual cat and kick), since the finitely many intermediate cotangent transports remain in fixed compact annuli. Constants depend on the word and the fixed symbol, not on \(R,N\). This is the requisite scaled Egorov, distinct from a propagation estimate for frequency-growing base Weyl symbols with no scale control.

### 3.2 Positive quantization at the scaled chord resolution

To obtain actual positive angular measures rather than signed symbol functionals, fix a real smooth nonzero compactly supported window on \(\mathbb R^2\) and sample it at \(w/\sqrt R\), normalized on \(\ell^2(\mathbb Z^2)\) to \(h_R\). Its support is \(|w|\le C\sqrt R\); the discrete translation estimate \(\|h_R(\cdot+l)-h_R\|_2\le C|l|/\sqrt R\) follows by telescoping unit shifts and the smooth derivative estimate with its Riemann-sum normalization. Regard the window as periodic on the finite centered grid (for large \(N\) there is no overlap). For \(w_0\in\Lambda_N\) and \(y\in\mathbb T^2\) use the unit vector with coefficients
\[
      h_R(\overline{w-w_0}) e(-w\cdot y),\qquad w\in\Lambda_N .
\]
These vectors give exact resolution of the identity by summing \(w_0\) and integrating normalized \(dy\): character orthogonality integrates all off-diagonal entries to zero and the diagonal window squares sum to one. Inserting a nonnegative scalar symbol evaluated at \((y,w_0/R)\) in the resolution defines a positive operator \(A_{R,N}(b)\). It satisfies
\[
                \|A_{R,N}(b)-B_{R,N}(b)\|
                          \le C_b R^{-1/2}.                         \tag{9}
\]
Indeed on the compact chord support the windows of both the row and column stay far from wraps. The entry at row \(w+l\), column \(w\) is the sum over \(w_0\) of
\(h_R(w+l-w_0)h_R(w-w_0)b_l(w_0/R)\). Replace \(b_l(w_0/R)\) by \(b_l(w/R)\) at cost \(C R^{-1/2}\sup|\partial_\eta b_l|\) using overlap Cauchy--Schwarz. The window correlation differs from one by at most \(C|l|R^{-1/2}\). Sum these coefficient bounds by the shift operator norm; omitted large l have uniformly negligible Fourier tails. These arguments also cover labels outside the support by extension of the symbol by zero. Equation (9) is uniform for all the fixed compact transported symbol families of (8). No Planck-size physical packet approximation is invoked for this scaled resolution; (5)--(9) are directly finite label algebra.

## 4. Dyadic assembly: a positive boundary measure from any sublinear escaping mass

Suppose (4) fails after removal of all bounded nonzero-label mass proved in §2. Passing to a subsequence and selecting slowly varying cutoffs, there are \(L_N\to\infty\), \(\gamma_N\to0\), and \(c_0>0\) such that
\[
        \sum_{L_N\le|w|\le\gamma_N N}p_N(w)\ge c_0 .                 \tag{10}
\]
For example choose decreasing positive widths \(\gamma_j\downarrow0\) retaining positive limsup mass; for each fixed finite radius \(L_j\uparrow\infty\) the nonzero mass below it tends to zero by §2. Select a subsequent dimension in those positive limsup sets, and proceed diagonally. This uses no loss of normalization to a single dyadic shell. There may be mass both outside the sublinear collar and on the exact identity, neither of which is discarded from the original density when invoking (2).

Choose a nonnegative smooth annular partition function \(h\) with support compact in \((1/2,2)\) and \(\sum_{j\in\mathbb Z}h(r/2^j)=1\) for \(r>0\) (normalize a smooth positive bump over its dilates). Take dyadic scales \(R_j=2^j\) and weights \(v_{j,N}\in[0,1]\), with the following properties. They are one on all j whose annulus meets \([L_N,\gamma_N N]\), and decrease to zero over \(K_N\to\infty\) adjacent j indices at either end; \(|v_{j+1,N}-v_{j,N}|\le C/K_N\). Choose \(K_N\) sufficiently slowly, e.g. less than a fixed small fraction of \(\min(\log_2 L_N,\log_2(1/\gamma_N))\), so the least active scale \(R_{\min}\to\infty\) and greatest active scale \(R_{\max}/N\to0\). Each active annulus is within a fixed factor of those extrema. Define the common radial envelope on log radius by
\[
      E_N(u)=\sum_j v_{j,N} h(e^u/R_j).
\]
Then \(0\le E_N\le1\), it equals one on the interval used in (10), and for each fixed derivative order \(p\ge1\), \(\|E_N^{(p)}\|_\infty\le C_p/K_N\). To see the derivative bound, at each \(u\) only a fixed number of consecutive j contribute; the unweighted partition sum has zero derivative at every positive order, so subtract the weight of one contributing j from all the terms (also at the finite endpoints by extending weights as zero). The neighboring differences are \(O(1/K_N)\) and the derivatives of the scale-invariant profiles are uniformly bounded. This is the global logarithmic cutoff; we do not assert that a sharp radial annulus is invariant.

For a fixed smooth test \(a(y,u)\) on the compact unit covector circle bundle (in torus dual coordinates \(u\in S^1\)), use the positive operators of §3.2 and put
\[
 C_N(a)=\sum_j v_{j,N} A_{R_j,N}\big(h(|\eta|)\,a(y,\eta/|\eta|)\big).        \tag{11}
\]
There is no singularity at \(\eta=0\) because each scaled test is supported in the same fixed annulus. For \(a\ge0\), this is positive. Its difference in operator norm from the sum of (5) with the same symbols is at most
\[
     C_a\sum_{j\text{ active}} R_j^{-1/2}=O_a(R_{\min}^{-1/2})=o(1).
\]
For \(a=1\) the sum of (5) is precisely the diagonal multiplier \(E_N(\log|w|)\), with zero at \(w=0\), hence \(\|C_N(1)\|\le1+o(1)\). By (10), \(\operatorname{Tr}\rho_N C_N(1)\ge c_0-o(1)\). The map \(a\mapsto C_N(a)\) is positive, linear and satisfies \(\|C_N(a)\|\le C\|a\|_\infty\) uniformly for real tests by ordering between \(\pm\|a\|_\infty C_N(1)\) (or a factor two for complex tests). Consequently the positive functionals \(a\mapsto\operatorname{Tr}\rho_N C_N(a)\) have along a further subsequence a weak limit given by a finite positive measure \(\nu\) on that compact direction bundle, of mass at least \(c_0\). Positivity is an exact property before taking limits, not inferred from pointwise positivity of a noncommuting Weyl symbol.

We show that this measure is invariant under the normalized angular cotangent lifts of all the original/conjugated classical translations. For each fixed quantum word \(G_N\) in §1 and corresponding classical \(g\), (8),(9) show that conjugation of (11) differs by \(o(1)\) from the sum of (5) transported by \(\kappa_g\). The total error is bounded by the geometric series
\[
 O_a\!\left(\sum_{j\text{ active}}\big(R_j^{-1/2}+(R_j/N)^2\big)\right)
       =O_a\big(R_{\min}^{-1/2}+(R_{\max}/N)^2\big)=o(1).            \tag{12}
\]
The constants include the fixed word and finitely many transported compact test norms, common to every scale. Thus no factor proportional to the number of active shells multiplies the error. To identify the transported sum, denote \(B_g(y)=Dg(y)^{-T}\) and \(\widehat g(y,u)=(g(y),B_g(y)u/|B_g(y)u|)\). Since (5) uses the **same index shift quantization** for every \(R_j\), the transported sum is exactly the quantization using unscaled arguments \(w\) of the common symbol
\[
 a\big(\widehat g(y,w/|w|)\big)
              E_N\big(\log|B_g(y)w|\big),\qquad w\ne0 .             \tag{13}
\]
At zero it is zero. Compare it to the symbol of the sum of (5) underlying \(C_N(a\circ\widehat g)\), in which the envelope is \(E_N(\log|w|)\). Since \(B_g\) is smooth and invertible on a compact torus, \(\log(|B_g(y)w|/|w|)\) and all its fixed y-derivatives are bounded uniformly over \(w\ne0\). The log-derivative estimate for \(E_N\) shows that the difference of these two common symbols is \(O_{a,g,p}(1/K_N)\) in every fixed y-derivative order, **uniformly over all centered labels w**, including cutoff transition regions. (When w=0 both symbols were assigned value zero.) In particular their Fourier coefficient absolute supremum norm sum is \(O_{a,g}(1/K_N)\), by taking more than two y derivatives, Fourier integration by parts and the finite summable polynomial tail on \(\mathbb Z^2\). The shift norm bound after (5), which holds equally for unscaled symbols depending on the finite labels, gives the same operator-norm bound irrespective of their radial support. Combining this with (12) proves
\[
          \|G_N^* C_N(a)G_N-C_N(a\circ\widehat g)\|=o(1).            \tag{14}
\]
This step is the reason for overlapping dyadic cutoffs with slowly varying weights: trying to assert equality of one fixed annulus, or paying errors proportional to its number of neighboring annuli, would not suffice.

Now (2), (14) and the uniformly bounded operator norm of (11) imply invariance of the finite positive limit \(\nu\) under \(\widehat g\) for each fixed word. This is valid for any test, even when much of the original density lies outside the cutoffs. The cotangent angular map depends continuously and uniformly on a diffeomorphism and its first derivative when the limit is a diffeomorphism. Consequently the group closure from [the native translation-group theorem](native_all_degree_translation_group_rigidity.md) gives invariance under all smooth Hamiltonian angular cotangent motions. But no nonzero finite positive measure on the unit cotangent sphere bundle of a symplectic torus is so invariant. The local argument in [TRACE-2047, §3](native_classical_all_degree_total_character_uniform_gap.md) applies directly: local affine Hamiltonian translations have derivative identity on a small chart, forcing product Lebesgue base factor times a fixed angular measure there, even for an initially singular measure; small supported rotations force the angular circle law uniform, while a supported reciprocal stretch (or its inverse transpose for cotangent directions) violates that law. This contradiction proves that (10) is impossible. Together with §2 it proves (4). In particular all limiting pair collision mass must sit at the exact identity label: by continuous cutoffs around the origin and (4), its amount is the corresponding subsequential limit of \(p_N(0)\). The proof retains the whole annular mass on logarithmically broad bands instead of requiring a positive fraction on one fixed-size shell.

## 5. Induction stripping an exact pair invariant and conclusion

By the all-degree quantum exact-character rigidity of [the native translation-group theorem](native_all_degree_translation_group_rigidity.md), the ordinary physical Husimi limit of the original near-lossless tensor sequence is supported on the finite union of balanced pairing loci. At every such configuration at least one of the \(k^2\) opposite-sign pairs is coincident. Passing to a subsequence, some fixed such pair has positive collision mass (at least \(1/k^2\) for that limiting probability). Its reduced density is exactly of the type in §1. The physical difference observable identity in that section and (4) therefore give \(\limsup_N p_N(0)>0\). Along a further subsequence the original tensor vector consequently has a positive norm projection onto the normalized identity on that pair tensored with the remaining endpoints.

Let \(J_{ij}:\mathcal H_{N,k-1}\to\mathcal H_{N,k}\) be the isometry inserting that exact normalized opposite-sign identity at the chosen positions. It intertwines \(Q_{N,k-1}\) with \(Q_{N,k}\) and every simultaneous balanced Weyl translation; hence its range projection commutes with the full quantum step and every total-character projector. This follows simply from \(V I V^*=I\) for any unitary \(V\) in the two paired factors. The projected vector, via \(J_{ij}^*\) and divided by its norm at least a fixed positive constant, is therefore a unit exact-character vector of degree \(k-1\) with target-character loss still \(o(1)\). It is orthogonal to the entire invariant permutation span at that degree: every former permutation vector, inserted by \(J_{ij}\), is exactly a full-degree permutation matching vector, and the original \(\psi_N\) was orthogonal to all of those. This argument does not assume disjoint physical neighborhoods of different pairing loci or a lower bound on the Gram eigenvalues of their matching tensors.

For \(k=1\) the positive collision-mass conclusion already contradicts \(\psi_N\perp I\). Inductively the reduction from any fixed failing degree to a failing smaller degree contradicts this base case. Thus no sequence of near-lossless blocks on the permutation-orthogonal sector can exist on odd dimensions tending to infinity. The sequential contradiction is exactly uniformity of (1) over all exact cyclic source and target characters and unit vectors in that sector. Degree-zero constants and the finite-dimensional invariant tensors have not been mistakenly counted as leakage. No rate for the gap, no bound for broad coherent sums of these blocks, and no implication for a fixed-time or Heisenberg-time BGS form factor is supplied by this argument.

**Dependencies and boundaries.** The actual ordinary-half Weyl multiplication, finite Fourier kick and exact cat covariance are the native source conventions; the fixed-order positive Husimi and total-character support argument is TRACE-1287 and its all-order translation-group extension. The additional scaled calculus (5)--(9), dyadic radial capture (10)--(14), trace-class finite-label argument and invariant-pair induction are supplied here. The abstract direction obstruction and Lie-group closure are TRACE-2047 and its translation-group predecessor. A finite symbolic or numerical fixture checks scaled commutators and window assembly, not the analytic operator limit by computation. There is no substitution of random history or measurement protocol for the original passive fixed map.
