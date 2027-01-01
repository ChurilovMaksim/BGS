# Actual paired rare hierarchy and an order-reversing, bounded-variance three-slot reader even for all its traceless Jordan fields

This extends frozen SHA256 d097e2ad9fcc2a91e8936e813d22737df0a5e4c6ac8313fb0d090de63fe75fef. In addition to its single-fibre physical statement and pure-Lie Ward result, a nonlinear mixed Lie/Jordan output on one physical slot has an explicit common geometric mirror acting *only on the other three physical slots*, at the original nearly Heisenberg squared error through the same diverging-depth scale. This is not a signed single-site additive Jordan Ward identity; extra products supported across the other slots are necessary. The fully nonlinear mirror is fixed by the label protocol, not chosen after inspecting the surviving state.

## 1. Paired opposite-fibre hierarchy at the correct near-critical rectangle

Use raw Grothendieck a33680348b9178f5b6389ec20b84cd70714942f4, record/checkpoints/grothendieck-20270101/turn-1210/horizontal_index/native_paired_rank_failure_propagates_haar_and_mixed_lie_packet.md §§4–5, exact Git blob c5db889765b904fd5bf4d81296eb99662b0dce15, SHA256 78661f3606eb60f089657ec06679a598fe76ce10945231fa61b206d7cdadc5ce. The actual pair uses N^.4999 near-critical rectangles at β and −β, reversing BOTH labels at the latter; different from the standalone N^.45 calibration in d097. At every base the two trace-zero Hermitian D_σ obey tr|D_σ|≤C log N, t_σ=tr D_σ²≥cN^ε*, ||D_σ||op≤C N^η, η=10^−8. Normalize their tuple by √(t_++t_−). If the extensive square rank failure at one base in the cited source occurs, on Haar mass 1−o(1) there is one genuinely paired frame purification Ψ with squared joint step displacement e²≤N^(−1+o). The near-critical tuple has squared additive Ward ≤N^(−.9996+o), including its same-word onecopy refresh. The associated joint K has dimension ≤N^(1+o) and I−K≤4J_Ψ*J_Ψ for the true four-slot derivative form. The curvature construction itself does not need that failure premise.

Use d097's binary hierarchy componentwise, always applying a single matched label word on the two opposite fibres. Use roots joined from two independent mathematical realizations of the same previous law, not independently evolving each physical leg of one realization. For a trace-one field pair (A_+,A_−), choose rarity a=Σ_σ E(tr|A_σ|)². With J-sample burn-in independently followed by the uniform [0,L−1] Cesàro continuation specified in d097, each physical row is within N^−5 in op of p_σ I, p_σ=E tr A_σ², p_++p_−=1. Weighted Cauchy and |x+y|²≤2|x|²+2|y|² give ||Q_ref||op≤2a+O(N^−5), with no independence of the two opposite coordinates. Entropy is bounded by log(2N²), and each marginal's Hellinger motion is ≤2 times that of the joint (and a fixed factor for its prescribed physical dispersion sublaw). At a given stage choose one coordinate of mass ≥1/2 only to normalize and apply the one-body Lie and Jordan mass floors there. The lower mass gained is multiplied by p_σ²; the total raw norm squared is the sum of the two nonnegative coordinate norms. Thus at every node its ζ≥α_N=cκ_N²/log(2N), decreasing c if needed. No coarea plateau or assumption about the retained mass of a separate spectral cutoff is used in this selection. The coordinate product trace-norm inequality of d097 summed over the pair gives a_next≤C a/α_N. Hence for d≤d_N=c ε* log N/log(C/α_N), with c small and c ε*≤.004, the joint law still has polynomial nuclear rarity, covariance cap and rank lower as in d097 (constant/power slack allowed), for every choice of levelwise Lie or traceless Jordan product. All-base geometric conclusions are unconditional.

Under the actual paired rank-failure antecedent, the true single joint frame applies to the all-minus recipe with every stage's additive Ward ≤N^(−.99) pointwise on the cited good base set. The root Ward is the source's .9996 estimate, not the standalone .45 error. The extra initial test-word *before* row flattening costs at most CN^(2η)(J+L)e² from the bare starting tuple, or start with the source's coupled one-design refresh. Subsequent independent Lie products use bounded coordinate rows, the four-slot derivative and ζ≥α_N exactly as in d097. The powers (C/α_N)^d≤N^.004 absorb the finite constants; J+L=N^o. The same genuine joint K captures all these pure Lie laws to relative trace leakage ≤4N^−.99. The remaining sections address a different, more informative nonlinear readout for the mixed signs, rather than extrapolating this linear Ward estimate.

## 2. A dimension-uniform Hermitian mirror normalization lemma

Let a normalized vector, including any logical reference, be reshaped into an arbitrary rectangular matrix X:E→D of Hilbert-Schmidt norm one by the cut of a chosen reader from everything else. For coupled ensembles of Hermitian A_i on E and Hermitian B_i on D suppose

    E A_i²≤vI, v>0,                 e=E||B_iX−X A_i||²_F.

Here A_i can include the usual transpose on the opposite side of the vectorization and an identity on any logical reference. Put K=E B_i² and define C from K by c(t)=min(1,√(v/t)) for t>0 and c(0)=1. Then

    B'_i=C B_i C is Hermitian,   E(B'_i)²≤vI,   E||B'_iX−X A_i||²_F≤16e.   (1)

No minimum Schmidt eigenvalue, bound on ||K||, spectral gap or exact commutant is needed. The *same* clipped physical readers work for every X whose original e is small; they do not depend on X.

