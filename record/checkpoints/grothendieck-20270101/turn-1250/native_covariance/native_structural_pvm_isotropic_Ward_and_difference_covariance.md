# Structural PVM filters of the actual rare orbit: isotropic Ward transfer and difference concentration

**Scope.** This uses the genuine entropy-shifted orthogonal quantum Koopman PVM, not a surrogate commuting group, to filter the actual normalized rare curvature orbit. Its small normalized-HS model errors are transferred without the crude rare-curvature op norm. It gives a strong conditional exclusion of an extensive frame by a positive structural difference distribution; proves exactly what fails if the difference distribution is too concentrated. It does NOT prove the missing actual difference anti-concentration, Lie subalgebra rounding, native same-fibre degree-two gap or Half.

## 1. Primary setup

Use maintained native_entropy_shifted_orthogonal_quantum_koopman.md §§1–3, the actual base-zero integer-loop/structural-coordinate dictionary, and actual origin-fibre frame transfer in native_bloch_horizontal_frame_zero_fibre_clock_entropy_transfer.md. For fixed β<γ<t0<H/(2χ) (β may exceed 1/2), choose the actual PVM I=Σ_i P_i, representatives y_i in structural torus cells of side N^(−γ), and the actual projectively calibrated H_l on |l|≤L=floor N^β. The exact commuting model is Z_l=Σ e(l·y_i)P_i. The maintained proof supplies ε_N=sup||H_l−Z_l||_{2,N}=O(N^(−c)) after the indicated phases. Let A=A_g be a real traceless Hermitian random test (the normalized actual rare curvature conjugated by the genuine all-base one-design) with
 E tr_N A²=1,   E A²≤C I.
Actual one-copy design/isotropization can enforce the latter without an individual op norm; keep its actual ensemble, not Haar conjugation. Suppose the given true collective physical s-slot frame Ψ has additive Ward E||J(A)Ψ||²≤δ0 and genuine mean or uniform squared physical gate defect δ_gate≤N^(−1+o(1)) against each H_l; in what follows all estimates against a frame mean column average, equivalently normalized frame purification. We use genuine first-design one-leg trace erasure or its exact approximation as in TRACE2636. Write J(B)=Σ_p signed one-slot B action (with conjugation/transposition as appropriate). This map is linear over C; its operator norm on Hermitian B is at most s||B||op.

The exact origin transfer against a single joined label law is sufficient: require δ_gate bound averaged over the SAME positive label weights used below, and corresponding actual native one-copy erasure. No separate favourable base per l or per A is used.

## 2. A two-sided MS error estimate instead of a curvature op loss

For any two fixed unitaries U,V, using A independent of their choice and E A²≤C I,
 E ||U A U*−V A V*||²_{2,N}≤4C ||U−V||²_{2,N},                 (1)
 E (U A U*−V A V*)²≤4C I.                                      (2)
Indeed split into (U−V)A U*+V A(U*−V*) and use the exact trace cyclic norm bound (1). For (2) use (X−Y)²≤2X²+2Y² in positive order for Hermitian X,Y. Scalar phases cancel from these conjugations. This avoids all dependence on ||A||op.

If the on-frame one-leg marginals ρ_p satisfy ||ρ_p−I/N||_1≤e_m, then for any Hermitian random C with E C²≤M I and E||C||²_{2,N}≤e,
 E||J(C)Ψ||²≤s²(e+M e_m).                                      (3)
Indeed Cauchy over the s summands gives s Σ_p Tr(ρ_p E C²); norm/trace estimate holds on dual legs by transpose as well. If a positive subdensity erasure bound ρ'_p≤I/N and lost mass e_m is available, the same statement follows from positivity. Note the quantity is a second moment of operators, not OpNorm of each sample.

For actual rotations of A by H_l, telescoping using frame gate defect and E J(A)^2≤s² C I gives
 E_A||J(Ad H_l A) Ψ||²≤2δ0+2s² C ||(R_l*−I)Ψ||²,               (4)
where R_l is the actual s-slot representation. Independence of A and the sampled l is required. Averaging l any of the stated genuine label laws preserves its δ_gate. Combining (1)–(4) yields
 E_{A,l}||J(Ad Z_l A) Ψ||²≤C_s(δ0+δ_gate+ε_N²+e_m).            (5)
