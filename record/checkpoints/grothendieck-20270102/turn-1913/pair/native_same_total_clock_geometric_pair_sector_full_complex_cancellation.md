# Full complex cancellation of the same-geometric pair sector in the actual two-target distinct cubic representation

Keep 6049ff4c, afbfb375, c9b1672b and cecf2e24, including the actual literal W6 coefficients, moving analytic ball g with all fixed-order derivatives polylogarithmic, r=δ_N/20, and proportional m,n,M=m+n. Consider the exact two-target same-M-clock representation (1) of 6049ff4c. Its sector

    C^diag_{m,n}=Σ_{Z,W∈Fix F^M: Z~W} β_M(Z)overline{β_M(W)}
                                                    A_m(Z) B_m(W)

is defined by equality of the actual geometric M-orbits, not by equality of their rootings. Here W is primitive via B_m, hence Z is primitive in this sector as well. We prove uniformly

    |C^diag_{m,n}| ≤ C M [ exp(−c r² log N/G) + N^−c0 ],       (1)

with constants c,c0>0 and G=ceil(C(1+log(1/r))) as in 6049ff4c. Thus its entire complex value, not just imaginary part, is negligible in the normalized N^−3 bounded proportional-clock cubic. This is the complete same-geometric pair sector after joining the actual localized original source roots; no particular target rooting, seam witness or offset a,b is required. It does not assert that every original triple whose target orbit is a join at *some other* cut belongs to this sector in the localized representation. The distinct joined-M-orbit pair remains open.

## 1. Remove all target history factors on the geometric pair sector by a positive cyclic telescope

Since W is primitive and Z~W, the M target rootings are exactly F^j Z, 0≤j<M. The original signed phases cancel by true cyclic invariance. Without the hard patch, afbfb375's target first-entry formula is a rerooting identity on each individual geometric orbit:

    Σ_{j<M} B_m(F^j Z)
      = Σ_{j<M} (1−B_0(F^j Z))(1−B_m^forward(F^j Z)).

Indeed expand independent a,b before rerooting the target and use the exact cyclic permutation of its M points. Restoring the hard support costs pointwise at most C M ℓ² E_N, since each excluded term contains at least one exterior g≤E_N. Therefore

    0≤ M−Σ_{j<M} B_m(F^j Z)
       ≤Σ_{j<M} [B_0(F^j Z)+B_m^forward(F^j Z)] + C M ℓ² E_N.

The positive squared-root measure ν_M is cyclically invariant, and the actual positive no-hit estimate of 7e21bfee/3480e014 bounds both forward-window integrals by O_D(N^-D). The source mark obeys |A_m|≤Cℓ² pointwise by bounded inverse K. Thus replacing the target geometric-rooting sum by M in C^diag costs O_D(N^-D), uniformly by choosing a larger exponent in the positive estimate. No arbitrary signed history weight is removed by unsigned half-density mass.

The exact inverse join formula then yields

    C^diag_{m,n}
     = M Σ_{x,y admitted primitive distinct; joined primitive}
            |β_m(x)β_n(y)|² overline{K_m(Z)} L(x)L(y)
           1_{source hard patches}
       + O_D(N^-D).                                          (2)

The phase is the true four-corner join phase (complex conjugate) with the actual half-density ratio. This uses |β_M|² K_m^-1 = |β_mβ_n|² overline K_m, exactly.

## 2. Positive short-history truncation controls the full complex error

Let j_0=floor(ε log N) with a fixed sufficiently small ε>0 chosen below, and L^{short}=Σ_{a<j_0}h_a. For d proportional, exact cyclic survival telescope gives

    ∫L dν_d ≤∫1 dν_d≤C,
    ∫(L−L^{short})dν_d = ∫(B_{j_0}^+−B_ℓ^+) dν_d
                        ≤ C exp(−c j_0 r²/G)+O_D(N^-D).

The last estimate is the positive cylinder-hitting bound (4) of 6049ff4c and norm-uniform periodic transfer, not signed FUP. All factors are positive and K is bounded. Telescoping the product L(x)L(y) in (2) against independent positive ν_m⊗ν_n therefore costs at most C M exp(−c j_0 r²/G)+O_D(N^-D). We are free to remove long histories this way only because the exact geometric pair has already converted amplitudes into positive squared independent source weights. This argument would not pay a long-history truncation in the distinct signed pair.

