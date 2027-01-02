# Actual center-averaged Planck aperture two-shore spectral-projector and signed root matrix cap

**Native scope.** Retain literal odd-dimensional native U, exact ordinary Gaussian coherent grid X_N=(Z/N)^2 in physical coordinates, G_z with exact N^-1Σ_z |G_z><G_z|=I and Weyl translation covariance. Use the actual uniform terminal-Weyl cubic forward-word packet estimate TRACE2218 (`native_deterministic_forward_word_weyl_delocalization_and_period_register.md` §§2–3), and half's operator-norm full radial root reconstruction `native_operator_norm_terminal_root_reconstruction_full_radial_matrix_field.md` §§1–3. No new semiclassical propagation through Heisenberg time is assumed.

For **any** nonnegative grid profile 0≤g≤1 define positive translated apertures

    C_c=N^-1Σ_z g(z−c) |G_z><G_z|,
    a=tr_N C_c=N^-2Σ_z g(z),   A_c=C_c−aI,
    v=tr_N A_c².

Both a,v independent of center c by exact Weyl covariance. Averages over centers are uniform over the N² grid; tr_N=Tr/N. Assume a≤N^-β for fixed β>0, and v≥c_0 a, as for any fixed-shape positive disk/Gaussian plateau of polynomial width δ≥N^-1/2 (including Planck). Then for T=floor(c log N), c>0 fixed sufficiently small depending on β, for the actual positive quantum spectral-gap measure of A_c averaged over c we prove the **sharp uniform all-gap-center Fejér mass**

    ∫ |T^-1Σ_{m=0}^{T-1} e^{im(u−ω)}|² dμ_N(u)
           =(1+o1) v/T,                                    (1)

uniformly in arbitrary ω. As a result for two microscopic spectral projector windows of arbitrary mutual angular separation, halfwidth L/N, 1≤L≤c′N/T, and one shared uniform angular origin θ,

    E_{c,θ} ||P_θ A_c P_{θ+ω}||_HS² ≤ C L v/T.              (2)

For two positive Poisson spectral multipliers Q_s(θ)=N^-1 P_{e^{-s/N}}(θ+arg U), at any fixed heights s,t>0 and any angular separation ω, the full actual ORDINARY-ROOT signed matrix fields Q_s^root from the cited half construction obey

    |E_{c,θ} Tr[Q_s^root(θ) A_c Q_t^root(θ+ω) A_c]| ≤ C_{s,t} v/T.       (3)

The quantum counterpart is nonnegative, and root error is O_{s,t}(v/N), much smaller than the cap. This is actual native two-shore centered aperture cancellation, uniform at Planck and polynomial apertures, without local count bounds, without arbitrary smoothing of signed root phases, and without altering U. It does NOT estimate the unmarked identity-aperture spectral statistic or J2.

## 1. Exact center-average cross-correlation with no derivative loss

Write k(d)=N^-2Σ_c g(y+d−c)g(y−c), independent of y. It is nonnegative and Σ_d k(d)=N²a². For m≥1,

    E_c tr_N(C_c U^{-m} C_c U^m)
       = N^-3 Σ_{d,y} k(d)|<G_{y+d},U^m G_y>|².             (4)

The exact packet translation identifies the modulus on the right with |<G_y,W_d^*U^m G_y>| (with the genuine physical label/convention, irrelevant unit scalar). TRACE2218 applies uniformly to all such terminal translations: for 1≤m≤c₁ logN, the **absolute** y-average is ≤C e^{Cm}/N. Since each overlap modulus ≤1, the squared average has the same upper bound. Inserting in (4) gives

    0≤E_c tr_N(C_c U^{-m} C_c U^m) ≤ C e^{Cm} a².           (5)

This works for discontinuous profiles, arbitrary support complexity, and Planck widths; the proof uses the native displacement-cover estimate on the exact marked maps, not growing symbol derivatives. The center average is exact physical translation readout, not a perturbation or averaging of the spectrum. Negative m use cyclicity and evenness of correlation for Hermitian C_c.

After centering, R_N(m)=E_c tr_N(A_c U^{-m}A_c U^m), one has R_N(0)=v and |R_N(m)|≤C e^{C|m|}a² for 0<|m|≤c₁ logN. Choose c with Cc<β/2, reducing c₁ if necessary. Then Σ_{1≤|m|<T}|R_N(m)|≤C T N^{β/2}a²=o(v), since a≤N^-β and v≥c_0a. This is the genuine absolute offzero decorrelation at the fine physical aperture, uniformly in the chosen profile. More generally the same argument applies whenever T≤c₁logN and T e^{CT}a²=o(v).

For the stated Gaussian/disk examples, v≥c_0a is elementary. Positivity gives tr_N C_c²≤a. The exact overlap f(d)=|<G_{y+d},G_y>|² is independent of y, and the known unsqueezed plane coherent overlap with exponentially small finite image errors (see `native_colored_planck_uniform_noncentral_regularizer.md`, FM013) gives f(d)≥c_2 for |d|≤c_3/√N. For a profile g≥g_* on a disk of radius comparable to δ≥N^-1/2, with a comparable to δ² and fixed constants, k(d)≥c_4 a throughout a small disk of radius c_5/√N by intersection of the plateaux. The exact formula tr_N C_c²=N^-1Σ_d k(d) f(d) then gives ≥c_6 a, counting at least cN grid labels in this disk, and subtracting a² leaves v≥c_0a for all large N. This also handles a fixed-shape smooth Gaussian with nonzero fixed plateau lower bound. For δ√N→∞ and a slowly varying fixed-shape profile one can additionally identify tr_N C_c²~N^-2Σ g² by Gaussian approximate identity, but the stated bound does not require this. A separate exact rank-one aperture C_c=|G_c><G_c| fits (5) with a=1/N, v=1/N−1/N² directly from the same TRACE2218 overlap at d=0 (no AW profile representation is needed for this additional case).

