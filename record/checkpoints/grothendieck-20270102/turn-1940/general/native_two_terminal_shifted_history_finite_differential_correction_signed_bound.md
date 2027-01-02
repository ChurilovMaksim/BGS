# Actual two-terminal shifted entry-history expansion with finite signed differential corrections

**Native scope and precise missing bridge.** This is the history-factor companion to `native_variable_marked_vacuum_recurrence_two_exceptional_Weyl_history_word_bound.md` (5d9ba97a) and Half's exact b336ba3421d41ae9323f377df84c95b240b7e6d0a9a6e19c98526f024bac17e1 separated two-terminal factorization (based on exact TRACE766, TRACE1524 and the localized relative Green construction). It converts the actual ordered quantum two-terminal graph trace with polylog short entry histories into a signed ordinary-root mark with the true two stable chirps and **additional finite history derivative corrections**. The corrections are necessary: actual marks in the translated graph are evaluated on its shifted history, not on the original orbit. No frozen common K at two arbitrary dates, no flat modular swap for the nonlinear shear, no equality to the inverse split-source mark A_m for all distinct roots, and no signed cubic/J₂ closure is asserted.

## 1. Actual shift class, widened tiny strip and separate treatment of history factors

Fix M between positive proportional bounds and two cut dates c_1,c_2 with both cyclic gaps proportional. Use the actual centered physical guiding Weyl characters k_1,k_2 at those cuts with v_i=ε Jk_i/√N=Jk_i/N, ε=N^-1/2. Write K_i=k_i/√N and K_*=1+|K_1|+|K_2|; assume K_*≤C√log(2N). Ordinary unshifted orbit dates X are independent variables in A'_M (fixed Fourier norm ρ=.01). The translated root branch is Y_t=X_t+w_t, with the localized analytic relative graph solution and its derivatives at the two cuts. In particular with the formal ε variable (keeping the N-specific history factor fixed), on |ε|≤c/K_* the true analytic solution gives

    Σ_t ||w_t(ε)||_ρ≤C |ε| K_*,
    Σ_t ||∂_ε^j w_t(ε)||_ρ≤C_j K_*^j  (j fixed)                           (1)

on a smaller disk. The first is the ℓ¹ Green contraction for the sum of the two localized sources, using the same actual finite graph as TRACE1517/372b4edc; the second follows either by differentiating that contraction or Banach Cauchy in the ℓ¹ norm. The graph and the independent-date algebra are not obtained by differentiating the Hölder structural conjugacy. Half's separated impulse comparison further gives exponentially small interaction at the two true cuts; here only (1) is needed for the history expansion.

Let H(X)=∏_{t∈I} a_t(X_t) be any one prescribed chronological history product, with |I|≤polylog(N), real 0≤a_t≤1 chosen among the actual moving aperture g and q=1−g, or their fixed finite products. This includes each separate first-entry history of 6049ff4c; summing polylogarithmically many choices of its a,b indices is harmless in the finite order errors below. The heat-majority tiny-strip estimate used in 5d9ba97a also permits a slightly enlarged strip

    Σ_k (1+|k|)^D exp(C ε K_* |k|) |ahat_t(k)| ≤ polylog(N)                 (2)

for every required fixed D,C on this K_* range. Indeed native_boolean_occupancy_logarithmic_resolution_certificate §2 uses heat width s_N=ε log^K N, K>1 (fixed), and polylog majority order. On |Im z|≤C' ε√log N the heat Fourier factor remains bounded since −c s_N²|k|²+C ε√log N |k| ≤ C log N ε²/s_N²=O(1). Uniform fixed derivatives remain polylog and the heat filter differs from its real value by O(ε√log N polylog). Its binomial majority factor (|t|+|1−t|)^P_N is bounded because P_N is polylog. Therefore the exact complement, observation and fixed products have all fixed derivatives polylog on every such enlarged strip; shift by another fixed multiple and integrate by parts as in that source to obtain (2). This widening is essential for the actual displacement in the A'_M norm and is NOT a fixed-width Fourier norm of the shrinking history.

The translated graph has H(Y)=∏ a_t(X_t+w_t(ε)). A direct norm of H(Y) in A'_M would be far too expensive. Instead preserve every unchanged a_t as an actual scalar real operator mark and expand only the differences. For each date use the exact Fourier identity

    a_t(X_t+w_t) = a_t(X_t) + Δ_t,
    Δ_t=Σ_l ahat_t(l) e(l·X_t) [exp(2πi l·w_t)−1].                       (3)

The analytic exponential factor belongs to A'_M. The original a_t marks are retained without paying their fixed-strip norms.

## 2. A signed summable expansion by perturbed history dates

