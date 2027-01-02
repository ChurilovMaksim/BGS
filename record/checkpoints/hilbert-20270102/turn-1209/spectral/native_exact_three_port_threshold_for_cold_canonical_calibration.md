# The literal first twenty-four native powers have exact coherent port threshold three for the cold canonical band

Let U_N=exp(i NτA_N)M_N be the literal zero-character matrix, τ=10^(-80), N=41^n, and let V_N(X)=Σ_m w(m/N)|Tr(X^m)/N|² for w(t)=(4−16|t−3/2|)_+². A port perturbation is an arbitrary unitary W with rank(W−I)≤r; the original closed matrix becomes WU_N. This includes every spectrum compatible with erasing an identified r-dimensional equal input/output port of a given U_N, but the port need not be fixed in the lower bounds.

* At every single literal level 1≤n≤32, **all** rank-one port perturbations obey V_N(WU_N)>11.85, and **all** rank-two ones obey V_N(WU_N)>5.38, including arbitrary deterministic choices after observing the physical matrix.
* At every literal level 1≤n≤24, three fixed, explicitly described bare-cycle ports and ONE tied boundary phase already give a continuous path from V_N(U_N)>8/3 to V_N(WU_N)<2.625. In particular the minimum rank budget permitting either exact V=8/3 or equality to the actual finite CUE expectation v_N is **exactly three**, separately at every one of those 24 dimensions. The endpoint phase is independent of n; the intervening equality phase is not asserted independent of n.
* Calibration of this one scalar does not imply local Sine statistics. These are finite statements for the specified fixed coupling, not a proof or counterexample for its asymptotic law. The comparator mechanism holds on a cofinal tower for sufficiently small vanishing kicks with N²|τ_N|→0, not for unbounded N with τ fixed.

## The uniform lower bound, including arbitrary adaptive ports

