# Exact open relay anti-twist difference fold on interior physical endpoints, and gauge-aware marked Gram reshuffle

**Native scope and boundary.** Work in the raw index and twisted deck convention of relay §§19.1--19.5 (user-supplied exact SHA285e599…); its K of §6 is the actual signed Half compression in that relay convention. We prove an OPEN matrix identity on interior ordinary-difference endpoints for the actual average of opposite dressed half-adjoint blocks, not merely its closed swap trace. We also state the exact gauge-aware relation to the boundary operator-valued Gram. This does not identify all OPEN kernels in the different deck-zero ordinary convention of main TRACE1972 without a separate index/winding check, and does not prove a broad operator gap.

## 1. Dressed half-adjoint blocks and exact integer winding phase

Use raw basis f_d=N^-1/2 T_N(d), standard centered ordinary representatives d∈Z² of residues. S=[[3,4],[2,3]], R=Sᵗ, and Q(α)=Ad U(α), \(Q(\alpha+n)=D_nQ(\alpha)D_{Rn}^{-1}\), where \(D_n f_d=e(n\cdot d/N)f_d\). For real α define the unitary diagonal matrix-coordinate dressing D(α) by this same phase on the chosen finite basis. This is simply a Hilbert-space basis dressing, not claimed to be a physical inner conjugation for nonintegral α. The actual half-block
\[
 \mathcal Q_h(\theta)=D(\theta)^*Q(\theta)Q(R\theta)\cdots Q(R^{h-1}\theta)D(R^h\theta)
\tag{1}
\]
is a genuine unitary matrix on the adjoint tape and descends under integer shifts of θ by exact telescoping of deck covariances. It is the coordinate form of the actual bundle map from the R^hθ fiber to θ, in the dressed Weyl charts. Its traceless sector is invariant.

Use the relay's exact cut at order floor(100τN), with op error ε_N=e^-cτN uniform in α, preserving scalar/traceless. Its allowed integer innovations v_t in raw d indices satisfy \(r(v_t)\le1400\tau N\), where \(r(v)=\max(|v_1+\sqrt2 v_2|,|v_1-\sqrt2 v_2|)\). Each cut matrix entry carries its total integer (not arbitrarily reduced) innovation phase e(α·v_t/N). Read path chronological right-to-left, d_{t+1}=Sd_t+v_t mod N. For any OPEN cut path d_0→d_h let
\[
 k=\frac{S^h d_0+\sum_{t<h}S^{h-1-t}v_t-d_h}{N}\in\mathbb Z^2.
\]
The dressing endpoints in (1) contribute e((R^hθ·d_0−θ·d_h)/N), the chronological path contributes e(Σ R^{h-1-t}θ·v_t/N). Thus their total multiplier is EXACTLY e(θ·k). This is the open analogue of relay (19.3), which is the special case d_h=d_0 with the terminal deck included separately. There is no semiclassical approximation.

Take \(\Theta^-_{2h,h}=\ker(R^h+I)\). Consider the actual mean on two traceless adjoint tapes
\[
 \mathcal M_h=\mathbb E_{\theta\in\Theta^-}\mathcal Q_h(\theta)\otimes\mathcal Q_h(R^h\theta).
\tag{2}
\]
The second dressed block equals \(\mathcal Q_h(-\theta)\) intrinsically, by torus descent. It is the physical paired bundle product (up to simultaneous tape order) in the independently audited micro full-fiber bridge. In the exact cut version of (2), a pair of open paths with integer windings k_0,k_1 is selected iff
\[
 k_1-k_0\in(S^h+I)\mathbb Z^2,
\tag{3}
\]
because their phase is e(θ·(k_0−k_1)) and (3) is the exact annihilator condition. No boundary seam needed.

## 2. Open inner-endpoint lift and exact compression equality

For a pair path let d_{a,t} be its two sets of ordinary centered integer representatives (a=0,1). At endpoints write ordinary difference r_0^{res}=d_{1,0}−d_{0,0}, r_h^{res}=d_{1,h}−d_{0,h}; these are NOT reduced mod N in the endpoint definition. Put P_in the diagonal orthogonal projection retaining traceless pairs with ordinary difference \(r(r^{res})\le200\tau N\). In particular P_in lies in the actual broad P of relay §6, whose modular aperture is \(\max(|u_1\pm u_2/\sqrt2|)\le4096\tau N\). We keep its exact aperture unchanged for every intermediate step. Let \(K=P(Q(0)\otimes Q(0))P\).