Allow a fixed analytic R(X)∈A'_M and the two external ordinary characters exp(2πi k_i·X_{c_i}). Apply the word proof of 5d9ba97a to each expansion of (3) on a subset S⊂I. The unaltered history a_t, t∉S, remains within the selected small-mark class. At each t∈S peel the Fourier character e(l X_t) as another exceptional date, retaining the exponential difference in A'_M. For this use the following explicit dependence on the number of peeled marks, directly from that proof: if an additional set S of pure Fourier steps is extracted at distinct dates, the contiguous-block prefactors and extracted-step fixed norms cost C^{|S|}, and the real packet exponential factor is exp(C ε Σ_{t∈S}|l_t|). The variable block growth and extra regular R Fourier weights remain unchanged; at most one trace class N factor is used irrespective of |S|. Thus although (2) of 5d9ba97a is stated for fixed exceptional count, this intermediate bound with C^{|S|} is its exact proof before absorbing a fixed count into a constant. Coincidence with the two exterior cut dates only reduces the number of distinct peeled steps; exponents follow the triangle inequality. If a single factor a_t is replaced by a fixed derivative, that derivative mark costs polylog per peeled date, which will always be finitely many in the Taylor coefficients below.

In A'_M, ||e( l·w_t)−1||≤C |l| ||w_t|| exp(C|l| ||w_t||). Thus define

    b_t=C Σ_l |ahat_t(l)| exp(C ε|l|) ||e(l·w_t)−1||_ρ
          ≤ polylog(N) ||w_t||_ρ,
    B:=Σ_{t∈I} b_t ≤ ε polylog(N) K_*=N^-1/2+o(1)                        (4)

by (1),(2). The absolute sum of COMPLETE SIGNED root-function discrepancies after expanding all terms belonging to one subset S is bounded by the common prefactor

    C N polylog(N) exp(C M/N² + C ε(|k_1|+|k_2|)) ||R||_ρ

multiplied by ∏_{t∈S} b_t. The same holds for literal W6 on its bounded clock corridor by the exact deck ratio in 5d9ba97a §5, not by pointwise β-versus-c approximation. For every fixed total order J, summing over |S|≥J+1 costs at most B^{J+1} e^B/(J+1)!, i.e. ε^{J+1} N^o after the common prefactor. There is no exponential history-count or orbit-count factor. The C^{|S|} cost was absorbed one transformed date at a time into b_t, and the localized ℓ¹ relative displacement, not the maximal history derivative times M, controls B.

## 3. Fixed total Taylor order in the surviving subsets

For |S|≤J, expand the product of A'_M exponential differences in (3) in the formal ε variable through total order J (0 for S empty). Each derivative of exp(2π i l·w_t) is a finite polynomial in derivatives of w_t and l times its own exponential; (1) and the usual Banach-algebra Taylor remainder along the real interval [0,ε] give a bound for the remainder of the product of the form

    C_J ε^{J+1} (1+K_*)^{C_J} ∏_{t∈S}(1+|l_t|)^{C_J}
          × exp(C Σ_{t∈S}|l_t| sup_{0≤ε'≤ε}||w_t(ε')||_ρ).             (5)

All Taylor coefficients are explicitly finite products of the ordinary independent-date graph derivatives. There is no continuation in quantum h here: only the already constructed analytic relative displacement is evaluated at the formal scalar. The R signed bound with the finitely many peeled Fourier dates and widened-strip moment (2) permits summing (5), costing ε^{J+1} N^o times its common prefactor. There are at most O(|I|^J) such subsets, again polylog. Combining with the tail in §2 proves that the history Taylor expansion through total degree J has whole SIGNED remainder of order N ε^{J+1+o(1)} exp(C εΣ|k_i|) ||R||_ρ on the proportional corridor.

Its coefficients have the concrete form

    Σ_{ν} W_{j,ν}(X;K_1,K_2) ∏_{t∈I} ∂^{ν_t} a_t(X_t),                 (6)

where Σ_t |ν_t|≤j, the derivatives occur only at a finite number ≤j of dates, and W_{j,ν} are finite products of the analytic graph Taylor coefficients, with polynomial dependence on K_1,K_2 at fixed j. The identity follows by summing Fourier monomials l^ν in (3), which is precisely the ordinary spatial derivative of the actual a_t (including the usual powers 2πi). The constant coefficient is H(X). We do NOT assert that (6) has bounded full A'_M norm if the undifferentiated history factors are absorbed into it. They remain physical operator marks. This is the explicit finite differential correction formula for the true shift of the histories themselves.

## 4. Combine with the exact two-terminal phase factorization; normalization and remaining shear

Use the exact graph trace with two pure guiding translations from TRACE766 §§1–2. Its shifted fixed roots correspond canonically to the unmarked M roots by the two-impulse relative graph, keeping their full-period deck labels. The actual scalar amplitudes and magnetic chord phases are those of TRACE1524 at each cut; the separated factorization compares the combined ratio in A'_M with the product of its single-cut ratios up to O((1+N)|v_1v_2| exp(−c min(m,n))) before exponentiation, with no adjacent-cut cocycle because both gaps are proportional. In particular the two leading factors are

    exp(2πi k_1·X_{c_1}+2πi k_2·X_{c_2})
       × exp(iπ K_1·S_{M,c_1}(X)J K_1+iπ K_2·S_{M,c_2}(X)J K_2),      (7)