To prove it take the rectangular column coefficient operators S=(B_i) and T=(A_i) from their physical domains into noise⊗domain, with the probability square roots absorbed in a finite discrete noise basis. For a general field one can expand the finitely many physical entries of A,B in their common real L² noise span, preserving all required second moments. Both intertwiners

    S X−(I⊗X)T,         S*(I⊗X)−X T*

have squared Frobenius norm e, by the separate column/row sums of the identical Hermitian entries. On their Hermitian dilations H_S,H_T put Z=diag(X,I⊗X). In spectral bases of H_S,H_T the squared Frobenius commutation defect for f(H_S)Z−Zf(H_T) is bounded by that for H_S Z−Z H_T for any scalar 1-Lipschitz f. Use f(t)=(|t|−√v)_+; the top-left dilation blocks are f-versions of |S| and |T|, while |T|=√(E A_i²)≤√v I. It follows that

    ||(√K−√v I)_+ X||²_F ≤2e.

This proves both E||B_i(I−C)X||²≤2e from (I−C)√K=(√K−√v)_+ and v||(I−C)X||²≤2e since √v(1−c(t))≤(√t−√v)_+. Now E||B_i C X−X A_i||²≤6e. Write C B_i C X−X A_i = C(B_i C X−X A_i)−(I−C)X A_i. The second term has mean squared norm ≤v||(I−C)X||²≤2e; the squared triangle gives 16e. Finally E(CB_iC)²≤C K C≤vI. This proof would fail if only a one-sided intertwining estimate on unrelated non-Hermitian blocks were available.

## 3. A geometric three-slot mirror at all mixed levels

Fix any one of the four physical/conjugate slots l and use its three other physical slots as D, identity on the logical reference. For each draw of a field tuple A write A^(l) for its genuine Hermitian coefficient on the slot, without its additive sign. We construct a Hermitian observable B^(−l) of this independent physical complement for each sample of each prescribed recipe such that, for every j≤d_N and every choice of the j signs,

    E||(A_j^(l)−B_j^(−l))Ψ||²≤N^−.99,          E (B_j^(−l))²≤2I.         (2)

The weakly measurable ensemble and all its normalizations are entirely determined by the true geometry, slot and recipe. The *same* statement holds for all four choices of l with their corresponding complement readers. It does not assert these overlapping readers can be measured jointly.

Start with the exact geometric reader of the component field, namely the negative of the sum of the three other signed slots divided by the target slot's sign. Its squared error on Ψ is exactly the tuple's additive Ward. All three terms use matching true physical labels and the correct conjugate identifications. Initial refresh of the tuple simultaneously conjugates that reader on the other three slots; after the first refresh the target row is ≤2I. Apply (1) with v=2. This clips only the reader, and the initial cost is ≤N^(−.9996+o) by the true source and the actual collective word estimate of §1.

Suppose two independent copies (A,Bhat) and (C,Dhat) of the previous field and its reader have discrepancy e_j in (2), target and reader rows ≤2I. Suppress slot symbols. Since target and reader supports commute, the product AC is read in the **reverse** order Dhat Bhat, because

    AC−Dhat Bhat=A(C−Dhat)+Dhat(A−Bhat).

The untouched A and Dhat are respectively independent of the corresponding errors in these two summands. Thus its mean squared error is ≤8e_j; the same holds with the order interchanged. For a raw ordinary Lie output on the target take i[Dhat,Bhat] as reader, and multiply by the target chart's ordinary/conjugate orientation sign if the target identification conjugates i. For the raw traceless Jordan output use Dhat Bhat+Bhat Dhat−2tr(A_f C_f)I, where f is the target physical fibre, and the scalar is the very same known real sample coefficient that is subtracted on that target. These are Hermitian readers on three slots. They have error ≤32e_j and row O(1): independent products give E(ST)(ST)*≤||E T²||op E S², and the scalar second moment is ≤C by row bounds and physical tracial Cauchy. Divide ordinary target and reader by the same joint √ζ, yielding rows O(1/α_N) and discrepancy O(e_j/α_N). No conditioning either sample on its successor is used.

Conjugate both by the actual next matched word, the target unitarily on slot l and reader by its genuine complement representation, leaving the reference untouched. Comparing their joint difference on the shifted Ψ to that on Ψ incurs squared mean O((J+L)e²/α_N), apart from the fixed factor on the previous discrepancy: the input joint operator difference has mean square bounded by C/α_N as a positive operator, the test word is independent, and its collective vector displacement uses the lazy self-adjoint linear word bound. Now the refreshed target has row ≤2I, whereas the reader may still have row O(1/α_N). Apply (1) to the sampled reader ensemble with v=2; the common deterministic C acts only on its three physical slots. Its parent/target-fibre prescription can be used without knowing the state or its Schmidt bases. This gives the recurrence

    e_(j+1)≤(C/α_N)[e_j+(J+L)e²]

and restores the reader row to ≤2 at *every* step. The transposed target in the rectangular proof of (1) is only the usual bipartite vectorization, not a change of chronological sign for the previously described physical reader. Reducing the fixed depth constant as in §1 proves (2). Without the two-sided mirror normalization the reader row can instead grow by a squared recurrence, losing this depth scale.

This produces explicitly computable native three-party mirrors, by summation of the other generators, reversed Lie/Jordan products, true word transport and state-independent spectral clipping. It should not be confused with the earlier abstract one-leg erasure of the logical reference, SHA256 a8ebe245a24bf81e65964d02bac57673a464f0b5b3121ae09bde456a024c3111; reconstructibility on all other slots without this specific observable form is not asserted new. In particular one reader acting jointly on the other three slots is not two disjoint readers. The missing second disjoint estimator, additive single-leg Jordan Ward and elimination of the extensive paired frame remain open.
