# Sublinear Poisson trace-log separation in the complete heated positive multi-ratio

Companion to `fixed-microscopic-heat-multiratio/full_ratio_one_shore_cauchy_frame_and_gauged_heat_control.md` SHA 670664992a70b79249ca9c48055902bad9258a2e6e1aa2413650fc839b4bf25d. Same fixed arbitrary probe number p, overlapping positive radial intervals and sufficiently close centers, generic distinct poles, N odd≥2p, normalized heat t=b/N with 0≤b≤b_1. This result separates the entire stochastic Poisson-smoothed sublinear trace-log part into a single deterministic positive slow-density factor common to every complementary pair. It is not a native approximation of that factor by one. The compact complementary high band is not evaluated.

## 1. Definitions and exact complement low-log identity

Write U for the starting unitary, V=B_tU under heat, D_V(z)=det(I−zV). Denominator parameters A_j=e^{−H_j/N+i s_j/N}, numerator parameters C_j=e^{−h_j/N+i s_j/N}, and complementary candidate subsets I,T=K(I^c) as in the multi-ratio frame. Let r_I count reciprocal candidates in I; then r_T=r_I. Let I^+ list its interior numerators, I^- the labels of its reciprocal numerators. On the unit circle the one-shore ratio Q_I(V,z)=prod_{c∈I}D_V(cz)/prod_jD_V(A_jz) has the exact reflected logarithm, apart from the determinant/winding and fixed scalar prefactors,
    log-part_I(V,z)=sum_{m≥1} [p_m(V) z^m a_{I,m}
                                 +overline(p_m(V)) z^{−m} b_{I,m}]/m,
    a_{I,m}=sum_j A_j^m−sum_{j∈I^+} C_j^m,
    b_{I,m}=−sum_{j∈I^-} overline(C_j)^m.
This is the interior determinant log expansion; the omitted prefactors are unchanged throughout.

Let H=H_N→∞ with H≤N (in particular H=o(N) permitted). Use the soft low-frequency multiplier w_m=e^{-Hm/N}, effective clock K=N/H=o(N), rather than a hard cutoff. Define
    L_I(V,z)=sum_{m≥1} w_m
                  [p_m(V) z^m a_{I,m}+overline(p_m(V)) z^{−m} b_{I,m}]/m,
    \bar L_I(U,z)=P_t L_I(V,z) evaluated at U,
and write S_m(t)=P_t p_m(U). All series converge absolutely at fixed N. The subset relation gives EXACTLY for each m
    a_{I,m}+overline(b_{T,m})=sum_j(A_j^m−C_j^m),
    b_{I,m}+overline(a_{T,m})=sum_j(overline(A_j)^m−overline(C_j)^m).
Indeed T's reciprocal list is the omitted interior list of I, and T's interior list is the omitted reciprocal list of I. Thus the deterministic low-log pair sum is independent of I:
    \bar L_I + overline(\bar L_T)
       = sum_m (w_m/m) [ S_m(t) z^m sum_j(A_j^m−C_j^m)+conjugate ].
Put D=sum_j(H_j−h_j)>0 and X_{v,s}(V,z)=Re C_{v,s}(V,z), where
    C_{v,s}=(1/N)sum_{λ in spec V}(1+e^{-v/N+i s/N}zλ)/(1−e^{-v/N+i s/N}zλ).
Writing \bar X=P_t X, Cauchy integration in v yields the exact positive factor
    F_slow(U,z):=exp[\bar L_I+overline(\bar L_T)]
      = exp[D−sum_j ∫_{H+h_j}^{H+H_j} \bar X_{v,s_j}(U,z) dv].
                                                                  (1)
In particular 0<F_slow≤e^D. The sign follows by integrating exp(−vm/N): ∫ from H+h_j to H+H_j of X−1 equals 2 Re sum_m (w_m S_m z^m/m)(C_j^m−A_j^m). This identity is exact, with no first-order approximation or assumption that the slow field is close to one.

## 2. Uniform exponential smallness of the STOCHASTIC low log on typical origins

We use the intrinsic heat concentration and Herglotz gradient estimates already proved in §4 of the frame source, at the same scaled distance N·HS. Put X_slow(V,z)=X_{H,s_0}(V,z) and \bar X_slow=P_t X_slow. There are absolute fixed-probe constants, uniformly in N,U,t,z for all large H≤N,
    ||∇_scaled L_I||² ≤ C X_slow/H,
    ||∇_scaled sqrt(X_slow)|| ≤ C H^{-3/2}.                    (2)