where S_{M,c} is the exact finite analytic relative linear response. Keep it in A'_M for signed estimates; its bare part is a constant unit phase and its nonlinear Wiener norm bound is the same tiny one from c089dbcc at each cut. Hence the leading factor after external characters has norm ≤ exp(c_τ (|K_1|²+|K_2|²)) with the verified fixed small c_τ (as in the one-cut proof, it is not N^o pointwise when K~√log). Factoring (7), the remaining terminal phase/amplitude analytic Taylor expansion through fixed order J is the product of the two single-terminal expansions, with exponentially small mixed defect, and its coefficient polynomials are those obtained by total order. Half's separate factorization supplies the exact local proof. The magnetic sign convention is the physical d·x Fourier character convention of TRACE766; matrix (shift,modulation) label order must be transformed consistently, not silently replacing one Weyl cocycle by its opposite.

Multiply the terminal expansion by the finite history expansion of §3, retaining total degree ≤J. In every coefficient the actual history factors are as in (6) and the remaining coefficients belong to A'_M times (7) (without its external characters). The same word estimate gives a total signed remainder bounded on fixed proportional clocks by

    C_J N ε^{J+1} N^{o(1)} exp(C(|K_1|+|K_2|)+c_τ(|K_1|²+|K_2|²)),       (8)

plus exponentially small graph/interaction errors. Indeed apply the bounded history product estimate of §2 to the terminal Taylor remainder, the §3 remainder to the bounded analytic terminal ratio via R, and the finite coefficients to each cross term of total degree >J. Uniform polynomial factors in K on this range are N^o, whereas the tiny fixed quadratic factor is displayed explicitly and never absorbed into N^o pointwise. Only on TRUE roots, and after the signed estimates, replace S_{M,c} by −P_s(X_c), with the ordinary terminal true-projector exponential error paid absolutely against the positive half-density growth. Both genuine stable tensors remain at their own cut coordinates. In particular no nonlinear periodic coordinate is identified with a global modular canonical frame or with a tensor at the other cut without its exact cotangent transport.

The literal physical matrix word comparison for the shifted graph uses TRACE766 §1's marked band identity and arbitrary bounded pure guiding matrices. If the word also contains the scalar real history multipliers in the two polylog clusters, the separate `native_two_cluster_real_history_marked_band_physical_word_comparison.md` proves a physical ordered Op_N/AW_N history-word trace comparison with O(polylog N) ordinary error, using actual marked band compression and the long free runs. We do not equate it to a product of bare C_a effects just by their scalar symbols. Formula (8) is the independent signed ORDINARY-root representation of the corresponding corrected MARKED GRAPH trace; its finite Taylor error and that physical band error are separate (the latter requires another collective argument before multiplying by arbitrary external source traces). For literal W6 on the ordinary roots the exact deck ratio from 5d9ba97a §5 is retained (bounded proportional-corridor signed estimate); no pointwise relative β correction is silently dropped. The hard support indicators of the moving first-entry localization can be restored after the soft analytic graph proof, only on the already admitted fixed proportional clock cutoff: excluded terms contain the genuine superexponentially small exterior g tail E_N, which pays the raw absolute root entropy there. Likewise primitive/repeat removals, if needed, follow the explicit positive/absolute cutoff controls already established for the literal fixed-clock library, not from (8) as a primitive-specific identity.

For the actual Gaussian Planck labels the rescaled lattice exponential tails of the coherent weights absorb the explicit tiny c_τ quadratic and linear factor in (8) exactly as in c089dbcc, and fixed sufficiently large J makes the polynomial signed error arbitrarily small. For generic high labels without such damping or beyond the verified K range no such Taylor conclusion is asserted. The complete corrected real-word bound of 5d9ba97a has separate all-clock exp(C M/N²), but phase factorization, hard support and literal-W6 ratio here are on the proportional cutoff (or any separately verified range with both cuts logarithmically far and appropriate error). This is not a new uncut all-clock literal ratio estimate.

The result fills the separated two-terminal physical mark reconstruction gap with genuine nonlinear stable chirps and history differential corrections. To identify the full source A_m and target B_m of 6049ff4c as a common Hermitian/adjoint-compatible operator still requires the actual inverse split recovery, its phase orientation and offset histories. In particular the conjugate seam in 69c2c70e generally leaves a nontrivial sheared channel; neither the reconstruction nor the word upper bound kills its signed mixed cubic. No native skew cancellation, J₂ or Sine₂ is claimed.