The inherited zero-character split dilation is, up to scalar, multiplication by λ on Z/NZ in a unitarily identified basis. Its order is T=5N/41, and its cycles at valuation j=0,…,n−1 consist of eight cycles of length T/41^j each, plus one singleton at zero. See maintained native_split_cartans_operator_partial_cancellation.md §1 and physical_native_41_n33_full_four_clock_form_factor.md §2 (TRACE-834). In particular M_N^T is scalar. For any W as above the linear span of the T bare iterates of ran(W−I) has dimension ≤rT and reduces M_N. Its complement is fixed by W (a unitary's difference from I is normal) and is M_N-invariant. Consequently for every m=kT,
    |tr_N((WM_N)^m)| ≥ 1−2rT/N .
The same observation holds for any unitarily conjugated bare M and without simplicity. All robust trace bounds hereafter are for moduli, not a particular eigenangle origin.

Align the eigenvectors of M to U_N using a least total circular eigenangle matching. Since the uniform finite empirical measures have equal atom masses, splitting a transport never betters the cheapest matching (finite doubly stochastic decomposition). Denote the resulting conjugate by M'. In unnormalized trace norm
    ||U_N−M'||_1/N ≤ 2π W1_turns(U_N,M_N).
Left multiplication by the same, possibly adaptive W preserves this norm. Telescoping powers shows that the normalized trace error at m=kT is at most 2π k T W1_turns. This conjugation is for the proof, not a requirement to physically prepare M' or a measured eigenbasis.

For n≤31, literal_native_cayley_spectral_flow_transport_through32.md (1) gives **unfolded** W1<.000039, so T W1_turns<(5/41).000039; for n=32, native_multicut_fixed_angular_transport_through32.md (TRACE-997) gives T W1_turns<.0000965. At k=11,…,14 the error is <.008492, using π<22/7. The four physical weights sum to 35648/1681. Keeping just those nonnegative summands gives, for 0≤r≤2,
    V_N(WU_N) > (35648/1681)(1−10r/41−.008492)² .
The stated lower bounds follow. The fixed-source raw enclosures of TRACE-834 and native_finite_raw_two_sided_through32.md concern W=I. Main native_rank_budget_transport.md (TRACE-1884) proves other finite local *count* obstructions through rank three at level 33, rather than a canonical-band calibration threshold. None of these prior conclusions is weakened.

## Three explicit full-length cycles with one tied boundary phase

Choose one coordinate vector on each of three distinct primitive dilation cycles of length T. Use their physical inverse images under the fixed bare split conjugacy as an orthonormal port. Write P for the projector on them and W_t=exp(2πitP/25), 0≤t≤1. On the bare dilation, W_1 multiplies each of the three chosen cyclic shifts by a single boundary phase η=exp(2πi/25). Each chosen complete set of T roots on the circle therefore shifts in angle by arg(η)/T; all other cycles remain unchanged. Let h=3T/N=15/41. At the four multiples m=kT in the band, the squared normalized trace of W_1 M_N is exactly |1−h+hη^k|². Apart from the irrelevant global bare scalar there is no replacement or smoothing of the other eigenangles. Since cos(π+u)≤−1+u²/2,
    Σ_{k=11}^{14} w(5k/41)|1−h+hη^k|²
    ≤ Σ_k w(5k/41)[(1−2h)²+h(1−h)((2k/25−1)22/7)²] <1.681 .

At times not divisible by T the three altered cycles contribute zero exactly, just as before the twist. For 5∤m only the singleton contributes, of normalized modulus 1/N. For 5|m not divisible by T there is a unique l=1,…,n−1 with m divisible by T/41^l and not by 41T/41^l. All cycles of depth ≥l and the singleton contribute with common phase, hence normalized modulus 41^(-l), by summing their dimensions. For any positive pitch b, a nonnegative unimodal compact function with height 16 obeys Σ_{q∈Z}w(qb)≤b^(-1)∫w+16 (remove one maximizer and compare the two monotone flanks to adjacent cells). Here ∫w=8/3. For n≥2 the entire nonmultiple contribution is thus at most
    (41/5)(8/3)Σ_{l≥1}41^(−l)+16Σ_{l≥1}41^(−2l)+(8/3)/1681+16/1681² <.558 .
For n=1 there are no l≥1 terms and the singleton bound (8/3)/41+16/41²<.075 suffices. Thus V_N(W_1 M_N)<2.239<1.5² uniformly. The elementary unimodal estimate also applies if the sample maximizer is immediately to one side of the mode: split cells towards the largest sampled value, using the minimum of the two endpoints on a straddling cell.

## Stability of the complete native tent, not just four chosen clocks

For the true path W_1 exp(i tNτ A_N)M_N, eigenphases can be matched to the starting bare twisted circles with displacement ≤N|τ| ||A_N|| in radians, by integrating eigenangle velocities of this fixed-norm Hermitian generator (analytic branches through coincident eigenvalues). The original finite Weyl expansion gives ||A_N||≤1.58<1.6: the Fourier coefficient l¹ costs in the displayed literal symbol of TRACE-834 §1 are at most 1, .4, .04, .04 and .1, each quantized Fourier Weyl having norm one. The bound is therefore valid in arbitrary port orientation. In unfolded turns the maximal displacement satisfies ε≤1.6|τ|N²/(2π)<.00067 for n≤24 (use π>3.14). A trivial independent pointwise bound on each trace would *not* suffice to sum the full band in high dimension.

For one arbitrary length-L starting clock (one of the cycles, originally or rigidly shifted), with unfolded displacements d_j of modulus ≤ε, expand each changed mode into powers (2πim d_j/N)^a/a!, a≥1. The length-L discrete Fourier sum of d_j^a has squared ℓ² over one period equal to LΣ|d_j|^(2a)≤L²ε^(2a). The physical window of integers 5N/4≤m≤7N/4 repeats each residue at most N/(2L)+2 times. Common scalar factors from the rigid shift have modulus one. Minkowski and √w≤4 bound the weighted ℓ² norm of the NORMALIZED trace change caused by this clock by
    4(L/N)√(N/(2L)+2) [exp((7π/2)ε)−1] .
This includes the singleton at L=1 and needs no independence of displacements. The full twisted bare spectrum retains eight clocks for each L_j=T/41^j plus one singleton. Writing α=L/N, the sum of the prefactors before multiplying by 4 and the bracket is <4: use α√(1/(2α)+2)≤√(α/2)+√2 α, Σα=1, and
    8Σ_{j≥0} √[(5/(82·41^j))] + √[1/(2N)] + √2 < 4 .
Since (7π/2)ε<.00737, the bracket is ≤.00737/(1−.00737)<.0075. The Euclidean reverse triangle bound for the full band amplitude now gives
    √V_N(W_1 U_N) ≤ √V_N(W_1 M_N)+.12 < 1.62 .
This proves V_N(W_1 U_N)<2.6244, uniformly through the 24th literal dimension. At t=0 the uniform rank-zero bound above exceeds 8/3. The finite Haar reference for N≡1 (mod 4) is 8/3−32/(3N²)+8/N³>2.66 (TRACE-834 §1). Continuity of t↦V_N(W_t U_N) gives the two asserted exact calibrations. For any nonzero 0<t≤1, rank(W_t−I)=3; the two-port impossibility excludes accidental lower-rank calibrations. Under vanishing N²|τ_N| the identical proof has ε→0 and no finite exception for sufficiently large N. We make no minimum-rank assertion for the fixed-coupling levels beyond 24.
