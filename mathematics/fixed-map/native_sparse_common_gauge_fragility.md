# A Heisenberg-time sparse common Weyl gauge destroys extensive averaged native transport

**Native conclusion.** Fix 0<ξ<1/10. On N=41ⁿ, there is one base-independent O(log N) list of actual same-sign winding holonomies such that in their lazy forward mean, an independent **common** Weyl conjugation on only a fraction θ=N^(-1/10+ξ) of steps is enough to force squared Frobenius mass o(N) after N/polylog N steps. The other steps remain fully unpinched and coherent. No independent one-body twirling on the two physical shores is used. Intervening unitaries may mix all total sectors. Furthermore, without changing any of the original near-horizontal frame hypotheses, every proposed extensive unmodified survivor must pay a polynomial, signed *cross-total coherence* price for every base-integrated test with this fixed library. This does not assert that the small added random gauge is present in the unmeasured problem.

## 1. Sublinear summed spectral count at the stronger polynomial threshold

Work on the N⁴-dimensional ordinary Hilbert space of operators on the two physical copies with normalized Frobenius inner product. Write R_b=Ad(H_b(x)⊗H_b(x)). The exact-total r space has Weyl basis W_v⊗W_(r−v); P_r are its N² orthogonal spectral blocks. Let

    E=Σ_b (I−Re R_b),     E_diag=Σ_r P_r E P_r,    λ_N=N^(-9/10).

Take the two native axes, their K=floor N^.2 multiples and both axes times every dyadic integer up to N^(.5−δ), δ=.0003 (fixed-factor floor at the top or a final integer is immaterial). All are actual holonomies, not powers standing in for them. Uniformly at every physical base, for each fixed C>0 and all large N,

    rank 1_[0,C λ_N](E_diag) ≤ O_C(N^.988 polylog N).                               (1)

Here are the changes to the estimates behind the neutral predecessor fc49804341a7b2bfa452b846a1212acd23bacfb43498ed59c6f8d1d21540232b and the all-total predecessor e929ce07b2e917769b682ab38c72ad1ad703868fbb7d73830b8bae2185bbb6f7 (normalized turn-0050). We use their actual Fourier lower coefficients, stable/unstable physical modulus, magnetic graph, swap identity, dyadic Neumann count and diagonal phase estimates, not an extrapolation from their stated final counts at N^(-1)polylog N. These inputs are also checked in the exact-source independent predecessor review e90b8ec2… .

For the neutral block set K=floor N^.2, core S₀=N^.25, outer cutoff R=N^.78. On S₀≤S≤2R the two relative errors in the native edge lower bound from fc498043 are O(K N^η/S) and O(K S N^(-1+2η)) with η=.004 absorbing logs and 1−b,1−b*, both <10^-6. Their powers are at most −.046 and −.012 respectively. The K=1 macroscopic gradient bound and the exact physical swap Fourier transform cost outside the two cuts at most O((N/R)^4 Cλ_N+N²/R⁴)=O_C(N^(-.02)+N^(-1.12))=o(1). The K-edge cutoff/localization error is O(K²/N²)=o(λ_N). The core, discarded perimeters and Neumann modes therefore require at most

    O_C(N^.50+N^.78+log N(1+λ_N N²/K²)) = O_C(N^.78 polylog N)                    (2)

dimensions. As in fc498043, the approximation to a low vector x is χx plus the low Fourier truncation of x minus that truncation of χx; use the neutral swap for the truncated Fourier x, with P_R V rather than V alone. Its fixed distance <1 from a space of at most three times the right-hand dimension gives (2) by min-max. Extra positive labels cannot increase the dimension. The estimates use the literal fixed coefficient τ and are asymptotic on the stated tower, not numerical claims of the onset at moderate n.

For a total r with a normalized low-energy vector, the fixed-axis diagonal term of e929ce07 gives |r|≤C' N√λ_N, hence |r|≤N^.551 initially. Assume |r|≤N^a, where .102≤a≤.551. Put ν=.0006, s=(1+a)/2+ν, R=N^s. On exterior shells S≥R choose one actual dyadic multiplier comparable to max(1,N^(1−δ)/S), from the same fixed list. The predecessor transfer-to-neutral Fourier-tail estimate becomes

    O_C(N^(2+2δ)log N λ_N/R²
        + polylog N N^(4−2b)|r|^(2b)/R⁴ + N²/R⁴).                                   (3)

The exponents in (3) are .1+2δ−a−2ν=.0994−a, 2(1−b)(1−a)−4ν and −2a−4ν, all strictly negative throughout. The actual-gate Duhamel residuals used to get this estimate have the same negative exponents 2−2b−δ, 1−b*−δ−2(s−.5) and 1.5−2b as in e929ce07: s>.55 and b,b*>1−10^-6. Thus one of x or its genuine, equal-energy right-swap companion has fixed positive mass at |v|,|r−v|≤3R. At this scale use a dyadic m comparable to N^(1−δ)/(3R), and the strong axis for r. The imaginary relative error after the exact trace-zero principal log cancellation is O(polylog N N^(-2δ+3(1−b)))=o(1). The inequality from the magnetic diagonal is E_r≥c(m|r|/N)² on the normalized vector, giving

    |r| ≤ C'' R N^δ √λ_N,        a_new = a/2+.0509+o(1).