The exceptional imprimitive source roots, equal geometric source pair, and imprimitive joined shadow have arbitrarily small positive cut-pair mass by cecf2e24 §2. Multiplying by the bounded K and L^{short}≤j_0 only costs polylog. Hence in (2) after truncation all source exceptional restrictions may be dropped with O_D(N^-D) additive error. Source hard patches can be replaced by fixed-shape smooth local cutoffs equal one on radius9r and supported in a slightly larger ball, since L^{short} outside radius9r is at most j_0 E_N; its small positive integral pays that replacement. Choose a uniformly bounded chart atlas and one larger chart containing each moving center with fixed margin, as in cecf2e24.

In this local chart, K_m(Z)=r_N(x,y)(1+O(N^-1)), where r_N is the true isolated four-corner ratio in cecf2e24 §1. The error in (2) after dividing by M is O(N^-1) because each ∫L^{short}≤C. The literal positive weights differ from ordinary stability weights multiplicatively by 1+O(N^-1) at proportional clocks, giving the same error. Norm-uniform positive periodic equidistribution in the two independent source roots transfers the resulting test to normalized physical area² with exponentially small error: its fixed Hölder norm is polynomial in N (including N-dependent phase), since all fixed-order g derivatives are polylog and the j_0 history growth is at most exp(Cj_0). Thus it remains to bound the actual oscillatory integral

    I_N = ∫∫ a_N(x,y) exp(2π i N j(x,y)) dμ(x)dμ(y),

where a_N is the real half-density ratio times truncated source history cutoffs (the bounded unitary feedback factor can be retained or dropped with O(N^-1) positive error); |a_N|≤C j_0². In fixed leaf coordinates, including the physical area densities, its C^α norm is bounded by N^{C_1 ε+o(1)} for some fixed α>0 and C_1. Indeed the fixed map and chart are uniformly Hölder, each of the O(j_0) one-step factors is bounded by one and has fixed derivative norm polylog, and composing through ≤j_0 true iterates costs at most exp(Cj_0). The fixed four-corner amplitude is Hölder by its density formula. This uses no long positive-history derivative bound.

## 3. Uniform elementary nonstationary phase in one leaf coordinate

Use the local product chart x=(u_1,s_1), y=(u_2,s_2) with positive C^α area density ρ bounded above/below. The oriented physical rectangle area has the exact coordinate formula up to a common orientation sign

    j(x,y)=∫_{u_1}^{u_2} ∫_{s_1}^{s_2} ρ(u,s) ds du.

In particular for fixed u_1,s_1,s_2, |∂_{u_2}j|≥c |s_2−s_1|. The thin region |s_2−s_1|≤N^-γ has product-coordinate measure ≤C N^-γ, and contributes at most C j_0² N^-γ. On its complement the one-dimensional change v=j(u_2) on the chart interval is strictly monotone, its inverse Lipschitz bound is CN^γ, and the reciprocal derivative has C^α in u_2 norm ≤C N^{2γ}, by the fixed Hölder density and the lower derivative bound. Thus the transformed amplitude in v has C^α norm ≤N^{C_1 ε+(2+α)γ+o(1)}, on a bounded interval. A bounded interval's Fourier integral at frequency N is bounded by C N^-α times its C^α norm (including its sup): extend by zero, take a translation by 1/(2N), bound the interior translation difference by Hölder and the two end intervals by O(N^-1); no smooth endpoints are needed. This is uniform in the three fixed coordinates, and their domain is uniformly bounded. Choose fixed γ>0 and then ε>0 with C_1 ε+(2+α)γ<α/2. It follows that

    |I_N| ≤ C j_0² N^-γ + N^-α/2+o(1) ≤ C N^-c0

for a fixed c0>0. The sign of the physical area phase is irrelevant to this estimate; no reflection symmetry or independent phase averaging is assumed.

Combining this estimate with (2) and the positive short-history truncation proves (1), reducing c or c0 if necessary. Since the explicit moving hole scales satisfy r^-2 G=(log N)^{o(1)}, the first error tends to zero, uniformly in the chosen center and clocks.

There are O(N²) proportional clock pairs and M=O(N); hence N^-3 aggregation with bounded radial weights gives o(1) for the *whole complex same-geometric pair sector* of the actual full distinct cubic after the exact source join. This is stronger than the previously selected direct seam-witness deletion and the symmetric four-corner imaginary identity: here no invariant four-corner weight is required, the true first-entry histories are retained and controlled after the exact geometric pairing, and every target root of the resulting join is included. It gives no estimate of the remaining off-diagonal M-orbit pair, for which the source and target amplitudes do not become positive squared weights, and where the short positive-history truncation is unjustified. Native full cubic and J2 remain open.
