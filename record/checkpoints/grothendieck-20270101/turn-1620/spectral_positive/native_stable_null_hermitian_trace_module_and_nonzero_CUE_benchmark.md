# Stable independent-null four-name Hermitian module and its strictly negative finite-CUE trace benchmark

**Result and limitation.** Aggregate the stable independent-spectator-null four-name core patterns of 56dd5caf over two small macroscopic primitive period indices. The entire actual original bare core contribution becomes an explicit Hermitian square of a two-trace primitive convolution minus a known diagonal collision correction; every independent balanced reservoir leaves it unchanged. Moreover the natural finite-Haar unitary trace benchmark, with normalized traces in place of primitive sums and classical diagonal stability weights, gives a **strictly negative nonzero** canonical limit for this selected null module. Thus annihilating every natural bare module individually is not even consistent with this CUE benchmark; genuine signed complement/coupled-core structure matters. The benchmark is not an assertion about the actual fixed map or a necessary consequence of weak local Sine₂ (it uses unbounded joint global traces), nor a proof that this actual module is nonzero.

## 1. Exact actual Hermitian null module

Take p/N∈[1.73,1.75] and a/N,b/N∈I=[.42,.45]. Positive distinct macro primitive periods a,p−a; negative b,p−b. Large periods p−a,p−b>N; small periods a,b<N with sum≤.90N<N−2g where g=1.75N−p≤.02N. All periods>g. Thus as 56dd5caf every such independent actual core profile has admitted marker P_adm=(1−T^a)(1−T'^b), value0, mixed derivative ab. Exact own core common corrections cost period>g; primitive support split and stable finite triangle fully direct. The entire actual weighted contribution is its bare mixed derivative only, exactly invariant under any independent balanced optional reservoir (true zero marker identities on each shore). Let S_d=Σ_(γ:d) Tr Tγ and D_d=Σ_(γ:d)|Tr Tγ|². If a≠b, all four periods a,b,p−a,p−b distinct, so the complete signed coefficient is S_a S_(p−a) conjugate(S_b S_(p−b)). If a=b, requiring the two small names distinct across shores and the two large names distinct across shores gives exactly (|S_a|²−D_a)(|S_(p−a)|²−D_(p−a)). No other period overlap is possible because long/small ranges disjoint. Thus sum over ALL a,b in the indicated integer band (including paired orientations automatically) yields exact bare actual normalized module

    M_N = N^-2 Σ_(p in [1.73N,1.75N]) w(p/N) [ |Σ_(a∈IN) a S_a S_(p−a)|²
                   − Σ_(a∈IN) a² {D_a |S_(p−a)|²
                          + D_(p−a)|S_a|² −D_a D_(p−a)} ].     (1)

Each term arises from actual distinct primitive profiles with no shared-flight requirement; unordered repetitions at same period excluded by the exact diagonal correction. All matched common spectators remain included but invisible to this bare channel. The actual precise stability D_d=1/d+O(e^-cd) follows from maintained literal zero-pressure matched factorization; exact trace identity and proper repeats bound S_d=O(1) uniformly on these macro intervals. No claim that these bounds evaluate (1). In particular independent spectator filtering cannot alter (1) at all, even if its generic raw universal response can be suppressed by genuine natural all-type reservoirs. This is a concrete squared global trace-convolution versus stability collision target, not a local positive-ratio criterion.

## 2. Exact finite-CUE four-trace cumulant in this time range

For Haar V∈U(N), write P_n=Tr V^n, P_−n=conjugate P_n. Classical attribution: the ordered-partition CUE trace cumulant formula is explicitly Soshnikov, *A Note on Cumulant Technique in Random Matrix Theory*, Entropy **25** (2023), 725, Lemma 1, Eq. (26), https://www.mdpi.com/1099-4300/25/5/725 ; there credited to Soshnikov, *Gaussian Fluctuation for Smoothed Local Correlations in CUE*, J. Stat. Phys. **190** (2023), 13, https://doi.org/10.1007/s10955-022-03028-9 . Our calculation is a direct finite four-frequency specialization and application to the exact selected primitive null module, not a novelty claim for the general cumulant formula. Use the standard CUE eigenangle determinantal kernel: projection Π_N to Fourier modes 0,…,N−1 on the circle. We derive the needed four-trace identity directly. For a finite vector f=Σ_j t_j e^(in_j θ), the DPP exponential moment is det(I+Π_N(e^f−1)Π_N). Its log Fredholm expansion near t=0 is Σ_(m≥1)(−1)^(m−1)/m Tr[(Π_N(e^f−1)Π_N)^m]. The coefficient t_1…t_k (joint cumulant with labeled indices even if some n_j coincide) sums over all ordered partitions of {1,…,k} into m nonempty blocks. Block sum s_j of frequencies gives the trace of the corresponding cyclic product of Π_N and shifts by s_j. If total sum not zero this trace is zero; if total sum zero it is exactly

    (N−[max_t S_t−min_t S_t])_+,  S_t=s_1+…+s_t, S_0=0.

Indeed count Fourier starting indices such that every shifted index remains in [0,N−1]. This directly gives means zero at nonzero frequency and covariance E P_n P_−m=1_(n=m) min(n,N), n,m>0.

Set labeled frequencies (a,p−a,−b,−(p−b)) with 0<a,b<N, p−a>N and p−b>N, p<2N (ranges in §1 satisfy this). Their total zero. The k=4 ordered-block cumulant contributions can be evaluated explicitly:

* m=1: N.
* m=2: each unordered split into two blocks occurs twice, canceling 1/2. Four singleton splits: a,b give N−a and N−b; the two long frequencies give zero. Three double splits: positive-positive has |sum|=p>N, zero; small positive and small negative gives N−|a−b|; small positive and long negative gives (N−(p−a−b))_+ (in the stated ranges p−a−b>0). Hence subtract exactly (N−a)+(N−b)+(N−|a−b|)+(N−p+a+b)_+.
* m=3: one double block and two singles. To have any nonzero trace, both long frequencies >N in absolute value must be in the same double block; otherwise at least one appears as isolated step with range>N. With those two in the double block, remaining increments a,−b,b−a have total zero and every order has range max(a,b) (for three increments with zero sum the range is max absolute step). The six block orders with factor 1/3 give +2(N−max(a,b)).
* m=4: both long frequencies isolated, all traces zero.

The linear N,a,b terms cancel exactly because a+b+|a−b|=2max(a,b). Thus the exact fourth cumulant is −(N−p+a+b)_+. Joint means zero; the only nonzero covariance pairing is small positive with small negative and long positive with long negative, possible precisely when a=b (no small/large equality in this range). Consequently

    E[P_a P_(p−a) conjugate(P_b P_(p−b))]
       = 1_(a=b) a N − (a+b+N−p)_+.                            (2)

This is a finite-N CUE identity in the displayed separated small/large clock range, not a large-N independent Gaussian approximation; the negative offdiagonal term survives exactly at a+b>p−N.

## 3. Negative benchmark for the exact null shape

Define a finite-trace comparison functional M_N^ref by the same algebraic expression (1), replacing S_d by P_d/d for Haar V and D_d by the classical stability value 1/d. (Using actual D_d=1/d+O(e^-cd) in this synthetic expression changes its expectation only exponentially times polynomial, since d proportional N.) This is a **benchmark**, not a primitive decomposition of Haar V nor a consequence of original weak Sine₂. The exact geometric primitive repeats of the literal map are not assigned to Haar orbit amplitudes.

The square term's Haar expectation has summand

    E[a b S_a S_(p−a) conjugate(S_b S_(p−b))]
       = [1_(a=b) a N − (a+b+N−p)_+]/[(p−a)(p−b)]

by (2). The correction at a=b has expectation

    a²[(1/a)·N/(p−a)²+(1/(p−a))·1/a−1/(a(p−a))]
         = aN/(p−a)²,

because small a<N and long p−a>N. It cancels the diagonal covariance contribution exactly, not the negative cumulant. Hence

    E M_N^ref = −N^-2 Σ_p w(p/N) Σ_(a,b in IN)
                                (a+b+N−p)_+/[(p−a)(p−b)].     (3)

On I=[.42,.45] and p/N∈[1.73,1.75], numerator a+b+N−p≥.09N>0, denominator positive separated from zero. Riemann summation with p,a,b integer yields the finite strictly negative limit

    − ∫_(1.73)^(1.75) w(t)
         ∫_.42^.45∫_.42^.45 (x+y+1−t)/[(t−x)(t−y)] dxdy dt <0. (4)

Indeed denominator bounded above/below, numerator ≥.09 and w positive on open period interval. The normalization N^-2 times summand 1/N times three clock sums N³ gives a genuine nonzero O(1) constant. This benchmark thus isolates a natural independent-null stable four-name module whose ideal global Haar trace analogue is NOT zero; arbitrary independent tag annihilation of all such bare modules would contradict this model shape. The needed full theory must account for signed compensation involving other core patterns or coupled primitive geometries and higher exact unitary constraints, not just independently removing common spectators. Equation (1) remains an actual exact finite spectral trace-convolution target with no proved asymptotic; equations (2)–(4) are only the reference calculation. Weak Sine₂ alone need not control these unbounded high global trace products; no necessity or sufficiency for weak native BGS is claimed.
