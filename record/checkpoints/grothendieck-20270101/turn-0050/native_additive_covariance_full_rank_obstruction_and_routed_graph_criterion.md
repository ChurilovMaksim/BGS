# Exact additive covariance rank obstruction, improved Weyl cross bound, and a routed two-permutation criterion

**Scope.** This note distinguishes three issues after the actual pointwise mixed-displacement theorem: (i) a rigorous obstruction to one un-routed covariance giving full degree-two low spectral rank at 1/N; (ii) an improved exact finite graph cross bound without an ℓ² assumption on the label law; and (iii) a conditional clock-routed criterion using the *already proved* true native signed conic compression. The missing step is genuine extraction of a broad normalized additive label law from true holonomy pulses with the quantitative errors specified below. No native Half, J₂, or full BGS result is asserted.

## 1. Full low-energy rank obstruction for any single structural additive observation

Let T_k be modular finite Weyl matrices on odd N, normalized HS basis. Let u be the fixed actual scalar displacement, with global Hölder exponent b>2/3 (indeed the near-linear hyperbolic structural conjugacy allows b near one). Use label weights \(a(k)=|\widehat u(k)|²\) for k∈Z², interpreted modulo N in the matrices, and define the positive full degree-two operator form

```math
\mathscr E(X)=\sum_{k\in\mathbb Z^2} a(k)
 \|[T_k\otimes I+I\otimes T_k,X]\|_{2,N^2}^2 .
```

This is exact even when raw labels share residues: the nonnegative weights sum and no interference is asserted. It is also the form obtained by integrating the additive translated Fourier marker over a Haar base, when a literal unfiltered Fourier quantization is legitimate.

Let \(\mathcal A_R\) be the subspace spanned by \(T_v\otimes T_w\) with both centered labels of size ≤R. For X in this subspace use the squared triangle inequality to bound the collective commutator energy by twice the sum of its one-leg energies. Each latter form is diagonal in the product Weyl basis, since for fixed k the label shift is bijective and its coefficient is a unit phase times \(1-e_N(\sigma(k,v))\) or the corresponding w phase. Exactly,

```math
\sum_k a(k)|1-e_N(\sigma(k,v))|^2
 =\|\Delta_{Jv/N}u\|_{L^2}^2\le C (R/N)^{2b}.
```

Thus \(\mathscr E(X)\le C(R/N)^{2b}\|X\|²\) on the entire subspace. Choose \(R=N^{1-1/(2b)-\epsilon}\) with fixed ε>0 sufficiently small. Min-max implies

```math
\operatorname{rank}1_{[0,CN^{-1-2b\epsilon}]}(\mathscr E)
 \ge \dim\mathcal A_R\asymp R^4
 =N^{4-2/b-4\epsilon+o(1)}\gg N.\tag{1}
```

The same conclusion holds after deleting the scalar and both mixed scalar/traceless flags since the all-traceless subset still has dimension asymptotic to R⁴. This is compatible with the new scalar pointwise lower exponent α<2; the latter does not in itself solve the full degree-two low-rank problem. In a single total-zero character block the analogous dimension is R²=o(N) and this particular counterargument no longer applies.

A Gaussian-smoothed (anti-Wick) additive covariance has the still stronger resolution obstruction. If its weight is \(a(k)e^{-c|k|²/N}\), the Hölder bound and dyadic averaging of the squared translation increment give \(\sum_{K≤|k|≤2K}a(k)\le C K^{-2b}\), hence

```math
\sum_k |k|² a(k)e^{-c|k|²/N}\le C N^{1-b}.
```

