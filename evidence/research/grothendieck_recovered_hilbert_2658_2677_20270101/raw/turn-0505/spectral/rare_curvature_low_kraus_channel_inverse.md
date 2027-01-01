# A physical low-Kraus-rank bistochastic channel is forced by any extensive actual horizontal frame

**Upgrade from the operator-space inverse.** Under the genuine extensive r≥cN Heisenberg horizontal-frame assumptions of `horizontal_frame_additive_tangent_inverse.md` (f6c4f4db…), there are base-dependent **exactly trace-preserving, unital, Hilbert–Schmidt self-adjoint completely positive channels** Φ_x on the original physical N-dimensional Hilbert spaces, and a single time j≤N^(2/3) witnessing them, with

    ∫ rank_Choi(Φ_x) dx ≤ N^(1+o(1)),
    ∫ E_g ||J(Ad_g∘Φ_x∘Ad_{g*}) − J(Φ_x)||₁ dx ≤ N^(−1/3+o(1)).                  (1)

Here J(Φ) denotes the trace-one normalized Choi density (in this note write L(A) for the four-physical-slot additive derivative). The test law can contain the actual broad generator distribution, the noncommutative Lie/shear witnesses, and O(log N) designated primitive/growing Bott windings, with inverse words included. Each named positive-mixture gate pays only its reciprocal weight. No ideal permutation, Haar stage or auxiliary qudit gate replaces any native gate. The transport estimate is a **normalized Choi trace norm**, not the unstabilized operator norm of the Kraus polar, or an unwarranted raw diamond-norm covariance. On the other hand, with respect to the full group, the channel is far from **every** U(N)-covariant channel Θ even in the directly accessible maximally-entangled-input measurement:

    ∫ inf_{Θ globally covariant} ||J(Φ_x)−J(Θ)||₁ dx ≥ 2−N^(−1/3+o(1)).           (2)

Thus the intermediate operator subspace has a genuine physical channel realization, not merely a vector-space dimension count. The channels are built from the true diffused rare Wilson marker and a single loss-repair Kraus operator. They need not be idempotents, *-endomorphisms or conditional expectations onto matrix algebras. This is a necessary inverse consequence, not a proof of native design order two.

## 1. Faster walk and true unital control of every diffused Choi density

Symmetrize any prescribed base-independent test law on genuine words by assigning equal total weights to g and g*, then lazify by holding half the time. This does not change integrated vector defect estimates nor lose any named test beyond a fixed factor. For the physical four-slot unitary product representation R at each base the mean M=E R(g) of the lazy law is selfadjoint with spectrum in [0,1]. For independent m-step test words W, E R(W)=M^m and hence

    E ||(R(W)−I)Ψ_x||² =2<Ψ_x,(I−M^m)Ψ_x> ≤ m E ||(R(g)−I)Ψ_x||².              (3)

The same holds for W*; symmetry produces identical word laws. Unlike a deterministic word telescope this costs m, not m², in squared displacement. This comparison is for an auxiliary joint word acting on the frame, not replacing the fixed spectroscopic time evolution by a random walk.

Use a true all-base h design with arbitrarily high fixed precision for positive-contraction twirls, independent of W. Write D_h=hD_Rh*, t=tr_N D_R², M₀=||D_R||op≤C N^η and q≤N^−10 for h's positive-operator approximation error. Then ||E_h D_h²/t−I||op≤q M₀²/t=o(N^−8) uniformly, and ∫ E_h||L(D_h)Ψ_x||²/t≤N^(−4/5+o(1)) from the genuine rectangle and the initial bounded-word horizontal defect. Crucially, for φ=(R(W)*−I)Ψ_x independent of h, the elementary four-term vector Cauchy and the **one-body** design give

    E_h||L(D_h)φ||²/t ≤4 Σ_i <φ,(E_h(D_h²)_i/t)φ> ≤ (16+o(1))||φ||².           (4)

Thus the normalized propagation doesn't pay the rare operator-norm maximum M₀²/t at each step. This argument and the symmetrization improvement (3) were observed independently in the companion geometry analysis. For the original curvature covariance X₀=E_h|D_h><D_h|/t and X_j=E_W U_W X₀ U_W* of the previous inverse (matrix-space inner product tr_N), the pull-through and (3),(4) show for every j≤m,

    ∫Tr(T_x X_j)dx ≤ C (N^(−4/5+o(1))+m e²),                                  (5)

where e²=N^(−1+o(1)). No x-dependent choice of a witness word occurred. Choose m=floor(N^(2/3)), giving N^(−1/3+o(1)).

Interpret each X_j as a density on the physical Choi space using the isometry A↦vec(A)/√N. Real Hermitian covariance means its positive eigenmodes are Hermitian matrices A_a with tr_N(A_a A_b)=δ_ab, and it annihilates the scalar mode. If X=Σ p_a |A_a><A_a|, its associated CP map Φ_X(C)=Σ p_a A_a C A_a is HS self-adjoint; its two marginal conditions are controlled by the **same** S=Φ_X(I)=Σ p_a A_a². For X₀, S=E_h D_h²/t. For X_j the subsequent physical word conjugates this whole S before averaging. Thus

    (1−α)I≤Φ_{X_j}(I)≤(1+α)I,       α=o(N^−8),                                (6)

