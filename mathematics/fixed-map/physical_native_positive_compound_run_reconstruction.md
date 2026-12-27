# Reconstructed positive compound-run inputs for TRACE-658

This is a replacement for the unavailable historical Q, not a recovered copy of it. Use the actual geometry and conventions of TRACE-644 sections 1–4 (N), TRACE-650 sections F2–F3 (F), the analytic run/stopping file (H), and the critical, square-root, and global-gap companions C,D,G. The repair below supplies the precise positive and angular ingredients needed by C,D,P and removes the reliance on Q6. It does not prove a signed relative asymptotic on the smaller independent-phase scale.

## 1. Actual positive volume and angle law

Fix R>0, let δ=R/sqrt(N), and use exactly the unit adapted invariant frames e^u_a,e^s_a, area Jacobian c_a>0, inverse expansion q_a>1, and A_a=2πc_a of N §4. All have uniform fixed positive bounds. For z=2,3, in the cyclic order of a permutation cycle write w_z=a and w_i=a+δ(u_i e^u_a+v_i e^s_a), with u_z=v_z=0. Define

$$
D_z(q)=\{1<\max_i|u_{i+1}-u_i|\le q,\quad
                 \max_i|v_{i+1}-v_i|\le1\},
\qquad Q_z=\sum_i u_{i+1}(v_{i+1}-v_i).
$$

This is the same terminal local cell as N11. The N §4 endpoint calculation uses the incoming last matched date at −1, outgoing first matched at zero, and first extra incoming date at zero, with errors O(δ²) in physical distance, hence O(δ) in the scaled coordinates. Replacing 1/sqrt N by R/sqrt N changes only the fixed constants. The local affine polygon phase is −A_a R² Q_z modulo 2π, with error O_R(N^-1/2), by N12's exact prequantum convention and ribbon argument. In particular no cancellation of non-opposite triple chords is used.

Define the positive constants and probability measures by

$$
V_z=R^{2(z-1)}\int c_a^{z-1}\operatorname{vol}D_z(q_a)\,da,
\quad
\nu_z=\frac{R^{2(z-1)}}{V_z}\int c_a^{z-1}
       (u,v\mapsto -A_aR^2Q_z\bmod2\pi)_*
                      (\mathbf1_{D_z(q_a)}du\,dv)\,da.
$$

Both are actual physical chart integrals. Explicitly D2 has volume 4(q−1). The set max(|u1|,|u2|,|u1−u2|)≤q is a hexagon of area 3q² (subtract the two triangles of total area q² from the square of area4q²); the stable hexagon has area3. Thus
$$
V_2=4R^2\int c_a(q_a-1)\,da>0,\qquad
V_3=9R^4\int c_a^2(q_a^2-1)\,da>0 .
$$
In independent physical area draws on z marked positions, the Jacobian c_a^(z−1)δ^(2(z−1)) is exact for these affine coordinates; all hard cell walls obey O(δ) scaled volume collars uniformly in a because there are only finitely many nonconstant affine differences. Hence the true local cell bracket/hit and terminal tests have mass N^(-(z−1))V_z(1+O_R(N^-1/2)). For the upper bound alone, this follows from enlarged cells. It applies to untouched cycles in a mixed layout having ≥100J-long strings adjacent to their cuts irrespective of any short-string behavior elsewhere: N's local shadow comparison applies on both long adjacent sides of each such join and supplies precisely these necessary enlarged endpoint tests. The probability loss from enlarging all untouched dimer/triple cells is at most the product of 1+O(N^-1/2) factors, not C raised to the total unaffected cycle number. This gives Q3's needed upper and exact cell masses. Larger untouched cycles need only the tree upper bound C^z N^(-(z−1)), as in N6.

