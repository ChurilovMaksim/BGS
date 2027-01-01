# The early Kac density detector is entirely unmarked: dimension-free Haar–flat comparison and actual corrected W6 transfer

**General exact plus actual scoped transfer.** The zero-clock endpoint of the true Haar-port microscopic first-return law (separately verified Kac theorem) can be tested using just the unmarked normalized characteristic logarithmic derivative, no eigenvectors or Haar direction and no count moment assumption. A finite dimension-free comparison of the early coherent return probability with the deterministic flat spectral seed proves this directly. For the actual fixed odd U_N, its corrected TRACE765 unmarked transfer E_N (with fixed bare vacuum) gives the same early coefficient criterion up to an absolute error tending to zero. One may simply patch the known exact native logarithmic trace prefix and then use the actual unmarked corrected traces at all subsequent clocks. This is a more direct physical native interface than arbitrary central marked aperture localization. Neither the needed low-clock coefficient bound nor weak Sine/J2 for the original U_N is asserted.

## 1. Quantitative early comparison without Haar mark fluctuations

For arbitrary U_N write p_m=Tr U_N^m, q_m=p_m/N, and define the unmarked analytic Carathéodory/resolvent fields and Schur function

    G_flat(z)=1+Σ_(m≥1) q_m z^m
             =1−(z/N)∂_z log det(I−zU_N),
    H_flat=2G_flat−1,   B_flat=1−1/G_flat=:Σ_(m≥1) b_m^flat z^m.

Exactly, the flat spectral seed v_flat=N^-1/2 Σ_i ψ_i in an orthonormal eigenbasis has these functions; at multiplicities any such resolved basis gives the same total repeated weight. This is the deterministic flat seed already used in native TRACE1563/1869. We need not access or estimate that eigenbasis, since B_flat is entirely expressed by the old unweighted p_m. For the genuine Haar port let G_v=v*(I−zU)^−1v, H_v=2G_v−1, B_v=(H_v−1)/(H_v+1). The coefficients b_m(v) are the true coherent detected return probabilities' amplitudes, as in `general_rank_one_quantum_Kac_return_law_density_and_distinct_intensity_endpoints.md` SHA d2d0a232... . Re H_v, Re H_flat>0 at interior points. Exact Haar covariance of a_m(v)=v*U^m v gives E|a_m−q_m|²=(1−|q_m|²)/(N+1), also for repeated roots. On r=e^(−h/N), uniform-angle Parseval yields

    E_(v,θ)|H_v(r e^(iθ))−H_flat(r e^(iθ))|²
       =4/(N+1) Σ_(m≥1) r^(2m)(1−|q_m|²)
       ≤ 4/[(N+1)(e^(2h/N)−1)] ≤ 2/h.                      (1)

Since |(x−1)/(x+1)−(y−1)/(y+1)|≤2|x−y| for Re x,Re y≥0, another Parseval and (1) imply

    E_v Σ_(m≥1) e^(−2hm/N)|b_m(v)−b_m^flat|² ≤ 8/h.

For arbitrary η>0 put h=1/η; weights for m≤ηN are at least e^-2. Thus the exact uniform finite bound

    E_v Σ_(1≤m≤ηN) |b_m(v)−b_m^flat|² ≤ 8 e² η.            (2)

There is no high-frequency feature of the old array in this bound. Both b sequences have full ordinary ℓ² norm one by the finite rational-inner Kac identity, independent of degeneracies. Therefore the triangle inequality in L²(v;ℓ²_clock) gives in particular

    |sqrt( E_v Σ_(m≤ηN)|b_m(v)|² )
       −sqrt( Σ_(m≤ηN)|b_m^flat|² )| ≤ sqrt(8 e² η).         (3)

The probability sums themselves differ by at most 2 sqrt(8e²η). On the actual N=41^n prepared pulse port, TRACE2011 exact degree-two closeness to Haar gives the same estimate up to o_N(1) for each fixed η (indeed arbitrary inverse powers using the uniform contraction norm of U^m and fixed two-tensor twirl, then the geometric radial sum); no increasing-degree pulse claim. But (3) already removes the need for any random port for the purpose at hand.

By the Kac two-endpoint theorem §3, for each rooted weak subsequence the exact deterministic-unit-component-density condition is thus equivalent to

    lim_(η↓0) limsup_N Σ_(m≤ηN) |b_m^flat|² = 0.             (4)

