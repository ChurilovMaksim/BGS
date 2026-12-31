# Actual additive open-connection extraction on every fixed ordinary total Weyl character

**Scope.** This removes the open-versus-closed observation obstruction on a **single fixed ordinary total-character block**, not on an arbitrary superposition. Under genuine fixed-axis integer holonomy near-invariance and actual common-clock near-eigenvector control, the full conditional graph/clock scheme now gives a rigorous rank-two permutation localization for such vectors. No ordinary deck operation is added as an independent physical pulse. The general same-sign marginal product involves superpositions and is not closed.

## 1. Local fixed-winding approximate exponential with actual connection generators

Use the exact base chart y and actual integer loop \(H_b(y)=S(y+s_b,y)G_b T(y+u_b,y)^*\), \(b=s_b-u_b\). Let \(e_s,e_u\) be fixed unit linear stable/unstable eigenvectors and write \(s_b=t_b e_s,u_b=q_b e_u\). Define genuine selfadjoint connection generators \(\mathcal A_s(y)=i\partial_t S(y+te_s,y)|_0\) and \(\mathcal A_u(y)=i\partial_t T(y+te_u,y)|_0\) as in the discounted derivative proof. Their op norms are O(τ) with fixed literal constants.

Use the prior fast fixed-winding flatness estimates (the maintained `native_fast_fixed_winding_holonomy_flatness_and_multiplicativity.md`, equations (10),(13)) in their arbitrary real compact-base/displacement form. The all-base relative transport difference estimate has factor |d| and gives after differentiating the own-leaf increment at zero

```math
\|\mathcal A_s(y+v)-\mathcal A_s(y)\|,
\ \|\mathcal A_u(y+v)-\mathcal A_u(y)\|
 \le C(1+\log N)^2 N^{-b_1}
 \qquad(|v|\le C_0)
```

with the certified literal \(b_1>.99\). The stable/unstable relative commutator estimate has factor |s||u|; differentiating both own-leaf displacements at zero, using norm convergence of the derived generators, gives

```math
\|[\mathcal A_s(y),\mathcal A_u(y)]\|
 \le C(1+\log N)^2 N^{-b_*},\qquad b_*>.99 .
```

Alternatively apply the same discounted-series commutator proof directly to the derivative generators. Exact integer deck covariance of the generators and the base modulus imply \(\|[G_b,\mathcal A_s(y)]\|,\|[G_b,\mathcal A_u(y)]\|\le C(1+\log N)^2 N^{-b_1}\) for fixed b (a possible scalar term in the connection changes neither commutator; in the scalar-free convention derivative covariance is exact).

Along each own leaf, the exact transport is the ordered exponential of its continuous generator by same-leaf composition. For bounded t_b,q_b the base modulus and unitary Duhamel give \(S(y+s_b,y)=e^{-it_b\mathcal A_s(y)}+O_{\rm op}(\eta_N)\), \(T(y+u_b,y)=e^{-iq_b\mathcal A_u(y)}+O_{\rm op}(\eta_N)\), with \(\eta_N=C(1+\log N)^2 N^{-b_*}\). Move G_b through the latter exponential by the just obtained commutator estimate; compare the product of exponentials to the exponential of their sum by the usual bounded-generator Duhamel identity, whose error is proportional to the commutator of the two generators (no fixed-coupling Taylor error independent of N is left). Thus for each fixed b,

```math
H_b(y)=\mathrm{phase}\ \exp[-iC_b(y)]G_b+O_{\rm op}(\eta_N),
\qquad C_b(y)=t_b\mathcal A_s(y)-q_b\mathcal A_u(y).\tag{1}
```

The phase is irrelevant to the adjoint channel. The literal τ ensures \(4\|C_b\|_{\rm op}\ll1\) for the two fixed ordinary basis axes, so all additive adjoint logarithms below lie well inside a real principal branch.

## 2. A fixed ordinary character supplies the missing deck phase exactly

Let the physical two-copy operator space use normalized HS, \(\pi(V)=\operatorname{Ad}(V\otimes V)\), and \(J(A)=A\otimes I+I\otimes A\). Consider a unit X in a **fixed** ordinary total Weyl character r; equivalently for every integer ordinary deck, \(\pi(G_b)X=e^{i\theta_b(r)}X\). These exact total-character phases do not mix the coordinates of X.

Suppose the two fixed axis holonomies satisfy \(\|(\pi(H_{b_i}(y))-I)X\|_2\le d_N\), i=1,2. By (1),

```math
\|(\exp[-i\,\operatorname{ad}J(C_{b_i})]-e^{-i\theta_{b_i}(r)})X\|_2
 \le C(d_N+\eta_N).
```

Here \(\operatorname{ad}J(C)\) is a bounded **selfadjoint** operator on Hilbert–Schmidt space. If the principal centered phase θ is separated from its tiny spectral interval, the left norm is bounded below by a fixed positive number, impossible for d_N→0. Otherwise θ and the spectrum are inside one small common real interval, and the scalar inequality \(|s-\theta|\le C|e^{-is}-e^{-i\theta}|\) there, followed by spectral calculus, gives

```math
\|(\operatorname{ad}J(C_{b_i})-\theta_{b_i}(r))X\|_2
 \le C(d_N+\eta_N).
```

The fixed two real coefficient pairs (t_b,−q_b) form an invertible matrix since the stable/unstable directions decompose the two ordinary basis vectors. Solve these two linear equalities on the vector X, with real scalars \(\gamma_s(r),\gamma_u(r)\) given by the same coefficient inverse applied to the two centered phases. We obtain

```math
\|(\operatorname{ad}J(\mathcal A_s)-\gamma_s(r))X\|_2,\ 
\|(\operatorname{ad}J(\mathcal A_u)-\gamma_u(r))X\|_2
 \le C(d_N+\eta_N).\tag{2}
```