The first inequality refers to the Euclidean combination of the real and imaginary gradients. To verify it, the angular derivative of each low-log summand removes m^{-1}; the resulting sum over m for each root is a fixed finite sum of geometric series of the form w/(1−w), with |w|=exp(−(H+fixed positive height)/N) and phase shifted by a fixed center. Its modulus squared is |w|²/(1−|w|²) times the ordinary Poisson kernel at this radius, at most C N/H times that kernel. All these Poisson kernels are pointwise comparable to the reference one at h=H, center s_0, by the elementary height/center derivative inequalities |∂_{v,s}C|≤(1/v)Re C used in the frame source (the shifts/heights differ by bounded amounts; H large). Sum angular gradient squares over the N roots: the bound is C (N/H)·N X_slow. Divide by N² for the scaled metric. The second inequality follows from the same calculation as (10) of the frame source keeping the explicit height factors: single-root angular derivative of C has magnitude ≤P_r/H, max P_r≤C N/H for H≤N, hence ||∇_scaled X||²≤C X/H³. Divide by 4X for sqrt.

Fix an origin with \bar X_slow≤M, where M≥1. Put Z=√X_slow. Markov gives P(Z>2√M)≤1/4. For either real component f of L_I, let m_f be any median under the heat law. Each set {±f≤±m_f, Z≤2√M} has probability≥1/4. The scaled heat-distance concentration of the frame source bounds distance d from that set by C+r except on probability Ce^{-c r²}. Along a geodesic from it to a point at distance d, (2) gives Z≤2√M+C H^{-3/2}d, so integration of the first gradient in (2) yields one-sided variation at most
    C √(M/H) d + C H^{-2} d².
Consequently each component satisfies
    P(|f−m_f|>C[√(M/H)(1+r)+H^{-2}(1+r)^2])
          ≤C exp(−c r²), r≥0.
Integrating gives |E f−m_f|≤C(√(M/H)+H^{-2}); the same tail with adjusted constants is valid about E f. In particular for M/H→0 and H→∞,
    E |exp[\bar L_I−L_I]−1|² ≤ C(M/H+H^{-4}).              (3)
For precision use |e^w−1|≤|w|e^{|w|}, the two component tail bounds and the union bound. The modulus of the centered complex variable is stochastically dominated, up to fixed constants, by A(1+R)+B(1+R)^2 with A=√(M/H), B=H^{-2}, R having a fixed subGaussian tail. Integrate |w|² e^{2|w|}; for large H the coefficient of R² in the exponential is smaller than the subGaussian tail constant, and A→0. The resulting bound is C(A²+B²) by completing squares, giving (3). All constants are uniform on the good origins, hence no hidden uniform exponential moment of the local counting density is assumed.

## 3. Complete paired ratio formula with common deterministic slow factor and O(H^{-1/3}) error

The frame source supplies
    G_I(U,z)=exp[i σ_I P_t C_*(U,z)] P_t Q_I(U,z),
    W_I(U,z)=exp[−2i σ_I Re(P_t C_*(U,z))]
and the exact full product expectation sum_I γ_{N,I}∫ W_I G_I overline(G_T) dz, with uniform coefficients and G_I bounded. Decrease center diameter if necessary so the same heat-gauge moment argument applies with doubled σ_I, obtaining at EVERY origin
    E |exp(iσ_I P_t C_*) Q_I(V,z)|²≤C.
Define the high-log mean, retaining the original determinant/winding and fixed prefactors,
    H_I(U,z)=exp[iσ_I P_t C_*(U,z)]
                          E[Q_I(V,z) exp(−L_I(V,z))].
On origins with \bar X_slow≤M, replacing stochastic low log by its deterministic mean has error
    |G_I−exp(\bar L_I)H_I|≤C sqrt(M/H+H^{-4}),
by Cauchy–Schwarz and (3), uniformly. This difference is estimated without bounding H_I separately. Both G_I and the compensated mean exp(\bar L_I)H_I are uniformly bounded on these origins. The exceptional origin measure is ≤1/M because the exact origin mean of \bar X_slow is one (also after heat). Drop that set in the original bounded integrals and in the approximation. Equations (1) and the uniform coefficients therefore give
    P_t Z(U)
       = sum_I γ_{N,I}∫_{\bar X_slow≤M}
             W_I F_slow H_I overline(H_T) dz
            + O(1/M+sqrt(M/H+H^{-4})).                       (4)