Equivalently require (4) for all subsequences to pin all weak laws. It is also directly visible by the unmarked secular lift plus Parseval. The new finite quantitative bound (2) is stronger than merely repeating the qualitative broad-density limit. It does NOT compare the Haar and flat probe laws at positive microscopic scaled clocks in general, or identify their positive-clock distributions, or transfer higher-order count UI. It is specifically the early endpoint, precisely where the common real/imaginary marked field noise vanishes at broad heights. For any ℓ² coefficient comparison at m≲ηN, (2) permits replacing the Haar direction by the flat seed at absolute error O(sqrt η) in norm, not a fixed-scale replacement of marked microscopic Sine laws.

## 2. Actual effective unmarked determinant gives the same coefficient test

Use the unmarked B=I case of the exact fixed-bare-vacuum Schur bridge, `spectral_positive/native_all_order_central_marked_corrected_first_return_Schur_pressure_free_bridge.md` SHA2e2cc1c8934dcfc8fc038cf2c7807046a8b3cc5acba45141b4ecc78dc9cfeedc, with its improved dimension-sensitive angular L² source `root_central_mark/general_central_mark_schur_absolute_high_clock_L2_transfer.md` SHA120e80a37addd21373b5fed78fa79d6393535a165fa41c0be80ee046322230a3. These apply to the actual original fixed E_N,U_N at the literal τ (not a different pin). Write Q_0 for the fixed bare complementary packet projection. Their exact decomposition is

    log D_E(z) = log D_inner(z)+log D_eff(z),
    D_inner(z)=det(I−z Q_0 E_N Q_0),
    D_eff(z)=det(I−z F_N(z)).

Here F_N(z) is N×N, analytic, and the proof §1 of the first source works on fixed strictly larger disks |z|≤1+c_* (choose c_* smaller than its stated 1+η disk with .4(1+η)<1): all coefficient functions of transverse degrees 1,2,3 vanish there identically by analytic continuation, and Cauchy in the fixed transverse parameter gives ||F_N(z)−U_N||≤C N^-2 throughout that smaller larger disk. The actual effective vs Taylor-matrix difference is uniformly O(N^-2) there by the same uniform inner resolvent identity. By Cauchy in z, on |z|≤1 one also has ||F_N′(z)||≤C_* N^-2. This fixed disk derivative uses no microscopic Cauchy loss. The improved root source, using the angular HS Parseval of the actual unitary resolvent, gives for δ_N(z)=log D_eff(z)−log det(I−zU_N), for each fixed h>0 and r_h=e^(−h/N),

    ||δ_N||_(L²(|z|=r_h))² ≤ C_h/N.                        (5)

All logs have the normalized zero branch on this microscopic interior disk for sufficiently large N.

Define

    G_eff(z)=1−(z/N)∂_z log D_eff(z).

Although D_eff is not necessarily a characteristic polynomial of a fixed contraction, its derivative has uniform positive-real protection on a suitably broad fixed microscopic disk. Indeed let R_F=(I−zF_N(z))^-1 and R_U=(I−zU_N)^-1. For fixed h≥1 and N sufficiently large, on |z|≤r_h we have ||R_U||≤2N/h, ||R_F||≤4N/h and by resolvent identity ||R_F−R_U||≤C/h². The latter follows exactly from R_F−R_U=R_F z(F_N−U_N)R_U. Differentiate finite log determinants to obtain

    G_eff−G_flat = (z/N) Tr[R_F(F_N+zF_N′)−R_U U_N].

Using the fixed disk derivative and trace/N bounded by op norm, we get the uniform pointwise estimate

    sup_(|z|≤r_h)|G_eff−G_flat| ≤ C/h²+C/(Nh).              (6)

The constants here may be very large fixed native constants; choose h_0 sufficiently large ONCE (independent N). Since Re G_flat≥1/2 for all |z|<1, (6) makes Re G_eff≥1/4 on the whole disk |z|≤r_h0 for large N. Thus the analytic function B_eff=1−1/G_eff has no denominator zero there. This is not an assertion that F_N or G_eff is unitary or positive-real all the way to the unit circle. It suffices to extract low coefficients on this protected radius.