The dimer angle law has bounded density on the circle. Conditional on (a,u), its v variable is uniform on [-1,1], and Q_2=uv with |u|>1, A_a R² uniformly bounded away from zero for fixed R. Its wrapped linear image has bounded density (the number of wraps is bounded by a constant depending on R); no atoms. For n≠0, its Fourier coefficient is the mixture of sinc(n A_a R²u), has absolute value strictly <1, and ≤C_R/|n|. Thus r_R=sup_{n≠0}|hatν_2(n)|<1, and Σ_{n≠0}|hatν_2(n)|²<∞. For p≥2, the convolution of p dimers and any q triples differs from normalized Haar in uniform density by at most r_R^(p−2) Σ|hatν_2|². This needs only that ν_3 is a probability measure. In fact ν_3 also has bounded density: on its u-shell at least one of |u1−u2|,|u2| is ≥1/2, and in the corresponding v-coordinate the phase is affine of slope bounded away from zero on a uniformly bounded interval; conditional slice integration gives the same bounded pushforward bound. This supplies the angular mixing of Q5 without assuming a pointwise nonzero signed coefficient.

## 2. Growing separated dimers/triples: relative mass and angle coupling

Take J=ceil(A log m), A sufficiently large. For a fixed all-long layout (all gaps ≥100J, or ≥101J when originally constructing one), with p dimers and q triples, k=2p+3q, k≤sqrt(m)/(log m)^5, let
$$
M_{p,q}= (V_2/N)^p(V_3/N^2)^q.
$$
We use one relative cyclic Gibbs comparison (G §3 of N, the area potential), on all centered radius-J words at cuts. It costs relative 1+O(m^-10), independent of the individual tiny cylinder masses; there is one absolute boundary error O(e^-cm). With A large, cylinder representative variations in the affine scaled test/phase variables are O(m^-10). On every independent cycle the local cell indicators can be bracketed by the enlarged/shrunken versions of §1; their masses relative to the fixed V_z are 1+O_R(δ+m^-10). The successive product therefore lies between exp(±C_R kδ) times M_{p,q}. The wall union bound likewise loses only O_R(kδ+m^-10) times the exact full product, since unaffected cycles keep their V_z, not an arbitrary C^z bound. This is the needed improvement over N13's absolute signed-magnitude estimate, which was intentionally used only at logarithmic ranks.

N §4's local phase/shadow/action proof has a uniformly bounded number (two or three) of marks in each cycle, separated long collars at each individual join, and exponential tail estimates per join. Its total error is therefore bounded by O_R(kδ) on the full all-long profile: local polygon area error O_R(δ³) per join times N, finite-to-isolated errors polynomial in m,N times 5^-J, actual scalar feedback difference O(k log m/N + m^-10), and relative modulus error O(kδ+N^-1) by the sum of cone tails on each string and source potential comparison. Since kδ=o(1), every one of these is a relative-to-positive error uniformly in the allowed range, after choosing A once. In particular the positive modulus ratio is 1+O_R(kδ) and the circular discrepancy from the sum of local phases is ≤C_R kδ. To couple distributions use the same independent cylinder tuple comparison, then the interior conditional area laws: discard only the wall/atom mismatch positive mass O_R(kδ+m^-10), and normalize; this produces the product of the actual ν_z phase variables up to that total mass and the stated deterministic circular perturbation. The independent product angle has uniformly bounded density whenever p≥1 (by the dimer density and convolution with probabilities); thus an arc enlarged by the perturbation changes its measure by O_R(kδ). This argument is uniform over all types with p≥1; for the angular conclusions p tends to infinity in probability, so the other types may be discarded.

The good-source estimate in N9 improves in exactly the same manner. Every bad comparison of J consecutive dates gives two distinct midpoint dates within C5^(-J/2). Enclose them by the two words or their short merge as in N §3, deleting only affected cut cycles (at most two because cut gaps≥100J). The bad test has stationary area mass O(5^-J), by true nonzero-lag displacement density in the merged case and independent area in the separated case. On all unaffected cycles use enlarged local cells of §1 under the same relative cyclic Gibbs comparison; their product bound is exp(O(kδ)) times their exact product masses. The at most two deleted cycles lose at most C_R N^4 relative to M_{p,q}. Summing O(m²) midpoint date pairs costs relative O_R(m^6 5^-J exp(O(kδ)))+absolute O(m²e^-cm). Increase A to make this O(m^-10). This preserves exact leading constants regardless of how slowly or quickly k grows. Summing exponentially small absolute errors over all schedules is harmless for k≤sqrt m/log^5 m, because number of schedules exp(O(k log m))=exp(o(m)). Even relative to an individual ideal profile its mass is exp(−O(k log m)), hence the aggregate absolute error is exponentially small on all its polynomially rare residue scales.