For any selected cut open pair with initial and final endpoints in P_in, (3) gives an integer ℓ with \(k_1-k_0=(S^h+I)\ell\). Set f_t=v_{1,t}−v_{0,t}, \(r(f_t)\le2800\tau N\). Define r_0=r_0^{res}−Nℓ and evolve r_{t+1}=Sr_t+f_t as an exact integer path. The winding formula gives
\[
 r_h=r_h^{res}+N\ell,\qquad r_h+r_0=s:=r_h^{res}+r_0^{res},
 \quad r(s)\le400\tau N.
\tag{4}
\]
Solve the affine anti-periodic boundary equation by extending f_t anti-periodically f_{t+h}=−f_t on Z. Its unique bounded two-sided Green solution r_t^0 obeys r_h^0=−r_0^0 (uniqueness), and the elementary stable/unstable geometric series give \(\max_t r(r_t^0)\le2800\tau N/(1-\lambda^{-1})<3400\tau N\). The difference from the affine solution is \(S^t(S^h+I)^{-1}s\), whose adapted r norm ≤r(s) for 0≤t≤h: stable scalar λ^-t/(1+λ^-h)≤1 and unstable λ^t/(1+λ^h)≤1. Thus
\[
 \max_{0\le t\le h}r(r_t)\le3800\tau N<4096\tau N.
\tag{5}
\]
Since \(|u_1|+|u_2|/\sqrt2\le r(u)\), this path is retained by the true aperture P at every date. Also r_0 and r_0^res both have adapted norm much smaller than the shortest nonzero N-lattice vector; consequently ℓ=0 in (4). In this endpoint region the selected winding difference is exactly 0, not just an arbitrary lattice multiple.

Conversely suppose an actual cut pair path is retained by P every date and its two endpoints are in P_in. Choose the unique small integer lifts u_t of its modular differences in the stated aperture (width tiny relative N). Their raw adapted norm is ≤8192τN. The congruence recurrence \(u_{t+1}\equiv S u_t+f_t\pmod N\) is therefore an exact integer equality: the possible nonzero N-lattice discrepancy has norm ≤\((1+\lambda)8192\tau N+2800\tau N\), impossibly small. At the endpoints these unique small lifts are the ordinary r_0^res,r_h^res in P_in. The winding formula thus yields k_1−k_0=0, proving (3).

This is a once-counted equality for EVERY open cut matrix element in the indicated endpoint block, with corresponding complex matrix coefficients unchanged. Therefore
\[
 \boxed{\quad
   P_{in}\mathcal M_hP_{in}=P_{in}K^hP_{in}+O_{op}(h e^{-c\tau N}).
 \quad}\tag{6}
\]
The error follows by telescoping the two unitary half blocks and the powers of the compressed true operator versus its cut approximant; the cut's norm is at most 1+O(e^-cτN). Both error bounds are in operator norm for polynomial h, and exact cut equality is already a matrix identity, so no exponential path or root count is paid.

**Endpoint boundary.** P_in is not the whole modular broad P. For general endpoint residues one may absorb integer re-labeling by additional endpoint phase dressing; then the selected affine anti boundary has a nonzero endpoint-source s. Its Green term decays from both ends but may exceed the fixed true aperture near them. Thus (6) does not identify the entire open P K^h P with (2) nor prove that an extensive actual survivor visits P_in. Its restriction is explicit.

## 3. Exact relation of (2) to the genuine marked boundary Gram

Use the separately derived marked physical unitary map from native_two_boundary_marked_tree_rank_one_Fourier_and_entropy_normalized_Gram.md: split the m=2h return as B0(θ)B1(θ), with actual terminal deck assigned to B1, so B0 maps θ_h→θ and B1 maps θ→θ_h as physical fibers. Set \(\mathscr L(Y)=B_0YB_1\), expressed in orthonormal boundary-dressed Weyl basis \(F_n(\alpha)=e(\alpha\cdot Jn/N)W_N(Jn)\). Its normalized vector \(\ell_\theta=\operatorname{vec}(\mathscr L)/N\) norm1. The adjoint blocks in these boundary bases are exactly (1) at θ and R^hθ, up to the fixed raw/ordinary permutation/sign coordinate change. The scalar terminal deck phase does not contribute to Ad.