## 2. Positive gap measure and both narrow windows, all offsets

In any original U eigenbasis, with eigenangles θ_i, define the finite positive averaged measure

    μ_N=E_c N^-1Σ_{i,j}|(A_c)_{ij}|² δ_{θ_i−θ_j mod2π}.

Its mass v and Fourier coefficients R_N(m) (possibly opposite sign, harmless by evenness) are exact. Expanding the normalized squared finite geometric sum proves (1), since its zero coefficient 1/T times v and the sum of absolute nonzero coefficients ≤T^-1Σ|R_N(m)|=o(v/T), uniformly in ω. For circular arcs centered anywhere with width O(1/T), the normalized squared Fejér sum is bounded below by a fixed positive constant on a smaller arc. Cover with fixed many arcs as needed: μ_N(I)≤C v/T for all arcs of length ≤C'/T (C' fixed). This supplies the same upper cap on every smaller arc, including the actual microscopic scale 1/N.

For P_θ the exact spectral projection onto |θ_i−θ|_T≤L/N, the unnormalized squared HS of P_θ A_c P_{θ+ω} is Σ_{i,j} |A_ij|² times the two inclusion indicators. The intersection of the two allowed origin intervals has Haar length ≤C L/N, and is empty unless the corresponding gap lies within 2L/N of ω (sign fixed by convention). Integrate θ and c, then use the uniform gap cap:

    E_{c,θ}||P_θ A_c P_{θ+ω}||_HS²
       ≤ C L μ_N({dist(gap,ω)≤2L/N}) ≤ C L v/T.

This is not a trace count UI assumption. It retains all eigenbasis off-diagonals and degeneracies, and is invariant under their basis changes. At rank-one C_c it in particular controls the true two coherent spectral-window masses (with centering corrections). At arbitrary polynomial v~a the relative variance divided by a² need not tend to zero; the estimate is intentionally absolute. It extends the fixed smooth aperture narrow-subspace bound (`native_uniform_microscopic_subspace_quantum_ergodicity.md` Eq.(4)) and the existing actual generic-ball logarithmic Fejér scale to all translated grid AW profiles with the stated mass/variance condition, including no symbol regularity and arbitrary gap center. TRACE2218 itself already gives logarithmic individual coherent arc concentration, not this general two-shore centered root matrix result.

## 3. Complete radial signed-root comparison of the two-shore field

Take Q_s(θ)=N^-1(I+R_s(θ)+R_s(θ)^*) where R_s=Σ_{m≥1}e^{-sm/N+imθ}U^m. This is the exact Hermitian positive normalized Poisson operator. It has ||Q_s||≤C_s and E_θ Q_s=I/N. Let Q_s^root replace each m≥C_0logN by the actual ordinary-root matrix T_m of half's theorem, retaining the exact finite quantum prefix, and use the adjoint for negative clocks. Half's uniform all-clock bound gives

    sup_θ ||Δ_s(θ)||=sup||Q_s^root−Q_s||≤C_s/N.            (6)

Indeed the positive-radius series of its O((1/N+m/N²)e^{Cm/N²}) band errors sums to O_s(1), then divide by N. Its N 2^-m and √N(1+Nm)e^-cm remainders sum to o(1) from C_0logN, increasing C_0 once. No high-clock truncation is used.

The exact quantum positive two-shore quantity is

    Tr[Q_s(θ) A_c Q_t(θ+ω) A_c] = ||Q_s(θ)^{1/2} A_c Q_t(θ+ω)^{1/2}||_HS²≥0.

The normalized Poisson convolution on the circle yields, after the common-origin average and center average, precisely N^-1∫ P_{e^{-(s+t)/N}}(u±ω) dμ_N(u). The kernel divided by N is ≤C_{s,t}(1+N dist(u,∓ω))^-2. Sum its microscopic shells using the uniform gap cap of §2 on every arc of length 1/N to obtain ≤C_{s,t} v/T, uniformly ω. For (6) replacements, each linear error obeys |Tr Δ_s A_c Q_t A_c|≤||Δ_s|| Tr(A_c Q_t A_c) because A_c Q_t A_c is positive; its expected trace is v because E_θ Q_t=I/N. The double error has modulus ≤||Δ_s||||Δ_t|| Tr A_c²≤C_{s,t}v/N. Thus the exact root error is O_{s,t}(v/N), as asserted.

Equivalently (3) is a global signed two-shore ordinary-root matrix expression (with a logarithmic exact prefix): by common-origin Fourier orthogonality the sum is

    N^-2 Σ_{m∈Z} e^{-(s+t)|m|/N} e^{-imω} E_c Tr[T_m A_c T_m^* A_c],

where T_0=I, T_{−m}=T_m^*, and positive small m use U^m as above. The sign of ω depends only on the common Fourier convention. All clocks have genuine native root matrix phases, no arbitrary orbit rephasing or absolute orbit-count estimate. The matrix mark expansion at m≥C_0 logN is the half ordinary root representation with exact guiding marks; no Weyl or Gaussian Taylor truncation is required. This gives a signed full-clock root bound for a natural selected **centered two-shore aperture insertion**. Since E_c A_c=0, it also expresses the covariance of the uncentered inserted pair relative to the constant aperture aI. Relative error normalized by a² is not controlled when a shrinks polynomially. Taking A=I is outside the decorrelation mechanism, so (3) does not determine the unmarked canonical pair energy or the bounded scalar mixed determinant phase. No universality assertion follows.
