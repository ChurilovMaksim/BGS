# Active multiheight directed-edge phase probes and exact physical zero-sum gap-delay detector

This gives a physical finite derivative realization of the all-fixed-q local gap Fourier factors in e7e1a958, using the exact outer aperture permutation tensor6863a9ce. It does not claim that the actual delayed signed response is small. All operators are copies or conjugates of the same fixed U, with pointwise common-origin identities before arbitrary event cutoffs.

## 1. Positive internal directed-edge pulses

Fix q≥2, active local resolvents B_i=z_i U(I−z_i U)^−1, internal copy indices i modulo q, and Bcal=diag(B_1,...,B_q), D=diag(z_iU). Let Q be any positive physical aperture matrix from the outer detector. For chosen integer delays t_i use Q_i=U^{t_i}Q U^{-t_i}≥0. On the internal q-copy space, define independent positive edge pulses

    R_i(α_i)=(|i−1>+e^{−iα_i}|i>)(<i−1|+e^{iα_i}<i|) ⊗ Q_i.

Its forward selected off-diagonal entry is e^{iα_i}E_(i−1,i)⊗Q_i (all indices cyclic). The reverse entry and diagonal entries are retained in the actual positive pulse before phase selection. For independent small complex t'_i let

    L( t'_1,...,t'_q;α)=−log det(I−exp[Σ_i t'_i R_i(α_i)]D).

Each t'_i=-ε_i+iφ_i is an actual passive loss/phase direction; their sum has nonpositive Hermitian part for ε_i≥0, so its exponential is contractive even though the directions need not commute. Only finite analytic derivatives at zero are used.

Take the mixed derivative once in every t'_i, then Fourier-select coefficient e^{iΣ_i α_i} by averaging against e^{−iΣ_i α_i} over independent phases of any finite order K≥3. Every R_i appears exactly once in this derivative, so exponents −1,0,+1 are distinguished with no alias. This retains exactly the directed entry E_(i−1,i)⊗Q_i from each pulse. The log determinant series after factoring I−D is

    L−L_0 = Σ_(j≥1) 1/j Tr([ (exp X−I) Bcal]^j),  X=Σ_i t'_i R_i.

The top j=q term uses q separate linear insertions. Every directed edge must follow the unique cyclic adjacency of the q-copy cycle for its block trace to be nonzero. There are exactly q cyclic orderings, all identical under trace cyclicity, and the factor 1/q cancels them. Thus the top selected physical coefficient is exactly

    Tr(Q_1 B_1 Q_2 B_2 ... Q_q B_q).                       (1)

For j<q the true exponential same-site groups compress some consecutive directed edges into products with intermediate B_i absent. Their finite coefficients are fixed by the logdet series, and are explicitly retained/subtracted to isolate (1). They are not falsely zero and do not require a fictitious affine unitary pulse. The derivative in complex coordinates can be obtained by physical phase/loss real derivatives (or polarizing their real and imaginary responses); target scalar products are held fixed on unperturbed U. q=2 uses independent ordered edges even though reverse geometry shares the same two copy indices, and independent phases still distinguish edge directions.

## 2. Outer tensor contrast gives exact zero-sum Fourier powers

Use Q from the outer independent-center physical inclusion–exclusion of6863a9ce (base P=VV*, exact T_q=(q!/N^q)Σπ w_π S_π, w_π=∏Tr P^{|cycle(π)|}). In tensor form (1) is

    Tr_[tensor] [ (⊗ Q_i) (⊗ B_i) S_C],  C(i)=i+1,

where take convention S_π(⊗ v_i) has component v_{π(i)}, so S_C orientation gives the stated trace order. Writing D_t=⊗ U^{t_i}, the averaged tensor contrast of ⊗Q_i is D_t T_q D_t^-1, and exactly

    D_t S_π D_t^-1 = (⊗ U^{t_i−t_{π(i)}}) S_π.

All B_i commute with U. In the contraction the permutation cancels S_C to the identity only for π=C^-1, weight Tr(P^q). In that term, reindexing j=π(i) yields precisely

    (q! Tr(P^q)/N^q) ∏_(j=1)^q Tr(U^{t_{C(j)}−t_j} B_j).    (2)

All other permutations give explicit lower cycle products (actual Tr of products of U powers and B_i, not scalarized), which are exactly subtracted. This also applies to the finite lower same-site terms from §1, by keeping their actual word contractions. No statistical assumption enters the algebra. Given ANY integer k_j with Σ k_j=0, take t_1=0 and t_{j+1}=t_j+k_j; cyclic closure holds. Hence (2) detects the exact product of shifted local resolvent traces for arbitrary zero-sum gap Fourier labels. For star-gap filter use k_q=−Σ_(j<q)k_j as in e7e1a958 and average with the explicit scalar weights ∏_(j<q)a_{k_j}. The delayed conjugations are genuine physical U powers, not shifts of a source-root clock or relabeling of a target root.

Combined with that fixed-origin endpoint Ward, the full active mixed field product differs from this Gaussian-delay-filtered detector by explicit lower-degree polynomial endpoint terms and a native short-trace-controlled o(1) on ANY bounded common-origin good event. Arbitrary Ω weighting is introduced only after these pointwise identities; no full-origin clock balance is reused. Finite q derivatives allow arbitrary additional bounded target-field multipliers held fixed. No smallness of the remaining coherent near-band current has been proved; exact detector and signed mesoscopic localization do not themselves imply microscopic stationarity or BGS universality.
