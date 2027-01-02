# The critical L² law on one actual unmarked classical graph: sharp canonical phase/amplitude budgets, and stable tomography of every true quantum operator

This companion uses exactly the true one-graph bridge K_{m,a}=N∫a(x)|Gₓ⟩⟨G_{Fᵐx}|dx of `native_sharp_canonical_capacity_of_every_scalar_phase_on_one_true_graph.md`, byte SHA cbcce1a510c573dc9efe5d71aa68305f8ec58e2966ee2659710d126bda99599d. Roots and F are not randomized; equal finite cells are essential. Write T_m a=K_{m,a} and r_m(x)=⟨G_{Fᵐx},Gₓ⟩. The reported canonical capacities are optimal comparator values, not the result of propagating the physical system by that scalar action. The matrix-tomography formulas below do apply directly to actual Uᵐ.

## 1. Sharp critical exponent and the deterministic matched profile

For each fixed p∈[1,∞] give each date unit Lᵖ(dx) budget on the true graph amplitude. For 1<p≤∞ let q=p/(p−1), including q=1 if p=∞. For every fixed such q and J, uniformly m≥C_{J,q}log N,

    sup_{‖a‖p≤1}|tr_N T_m a| = ‖r_m‖q = [2/(qN)]^{1/q}(1+O_{q,J}(N⁻ᴶ)).            (1)

For p=1 the answer is exactly 1 for every such late date. The same holds for any physical single Weyl translation inserted at the output, including a different one at every date. Therefore with W_N=Σ_m w(m/N), W_N/N→8/3, using the original squared tent at every actual clock,

   sup_{all ‖a_m‖p≤1} Σ_m w |tr_N K_{m,a_m}|²
      = (8/3)(2/q)^{2/q} N^{1−2/q}(1+o(1)),                                      (2)

with endpoint coefficient interpreted as 1 for q=∞. Thus p>2 is subcritical (capacity →0), p<2 supercritical (capacity diverges), whereas p=2 has finite positive sharp capacity **8/3**. At this critical exponent the true-graph profile a_m(x)=√N conjugate(r_m(x)) is of norm 1+O_J(N⁻ᴶ), and its scalar output is N⁻¹ᐟ²(1+O_J(N⁻ᴶ)) at every canonical date. Using the exact normalization gives the optimizer rather than a nearby one. This explicit deterministic profile of the same two endpoint packets works across the entire clock window; it is NOT shown to equal the phase/amplitude of Uᵐ. The phase-only constant of cbcce1a5 is exactly p=∞.

Indeed tr_N T_m a=∫a r_m and the Hilbert-space/fixed-p Hölder dual is exact, with a=phase(conjugate r_m)|r_m|^{q−1}/‖r_m‖_q^{q−1} for 1<p<∞. For p=∞ use the phase alone. For p=1, equal-cell overlap is one on a positive true cell intersection by cbcce1a5 (5); concentrate a with its opposite phase there (or match the translated cell for W_s). Equality and changes of packet gauge must be taken before the absolute full-window sum. Apply the genuine nonnegative mass comparison p_m(X,Y)=N⁻⁴(1+O_J(N⁻ᴶ)) to |r|^q. The independent-cell value is N⁻² times the sum over all relative displacements. The explicit Gaussian alias proof in cbcce1a5 §2, taking any fixed q≥1, gives e^{−qπ |k|²/(2N)} plus exponential error after periodization and normalization; every term of a far cell is exponentially small, and q-th powers on [0,1] are uniformly Lipschitz for q≥1. Poisson summation gives the independent mean 2/(qN)+O_q(e^{−c_qN}). For q=2 it is IDENTICALLY 1/N by the tight frame, even for finite N. This proves (1),(2). No semiclassical graph ansatz at m≈N entered this argument.

## 2. A physical late-graph operator frame with uniform near-isometry, and optimal simultaneous reconstruction of arbitrary tests

Equip E=M_N(C) with normalized HS inner product tr_N(B*A), and L²(dx) with its standard complex inner product, conjugate-linear first. The exact adjoint satisfies

    T_m* B(x)=⟨Gₓ,B G_{Fᵐx}⟩.