uniformly, all j. This special positive order will allow trace-loss rather than square-root-loss repair.

## 2. Spectrally truncate and repair with one Hermitian Kraus operator

By the lazy entropy/Hellinger argument of f6c4f4db… there is one j<m, independent of the base, such that

    ∫ E_{g,nonlazy} ||U_g√X_j U_g*−√X_j||_F² dx ≤ C log N/m.
  
For trace-one positive X,Y, factor X−Y=(√X−√Y)√X+√Y(√X−√Y) and use trace Cauchy to obtain ||X−Y||₁≤2||√X−√Y||_F. Thus the raw normalized Choi density X_j itself is invariant in the integrated averaged trace norm to N^(−1/3+o(1)).

Let k(x)=dim K(x) with the actual weak-additive spectral cutoff of (2) in f6c4f4db…, and take Y equal to the sum of the **top k(x) spectral components of X_j** on traceless Hermitians. Break ties measurably by choosing a real basis; include only positive components. This gives 0≤Y≤X_j, rank Y≤k(x), and by Ky Fan and (5),

    ∫β_x dx ≤ N^(−1/3+o(1)),   β_x=Tr(X_j−Y)≤Tr((I−P_K)X_j)≤Tr(T_x X_j).

We do not compress X_j by P_K: an arbitrary noncommuting compression might not be a positive subdensity and would incur a square-root loss. By complete positivity of X↦the CP map evaluated on I, and (6), the normalized Y'=Y/(1+α) has S'=Φ_{Y'}(I)≤I. Add **one** genuine Hermitian Kraus operator B=(I−S')^(1/2), defining

    Φ_x(C)=Φ_{Y'}(C)+B C B .

The map is CP and exactly unital, and hence by its HS self-adjointness exactly trace preserving. Its Kraus rank is at most k(x)+1; its added normalized Choi component is positive of trace tr_N B²=1−Tr Y'. Consequently

    ||J(Φ_x)−X_j||₁ ≤ 2(1−Tr Y') ≤ 2(β_x+α).                                 (7)

This bound also covers k=0, where the repair returns the identity channel. Integrating gives (1) by the triangle and unitary invariance. A fixed-rank version sets k=min(dim K,ceil(N^(1+τ))) but loses at most the exceptional base mass N^(−τ+o(1)) in the estimates; no pointwise rank cap is required for (1).

## 3. Global covariance obstruction and an all-input controlled comparison

A globally U(N)-covariant channel's Choi density commutes with g⊗bar g for every g. On the orthogonal complement of the scalar vector Ω=vec(I)/√N that representation is the irreducible complex traceless adjoint representation: a complex invariant subspace is an ideal in sl_N by differentiation and linearity, and elementary matrix-unit commutators prove its simplicity. Thus the Choi matrix has form c|Ω><Ω|+(1−c)(I−|Ω><Ω|)/(N²−1), 0≤c≤1. For the range projection P of Y each of these densities has weight at most k(x)/(N²−1), whereas J(Φ_x) has weight ≥Tr Y'≥1−β_x−α. This binary measurement proves (2), using ∫k≤N^(1+o(1)); in particular the same lower bound holds for usual diamond distance from any such globally covariant channel. Choosing a maximally entangled input is legal in this *controlled channel* diagnostic.

There is also a genuine all-input upper bound for a **specified shared pre/post control**, not a raw diamond upper bound for (1). Write Δ_g=Ad_g∘Φ_x∘Ad_{g*}−Φ_x and define the controlled difference T_h(Δ_g)=E_h Ad_h∘Δ_g∘Ad_{h*}, with the same fresh broad h on both sides, unrecorded. Decompose the normalized Hermitian Choi difference D=D_+−D_- and use the two associated CP maps with those respective positive Choi matrices; their input partial traces determine their Hilbert adjoints on I, with a transpose and factor N. For any CP map A, its diamond norm equals ||A*(I)||op: Stinespring gives the upper bound by the squared dilation op norm, attained on a maximizing unit input. The broad conjugation twirls each positive-input marginal to within q times its operator norm of its normalized trace scalar (the conjugated orientation of the design enjoys the same bound). Since the two unnormalized marginal operator norms sum to at most N Tr|D|, triangle gives

    ||T_h(Δ_g)||_diamond ≤ (1+Nq)||D||₁.                                       (8)

An eigenbasis transpose or reversal of h orientation does not change the stated one-design precision. This is a common randomized measurement/control comparison on the original system, uniformly with any ancillary input, after the controlled conjugation indicated; it does not assert raw diamond covariance or a physical stochastic time step. The construction does not manufacture an exact physical tensor decomposition, and the original r=o(N), F₂ or Sine₂ questions remain unresolved.