Canonical terminal uniqueness and minimality have a direct proof from N §3 and do not require k≤c log m. On a good source a long-run description has distinct adjacent source offsets at each join. If any competing alignment has no join within J of an original join, its single source offset in that 2J interval must agree with both adjacent original offsets by self-goodness (compare J matched consecutive dates on each side, using common target); contradiction. The disjoint join neighborhoods imply ≥k competitor joins. If exactly k, exactly one per neighborhood, hence long gaps, and the same source offsets on the intervening common interiors. Corresponding join slides have common value on each π-cycle as in N §3. If both descriptions terminal, a nonzero slide contradicts the missing first extra incoming date in the earlier terminal description. Thus a terminal all-long good description forces b(E)=k, and is unique among terminal rank-k descriptions; an arbitrary competitor of equal rank need not be terminal. Every actual minimal alignment can be made terminal **if its gaps ≥101J** by the cycle-common forward extension <J given in N; shifted gaps≥100J. Minimal schedules having smaller original gaps are covered by the exceptional short-layout upper count, not discarded by this construction. In C and D upper estimates on ORIGINAL minimal schedules use a short gap <101J instead of <100J; the forest counting and stopped-expansion estimates use only a fixed O(J) cutoff and are unchanged after enlarging the constants. The canonical terminal lower threshold stays ≥100J. Thus the gap band [100J,101J) is included in the exceptional bound and never dropped. The good source is primitive, and target cannot be a rotation of it from the distinct source offsets on long arcs. For a fixed schedule the map x↦y is injective by reversed expansivity, so imprimitive target cost O(m λ^(m/2)5^-m) per schedule as in N §3. All these absolute errors remain negligible. The fraction of layouts with ≥1 short gap is O(k²J/m) by the cyclic composition bound, so the separated connected cycle-profile contribution is M_{p,q} times its exact combinatorial count with relative error O_R(kδ+k²J/m+m^-10); the profile angle coupling has the same error for p≥1. This supplies Q4 as used by C5/D8/P3.

## 3. Replace Q6 in D2, including arbitrarily slowly growing rare-residue ranks

For small growing k≤m^(1/20), D2's original forest bound on a touched component with B labels, t internal short successor edges, n=B−t, p_C original permutation cycles, and repeat flag u is
$$
W_f\le (CJ)^t C^B (k/m)^{B/2}t!\,m^{1-u}/p_C! .
$$
It follows directly from C2/C3/N6's connected layout/product forest estimates, using the **exact** unaffected dimer/triple upper masses supplied in §1. (The connected-cycle completion bound C2 gives one global 1/k, not one factor per component.) The total of untouched z≥4 cycle bases is O(k²/m); detached dimers and triples retain the exact factors of D2. It suffices to handle λ_k≤1, since small-rank λ_k=O(k^(3/2)/sqrt m)→0. Let h≡−k mod4, 0≤h≤3. The total original number of cycles r satisfies r≡k mod2, so actual excess k−2r is nonnegative, congruent to h mod4 and ≥h.

