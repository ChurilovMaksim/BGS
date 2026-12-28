# Balanced quantum low-Weyl corollary of native discrete classical gap

**Scope.** Separate audit of a corollary, not a full fixed-alphabet quantum norm gap. This note uses only the native balanced finite-alphabet problem of TRACE-2001 §4, the [stable classical pair gap](native_finite_alphabet_stable_classical_pair_gap.md), and the already established Weyl comparison for the literal model.

Fix r and 0<α<2/3, odd K|N with K≥K₀, and use the three actual balanced affine subgroup projectors, including permitted preceding low residues in their conjugations. Let X be a unit input at the first phase with its true two-step squared norm loss L, and when all phases are zero assume X is orthogonal to the physical permutation span. For each permutation R_π, with Q_M the projection in normalized Hilbert–Schmidt Weyl space to the centered-representative labelled cube of radius M=⌊N^α⌋,
\[
     \|Q_M(XR_\pi)\|_{HS}\le C_{r,\alpha}\bigl(\log N\sqrt L+N^{-\eta_{r,\alpha}}\bigr). \tag{LW}
\]
This covers the case of arbitrarily fixed permitted K≥K₀. For details, denote the actual affine quantum subgroup observer by T_q and its actual **finite-grid** classical counterpart by T_c. Use TRACE-1932 §2 and TRACE-1939 §3 for ordinary signed sine/Duhamel and finite Weyl alias bounds. The powers are fixed kick-conjugated exact translations, with uniformly bounded smooth factors and scalar character weights of norm one. At every mesh point use the same true chronological coset-adjusted classical map; no Riemann-sum comparison or estimate increasing with K is made. For any fixed integer a>r the one-step error on f is bounded by
\[
     C_{r,a}N^{-2}(\|f\|_{H^3}+N^{-a}\|f\|_{H^{a+3}}).
\]
On a unit L² input f with frequencies ≤M, telescope n=⌊b log N⌋ steps. Uniform smooth composition controls the finitely many required Sobolev norms of T_c^j f by B^n C M^t at derivative order t. The summed error is ≤C n B^n N^{-2}M³(1+(M/N)^a), and the last quantization has alias cost C B^n(M/N)^a. The classical low-input norm is ≤q^n with q=max(2/3,1−γ/2) for the applicable subspace. Choose b so b log B<min(2−3α,a(1−α))/2. All three contributions decay polynomially. For c≡0 use centered test functions after deleting the scalar component, which pairs to zero with every XR_π by the hypothesis. For other c no centering is required. The true two-step loss controls all three full-power projective defects by 2√(2L), independently of m, by the projection triangle estimate in TRACE-1939 §1 (3). Thus ||X−T_q^n X||≤2n√(2L), also for XR_π since right permutations commute with each collective observation. Testing against all low Weyl vectors gives (6).

**Limit.** There is no estimate on the total complementary high-Weyl mass. In particular near-survivors need not have been shown to pair. This corollary is not fixed-alphabet quantum deconditioning or unmarked BGS.