With the same fixed C_J, simultaneously for EVERY matrix and every m≥C_J log N,

    (1−ε_N)I_E ≤ N T_m T_m* ≤ (1+ε_N) I_E,     ε_N=O_J(N⁻ᴶ).                       (3)

Indeed N∫|⟨Gₓ,BG_{Fᵐx}⟩|²dx is within those multiplicative factors of N times the independent uniform-cell average. The average is exactly Tr(B*B)/N² by two tight frame identities. Positivity at each initial-final cell allows UNIFORM relative errors without inserting actual traces or eigenvector regularity and without a dimension-sum loss. All singular values of T_m onto E are N⁻¹ᐟ²(1+O_J(N⁻ᴶ)); the infinite-dimensional kernel is not counted.

In particular the literal Uᵐ and every part of it can be stably reconstructed from its complex true matrix elements on the single actual long classical graph. For every B,

    B=N²∫ ⟨Gₓ,BG_{Fᵐx}⟩ |Gₓ⟩⟨G_{Fᵐx}|dx + E_m(B),
    ‖E_m(B)‖_{2,N}≤ε_N‖B‖_{2,N}.                                                     (4)

Multiplying the integrand in each cell X∩F^{-m}Y by [N⁴ p_m(X,Y)]⁻¹ gives EXACT equality with E_m=0; these factors are 1+O_J(N⁻ᴶ), not a physical phase assigned separately at the endpoints. This is informational reconstruction: the measured unknown B occurs in the data. A single constant scalar trajectory, or knowing only B's output intensity on an uncontrolled gauge, does not furnish them. An independent synthetic product endpoint law is not assumed to be the original physical orbit.

For EVERY Hilbert subspace S⊂E, including arbitrary possibly varying noncommutative measurement spaces chosen from the inspected eigenbasis, let P be its orthogonal projection. The exact minimal squared L²-amplitude to reproduce P B on that date equals

    min_{P T_m a=P B} ‖a‖₂² = ⟨P B, (P T_m T_m*P|_S)⁻¹ P B⟩_E
                             = N‖P B‖²_{2,N}(1+O_J(N⁻ᴶ)).                             (5)

To prove it solve the exact finite system on S and take a₀=T_m*P(P T_m T_m*P|_S)⁻¹ P B. Every other solution differs by an element of ker(P T_m), orthogonal to a₀; (3) bounds the inverse above and below uniformly, even if S depends on m or has increasing dimension. For B=Uᵐ, reconstructing the whole true operator requires L²-amplitude cost √N(1+o(1)) UNCONDITIONALLY. For S spanned by the identity the minimum at each date equals |q_m|²/‖r_m‖₂². For every bona fide scalar representation of these true q_m, with no restriction on its norm, its excess clock-by-clock cost above minimum is exactly the squared L² distance from q_m conjugate(r_m)/‖r_m‖₂². This last Pythagorean statement, not an expectation that arbitrary amplitudes are matched, controls the equality case.

On the entire true canonical window, if C_N is the minimal weighted MEAN squared L² cost to reproduce the actual scalar q_m=tr_N Uᵐ, then

    C_N=(N/W_N)V_N(1+O_J(N⁻ᴶ)) = (3/8)V_N+o(1) = 3/2+(3/8)J₂,N+o(1).                 (6)

Indeed W_N/N=8/3+O(N⁻²) by the trapezoidal rule for the compact continuous piecewise quadratic w: on intervals free of its finitely many breakpoints use the O(N⁻³) single-cell rule, and O(N⁻²) on each of the finitely many corner cells by Lipschitz continuity. Even the trivial V_N≤W_N=O(N) then makes the coefficient error o(1). The last equality uses the registered native direct decomposition V_N=4+J₂,N+o(1), not a synthetic diagonal normalization. Thus the literal desired −4/3 is equivalent to unit optimal critical budget. This is a calibrated necessary-and-sufficient formulation, not a proof that the original U picks the unit-budget plateau, nor proof that Haar/CUE or Gaussian clock fluctuations hold. All claims remain true without a source of phase randomness or nonlinear-field smoothing beyond the validated classical cell mixing. The high-accuracy physical single-graph reconstruction (4) and critical Lᵖ classification (1)–(2) are the positive results; the value of the native budget remains unknown.