(The annular estimate follows by averaging translations in a disk of radius 1/K; each Fourier multiplier on the annulus has a fixed positive average.) The corresponding collective quadratic form on \(\mathcal A_R\) is ≤CR²N^{-1-b}; taking \(R=N^{b/2-\epsilon}\) gives \(\dim\mathcal A_R=N^{2b-4\epsilon+o(1)}\gg N\) with form at most \(CN^{-1-2\epsilon}\). This statement applies to any such Fourier multiplier, including the ideal periodized Gaussian smoothing in the ordinary raw-frequency chart. It is not a claim about a different quantization preserving high harmonics. In particular a broad label radius \(K\gg\sqrt N\) cannot be extracted from this Gaussian smoothing by merely pointing to the classical lower Fourier mass: its multipliers are superpolynomially small there when K is a separated power of N.

## 2. Improved projective Weyl cross estimate

In the exact graph note `native_fractional_additive_weyl_graph_low_rank_criterion.md` we had the cross error bound \(4\sqrt N\|p\|_2\) for any residue probability p. Here is a stronger alternative at the needed broad scales. Write \(\widehat p(z)=\sum_k p(k)e_N(\sigma(k,z))\). Suppose \(|\widehat p(z)|≤\eta\) outside a set S. For every irreducible Weyl projective representation V_k on dimension N with a nondegenerate modular cocycle, and **arbitrary** phases θ_k,

```math
\boxed{\left\|\sum_k p(k)e^{i\theta_k}V_k\right\|
 \le \sqrt{\eta+|S|/N}.}\tag{2}
```

Indeed for unit f,g, Cauchy–Schwarz bounds the squared matrix element by \(\sum_k p(k)|\langle g,V_k f\rangle|²\). This is the matrix element of \(\sum_k p(k)V_k\otimes\bar V_k\) between \(f\otimes\bar f\) and \(g\otimes\bar g\). That representation is commuting and is diagonal in the vectorized normalized Weyl matrices \(N^{-1/2}V_\ell\), with eigenvalues \(\widehat p(z_\ell)\) under a fixed invertible relabel of the residues (for the doubled cocycle the relabel is multiplication by a unit 2 modulo odd N, up to convention sign). Every such normalized matrix is maximally entangled, with overlap ≤1/√N with any such unit product vector. Therefore the part with z in S contributes in absolute value at most |S|/N, and its orthogonal complement contributes at most η by Cauchy. Taking the supremum proves (2). For any direct sum of equivalent irreducibles it gives the same bound, not a dimension multiplicity factor.

In the total label r graph of the companion, the two tilted representations \(M_k S_{\pm k}\) have exactly this nondegenerate doubled cocycle. Their coefficient phases may depend on r; (2) is uniform in those phases. Consequently the graph identity

```math
L_{p,r}=4I-2[A(v)+A(v-r)+\widehat A(\xi+r/2)+\widehat A(\xi-r/2)]+\mathcal E_{p,r},
\qquad \|\mathcal E_{p,r}\|\le4\sqrt{\eta+|S|/N},\tag{3}
```

holds with \(A=\Re\widehat p\), where all other notations are identical to the exact companion graph. No small ℓ² norm of p is required.

Take S a symmetric centered square of radius R with R²=o(N) (or enlarge an acceptable S to such a square). Define P_r as the position projection onto S∪(r+S), Q_r as the Fourier projection onto (r/2+S)∪(−r/2+S). Exact finite Fourier flatness gives \(\|P_rQ_r\|\le C R²/N\). For \(r\notin S-S\) both pairs of sets are disjoint, and the same diagonal estimate as in the companion yields \(L_{p,r}\succeq c I\) uniformly when η+R²/N is sufficiently small. For the other r each two-term diagonal sum is at most twice its projection plus \(2\eta I\). Put \(P_{\Sigma,r}\) equal to the orthogonal projection onto \(\operatorname{Ran}P_r+\operatorname{Ran}Q_r\). The projection-sum norm bound gives \(P_r+Q_r\le(1+\|P_rQ_r\|)P_{\Sigma,r}\). Therefore

```math
L_{p,r}\succeq
 4(I-P_{\Sigma,r})-C\big(\eta+R²/N+\sqrt{\eta+R²/N}\big)I
 \qquad(r\in S-S).\tag{4}
```