This removes stochastic fluctuations of the full soft sublinear trace-log band at once, not only a fixed finite prefix. It makes no claim that unweighted high-log means are bounded.

Moreover the derivative estimates and bounded shifts imply, pointwise,
    \bar X_{H+v,s_j}=(1+O(H^{-1}))\bar X_{H,s_0}
for the fixed radial ranges v∈[h_j,H_j]. Hence on good origins
    F_slow=exp[−D(\bar X_slow−1)] (1+O(M/H))
as a RELATIVE error. Since the compensated products F_slow H_I overline(H_T) are bounded there, replacing F_slow in (4) by that simpler factor costs O(M/H). Taking M=H^{1/3} yields a total uniform O(H^{-1/3}) error for H→∞, N≥H, at all bounded microscopic heat times, including mixtures:
    P_t Z(U)
      = sum_I γ_{N,I}∫_{\bar X_slow≤ H^{1/3}}
             W_I exp[−D(\bar X_slow−1)] H_I overline(H_T) dz
             + O(H^{-1/3}).                                  (5)
If one instead bounds approximated compensated means by disk projection, it fixes the true bounded means and cannot increase the error; the explicit conditional good-origin representation above already suffices. The exact determinant scalar is retained in H_I, no extra random scalar or coupling is inserted.

## 4. Broad slow density has asymptotically unchanged marginal law under bounded microscopic heat

This auxiliary fact sharpens the interpretation of the common factor. It does NOT say the same individual origin has unchanged slow density, nor does it remove correlations with the high-log means.

For a fixed height H≤N, H→∞, fix D>0 and let F_H(U)=E_origin exp(−D X_{H,s_0}(U,z)). Let G=L_N/N, the generator in b with normalized group time t=b/N. Exact determinant-log split/join gives
    G log D_U(e^{-H/N+i s_0/N}z)=(C_H²−1)/8,
    G C_H=(1/2) C_H ∂_H C_H.
Indeed log determinant =−sum p_m w^m/m, use the exact finite trace generator in the frame's native prefix section and Herglotz C=1+2 sum p_m w^m/N; differentiate in H using ∂_H log D=(C−1)/2. In unfolded origin x (z=e^{2π i x/N}), ∂_H C=(i/(2π))∂_x C, hence
    G X_H=(1/2) X_H ∂_H X_H−Y_H ∂_x X_H/(4π).
In G F_H, damping controls the first term by C_D/H (|∂_H X|≤X/H, X²e^{-DX}≤C_D). Integrate the second term against e^{-DX} by parts on the period, moving ∂_x onto Y_H. Since ∂_x Y_H=−2π∂_H X_H, its integral is also bounded by C_D/H. The quadratic chain-rule term is bounded by C_D/H³ because Γ_G(X_H)=||∇_scaled X_H||²/2≤C X_H/H³ by (2). All derivatives are smooth even at multiplicities. Thus ||G F_H||∞≤C_D/H and
    |P_t F_H−F_H|≤C_{D,b_1}/H.                              (6)

The heat Poincaré inequality from the same gradient contraction gives
    Var_heat(X_H)≤C b_1 E_heat X_H/H³
at each root (variance identity, or linearize the entropy proof). Average over roots, using exact mean one, and Cauchy–Schwarz to obtain
    |E_origin exp(−D P_t X_H)−P_t F_H|≤C H^{-3/2}.
Together with (6),
    |E_origin exp(−D \bar X_slow)−E_origin exp(−D X_{H,s_0}(U))|
          ≤C_{D,b_1}/H.                                     (7)
Thus along ANY diverging H≤N the two marginal laws have the same subsequential limits, by tightness (positive fields of mean one) and Laplace uniqueness; in particular concentration at one holds for one iff the other. If concentration at one holds, mean one and positivity imply convergence also in L¹. No such concentration is claimed on all native slow scales.

## 5. Exactly what the existing native estimates do and do not provide

The literal native all-odd arc discrepancy D_N≤C/log N implies sup_origin|X_H−1|≤C D_N N/H by integration by parts of the normalized empirical measure against the circle Poisson kernel (its total variation is O(N/H)). Therefore the slow factor may be dropped unconditionally on H≫N/log N, and the heat-mean field has the same concentration by (7). This is only an extremely broad mesoscopic scale; the full separation (5) permits every H→∞, H≤N. One can sharpen the rate there using the actual TRACE-113 log prefix: take K=floor(c log N) so sum_{m≤K}|p_m/N|²=O(N^{-η}) for some η>0. The shifted positive Fejér block bound in `native_subheisenberg_log_trace_cap_and_soft_energy_compactness.md` then bounds the normalized squared-trace mass of every K-block by a fixed constant. Hence
    E|X_H−1|² ≤ C N^{-η}+C exp(−2HK/N)/(1−exp(−2HK/N)),
