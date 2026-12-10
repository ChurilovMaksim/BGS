# A calibrated one-state readout of the original microscopic pairs and Heisenberg band

**BGS-TRACE-435 (scoped).**

Keep the native fixed U and its *one* flat position-coordinate preparation w of the [weak theorem](physical_single_state_spectral_measure.md); Λ=T=⌊c log N⌋. Optionally v_k may be the eigenvectors of the genuine nearby V under the same theorem with Λ=qT. No second matrix is needed in the primary coordinate measurement. Here the origin is uniform on the full circle. Radians are used for Fourier frequencies, unfolded units t_j=Nθ_j/(2π) for microscopic spatial tests. Put
~~~
 Q_jl=Σ_k p_jk p_lk,        J_m=(1/N)Σ_k |⟨v_k,U^m v_k⟩|²,
 ρ= (1/N)Σ_{j,l} Q_jl δ_{θ_j−θ_l (mod 2π)}.
~~~
Q is symmetric and stochastic; ρ is a probability with nonnegative real Fourier coefficients J_m for **every** integer m. This is a weighted *one-U-spectrum* difference law, not a two-parameter echo (if the optional alternative is used). Direct calculation gives E Y_j=1 and
~~~
 E(Y_jY_l)=1+1_{j=l}−Q_jl .                                         (1)
~~~
The two phase pairings follow by independence; the all-equal-coordinate terms were counted twice and subtract Q_jl. This holds for arbitrary orthonormal choices inside degeneracies.

## Actual uniform contact bound and all-start time budget

For the original position basis, J₀=1 and 0≤J_m≤N^(−2η) for 1≤|m|≤T, by the genuine entrywise plane-comb bound. For the optional companion instead the reverse-column estimates (7),(10) and the bounded-band dephasing (8) of [the actual individual-state theorem](physical_parametric_eigenstate_line_shape.md) imply J_m≤C[exp(−cq|m|)+(qT)^(-1)+N^(-η)] on that range: the column characteristic is a unit scalar phase times ⟨v_k,U^m v_k⟩, its centered variance is O(min(|m|+1,1/q)/T+N^(−η)) and its classical mean decays at rate cq. Both give the following bounds with their stated Λ. Write K_T(x)=T^(-2)|Σ_{0≤h<T} exp(ihx)|². Its integral against ρ is T^(-1)Σ_{|m|<T}(1−|m|/T)J_m≤C/(Λ). Every translate satisfies the same upper bound by nonnegativity of the coefficients J_m. Since K_T≥c₀ on |x|≤1/T,
~~~
 sup_x ρ([x−1/T,x+1/T]) ≤ C/(Λ).                                   (2)
~~~
Also for any integer M, the translate in **time** Σ_{|m|<T}(1−|m|/T)J_{m+M} is at most T∫K_T dρ: write its integral with the unit multiplier exp(iMx) and use K_T≥0. Cover a long interval by triangular central halves (where the weights are ≥1/2), using J_m≥0. Uniformly for any H≥T and any start M, including Heisenberg or later,
~~~
 (1/H) Σ_{M≤m<M+H} J_m ≤ C/(Λ).                                     (3)
~~~
No propagation to those late clocks is used. Neither (2) nor (3) gives a similarly small *unweighted* difference law.

## Spatial factorial transfer with no hidden simplicity or count assumption

For f real continuous of fixed compact support write f_N(x)=Σ_{h∈ℤ} f(x+hN). Denote the actual factorial statistic F_N(f)=N^(-1)Σ_{j≠l} f_N(t_j−t_l); indices, not coinciding phase values, are excluded. The all-pair observable of the single wavefunction is A_N^w(f)=N^(-1)Σ_{j,l}Y_jY_l f_N(t_j−t_l). It only uses grouped spectral masses if some phases coincide. From (1) and (2),
~~~
 | E A_N^w(f) − F_N(f) − 2f(0) | ≤ C_R ||f||∞ /(Λ),                 (4)
~~~
once N exceeds twice the support radius R. At finite N replace f(0) by f_N(0) and the error before taking its absolute value is exactly −N^(-1)Σ Q_jl f_N. This is an **absolute** o(1) bias, even if the unweighted count grows without bound. If a labelled off-diagonal statistic is available its corresponding correction is only the vanishing off-diagonal Q-contact term. If one computes the raw one-state self-line subtraction in any chosen eigenbasis,
~~~
 (1/N)Σ_j Y_j² → 2 in L² over the preparation.
~~~
Its mean is 2−N^(-1)Σ_j Q_jj=2+O((Λ)^(-1)); its variance is O(1/N) by the gradient bound below with kernel 1_{j=l}. One should not split a measured degenerate line: subtracting the universal 2 f(0) in (4), **not the square of each grouped line mass**, works without resolving labels. Genuine factorial collisions between different indices at one phase are then retained.