This controls projection leakage, not just an eigenvalue count.

For r∈S−S every position label selected by P_r has both |v|,|r−v|≤C R. The modular half r in the Fourier description does not create a large physical residue after the proper swap relabel. Indeed physical left-swap multiplication \(\mathcal S X=\mathrm{Swap}\,X\) satisfies in the same r space

```math
\mathcal S(T_v\otimes T_{r-v})=
 \frac1N\sum_{u\in(\mathbb Z/N)^2}
 e_N\big(\sigma(u,v-r/2)+\sigma(v,r)/2\big)T_u\otimes T_{r-u}.
```

This follows from \(\mathrm{Swap}=N^{-1}\sum_a T_a\otimes T_{-a}\) and the literal Weyl multiplication. Thus \(\mathcal S P_r\mathcal S=Q_r\) in the compatible symplectic Fourier convention. Enlarging the common position cutoff, let E be the product Weyl low-label subspace of radius C R and let B be the sum \(E+\mathcal S E\). For any unit \(\psi\) on the full degree-two operator space, (4) and the uniform exterior r-gap imply

```math
\|(I-P_B)\psi\|²
\le C\big(\langle L_p\psi,\psi\rangle+\sqrt{\eta+R²/N}\big).\tag{5}
```

We used orthogonality of total-character blocks and positivity throughout. The stronger estimate (2) means that even slowly decaying η→0 suffices provided the large-character set fits a sub-Planck label box.

## 3. Actual clock dynamics close the localization criterion

Use the true finite adjoint \(Q=\operatorname{Ad} U_N\), \(\mathcal Q=Q\otimes Q\) on physical two-copy operator space. Physical left-swap \(\mathcal S\) commutes exactly with \(\mathcal Q\), since U_N⊗U_N commutes with the physical swap. It is not the adjoint-tape permutation; these two operations must not be conflated.

We invoke, with priority explicitly credited, the previously proved uniform small-band signed conic operator contraction in `general_small_bandlimited_hyperbolic_torus_near_critical_designs.md`, equation (6): between any centered *nonzero* ordinary Weyl masks inside a fixed sufficiently small fraction c₀N, the true Q has weighted op norm ≤1/4 for a fixed positive diagonal conic weight b_p(v) with ratios bounded by a fixed power of 1+|v|. Scalar T_0 is exactly reducing. Its equation (7) gives the actual relative truncated kick path support and uniform operator tail O_D(N^{-D}) after increasing the logarithmic cutoff: if |v|≤C R, one-step output labels lie in a larger centered radius C'R+C_D logN, up to the stated norm tail. These are signed/unweighted operator support results, not entrywise absolute path claims.