This is a nontrivial native replacement despite the pressure-scale rare curvature op N^η possibly much greater than 1/ε_N. In the actual extensive contradiction, we only need the right side o(1) to use the covariance erasure bound once its effective rank is superlinear; do not claim preservation of the original Heisenberg squared rate.

If P_bad is any exceptional union of structural cells with rank fraction p_bad=o(1), compress each sample to A_g=(I−P_bad)A(I−P_bad). Then E||A−A_g||²_{2,N}≤2C p_bad by block orthogonality and E A²≤C I. Both E A_g²≤C I and E(A−A_g)²≤4C I. Hence (5) remains true for A_g with an additional O_s(p_bad+e_m) error. We may subtract tr_N A_g I, if desired; since the collective representation is balanced the scalar generator is zero and the HS scalar-energy cost is at most E||A−A_g||². Thus the retained energy mass 1−o(1) is actual and nonnegative. Use the same notation A below for the compressed (uncentered if convenient) version.

## 3. Exact smooth Fourier filters and covariance test

Choose a fixed nonnegative smooth product probability window a_l on the square |l|≤L, normalized to sum one, with a_l≤C/L² and scaling derivatives uniformly bounded. It may be constructed by a product of one-dimensional smooth bumps in (−1,1) sampled at l/L. Its torus characteristic k_L(t)=Σ_l a_l e(l·t) satisfies for every fixed K,
 |k_L(t)|≤C_K (1+L dist(t,Z²))^(−K)                             (6)
by repeated finite differences or ordinary Poisson summation with the fixed smooth bump. This uses actual integer labels wholly in the maintained box.

Fix the real matrix Hilbert space complexification with normalized HS metric, use diagonal PVM block splitting, and define the PSD covariance
 Q=E_A Σ_l a_l |Ad Z_l A><Ad Z_l A|,    Tr Q=E||A||²_{2,N}=1−o(1).
The support blocks are H_{ij}=P_i M_N P_j and carry character t_{ij}=y_i−y_j. Define the positive energy law π_{ij}=E||P_i A P_j||²_{2,N}, including any zero-rank labels as zero. Its row and column marginals are bounded by C tr_N P_i and C tr_N P_j exactly, by E A²≤C I. Let m be its pushforward under (i,j)↦t_{ij}.

Write Q0=E |A><A| in the same Hilbert space. Exact character conjugation gives Q_{ij,i'j'}=k_L(t_{ij}−t_i'j') (Q0)_{ij,i'j'}. By Cauchy for the PSD covariance, the block bilinear estimate
 |<v_{ij},(Q0)_{ij,i'j'}v_{i'j'}>|≤sqrt(π_{ij}π_{i'j'})||v_{ij}|| ||v_{i'j'}||
holds for arbitrary block vectors. Therefore a weighted Schur test in scalar blocks (restrict to π>0, take weights sqrt(π)) gives
 ||Q||op≤sup_t ∫ |k_L(t−t')| dm(t')≤C sup_t m(B(t,1/L)).        (7)