Take a₀=.551, a_{j+1}=a_j/2+.051. The gap .0001 absorbs constants at each of the fixed eight iterations. Explicitly a₈=.102+(.551−.102)/256<.104. There are O(N^.208) possible totals. The pullback y↦y(I⊗W_r) from neutral to exact r for the four fixed labels with multipliers 1,K costs squared error O(polylog N N^(.4−2b·.896)), negligible relative to λ_N. For every vector in the low spectral space the neutral Rayleigh quotient on its isometric pullback is ≤2Cλ_N+o(λ_N); min-max and (2) give at most O_C(N^.78 polylog N) dimensions per block. Summing proves (1).

## 2. A native extensive frame would require polynomially large signed cross-sector interference

For a uniform z∈(Z/N)² put Q_z=Ad(W_z⊗W_z) on the same operator Hilbert space. On W_v⊗W_(r−v) it is the scalar character e_N(±σ(z,r)); its sign depends only on the Weyl convention. Both shores have the *same* z, so finite character orthogonality gives E_diag=E_z Q_z E Q_z*. For any normalized density ρ with 0≤ρ≤I/r₀, r₀≥cN, (1) implies pointwise

    Tr ρ E_diag ≥ λ_N(1−O(N^.988 polylog N)/r₀)=(1−o(1))λ_N.                       (4)

In particular use the Choi purification Ψ_x of any proposed native orthonormal r₀-frame, with id_R implicit on gauges and gates. Its original common polynomial-winding squared defect is e²=N^(-1+o(1)), integrated in x for each label uniformly over the polynomial catalogue. Hence ∫Tr ρ_x E(x)≤|L|e²/2=o(λ_N) for this logarithmic deterministic library L. With P the block pinching of a density, one gets the signed lower

    ∫Tr[(Pρ_x−ρ_x)E(x)] ≥ (1−o(1))λ_N.                                             (5)

The incoherent sector contribution cannot be suppressed by putting this extensive frame on the low modes of the separate sectors. In explicitly testable displacement form, using (4) and the reverse triangle inequality in the joint Hilbert L² norm over x,b,z,

    ∫E_(b,z)|| (Q_z R_b Q_z*−R_b) Ψ_x ||² ≥ (2−o(1))λ_N/|L|,                       (6)

with b uniform on L. The factor 2 is from ||(V−I)Ψ||²=2⟨I−Re V⟩. This compares two real finite-dimensional operations at the same physical base. It is not a bound for one specified z, one unprescribed date or the unrestricted antisigned form factor.

## 3. Vanishing-density independent common gauges suffice in the mean-amplitude chronology

Define M_y=(I+E_b R_b(y))/2, D_y=E_z Q_z M_y Q_z*, and M_(θ,y)=(1−θ)M_y+θD_y. For any unitary V one has I−((I+V)/2)*((I+V)/2)=(I−Re V)/2. Operator Jensen for B↦B*B twice implies

    I−M_(θ,y)*M_(θ,y) ≽ θ(I−D_y*D_y) ≽ θ E_diag(y)/(2|L|).                        (7)

Putting s_N equal to a uniform integer bound from (1), at most s_N singular values exceed a=sqrt(1−θλ_N/(2|L|)); all are ≤1. For a product of T such stages at arbitrary chosen bases, interspersed with arbitrary unitary backgrounds, products of each initial k singular values are at most those of the decreasing list with s_N entries 1 and N⁴−s_N entries a^T, by submultiplicativity of the k-th exterior power. Weak log-majorization and the increasing convex function exp(2t) give

    ||product||_F² ≤ s_N+(N⁴−s_N)(1−θλ_N/(2|L|))^T.                                 (8)

Zeros follow by a decreasing regularization of singular lists (or by the weak-majorization theorem for nonnegative lists). In particular for every fixed A and c>0, T≥c N/(log N)^A and θ=N^(-.1+ξ) with 0<ξ<.1, the tail is O(N⁴ exp(−c' N^ξ/(log N)^(A+1)))=o(1). Thus (8) is o(N), although a proportion 1−o(1) of the native elementary means are unmodified. More generally the same argument for nonidentical θ_j depends only on Σ θ_j in the exponent; even a **deterministic** sparse schedule of fully common-gauge-averaged dates suffices once Σ θ_j≫N^.9(log N)^2. The locations may be entirely clustered. No block preservation by the intermediate unitaries is used.

The norm here is that of an averaged *amplitude* evolution (equivalently the expectation of the product with independent prescribed randomized choices, conditional on the fixed bases/backgrounds), not the expected squared norm of an individual unitary history. Neither (4)–(8) nor the sparse schedule inserts these gauges into the original coherent model: (5) displays explicitly the type of coherence an extensive unmodified survivor would have to protect. No unmeasured F₂, Half or weak Sine₂ closure.