a quantitative exponential improvement when H log N/N→∞, but not a new scale of concentration. The maintained TRACE-1599 `native_flat_clark_first_return_survival.md` already proves the equivalence of fixed-then-large-window relative L¹ density condition (D) to the positive flat Clark first-return infrared criterion and obtains ONLY the actual logarithmic first-return bound. The present heat slow-factor result does not supply the missing native return estimate at a positive Heisenberg fraction.

If the previously identified but **unproved** native fixed-fraction logarithmic prefix cap
    (1/N)sum_{m≤εN}|p_m|²/m=O(1)
at one ε>0 were available, it would imply E_origin|X_H−1|²=O(1/H) for every H→∞ (H≤N). Indeed low frequencies are bounded by the cap times max_{u>0} u exp(−2Hu)=1/(2eH), while the higher frequencies are dominated by the shifted Fejér block bound of `native_subheisenberg_log_trace_cap_and_soft_energy_compactness.md`, whose normalized block mass is O(1) under this cap, with geometric exp(−cH) tails. This conditional estimate and (7) would remove the slow density factor at all diverging widths. Neither the cap nor this conclusion is known for the actual map. The established native double-log mesoscopic echoes concern absolute fluctuation, not normalized density; their trace amplitudes divided by N vanish on the stated scales and do not settle the present issue.

Here is a precise non-native guard against deducing slow-density concentration from the known kind of short-prefix and macroscopic discrepancy alone. Choose odd N=M r with M,r→∞, M≫log N; take an evenly spaced M-gon repeated r times. Its normalized arc discrepancy ≤1/M, and p_m=0 for 1≤m<M. Direct Fourier summation at width H gives X_H=P_{exp(−H/r)} of one uniform phase, the ordinary circle Poisson kernel: p_{jM}=N. At H/r→c∈(0,∞) its law is a nonconstant positive random variable of mean one, and at H/r→0 it tends to zero in probability, not one. These are allowed sublinear diverging widths H=o(N). A simple version replaces each repeated point by r distinct shifts inside a microscopic width η_N→0, taking identical shifts in all M cells. The same vanished prefix is exact by periodicity; discrepancy is at most 2/M; uniform slow-density error tends to zero because the Poisson kernel's relative log derivative is O(1/H) in unfolded x (or use expected L¹ translation error). A deterministic global rotation enforces any chosen determinant without affecting these facts or common-origin law. The guard can be made stronger using the maintained exact surgery theorem `exact_low_trace_surgery_and_sharp_discriminant_energy_indistinguishability.md` Eq. (1): start with the simple period-identical cluster list (choose M≫log N, e.g. M=r along odd squares), rotate to the native determinant, then fit the actual native complex traces p_m(U_N) simultaneously for 1≤m≤K=floor(c log N). The starting powers vanish to 2K; the theorem's A=1 and B≤C a_*^K by TRACE-113, so its H^3(1+A+B)/N guard holds for sufficiently small c, and the resulting orientation-preserving circle diffeomorphism has derivative distortion ε=O(K² a_*^K/N)=o(1/log N), preserving determinant and simplicity. This does not destroy any broad-density conclusion. For every H≤N, couple roots by α' = Φ(α), whose law has density 1+O(ε) against uniform. The shortest circle distances change by multiplicative 1+O(ε) since Φ and its inverse are uniformly bi-Lipschitz with these near-one constants. The exact circle Poisson kernel satisfies |d ∂_d log P_{N,H}(d)|≤C on 0<d≤N/2, directly from the sine/cosh formula, so the resulting slow fields satisfy X'_H(Φ(α))=(1+O(ε))X_H(α), hence their L¹ difference ≤C ε by mean one. The new macro discrepancy is at most the old plus O(ε) by the same near-one arc-length distortion. Thus comparison lists can meet the EXACT known native logarithmic traces and determinant, plus the same macro discrepancy bound, yet have nonconstant slow-density limits. This is still NOT the fixed physical map or a spectral counterexample to its true law; it proves the precise insufficiency of these actual known short data for the arbitrary slow-density step. The central-band signed native ratio matching, and hence BGS, remain open.
