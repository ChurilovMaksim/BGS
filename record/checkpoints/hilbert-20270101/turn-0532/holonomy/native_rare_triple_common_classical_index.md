# A clipping-resistant native survivor must emit a high-entropy common classical index on three separate sites

This is a one-copy diagnostic by three local instruments, with no communicating receivers, no chosen input message, no success herald sent from one site, and no separately randomized gates on the three shores. On a resistant set of genuine bases a fixed dictionary of true winding labels gives a **constant** probability of all three sites naming the same nonzero index out of order 1/p, where p is the genuine rare-curvature spectral fraction. Given that this happened, even the entire passive logical register cannot guess the index with probability more than C p. Agreement is not asserted to be probable near one; conditioning to *describe* the matched outputs is not a trace-preserving preparation that can then be called near-horizontal.

## 1. Sparse first-hit instruments and their simultaneous probability

Use the positive-measure resistant set and one fixed triple of acb49b26… §1. We can use either the original field ψ, or the new isometric field there having the same genuine rare event, comparable logical rank and the three-cut Schmidt bounds. On the chosen bases the genuine probability ⟨M_1M_2M_3⟩≥b p, the local true spectral effects satisfy tr_N M_i≤C p, and the one broad winding law has δ=E_h||(R_h−I)ψ||²≤C_b N^(-3/4)=o(p). The notation 1,2,3 here refers to the chosen physical shores, with whatever conjugation convention applies. Its genuine one-design has error ≤N^-2 for effects on each slot.

For common winding h let A_i(h)=Ad(h_i)M_i and Q(h)=A_1(h)A_2(h)A_3(h). Thus 0≤T=E_h Q(h)≤C₀pI by dropping two factors before the actual one-design. Reverse triangle and the displacement of ψ give ⟨ψ,Tψ⟩≥b' p, b'>0. In particular these bounds use the genuine **same-label** triple, and not a draw independent at each site.

Choose a list h_1,...,h_K of independent winding labels provisionally, K=floor(κ/p) for a sufficiently small fixed κ>0 depending on b,C, and eventually K≥κ/(2p). At site i, in the order m=1,...,K, measure the local two-effect test A_i(h_m) using its square-root instrument. Stop on its first positive result, returning m; otherwise return 0 after K. This defines one ordinary local POVM, even if effects in that site's different settings do not commute. No other site's outcomes are consulted. A common deterministic list will be chosen below; its existence proof uses independent labels **over list positions only**.

Put B(h)=∏_{i=1}^3 sqrt(I−A_i(h)), multiplying the three commuting, spatially disjoint contractions. Each B(h) is a positive contraction. The probability that all three return the same specific m is

    s_m=||√Q(h_m) V_(m−1) ψ||²,     V_j=B(h_j)⋯ B(h_1).                        (1)

The other branches where one site already returned a different value cannot lead to this event. Since I−B(h)≤Σ_i A_i(h) by elementary scalar calculus on the disjoint sites, 0≤I−E B≤3C₀ p I. Independence between list positions gives E V_j=(E B)^j, although the realized B(h_j) across time need not commute. Thus

    E ||V_jψ−ψ||² ≤2[1−⟨ψ,(E B)^j ψ⟩] ≤6C₀ j p.                               (2)

The crucial extra square-root gain in the next estimate uses independence only between h_m and the preceding *measurement* tests: the averaged squared perturbation is E⟨(V_j−I)ψ,T(V_j−I)ψ⟩≤C₀p E||(V_j−I)ψ||². Hence reverse triangle in joint L² gives

    (E s_m)^(1/2) ≥ √(b' p)−√(6 C₀² (m−1) p²) ≥ √(b' p)/2                     (3)

for all 1≤m≤K, choosing κ≤b'/(24 C₀²). The nonzero common events are disjoint, so their total probability averaged over the provisional dictionary is at least b'κ/8, not of order p. This proof specifically avoids treating an unobserved positive test as nondisturbing.

At any fixed resistant base a deterministic dictionary is available by averaging. More uniformly, in the common-p case the same **one fixed list of winding labels** works on a positive fraction of the full genuine base law: integrate (3) on the positive-measure resistant set, fix a list achieving at least its average integrated success, then drop bases of success less than half that positive conditional mean. Its word actions and local physical effects are evaluated at the genuine base. For a varying p the same statement holds in the p-weighted base law with K(x)=floor(κ/p(x)); one can preselect one list of length max_x K(x), and take its corresponding prefix as calibrated by x. The outcome m has no randomness coming from an unreported public random seed once the list is fixed.

## 2. Conditional on the common event the index is not pre-existing logical information

Fix any one of the three sites and the chosen deterministic list. Its m-th local effect is E_m=V_i^* A_i(h_m)V_i where V_i is the product of that site's preceding negative-result Kraus operators. Since V_i is a contraction, the normalized trace tr_N E_m≤tr_N A_i(h_m)≤C p for **each** nonzero m; no loss in number of positions K enters. Also Σ_{m≥1}E_m≤I. For the actual isometric Choi state with passive rank-r reference, its one-site/reference marginal is within trace norm O(√δ) of I/(Nr), from the squared square-root decoupling in 9c52bead… §1. The same holds for the restored isometric frame of acb49b26…, whose broad error is bounded on these selected bases.

Let ω_{R,m}^{match} be the subnormalized logical state with all three outputs equal to m>0, and ω_{R,m}^{(i)} the subnormalized logical state on just output m at site i. Positivity on disjoint sites gives the exact order 0≤ω_{R,m}^{match}≤ω_{R,m}^{(i)} (use the joint POVM, not a simultaneous PVM at a single site). For any further POVM (D_m) on the entire passive R, ΣD_m≤I, we therefore have

    Σ_{m≥1}Tr D_m ω_{R,m}^{match}
     ≤ Tr ρ_Ri Σ_{m≥1}D_m⊗E_m
     ≤ C p + O(√δ).                                                              (4)

Indeed the positive test in the trace is ≤I on the product, since D_m≤I and ΣE_m≤I. Its expectation in I/(Nr) is ≤C p Σ_m tr_r D_m≤C p. This **single trace-distance error** is not multiplied by 1/p. On the selected positive-success bases P(match)≥c_b, √δ=o(p), (4) gives

    p_guess(m | passive R, match) ≤ C_b p,        H_min(m | R, match) ≥ log(1/p)−C_b.

In particular no single index, or list of o(1/p) indices even with optimal logical quantum advice of that list size, can account for an order-one fraction of these common records (for a list allow ΣD_m≤kI with the usual sum-of-list-effects and use the same test bound or k-fold scaling). The same statement with no reference is automatic. This is stronger than a lower on the three pairwise mutual informations, which by itself gives neither a single set of local decoding instruments, a common three-party output, nor protection against a pre-existing passive label.

The list is a deliberate measurement readout, not the physical unmeasured BGS clock or an independently driven three-body pulse. Comparing the three returned indices would reveal whether a particular run matched; no such comparison is needed to run the instruments, and the protocol does **not** make the match flag locally known or claim a deterministically shared classical factor. A fixed positive probability of coincident high-entropy outcomes can coexist in general with a nontrivial residual incoherent component. Proving that every such actual family induces a common nearly deterministic commutative factor, or excluding it by primitive Bott and the true noncommutative shear, remains additional work.