The important strengthening is to allocate h units of excess to components subject to the **actual** budget
$$
e_C=B-2p_C\quad\text{(touched)},\qquad e_C=z-2\quad\text{(untouched z-cycle)}.
$$
These budgets are additive and sum exactly k−2r≥h. This is stronger than D7's coarser grade B−2+2u and is legitimate for every actual schedule before taking upper bounds. Allow every allocation (each exceptional component has at most four choices of allocated unit count), so none is omitted. The connected-count upper bound and product of component estimates are unaffected. A triple can receive at most one unit; summing over their choices costs at most (q+1)^3, whose factorial sum is bounded when λ_k≤1. Unaffected dimers have zero budget. A touched component's upper factor after division by λ_k^j, j≤min(h,e_C), is bounded by
$$
C^B (CJ)^t t!\,k^{(B-3j)/2}m^{1-u-(B-j)/2}.
$$
Ignore 1/p_C! only for this small-rank argument. Untouched exceptional z≥4 has same expression with t=0,u=0,B=z. If B≥3j, substitute k≤Cm^(1/3) (true in λ_k≤1 range): the remaining m exponent is 1-u-B/3, irrespective of j. For k≤m^(1/20), t!≤m^(B/20), and (CJ)^t C^B≤m^(B/100) eventually. If B≥4 the exponent ≤1-(1/3−.06)B is strictly negative with a fixed linear B margin (at B=4, ≤−.0933). If B=2 or3, a touched component has u=1; these also have fixed linear negative exponent. Untouched z≥4 is easier. Thus these factors are summable with total o(1).
If B<3j≤9, the sizes are fixed and the k exponent is ≤−1/2. For a touched component, using j≤B−2p_C gives
$$
1-u-(B-j)/2\le1-u-p_C\le-1 .
$$
Here p_C≥1 and p_C=1 forces u=1 by the repeat definition; otherwise p_C≥2. Thus even the fixed polylogarithmic short-layout factor is overwhelmed by m^-1, regardless of how slowly k→∞. For an untouched exceptional cycle, t=0, the m exponent≤0 and k^-1/2→0 suffices with fixed B. No J factor occurs. This is precisely the missing slow-k estimate: using only coarse grade could instead leave a suppression factor J^t/k^c which is not uniform along all growing k. Fixed choices of p_C,t,u and all allocation indices are absorbed in C^B, as in C3/D7. Summing all exceptional components, with at least one present, gives o(λ_k^h) relative to the common B_k normalization, using their geometric summable factors and the untouched triple factorial sum. Configurations with no exceptional components are separated dimers/triples with p even, q≡h mod4, and are evaluated by §2. This establishes the needed small-rank part of D1 directly without Q6. For k≥m^(1/20), D2–D8 already provide the forest/dense-component and rare residue estimates; the strengthened actual excess allocation can also be used there in D7 without weakening any bound.

For fixed finite ranks the same N6 bound gives a simple replacement for Q1: for fixed k, r≤(k−h)/2 by parity. For a fixed t,a,u, cyclic layout factor O_k(m^(k+1)(J/m)^t), N6 factor O_k(m^(-(k−t−a+u))), hence total O_k(m^(a-u+1)J^t). If t=0 this is O_k(m^(r+1)); if t>0 then r-a+u≥1, so J^t=m^o(1) is harmless. The absolute coding error is exponential for fixed k. Therefore U_k≤C_k m^(r_max+1) and
$$
 U_k (t_{\mathrm{fug}}\sqrt N/m)^k/m\le C_k N^{-h/2}t_{\mathrm{fug}}^k .
$$
The rank zero O(m) term comes from rotations, independent of R; ranks1,2 impossible. This is all Q1's finite-rank information used by P2/P3; no signed main term is needed.

## 4. Consequences and remaining proof verification

The reconstructed ingredients supply explicit V_z and ν_z, positive local mass/uniqueness/minimality/angle laws for growing separated profiles, fixed-rank rare residue bounds, and the small growing rank reduction that D2 delegated to Q6. The combinatorial C9 and actual P4 summation then follow exactly as in C,D,P, with no change to their leading constants and with the original allowed error O(N^-1/6) at compact t/N^(1/6): in the bulk k~N^(1/3), relative profile errors kδ=O(N^-1/6), k²J/m=o(N^-1/6), small touched component errors as in P3 and all higher cycles O(k²/m), and angle perturbation of the same order. The high rank gap G1 uses H/F stopping inputs plus D4–D6 and is independent of the exact missing Q masses, by G2's explicit replacement with forest weights. Its strict entropy proof and D3–D8 large-component coding require their own prior audit to stand; this reconstruction does not replace those arguments.

An independent hostile audit has verified §2 (relative localized positive wall and bad-source mass at growing k) and §3 (actual excess allocation versus connected completion), with the explicit threshold clarification above. No counterexample to the original stated TRACE658 has been shown. This file is a self-contained proposed repair of the identified missing Q interfaces using the cited tracked geometric/stopping proofs, not the unavailable original Q document.