For radial r_(h+1), the error e_N=G_eff−G_flat=−(z/N)δ_N′ has squared Hardy norm ≤e^-2||δ_N||²_(r_h) by coefficient damping (m/N)e^(−m/N)≤1/e. From (5), ||e_N||_(r_(h+1))²≤C_h/N. On the above protected disk,

    |B_eff−B_flat| = |G_eff−G_flat|/(|G_eff G_flat|)
                   ≤ 8 |G_eff−G_flat|.

Hence for every fixed b>0, with h=h_0 held FIXED,

    Σ_(1≤m≤bN) |[z^m]B_eff−b_m^flat|² ≤ C_b/N.             (7)

The constant can absorb exp(2b(h_0+1)), independent N. Both analytic coefficient sequences are defined at zero; no assertion of H² control at the boundary for the effective corrected function. Their finite low-clock probability-sum difference is O_b(N^-1/2) by Cauchy–Schwarz and the exact physical ℓ² bound one. This includes every band m≤ηN for 0≤η≤b and any moving thresholds. Crucially this comparison uses only the actual UNMARKED determinant with its exact fixed inner factor removed—no rank-one guiding aperture, no prepared port, no classical rare-hole replacement. It compares a nonlinear rational transform of the actual corrected trace generator, not the raw corrected moments assumed bounded.

## 3. Equivalent actual corrected trace version using the exact native logarithmic prefix, no inner determinant needed

If one wants an interface strictly in the literal unmarked corrected W6 trace sums, not the auxiliary inner factor, use the actual native short logarithmic prefix J_N→∞, J_N=O(log N) of TRACE651 (`physical_native_raw_leclerc_pressure_prefix.md` SHA7ab2df10...). Define the patched formal analytic generator inside the protected disk

    G_patch(z)=1+Σ_(1≤m≤J_N) (p_m(U_N)/N)z^m
               +Σ_(m>J_N)(Tr E_N^m/N) z^m.                (8)

The corrected log power series converges on that disk by the exact Schur decomposition and nonvanishing factors, so (8) defines the same analytic function there as the patched coefficients; no assumption concerning convergence at |z|=1. The inner trace coefficient bound follows from the actual fixed packet complement norm ≤.4 and trace norm O(N): |Tr (Q_0 E_N Q_0)^m|/N≤C .4^(m−1), uniformly. Therefore

    G_patch−G_flat = (e_N)_(m>J_N) + (−z/N ∂_z log D_inner)_(m>J_N).

At r_(h_0+1), the inner tail has sup and L² bounds C .4^J_N. The early truncation of e_N has sup ≤ sqrt(J_N)||e_N||_(r_(h_0+1)) ≤ C sqrt(J_N/N), by elementary Cauchy–Schwarz on the coefficient polynomial. Since the full e_N has sup C/h_0²+O(1/(Nh_0)) on the larger r_h0 by (6), the patched G retains Re≥1/4 for sufficiently large N, choosing h_0 with strict margin in (6). Hence B_patch=1−1/G_patch analytic there, and the same L² argument with its retained tail gives

    Σ_(m≤bN) |b_m^patch−b_m^flat|²
                          ≤ C_b[N^-1+.4^(2J_N)].            (9)

At clocks m≤J_N, b_m^patch=b_m^flat exactly by chronological analytic causality; the actual TRACE651 short scalar bound and ||1/G_flat||∞≤2 give the deterministic short return mass C J_N N^-2β→0 exactly as in the marked Kac theorem (15). Thus (4) is equivalent for the literal U_N to the **actual unmarked corrected low-clock test**

    lim_(η↓0) limsup_(odd N) Σ_(J_N<m≤ηN) |b_m^patch|² = 0. (10)

Uniform quantitative transfer of the probability sums on m≤ηN follows from (2),(3),(9), with error in their square roots ≤sqrt(8e²η)+C_b(N^-1/2+.4^J_N). Every object in (8)–(10) is an actual scalar trace of either the original U_N (only its known prefix) or the original exact corrected E_N, with the full signed trace sums retained. The known geometric W6 pressure/completion methods must genuinely control this analytic Schur function, not individual absolute trace families. The normalized denominator is important: directly bounding raw |Tr E_N^m|²/N² uniformly over low bands is stronger and not necessary in the presence of rare clusters. The exact-prefix simple vacuum comparator and the genuine cot log-production adverse in the preceding Kac bridges establish why neither short-prefix numerical matching nor a universal pressure-free induced determinant cap alone implies (10). This is an actual unmarked transfer and exact positive density detector, not a proof of (10), weak Sine2, or J2.
