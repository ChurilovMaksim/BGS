# The exact three-port cold canonical calibration threshold at the literal 32nd level

At the original zero-character fixed-coupling N=41^32, τ=10^(−80), every rank ≤2 port perturbation W gives V_N(WU_N)>5.38, but three genuine prescribed-after-measurement rays admit a continuous rank ≤3 path attaining both the finite CUE expectation v_N and 8/3. Together with 747c1bde and 4c8c9489, the minimum is **exactly three separately at every one of the first thirty-two native dimensions**. The all-ports lower bound is the one already proved in 747c1bde; the new part is the true rank-three upper at this last dimension. The construction below does not predict the optimum at level 33 or give a cofinal statement at fixed τ. These adaptive rays need not be the three bare-coordinate rays used through 24.

## 1. Imported native budgets, all on the same true gauge/matching

Put D=N/T=41/5, T=5·41^31. The complete finite physical comparison in native_finite_raw_two_sided_through32.md §1 produces matched signed displacements from each bare tooth to the actual eigenpoint. Write them in **unfolded turns** as u_i+v_i: the first leg from the dynamical/bridge/short comparison has mean absolute value U≤D E/4; the static commuting zero-mode shift has RMS G≤D γ/(2π). Here E is the full normalized nuclear one-step numerator and γ the normalized HS zero-mode cap, not a rescaled time. The native_finite_transport_refinement_through32.md mathematical input and its recorded level-32 rational and Arb outputs give
    E<.00001489,       γ<.000582,      U<.00003053,       G<.000761 .       (1)
For direct numeric replay the source is record/audits/editorial_review_cycle35_20261228/native_finite/outputs/arb256.json, levels[n=32], E_upper_e24=14886454160025198446, gamma_upper_e24=581502883688904583704 (divide by 10^24; the guard inequalities (1) are deliberately looser). The two numeric bounds on E and γ suffice to recover U,G using π>3.14; the legs are the same signed native matching, not independently rotated spectra.

At k=11,…,14 write q_k for the normalized complex original trace of U_N^(kT) after removing the common bare phase. Then
    |q_k−1|<.00025 .                                                       (2)
Indeed the one-step nuclear comparison to the full commuting static operator of that same source costs kE. Expand its exact exp(ikF_0): the normalized trace remainder is ≤k²γ²/2. In its linear term the TsA_0 component has zero trace (the centered primitive Weyl marks); the remaining component costs at most kY_s, Y_s=180s²T/√L, L=10^24, s=N·10^(−80). At this level Y_s<10^(−12) by direct rational substitution. Thus (2) bounds the actual COMPLEX difference, not just 1−|q_k|. The subsequent maintained native_finite_raw_mixed_upper_through32.md certifies the complete unmarked V_N(U_N)<21.864332 at this N. The four nonnegative terms have total ≥S(1−.00025)², S=35648/1681. Consequently the entire complementary set of clocks, without exclusions, has squared amplitude <.670.

Select the three nearest of eight designated true partners at each fundamental tooth as in 4c8c9489, now with cutoff b=3/20 in unfolded units. At each good tooth individually replace its true selected labels α=q_j+d by β=q_j+D/25; leave all labels on every bad tooth unchanged. Since b<D/25<D−b and the teeth are D-separated, this is strictly interlacing in each selected good row. The three orthogonal genuine unit-ray realizations and continuous path are exactly the elementary determinant/residue construction of 4c8c9489. The next bounds show there are good teeth and control every Fourier coordinate of these replacements.

## 2. Capped RMS and weighted carrier centering

Use d_i for a shortest signed actual displacement, |d_i|≤|u_i|+|v_i|. For s_i=min(|d_i|,b), s_i²≤b|u_i|+s_i|v_i|. If X² denotes the mean of s_i², Cauchy and (1) give
    X≤[G+√(G²+4bU)]/2 < .00256 .
Since s_i² is nondecreasing in |d_i|, the sum of its three nearest values among eight is at most 3/8 the sum of all eight. If B is the number of bad teeth, at least six capped values there equal b². Hence
    (3T)^(−1)Σ_good rows d² ≤ D X²/8,       B/T≤D X²/(6b²)<.000399 .     (3)
The selected good-row mean absolute errors, normalized over ALL 3T slots, are also ≤D(U+G)/8, using the same ordered observation for |d|.

For x∈[0,1] and integer j define t=(j+x)/D. The exact weighted alias bounds
    S0=max_x Σ_j w(t)<24.5,      S2=max_x Σ_j (2πt)²w(t)<2180
follow by evaluating the finite sums at rational breakpoints x=0,1/4,3/10,7/20,1, using π<22/7. Between them both sums are convex: w is a convex quadratic on each half, and t²w(t) is also convex on each open half since on the descending one its second derivative is 512(t²−4t a+a²)>0 with a=7/4−t≤1/4, t≥3/2. The outer zero extensions are harmless. These are actual alias sums of the specified weight, not the height 16 multiplied by the number of all clocks.

The good-label displacement error is the Fourier change from the original three full teeth with site displacements d on good teeth and zero on bad teeth. Let h=3T/N. At each interpolation parameter s∈[0,1] differentiate the shift q_j+s d_j. Write m/N=3/2+(m/N−3/2) BEFORE expanding its oscillatory factor:
    exp(2πi m s d_j/N)=exp(3πi s d_j) Σ_{a≥0}(2πi(m/N−3/2)s d_j)^a/a! .
The first factor has modulus one and sits INSIDE every site coefficient; the residual band has |m/N−3/2|≤1/4. The derivative still uses the FULL factor 2πim/N. Parseval for each length-T DFT with the weighted alias sum S2 bounds the norm of the differentiated row by (T/N)√S2 exp(πb/2) times its site RMS d. Indeed at order a the site coefficient magnitude is |d_j|^(a+1)≤b^a|d_j| and the sum over each residue class of Fourier frequencies is bounded by S2. Integrate s, sum the three rows by Cauchy and (3). The full good correction norm is at most
    h√S2 exp(πb/2) √(D/8) X <.057 .
For the bad teeth not shifted in reality but present in the ideal full three-clock replacement, the old indicator of B teeth and its rigid shift both have norm controlled by √S0 times the indicator RMS. Thus the full missing correction norm is
    2h√S0 √(B/T)<.073 .
Together these bounds control the correction relative to the ideal three-track difference for every frequency, including the complete off-resonant set. In particular its off-resonant norm is <.130, and after the genuine perturbation that off-resonant energy is at most (√.670+.130)². The ideal complete rigid correction itself has zero off-resonant part.

## 3. Use a first moment, not a second, on just the four resonances

At m=kT the absolute error of the true normalized trace relative to the ideal bare-twisted amplitude (common phase removed) is bounded by
    .00025+h[(7π/2)D(U+G)/8+2B/T] .
The first term is the original actual-to-bare complex error (2); near selected labels pay |exp(2πi m d/N)−1|≤(7π/2)|d|, and omitted complete moves cost at most 2 each. Multiplying by √S bounds the weighted norm on the four resonances by <.018. Their ideal squared norm is <1.681, as proved exactly for η=exp(2πi/25) in 747c1bde. These four terms and the ENTIRE complement are disjoint squared coordinates. It follows that
    V_N(WU_N) < (√1.681+.018)²+(√.670+.130)² <2.632 < v_N,8/3 .
Using the global norm error twice in place of the sharper four-resonance estimate would not prove this result. The starting V_N(U_N)>8/3 and the all-orientation lower bound through rank two were already obtained from four actual return clocks. The intermediate-value argument on the three fixed genuine rays finishes the proof for this last native level.