For external Weyl indices u0,v0 (first block input/output) and u1,v1 (second block), write
\[
 q_0=\operatorname{tr}_N(F_{u_0}(\theta)^* B_0 F_{v_0}(\theta_h) B_0^*),\qquad
 q_1=\operatorname{tr}_N(F_{u_1}(\theta_h)^* B_1 F_{v_1}(\theta) B_1^*).
\]
Let L_A,R_B denote left/right multiplication on matrix HS. Define boundary multipliers
\[
 C_0=L_{F_{u_0}(\theta)^*}R_{F_{v_1}(\theta)},\qquad
 C_1=L_{F_{v_0}(\theta_h)}R_{F_{u_1}(\theta_h)^*}.
\]
They are unitary. By direct multiplication of maps and \(\operatorname{Tr}_{HS}(L_A R_B)=\operatorname{Tr}A\operatorname{Tr}B\),
\[
 q_0 q_1=N^{-2}\operatorname{Tr}_{HS}(C_0\mathscr L C_1\mathscr L^*)
         =\langle \ell_\theta,(C_1^T\otimes C_0)\ell_\theta\rangle.
\tag{7}
\]
The transpose is ordinary coordinate transpose in the exact dressed Hilbert basis, not an illegal partial conjugation of one physical tape. This is the required gauge-aware realignment identity.

The multiplier C=L_{F_u^*}R_{F_v} sends each dressed basis vector F_n(α) to a unit bare Weyl phase times F_{n+v-u}(α). If n+v-u=\bar n+Nk after reducing to chosen fixed fundamental reps, the exact additional base factor is \(e(\alpha\cdot Jk)\) times the ordinary Weyl sign (already part of the bare constant phase). For all chosen reps and external labels, k ranges over a FIXED finite set of small integers. Thus C in dressed coordinates is a sum of finitely many base-independent partial permutation matrices C_k (each norm ≤1), multiplied by e(α·Jk); similarly for C1 and its transpose, retaining phases correctly. On anti θ, θ_h≡−θ mod integer, so in (7) only finitely many characters \(\chi_k(\theta)=e(\theta\cdot Jk)\) occur. This proves that every entry of (2) is a finite linear pairing with the actual phase-modulated boundary Grams
\[
 \Gamma_k=\mathbb E_{\theta\in\Theta^-}\chi_k(\theta)|\ell_\theta\rangle\langle\ell_\theta|,
 \qquad \|\Gamma_k\|_1\le1.
\tag{8}
\]
The k=0 case is the PSD trace-one Gram of the marked-tree source. In the closed swap seam u0=v1 and u1=v0, no Weyl-index carry appears and C0,C1 are simply conjugation multipliers on unchanged basis labels. In general (8) rather than an unqualified reshuffle of Γ0 is necessary; the gauge characters do not disappear.

By finite Fourier orthogonality each Γ_k corresponds to an affine root-displacement condition x−y∈G_h^++u_k, with u_k the small integer-character-root shift dual to χ_k under the exact relay Fourier pairing. Its entropy-normalized factorization errors are treated identically to Γ0, since in (8) the character multiplier is unit modulus. Equivalently a modulated cross-Gram of P_H projected root fields uses two shifted twist cosets (each with the same exact norm suppression). We do not assert the scalar UNI phase formula for all such shifted affine conditions without accounting for their extra center/anti components; k's finite number of shifts is an explicit remaining detail in any full operator cancellation.

Together (6),(7),(8) give a precise ACTUAL OPEN physical lift on interior difference endpoints of the marked quantum Gram rather than an inference from its summed scalar trace. A trace-norm-small global Gram discrepancy would estimate the corresponding interior open entries with only fixed-factor losses and polynomial rank/norm penalties. The outstanding scalar/physical Schur Gram comparison remains: local relative UNI damping of individual center pairs is not by itself such a discrepancy, and Γ0 PSD trace1 does not make all coherent cross terms negligible. No broad gap or signed Half closure follows from this partial operator identity.