For any integer deck g, conjugating the operator in (2) by \(\pi(G_g)\) gives the same defect on X, since \(\pi(G_g)X\) is exactly a scalar multiple of X. The deck is **not** claimed to be an available pulse; this is only an algebraic use of the assumed exact ordinary character of X. Average the squared defect over the full finite residue group g∈(Z/N)². Ordinary Weyl twirling sends each A_s or A_u to its scalar normalized trace, so the mean additive commutator is zero. Expanding the square therefore gives

```math
\mathbb E_g\|[J(G_g\mathcal A_s G_g^*),X]\|_2^2+|\gamma_s(r)|²
 \le C(d_N+\eta_N)^2,\tag{3}
```

and the analogous u bound. In particular both actual ordinary total-character phase coordinates are O(d_N+\eta_N), by the invertible real coefficients, hence the centered r has size O(N(d_N+\eta_N)). More importantly, ordinary finite character orthogonality turns the first term of (3) **exactly** into the positive diagonal additive graph form with actual residue weights \(|c_{N,k}(y)|²\) of the connection \(\mathcal A_s(y)=\sum_k c_{N,k}(y) W_k\). This solves the previously missing additive-observation extraction on a fixed total character.

## 3. Actual broad coefficient law and routed rank-two consequence

The actual ordinary-HS stable connection approximation, the matched Rényi pressure label law, and its power characteristic decay are proved in the three companion notes. Let \(\beta>1/2\) be fixed just small enough that \(\beta(1+d_2)<1\) and β<.6, \(r_0=N^{-\beta}\), \(K=N^\beta\). Classical \(p_{r_0}\) is the normalized law with coefficients \(|(v_0\cdot k)\widehat u(k)|²\widehat\Phi(r_0 k)\), dimension exponent δ₂=1−d₂ and zero atom removed. Define the actual corresponding law at fixed y by replacing \(\widehat u(k)\) with \(c_{N,k}(y)\), on the same centered band |k|≤CK (fixed unit alias signs irrelevant). The uniform direct ordinary-HS coefficient error from the actual connection approximation is \(O(N^{-.6+o(1)})\), and the classical smooth truncation tail is no larger. Multiplying by the derivative frequency gives weighted ℓ² amplitude error ≤C K N^(-.6+o(1))=o(1). Since the classical normalized derivative amplitude norm before normalization is \(\asymp K^{\delta_2/2}\), the two normalized probability laws differ in ℓ¹ by at most \(C K N^{-.6+o(1)}/K^{\delta_2/2}\), a polynomially small error. This uses the elementary difference-of-squares Cauchy bound and normalization. Uniformly y,

```math
|c_{N,k}(y)|² \ge c\, w_N p_{N,y}(k),\qquad
w_N=K^{-1-d_2}\gg N^{-1},
```

and \(|\widehat p_{N,y}|\le N^{-c}\) outside a centered box of radius \(R=N^{1-\beta+\zeta}=o(\sqrt N)\), for some fixed \(0<\zeta<\beta-1/2\) and possibly small c>0. All positivity, rare curvature, and broad classical Fourier bounds here were proved separately; no AW smoothing is used.

Consequently (3) bounds the actual finite graph quadratic form \(w_N L_{p_{N,y}}\) on X by \(C(d_N+\eta_N)^2\). If the genuine near-invariance defects satisfy \(d_N=O(N^{-1/2}\operatorname{polylog}N)\), this gives the small normalized graph energy and characteristic error in the actual routed graph criterion in `native_additive_covariance_full_rank_obstruction_and_routed_graph_criterion.md`. In particular X has o(1/logN) leakage from the sum of the low product-Weyl charge box of radius CR and its **physical left-swap** image.

If in addition X is a genuine near-eigenvector of the actual common adjoint clock \(Q\otimes Q\) with unit phase and defect \(O(N^{-1/2}\operatorname{polylog}N)\), the actual signed conic compression (credited prior result) and one-step cross/swap estimates of that routed criterion show that X is o(1)-close to \(\operatorname{span}\{I\otimes I,\mathrm{Swap}\}\). This implication uses no assumption that the actual clock preserves the initial fixed character: the projected J=O(logN) propagation only uses the near-eigenvector relation to keep the vector within the same low-box/swap-left sum on every date. Any orthonormal family satisfying these hypotheses has cardinality at most two asymptotically; on the orthogonal permutation complement none can persist.

## 4. Fundamental distinction for arbitrary total-character superpositions

For a general normalized X spread over many ordinary total r, the phase of \(\pi(G_b)\) is an operator of total charge, not a scalar. The logarithm relation from (1) then gives a **covariant charge cancellation** between that ordinary total-charge operator and the connection commutator. It does not imply the separate additive commutator estimates (2). Near invariance of X under the true integer closed holonomies is not invariance under the ordinary deck; one cannot average (2) over G_g on such an X. These cancellations are consistent with leading classical equal-total structural-coordinate conditions and existing nonpair quantum obstructions. The fixed ordinary character hypothesis here is indispensable.

The full same-sign marginal frame potential and actual static monitored near-survivors need not have fixed total r, and the native clock does not preserve that decomposition. Some exact Fourier-selector formulas have fixed-character source slices, but a large summed Frobenius weight does not itself imply the near-isometry of any individual coefficient/slice or the simultaneous assumptions above. A proof of genuine phase dephasing, suitable multi-time slice localization, or a method controlling the covariant charge cancellation for superpositions is still required. Thus this result is a real extraction and clock closure **in the fixed total-character sector only**, not a proof of full F₂=o(N), actual Half deletion, J₂ closure, or weak Sine₂.