Suppose R=N^{1-\beta} up to fixed constants, with fixed β>1/2 (so R²/N is polynomially small), and let \(E'\) be the enlarged product mask for one-step containment. In each total r both low-label position cutsets have at most C(R+logN)² elements, so finite Fourier flatness in the swap-left formula gives

```math
\|P_E\mathcal S P_E\|+\|P_E\mathcal S P_{E'}\|
 \le C (R+\log N)^2/N .
```

One-step support and commuting swap imply
\(\|P_E\mathcal Q\mathcal S P_E\|\le C(R+\log N)^2/N+O_D(N^{-D})\).
The same bound for the reverse block follows by adjoint or the inverse one-step support. The two spaces E and \(\mathcal S E\) thus have angle overlap θ=O((R+logN)²/N)=o(1). Their direct-sum embedding \(W(f,g)=f+\mathcal Sg\) has Gram \(W^*W=I+O(\theta)\), so the compression \(P_B\mathcal QP_B\) on its orthogonalized direct sum is, in operator norm, within O(θ+N^-D) of the block diagonal sum of two identical \(P_E\mathcal QP_E\). This follows by the exact isometry \(W(W^*W)^{-1/2}\) and the cross-block bound (both Gram conjugations cost O(θ)). Repeating for J=C₀ logN steps costs O(J(θ+N^-D))=o(1), since all compressed true factors are contractions.

The E block is the tensor product of the one-copy low-mask compressions, since E was chosen as the full product mask. On every flag with at least one nonzero copy, the credited weighted conic contraction is ≤1/4 per step after tensoring; if both nonzero it is ≤1/16. Scalar alone survives exactly. Endpoint weights and inverse weights cost at most N^{C_p} for fixed C_p. Choose C₀ sufficiently large and J=ceil(C₀ logN); the true E power then differs in op norm from its scalar projection by o(1). The same holds for the second E block. It follows that \( (P_B\mathcal QP_B)^J\) differs in norm by o(1) from an operator of rank at most two with range in (or tending to) \(\operatorname{span}\{I\otimes I,\mathrm{Swap}\}\). The two vectors are in fact exact clock invariants and belong to B; projecting off their joint span removes that part.

For a normalized actual near-eigenvector with \(\|(\mathcal Q-z)\psi\|\le d_N\), |z|=1, assume \(J²d_N=o(1)\) (valid at genuine Heisenberg near-peripheral defects \(d_N=O(\sqrt{\log N/N})\)). If (5) gives leakage \(\epsilon_N=\|(I-P_B)\psi\|=o(1/\log N)\), then unitarity telescope gives \(\|(I-P_B)\mathcal Q^t\psi\|\le\epsilon_N+t d_N\). Compare the actual \(\mathcal Q^J\psi\) with the projected \( (P_B\mathcal QP_B)^J P_B\psi\); the telescoping cost is ≤C(J ε_N+J²d_N)=o(1). As the actual \(\mathcal Q^J\psi\) is within Jd_N=o(1) of \(z^J\psi\), the rank-two bound just proved shows that \(\psi\) is o(1)-close to the permutation invariant span. In particular any mutually orthonormal family satisfying these estimates uniformly has cardinality ≤2+o(1), by summing the squared projection norms (or count on an orthogonal invariant complement is eventually zero).

## 4. Precisely quantified remaining native extraction

The sufficient condition can now be stated in the actual finite graph variables. Need an observed positive additive form dominating \(w_N L_{p_N}\), with
- \(w_N\gg N^{-1}\operatorname{polylog}N\);
- actual normalized residue law \(p_N\) with \(|\widehat p_N|≤\eta_N\) outside square radius R=N^{1−β}, fixed β>1/2, and \(\eta_N=o((\log N)^{-4})\);
- relevant actual near-survivor energy \(\langle w_N L_{p_N}\psi,\psi\rangle\le O(N^{-1}\operatorname{polylog} N)\) with ratios sufficiently small to give \(\langle L_{p_N}\rangle=o((\log N)^{-2})\).

Then (5) yields the required \(\epsilon_N=o(1/\log N)\) (make the polynomial logarithmic margin strict), and §3 applies with the already available true clock d_N. For example any polynomial separation \(w_N≥N^{-1+c}\) is more than enough if the energy is ≤O(log^C N/N).

The pointwise fractional scalar theorem proves a gain for the **classical** symbol at the needed geometric scale, but not domination by these actual quantum additive forms. Gaussian/AW smoothing of the structural displacement supplies no such broad weights by itself (§1). Even an unfiltered fixed additive covariance without routing has the rank obstruction (1). The revised projective cross estimate removes the earlier strong ℓ²-flatness demand: only the characteristic smallness outside a small square is needed, and could in principle come from logarithmically many convolutions of a native high-label probability with fixed characteristic gap; such convolution-to-Lie-energy transfer must still be proved with the symplectic commutator sine factors, not assumed. No currently established scalar echo WKB approximation at t≤N^a justifies broad >√N weights at error o(N^-1) in this native observed form. Actual pulse/base dependence and finite clock propagation must remain explicit.

This separates a complete conditional quantitative quantum clock step from the still genuinely open native broad extraction. It is not a claim that the actual holonomy law already obeys these conditions.