For the last inequality split into dyadic distance annuli, cover each radius 2^h/L ball by O(2^(2h)) small balls and use K>2 in (6). Likewise
 Tr Q²=Σ_blocks |k_L(t−t')|² ||(Q0)_{block pair}||_F²
       ≤∫∫ |k_L(t−t')|² dm(t)dm(t').                           (8)
The Frobenius block inequality here follows directly by two independent draws of A and block Cauchy, or by PSD factorization C_{ij} C_{i'j'}* and Frobenius ≤product of their Frobenius norms. No factors of N are hidden; Tr Q is a covariance trace on the N²-dimensional normalized-HS space.

For the balanced collective J, (5) and the compressed version show
 Tr(T_Ψ Q)= E||J(C)Ψ||²=o(1)
whenever δ0,δ_gate,ε_N,e_m,p_bad→0. Here T_Ψ is the positive linearized Ward form. For clarity the compression need not preserve an operator-norm LOWER bound on E C²; the needed adapted TRACE2636 estimate follows directly from its proof. For the Hermitian model tests C=Ad Z_l A, put t=E tr_N C²=1−o(1), E C²≤C_0 I by positivity, and let ρ_p be the actual one-leg margins. Their one-body contributions are ≥t−C_0 e_m, by the true one-design. On each pair the cross covariance L_ij=E C_i⊗C_j has op norm ≤C_0 by the commuting-slot inequality 2|st|≤s²+t², and ordinary Hilbert-Schmidt norm squared N² Tr Q², by expanding two samples (conjugation/transpose leaves the real inner traces unchanged). TRACE2636 spectator erasure gives a clipped pair marginal of cap 1/r and lost mass o(1), so each cross contribution has magnitude ≤N sqrt(Tr Q²/r)+o(1) by HS Cauchy. Expanding the fixed s=4 collective Ward square, the left diagonal sum approaches 4, while the six cross terms have this upper bound. Thus if rank r≥cN and total Ward=o(1), Tr Q²≥c'/N. This derivation explicitly accommodates the exceptional compression and upper-only Casimir bound; no unproved operator-norm isotropy is substituted. Therefore either the native extensive frame is absent, or for this actual orbit
 ∫∫ |k_L(t−t')|² dm(t)dm(t')≥c'/N,                              (9)
and in particular sup_t m(B(t,1/L))≥c''/N. Conversely, an actual estimate on the left side in (9) of o(1/N) is sufficient to rule the frame out. The model tests used here are allowed only as linearized Ward tests justified by (1)–(5); they need not themselves be exact native unitaries.

### Explicit gap filters
For M>4L integer, take B_j=M^(-1)Σ_l sqrt(a_l) e(−l·j/M) Ad Z_l A for j∈(Z/M)². With the convention B_j includes 1/M (square torus DFT unitary factor), Parseval gives Σ_j E||B_j||²=E||A||², and Σ_j E||J(B_j)Ψ||²=E_{A,l}||J(Ad Z_l A)Ψ||². In block H_{i b}, B_j equals scalar f_j(t_{ib})P_i A P_b where f_j(t)=M^(-1)Σ_l sqrt(a_l)e(l·(t−j/M)). Choose the smooth weights as squares of a fixed smooth bump to ensure sqrt(a_l) is also a smooth sampled bump. Then f_j has arbitrary inverse-power decay away from dist(t,j/M)≲1/L and maximum O(L/M). Keeping only edges within N^ζ/L for any fixed ζ>0 produces aggregate error superpolynomial in HS and Ward by the individual polynomial cell count and uniform frame op defect comparison. Each such B_j has a block row and column degree ≤C(1+N^ζ N^(γ−β))². Its GLOBAL matrix rank may be N, however, since many distinct rows and columns are allowed.

## 4. Typical cell rank and actual barrier

The two-sided Gibbs good-center upper bound in native_entropy_shifted_critical_holonomy_frame.md §6 gives for cells intersecting the retained good set a uniform mass bound μ(C_i)≤C N^(−2γ(χ−ε)/H) (choose the fixed LDP slack and scale as in that proof). Restrict further to cells meeting that good set, and charge the mass of all others to the exceptional block. Naimark rounding gives Σ_i |tr_N P_i−μ(C_i)|≤C sqrt(D) where D is its exact positive-frame defect. Discard cells with rank fraction >2 the displayed μ bound; their total normalized rank is at most 2Σ_i |rank fraction−μ(C_i)|. Hence on the remaining cells each rank ≤C N^(1−2γ(χ−ε)/H), an arbitrarily small positive exponent as γ approaches H/(2χ) from below with the required fixed margins. This is an averaged good cell statement, not an assertion that all original cells have this cap. It can be combined with the filtering after compression in §2.

The structural difference condition (9) is a genuinely new positive obstruction, but flat marginals alone do not rule it out. E.g. a block-diagonal field A has all mass at t=0 while having E A²=I, even at rank-one block resolution; or an approximate graph joining t=constant can make the distribution concentrated. The maintained ragged bidirectional block collision floor TRACE2135 excludes low-entropy physical routing only if one proves that a surviving covariance concentrated in some difference bins forces the actual broad gate to approximately route a balanced projective decomposition. Formula (9) alone does not provide that implication: concentration may be distributed over O(N) moving bins, while each explicit B_j still has rank N. No such block approximation is imposed here.

The PVM rank cap, Fourier localization, and isotropic replacement together supply the correct actual setup for a future Lie-algebra/difference anti-concentration argument; they do not prove this last argument and do not identify structural graph joins with the original signed physical spectrum.
