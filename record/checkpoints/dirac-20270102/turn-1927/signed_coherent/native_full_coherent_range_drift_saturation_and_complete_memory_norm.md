# Full coherent-range drift saturates on actual gap clusters; the completely calibrated memory cost of arbitrary native clocks

Use the exact cell-constant, normalized torus packet frame of 824cfe0e, literal fixed FM001 map F, and Q=Ad U. No large-time semiclassical approximation is used. Write W₁v(x)=√N⟨Gₓ,v⟩ in one physical phase plane (ordinary area), W=W₁⊗bar W₁ on the doubled phase space; real pullback P_d f=f∘Fᵈ is unitary on L². Define

    K_d=W₁* P_d W₁,  k=W₁*1,  L_d=W*(P_d⊗P_d)W=K_d⊗bar K_d,   s=k⊗bar k.

Here L_d vec(A)=vec(K_d A K_d*), row-major vectorization with the actual adjoint, not K_d A K_dᵀ. The last identity uses that F×F acts by the SAME actual map on the two arguments and that the second packet is complex conjugated. Set 0<a≤H/N≤b. Time-zero K₀=I, L₀=I. First two statements permit arbitrary independently chosen coherent-packet phases at the N² grid sites (held fixed at all dates).

**A. Complete flat-matrix estimate, exactly extremized.** For every ancilla dimension e≥1, use the normalized Hilbert–Schmidt norm ‖X‖₂²=Tr(X*X)/(Ne) on matrices on Cᴺ⊗Cᵉ. Uniformly and simultaneously over all sizes and all choices of physical/memory contractions,

    sup_{‖A‖op≤1} (1/H) Σ_{d=1}^H ‖(K_d⊗I_e)A(K_d*⊗I_e)‖₂²
      = (NH)⁻¹ Σ_d Tr[(K_d*K_d)²] ≤ C/N.                                         (1)

The supremum is attained by A=I on every date at once. No hypotheses on how A is selected, for instance after seeing U, or on its time of formation. For unitary A=Uʲ this removes the fixed-power, fixed-propagation-order restriction from (1) of 53dd4fab, including every super-Heisenberg j. A is not used as a classical symbol. The stored classical memory of any one such graph amplitude has positive trace O(1/N), whereas its exact d=0 trace is one.

**B. One explicit spectrum-independent kernel detects almost the entire true commutant.** Choose the true coherent *range projection* B₀=WW*, a four-point integral kernel. In the actual cells its kernel is N²⟨H_z,H_{z′}⟩ for H_z=Gₓ⊗bar G_y. No spectral projectors, fitted tests, or unknown trace phases enter its definition. Put B_d=(P_d⊗P_d) B₀ (P_d⊗P_d)*, M=Σ_{d=0}^{H−1}(1−d/H)B_d. Define the signed true quantum-minus-classical one-step drift

    D=Q* W* M W Q − W*(P₁⊗P₁) M (P₁⊗P₁)*W,
    C_H=H⁻¹ Σ_{d=1}^H L_d L_d*.

On the exact commutant Π (and on every single spectral sector of Q),

    ΠDΠ=Π−Π C_H Π,  C_H≥0,
    ‖C_H−‖s‖² |s⟩⟨s|‖op ≤ C log(2N)/N.                                           (2)

There is at most ONE exceptional direction for this near-identity lower bound in any sector, at arbitrary packet gauge. In any orthonormal physical basis with rank-one P_j, the diagonal algebra projection Π_b=Σ|vec(P_j)⟩⟨vec(P_j)| also satisfies

    Tr(Π_b C_H Π_b) ≤ H⁻¹ Σ_d Tr[(K_d*K_d)²] ≤ C.                                  (3)

For the native simple 41-tower the true commuting algebra is such a b, so the ENTIRE traceless commutant has total signed shortfall O(1) from the identity (and therefore at most C/η eigenvalues more than η below it). No simplicity is used elsewhere. These estimates concern the four-point range kernel, not the two-width scalar annulus of earlier work.