For support radius R>0 define P_R=N^(-1)#{j≠l: d_N(t_j,t_l)≤R}. For N>4R the following finite variance estimate holds with a numerical constant (or a constant depending on a fixed support convention):
~~~
 Var A_N^w(f) ≤ C ||f||∞² N^(−1/2)(1+P_R)^(3/2).                    (5)
~~~
Replace f by its even part because the ordered sum is symmetric. For any real symmetric array B and T_B=N^(-1)Σ B_jl Y_jY_l, with H_j=Σ_l B_jl Y_l, the sharp spectral-gap-one Poincaré inequality on the product circle (by Fourier/Parseval) gives
~~~
 Var T_B ≤ E Σ_k |∂_{arg ξ_k} T_B|²
         ≤ (16/N²) Σ_j E [Y_j |H_j|²]
         ≤ (96/N²) Σ_j (Σ_l |B_jl|)².                               (6)
~~~
Indeed ∂Y_j=2 Re(i D_jk ξ_k conjugate(Z_j)); after bounding the real parts, the sum of squares in k contracts by the exact unitarity of D. Hölder and E Y³≤6 bound each triple expectation. For support R a degree d_j counts labels in the radius-R interval around j including itself. Split that interval into two length-R arcs (endpoints assigned once). Every pair in each piece has distance≤R, so either piece has at most √[N(1+P_R)] labels. Now Σ_j d_j=N(1+P_R) and d_j≤2√[N(1+P_R)] prove (5), also for indicator windows. For B_jl=1_{j=l} use (6) directly.

Thus the unmarked original factorial measures converge vaguely to any locally finite measure if and only if the **corrected grouped one-state pair measures** A_N^w−2δ₀ converge vaguely in probability to that measure. Indeed local boundedness of the former makes (4),(5) give absolute testwise convergence in probability; use countable compact determining tests. Conversely if any P_R is unbounded on a subsequence, for the radius-R indicator the variance divided by (1+P_R)² is O(N^(-1/2)), while (4) fixes its mean up to o(1). A nonnegative continuous majorant of that indicator shows corrected one-state measures are not locally tight in probability. Signed subtraction of 2δ₀ is fixed; this argument acts on the raw positive measure before subtraction. Therefore the required local bounds are forced by either side, not assumed as an extra microscopic hypothesis. This is an equivalence of criteria, not identification of either physical measure with the sine pair law.

## Central Heisenberg form factors in the original normalization

Let p_m=Tr(U^m)/N and b_m=⟨w,U^m w⟩. The same fourth-phase identity gives, for every signed clock,
~~~
 E |b_m|² = |p_m|² + (1−J_m)/N.                                      (7)
~~~
Consequently for any bounded weights supported in an interval of O(N) consecutive clocks, independently of its start, the expectation of Σ a_m |b_m|² minus N^(-1)Σ a_m differs from the original **N^(-2) Σ a_m |Tr U^m|²** by O(||a||∞/(Λ)) (use a containing length at least T if necessary). No boundedness of P_R is required for this expectation. In particular for f∈C_c((0,∞)) the CUE band target of the *uncorrected* one-state return, if the original has that target, is ∫f(t)[1+min(t,1)]dt.

For a **single** w, a smooth fixed compact weight a_m=f((m−M)/N) with arbitrary integer M has the same calibrated comparison in probability whenever P_1=O(1); this includes M=0 and f supported on the positive half-line. The pointwise probability bound is uniform for each prescribed sequence of starts, not a simultaneous supremum over infinitely many random starts. To check it, expand Σ a_m |b_m|² into ordered Y_jY_l as in (6). The symmetrized spatial kernel is the real part of N^(-1)Σ_m f((m−M)/N)exp(2πimu/N). Its modulus is bounded by C_f Σ_h (1+|u+hN|)^(-3) by Poisson summation (the start contributes a unit phase). Partition the unfolded circle into N unit bins with multiplicities n_i. Σ n_i²≤N(1+P_1); for **every** cyclic lag d, Σ_i n_i n_{i+d}≤Σ_i n_i². Hence the total absolute row-degree sum of this kernel is ≤C N(1+P_1), and the maximal absolute row-degree ≤C max_i n_i≤C√[N(1+P_1)], by summing the decaying bin weights. Equation (6) again gives (5) with C_f, P_1. Without a local count bound, (7) remains valid in mean but no absolute single-state convergence for every signed band is inferred.

A test of the actual weighted long return at the calibrated CUE level, or of its positive spatial pairs, would address the original one-unitary problem. Short entrywise flatness or optional two-parameter coherence does **not** evaluate this remaining record. The distinction between tr(V^m U^(−m)), the column average J_m, the central p_m, and the one-state b_m is essential.
