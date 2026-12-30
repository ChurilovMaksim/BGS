# Fixed higher paired moments: exact union-support topology entropy (working companion)

**Prerequisite and scope.** Use the exact source `spectral-global/branch-near-equal/native_literal_branch_gauge_near_equal_directed_aggregate.md`, SHA `86659ba4f2944908766a92515242ccc28f08a83930ed06825924d283358f0660`, sections 1–3, and the separate working union-support edit-entropy companion `near_equal_directed_unequal_occupations_working.md`, SHA `8a2152c7c6e080b8cc3331a8e4726e9da16aa90010fba4eb9fdd1944cec6854f`. This is purely a generalization of the exact combinatorial summation, conditional on the same independently reviewed actual fixed-topology branch-image TT* estimate. It is not a new phase lemma or any asserted full physical higher moment value. Do not edit the frozen packet or register a new claim on this note alone.

Let p≥1 be fixed, and each m_j/N∈[b0,b1] with b0>0, j=1,…,p. Consider the actual raw expansion of ∏_j |Tr U_N^{m_j}|² with the p positive/negative shore pairs fixed in advance. Set M=Σ_j m_j (thus total edge occurrences 2M), and let k≤min(2M,N) be the number of distinct physical position labels in the union of all 2p rooted word supports. Abstract labeling of this union introduces exactly k! copies of each original physical rooted tuple and its branch assignment, independent of periods or automorphisms. Individual shore supports and occupations need not coincide. For designated pair j, write d_j for directed count edit distance and C_j(A) for its rooted word count on abstract labels [k] at length m_j. The pairwise unrestricted edit-entropy companion gives

    Σ_{Eulerian A,B on [k], d(A,B)=d_j} C_j(A) C_j(B)
        ≤ C^{m_j} N^{d_j} m_j² m_j! · 2^{m_j+k}.

In the above constant one can also absorb 2^{m_j+k}, since p is fixed and k≤2M≤2p b1N while m_j≥b0N. It is immaterial that some arrays have inactive abstract vertices, because we impose full union only after the positive upper-topology count. Multiplying the p independent *enumeration bounds*, not physical expectations, gives a bound for all abstract tuples with the prescribed edit vector

    poly(M) C_p^M N^{Σ_j d_j} ∏_j m_j!.

No analytic independence is assumed: every subsequent phase estimate acts on the entire 2p-shore union graph. Select those exact original branch assignments with an induced matching of r≥ηM distinct-vertex pairs in this **full underlying edge union**, each having bounded total directed incidence B and a nonzero signed imbalance in its four image counts. Section 3's exact injection coloring and tensor estimate for this one fixed total topology is C_B^{2M} N^{k−M−ν_BηM}. It counts frozen union labels, not separated shore labels, and is valid for any k. It is applied before the topology sum modulus. Actual 2M edge prefactors are counted once. All finite branch labels are indexed before physical label summation.

If Σ_j d_j≤D=floor(δM), summing the polynomially many edit vectors (p fixed), the full selected signed contribution is at most

    Σ_{k≤min(2M,N)} poly(M,N) C^M N^{k−M−ν_BηM+D} ∏_j m_j!/k!.

The elementary multinomial inequality ∏_j m_j!≤M! and M/N∈[p b0,p b1] give N^{k−M} M!/k!≤C_{p,b0,b1}^M, both for k≤M (bound each factor by M) and for k>M (bound each reciprocal factor by 1/M). Therefore the full estimate is poly(M,N) C^M N^{D−ν_BηM}. For fixed 0≤δ<ν_Bη, it is O_A(N^{-A}) for every A>0 uniformly over all p clocks in the fixed band. This also survives summation over at most O(N^p) bounded-weight clock choices. The pairings and image convention are prescribed in advance and the induced matching criterion is relabel invariant. The result is a selected actual raw higher-moment cancellation under the same phase lemma, not full mixed-shore phase genericity, primitive triangular W6 equality, or complete giant sector/J2/BGS closure.