**C. In the literal modular midpoint coherent phase convention there is not even one exceptional direction.** Take G_{q,p}(j)=e_N(p(j−2⁻¹q))g(j−q), with normalized torus Gaussian g, 2⁻¹ modulo odd N. This is the same normalized frame of coherent rays at exactly the same physical cell centers, in a specified reproducible scalar convention. Directly k=√N⋅N⁻²Σ_{q,p}G_{q,p}=N⁻¹ᐟ²g(−·). Thus ‖k‖=N⁻¹ᐟ², ‖s‖=N⁻¹ and ‖s‖²|s⟩⟨s| has norm N⁻⁴. In this gauge ‖C_H‖op≤C log(2N)/N and ‖W*MW‖op≤C log(2N). For every true adjoint spectral arc I of width θ (angles in radians, any center) with spectral projection P_I,

    ‖P_I D P_I−P_I‖op ≤ C log(2N) (θ+1/N).                                       (4)

In particular ALL states in any Planck-size true gap cluster, including coherences between distinct equal/nearby gaps, have one-step drift 1+O(log N/N), simultaneously in every center. On the exact traceless commutant, every eigenvalue is in [1−C log N/N,1] and their total shortfall is O(1). The source is not an n-dependent sum of individual true eigenvector observers. This is a failure of a specified unheated coherent-range Egorov assertion in nearly the whole operator spectrum, not a conclusion about the statistical law of its gaps.

### 1. Single-leg estimates without propagating the quantum test

K_d is a contraction and has the explicit weak integral K_d=N∫|Gₓ⟩⟨G_{Fᵈ x}|dx. Its squared Frobenius norm is a double integral; pointwise absolute values yield

    N⁻¹Tr K_d*K_d ≤ N∫∫ |⟨Gₓ,G_y⟩| |⟨G_{Fᵈy},G_{Fᵈx}⟩| dxdy
                      ≤ C(N⁻¹ᐟ²+λ_*^(−d)),    d≥1.                                 (5)

For the last inequality the exact chosen torus Gaussian overlap is bounded by two Gaussian tubes of radii δ=N⁻¹ᐟ² around their continuous arguments (cell replacement changes distances by ≤C/N separately before/after Fᵈ; never propagate a grid-center rounding error). At each x use the actual unstable-leaf area estimate from 0b2e233e: the simultaneous conditions dist(y,x)≤ε and dist(Fᵈy,Fᵈx)≤η have area ≤C(ε²η+εη λ_*^(−d)) for small radii. Sum dyadic Gaussian shells ε~2ᵃδ,η~2ᵇδ twice, and cover the exponentially negligible large shells by total area one. Since Nδ²=1, (5) follows uniformly over all packet phases.

For every J, a fixed C_J gives, for all d≥C_J log(2N),

    ‖K_d−|k⟩⟨k|‖op=O_J(N⁻ᴶ).                                                      (6)

For arbitrary input/output physical unit vectors, each W₁ coefficient is constant on N² cells and bounded by √N. Smooth both functions with a positive smooth bump of width N^(−K) in T². The union of the grid boundary strips has area O(N^(1−K)); each L¹ error is ≤C√N N^(1−K), which against the other uniformly bounded input costs O(N^(2−K)), using area invariance on pullback. Both smoothed C¹ norms are at most polynomial in N (uniformly in both vectors and all coherent phases). Exponential area correlation for the prescribed mixing Anosov map then gives any chosen power by increasing the fixed K,C_J. The means factorize without smoothing error. Taking the supremum jointly over the original two vectors gives (6) in operator norm, not merely entrywise. Also ‖k‖≤1 by W₁'s isometry. Equation (6) plus (5) for d<C_J log N prove

    Σ_{1≤d≤H} Tr[(K_d*K_d)²] ≤ C N:

early Tr[(K_d*K_d)²]≤Tr(K_d*K_d) by contractivity; summing (5) gives O(N). Late Tr[(K_d*K_d)²]≤1+O_J(N^(1−J)) by (6) and rank one. No derivative of the long classical map, influence of τ on the counting constant, or Heisenberg-time propagation of U is in this estimate.

### 2. Extremal contraction, signed projector, and uniform arcs

Set ρ=(K_d*K_d)⊗I_e. By cyclicity the unnormalized squared norm in (1) is Tr(ρ A ρ A*). In an eigenbasis of ρ with eigenvalues t_i≥0, this is Σ t_i t_j |A_ij|². The row and column sums of |A_ij|² are at most one for every contraction; 2t_i t_j≤t_i²+t_j². The result is ≤Tr ρ², attained at A=I, also for all d concurrently. Normalize by Ne and sum. In particular for f_A=W vec(A)/√N the classically pulled-back four-point rank-one mean has trace bounded by (1) uniformly in all ‖A‖≤1 (e=1), and shifts of the unitary may be taken arbitrarily without fixed-time symbol bounds. Polarization or rectangular Cauchy also gives O(1/N) trace norm for cross kernels f_A conjugate(f_B) with ‖A‖,‖B‖≤1 (average of product of two norms).

Quantizing the range kernels gives W* B_d W = L_d L_d*. Their registered triangular identity yields D = Q*XQ−X + I−C_H, X=W*MW. In a single Q-eigenspace the first difference vanishes after compression. From (6), ‖L_d−|s⟩⟨s|‖≤C_J N^(−J) late, since the rank-one limit is exactly |k⟩⟨k|⊗bar{|k⟩⟨k|} and both factors have norm≤1. For the O(log N) early dates every L_d L_d* has norm ≤1. Dividing by H proves (2). For any physical basis, the contribution to Tr Π_b L_d L_d* Π_b is Σ_j ‖K_d* P_j K_d‖_F² = Σ_j ⟨e_j,K_d K_d*e_j⟩² ≤ Tr[(K_d K_d*)²] by scalar Cauchy, with no eigenbasis assumptions. This gives (3) and the simple actual case. In the specified midpoint gauge the p-Fourier summation vanishes unless q=2j, giving the stated k. For X the O(log N) early summands have norm ≤1, and all later summands have norm ≤N⁻⁴+O_J(N^(−J)); there are O(N) of them. Thus X=O_op(log N). On I fix its midpoint phase ζ of modulus one; ‖(Q−ζ)P_I‖≤θ. The estimate ‖P_I(Q*XQ−X)P_I‖≤2θ‖X‖, and (2) in this gauge, prove (4).

### 3. Uniform true-clock implication (no limit substitution)

For ANY integer r, use the rank-one source f_r=W vec(Uʳ)/√N and its own drift D_r, as in 53dd4fab. By (1) its positive classical tail has trace ≤C/N uniformly over the entire integer line. The native block/Bessel bound on every O(N)-length clock interval by O(N/log N), applied after any orthogonal projection, now gives the uncentered canonical identity

    V_N=Σ_m w(m/N)⟨v_{m+r},D_r v_{m+r}⟩+O(1/log N),      uniformly in r∈Z.          (7)

Here ⟨v_r,v_{m+r}⟩=q_m exactly. For fixed r≠0 the traceless replacement in 53dd4fab still costs O(1/log N); a growing r with large |q_r| is not replaced by a traceless state for free. More generally ⟨v_A,P_c v_m⟩ reads tr_N(A* Uᵐ)−overline(tr_N A) q_m and its squared-modulus clock sum is recovered with the same O(1/log N) total tail for every matrix contraction A in the commutant. This gives a uniform result for arbitrary spectrum-dependent bounded physical filters without inserting independent matrix phases into U. It does NOT prove that their connected clock sums agree with Haar or establish V_N→8/3, J₂→−4/3 or weak Sine₂. The range saturation in (4) is a property of the specified four-point calculus, not of all observables.
