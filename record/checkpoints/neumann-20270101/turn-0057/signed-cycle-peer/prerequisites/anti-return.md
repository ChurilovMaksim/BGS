# Full exact anti-periodic fiber normalization from a paired holonomy gap on the polynomial-dimensional physical space

**Native scope and precise conditional result.** For the original literal fixed symbol, τ=10^-80, odd physical N (the currently available broad-loop library inputs are proved on N=41^n), and h∼N, consider the complete signed Half term `Tr(S K^h)` of relay §19.5/§79.3. We prove that it is o(1) per clock, uniformly on compact positive h/N bands, if the TRUE all-base opposite-fiber **traceless-adjoint tensor** holonomy means over a polynomial-height square have gap (g_N) with (Ng_N/\log^2 N\to\infty). No scalar transfer pressure estimate, no absolute sum over classical center pairs, and no entropy fraction of a periodic-root subset is used. It is an exact full-fiber bridge, exploiting Haar invariance under localized allowed anti-root translations and unitary finite-dimensional products. The asserted paired gap is not yet established; the prior single fiber expander and the new crossed projective two-leg gap do NOT prove it. This result identifies a concrete stronger route than scalar relative weighted block contraction. It concerns Half only, not the distinct primitive J₂ residual or full weak Sine₂.

## 1. Exact bundle orientation, physical deck, and the swap trace

Use relay §19.1 with the **raw** index d=(shift,clock), S=[[3,4],[2,3]], R=Sᵗ, and Q(α)=Ad U(α), D_n=Ad J_n. Its exact covariance is

    Q(α+n)=D_n Q(α) D_{Rn}^{−1}.                               (1)

Define B=R^−1, and use the flat Hilbert bundle over T² with fibers of matrices (ordinary HS norm) in real charts: ((ξ+n,D_n X)\sim(ξ,X)). The D_n compose exactly since the raw Weyl projective scalars cancel under Ad. Define the actual forward one-step fiber unitary 

    A_ξ=Q(Bξ): E_ξ -> E_(Bξ).                                  (2)

This is well defined by (1). The flat comparison T_u:E_ξ->E_(ξ+u) for real u acts as the identity in the two real lift charts. It is independent of jointly translating lifts by an integer, and precise transport composition T_v T_u=T_{u+v} holds on consecutive fibers. It differs from T_(u+n) by the actual deck (not equal maps in general), so no arbitrary unwrapped real shift is replaced by a torus shift without choosing its lift.

This is the actual physical scalar-free center cocycle and the true dual Bloch family with a coordinate change, not an auxiliary dynamics. To check explicitly, let C=[[0,1],[1,0]] switch raw index (shift,clock) to ordinary Weyl index (clock,shift). Ordinary W_N differs in this identification from raw T_N only by the fixed integer half-phase; Ad discards it. Set L=[[3,-4],[-2,3]], then L C=C B exactly. In `native_exact_all_clock_deformed_weyl_holonomy_and_frame_growth.md`, ordinary center x=Cξ has physical U_n(x)=exp(iNτ A_n(Lx)) M_N; because L Cξ=C Bξ its adjoint is exactly Q(Bξ). The ordinary deck G_(Cn)=W_N(−n_1,n_2) is the same adjoint as raw J_n=T_N(n_2,−n_1). The exact existing `native_scalar_free_dual_holonomy_coordinate_dictionary.md` identifies x=Jζ, J=[[0,1],[-1,0]], to the true dual Bloch base ζ, so ζ=J^−1 Cξ=Zξ, Z=diag(−1,1). Its base R satisfies RZ=ZB; winding d maps to Zd exactly, with integer square invariant under Z. The flat T_u comparison at matrix-adjoint level is exactly the fractional chart comparison: composing two physical fractional Weyls changes only a scalar. Thus actual true dual stable, unstable and loop transports are the same in these charts with these labels. This also fixes the inverse base and chronology; using R instead of B in (2) would be incorrect for the relay product order.

Write E^0_ξ for the traceless-matrix subbundle, invariant under all these unitaries. For θ∈ker(R^m−I), choose real lift θ and b=(R^m−I)θ∈Z². The forward B trajectory starts at R^m θ=θ+b and ends at θ. Its starting fiber coordinates compared to θ are D_b by the real deck; ordered product (right operator first) is exactly

    Q(θ) Q(Rθ) ... Q(R^(m−1)θ) D_b.

Its trace on the full matrix space equals the physical F_m(θ)=|Tr ℰ_m(θ)|² of relay (19.2). This uses the identity Tr(Ad U)=|Tr U|², including the actual closing Weyl J_b; no uncontrolled scalar gauge remains. Restricting to E^0 subtracts precisely1.

Now take m=2h and θ∈Θ_(2h,h)=ker(R^h+I), equivalently ker(B^h+I). Then B^h θ=−θ as a **torus** equality. On the paired bundle E_ξ tensor E_(−ξ) let

    A_pair(ξ)=A_ξ tensor A_(−ξ),
    E_pair^00(ξ)=E^0_ξ tensor E^0_(−ξ),
    T_pair(u)=T_u tensor T_(−u).

All pair transports preserve this mixed traceless-traceless subspace of dimension D_N=(N²−1)² < N⁴. Let Σ_ξ be the canonical swap E_(−ξ) tensor E_ξ -> E_ξ tensor E_(−ξ); it agrees with the actual adjoint swap and intertwines the flat comparisons EXACTLY:

    Σ_(ξ+u) T_pair(−u) = T_pair(u) Σ_ξ.                         (3)

Here maps have the corresponding source and target opposite fibers. The h-step paired product is A_h(θ) tensor A_h(−θ). Swap closes it on the original pair fiber. The identity Tr[(swap)(X tensor Y)]=Tr(YX) also holds when X and Y map opposite (equal-dimensional) fibers. It follows that its full trace equals F_(2h)(θ), since the second actual h-step orbit is the continuation from −θ, including the integer deck on the torus. Decompose each full matrix space into scalar I/√N and traceless. The scalar-scalar sector contributes1, the scalar-traceless and traceless-scalar sectors are EXCHANGED by the swap and have trace0, and the only remaining sector is E_pair^00. Consequently

    F_(2h)(θ)−1 = Tr_(E_pair^00(θ))[ Σ_θ A_pair^[h](θ) ].        (4)

This is the exact signed trace we will bound. In particular no gap on any unrelated four-leg space is required; the correct space is the true mixed traceless-traceless adjoint representation with opposite fibers and opposite labels. Relation (4) retains the scalar subtraction and swap, not an unsigned trace proxy.

## 2. Precise quantitative gap premise

Let the genuine paired homoclinic loop at base ξ and winding d be

    W_pair,d(ξ) = R_d(ξ) tensor R_(−d)(−ξ),

where R_d(ξ)=Ad W_(Zd)(Zξ) in true TRACE1253 dual coordinates through the exact dictionary above. Equivalently define by the true paired stable and unstable limits, with latter real lift P_s^B d−d=−P_u^B d instead of P_s^B d; the two targets are the same torus fiber and all flat translations are included. Its action on E_pair^00 is unitary. Let Q_N=floor(c_R N^p) for a fixed p>0, c_R>0; e.g. the available nearcritical broad winding square has p=1+10^-62. Assume

    sup_ξ || E_{|d|∞≤Q_N} W_pair,d(ξ) ||_(E_pair^00→E_pair^00)
        ≤ 1−g_N,   0<g_N≤1,                                   (G)

with Ng_N/log²N→∞ along the physical sequence. Any fixed positive gap, or g_N≥c N^-α with α<1, suffices. This is the only new gap input. The older `native_polylog_holonomy_transfer_mixing_effective_curvature_variance.md` gives all-base corresponding one-adjoint gap, not (G). The new `native_opposite_fibre_mixed_projective_holonomy_gap.md`, SHAfc91fa18424577802d06060f0781821c8cf6f7059e7a98d8bb98f02160746d62, has a crossed two-leg projective gap but not (G).

The global one-step relative comparison follows directly from finite Fourier support and τ-literal Duhamel: for all real lifts u,

    || T_pair(Bu)^* A_pair(ξ+u) T_pair(u) − A_pair(ξ) || ≤ Cτ |u|.         (5)

In the single physical chart this is the bound on U(Bξ+Bu) vs U(Bξ) from raw phase definition. Ad costs at most twice the unitary norm difference and tensor pair at most the sum. All norms are induced HS and independent of N besides the declared factor τ. This estimate and the true stable/unstable tail bound obtained by summing (5), Cτ |d| λ^−J, hold at arbitrary base ξ. They hold directly in the actual mixed traceless sector, where all factors remain unitary. No semiclassical long-time approximation is needed.

## 3. Localized allowed anti-root shifts and true finite block holonomy

Let h∈[aN,bN] for fixed 0<a<b. Choose large fixed K_0 (depending on p and a desired fixed precision D>0), L_N=ceil(K_0 log_λ N), r=floor(h/L_N)≥1. Partition [0,h] by integer endpoints t_j=floor(jh/r), j=0,...,r, and choose center c_j=floor((t_j+t_(j+1))/2), j=0,...,r−1. For large N each block length is between L_N−1 and 2L_N+1, the centers have circular spacing≥L_N−2, and each center distance to its block endpoints≥L_N/2−2. With independent auxiliary uniform labels d_j in Q_N square, set actual homogeneous anti-root shifts (all on the original torus)

    q_h(d)=(B^h+I)^−1 d,
    δ_j=B^(-c_j) q_h(d_j) mod Z²,
    δ=Σ_j δ_j.                                                (6)

Thus they all lie in ker(B^h+I), so shifting θ by δ preserves the exact anti-root Haar fiber for every choice of labels. The stable lift of q_h(d) is q_h itself, the unstable lift q_h(d)−d, both the same torus point; their respective limits are s=P_s^B d and u=−P_u^B d=s−d. In the adapted norm

    |q_h(d)−s|=|(q_h(d)−d)−u| ≤ C Q_N λ^-h,
    dist(B^t q_h(d),0) ≤ C min(1,Q_N λ^-dist_h(t,0)).           (7)

For t≥0 through h/2 use q_h(d); its unstable component is ≤C Q_N λ^-h. For t≤0 use q_h(d)−d; its stable component is ≤C Q_N λ^-h. Extension by h changes sign in torus, preserving distance. All these are exact integer-lattice shifts, no independent changes to the underlying orbit invented.

For one block j let ξ=B^c_j θ be its unshifted center, J_−=c_j−t_j, J_+=t_(j+1)−c_j; denote unshifted first-part paired product P, second-part Q (these are unitary maps between respective mixed-traceless pair fibers). Let P',Q' be the corresponding actual products along θ+δ_j on JUST this block. In real lifts the shift at the start is e_−=B^(−J_−)(q_h(d_j)−d_j), at the end e_+=B^(J_+)q_h(d_j). Both uniquely small torus lifts by (7). Define real finite comparisons at center

    U_J=P' T_pair(e_−) P^*,
    S_J=Q'^* T_pair(e_+) Q.

These are unitary maps from the unshifted center fiber to the shifted center fiber. The two real arguments at center differ by integer d_j and are the SAME torus point. Direct exact cancellation yields the identity between end/start-transported shifted block product and the true centered finite loop:

    T_pair(e_+)^* Q' P' T_pair(e_−) = Q S_J^* U_J P.            (8)

No approximate commutativity is used. Both endpoints are identified using actual flat translations; scalar projective factors disappeared before forming adjoint tensors.

Let e=q_h(d_j)−s, small real. The true infinite stable S and unstable U at s,u have common target ξ+s (mod Z²); align them both to the shifted target ξ+q_h(d_j) by T_pair(e). Their finite comparisons through J_+ and J_− differ from S_J and U_J by at most Cτ Q_N λ^(max(J_+,J_−)−h). Indeed compare each shifted orbit ξ+s vs ξ+s+e using (5) with B^t e along the finite length; telescoping the flat T_pair and unitaries costs the geometric sum. For the unstable side repeat in backwards time with u, u+e and B^−t e; the same (5) follows by adjoints. Infinite true tails cost Cτ Q_N λ^−min(J_+,J_−) by summing (5) along the true contracting leaves. Since both target alignments are the same T_pair(e), they cancel in S_J^*U_J. Hence uniformly in all labels and base

    ||S_J^* U_J − W_pair,d_j(ξ)||
       ≤ Cτ Q_N[λ^−min(J_+,J_−) + λ^(max(J_+,J_−)−h)].       (9)

The first factor is polynomially small for sufficient K_0, the second exponentially small because J_±=O(log N), h∼N.

## 4. All shifts together: exact Haar labels, unitary error not classical entropy

For each t in block j, consider its other shifts δ_l(t)=B^t δ_l, l≠j. Their small torus lifts e_l(t) are uniquely determined and uniformly bounded in sum by C Q_N λ^−L_N/2 (absorb constant shifts of endpoints into C) by (7) and the uniform geometric sum over separated circular centers. They are smaller than a fixed injectivity radius, and for consecutive dates *inside the inclusive block* they satisfy e_l(t+1)=B e_l(t) as real vectors: both sides represent the same torus point, are sufficiently small under fixed ||B||, so their integer difference is zero. Thus total nonmain shift e(t)=Σ_{l≠j}e_l(t) obeys the same exact real recurrence. The pointwise transported comparison (5) between the all-shifted and single-main shifted trajectories on this block costs Cτ |e(t)|. Telescoping the actual unitary maps through the block gives op error ≤Cτ (block length) Q_N λ^−L_N/2 between the all-shifted block with endpoint transports T_pair(e) to the single-main block and the latter exact product.

At every boundary t_j, ALL shifts have unique small lifts. Denote their sum by b_j (small real). Inserting the main small shift lift at the block endpoints and then the other shifts composes precisely to T_pair(b_j) because the comparisons are flat on adjoint pairs. Thus after conjugating all exterior endpoints back to unshifted fibers, every true all-shifted block product differs from

    Q_j W_pair,d_j(B^c_j θ) P_j                                  (10)

by the stated O(τ length Q_N λ^−L_N/2) plus (9). Intermediate endpoint transports for adjacent blocks cancel exactly in the complete product. All exact and comparison factors are unitary, hence the total op error is additive, ≤Cτ h Q_N λ^−L_N/2 + Cτ r Q_N λ^(C L_N−h). By taking K_0 sufficiently large and fixed, this is ≤ N^−(D+4) uniformly all bases and labels for large N. We do NOT multiply this error by any exponential number of roots: it is a physical operator bound for one complete product. Since δ is exactly anti-periodic, b_r=−b_0 as real vectors (small lifts at dates h and 0, opposite torus points). Therefore the transported closing swap equals the original unshifted swap by (3). The traces of all-shifted and transported return agree exactly. With D_N<N⁴, trace comparison error is ≤N^−D.

For completeness if some t_j includes a half-integral representation on a seam, all work above uses the genuine fiber, and any integer change of real lifts obeys (1). At every seam where a small transport is used its lift is unique. The sign of the periodic root at t=h is precisely why b_r=−b_0, not b_r=b_0. There is no dropped scalar or bare signed factor in the target pair trace.

Now fix θ. The auxiliary independent labels only index allowed anti-root translations of its actual deterministic orbit; (10) is uniform for ALL such tuples. Expecting its ordered product over independent d_j gives the ordered product of the mean loop blocks (orientation fixed by time), each of norm ≤1−g_N on E_pair^00 by (G), since its unshifted P_j,Q_j are isometries. Closing swap is likewise isometric. Thus from exact (4) and dimension D_N

    | E_{d_0,...,d_(r−1)} [F_(2h)(θ+Σ δ_j)−1] |
        ≤ D_N (1−g_N)^r + N^−D,                              (11)

uniformly θ∈Θ_(2h,h). We have only used finite products of operator means at fixed actual bases. We did not assume independent phase-space coordinates or independent periodic trajectories. For each fixed label tuple, addition by Σδ_j permutes the ENTIRE finite group Θ_(2h,h), with uniform Haar exactly invariant. Therefore

    | |Θ_(2h,h)|^−1 Σ_{θ∈Θ_(2h,h)} F_(2h)(θ) −1 |
        ≤ N⁴ exp(−g_N r) + N^−D.                             (12)

The assumed Ng_N/log²N→∞ makes g_N r≫log N uniformly on the fixed clock band. The RHS is o(1). Relay (19.5) gives, on this same band, the true signed Half trace Tr(S K^h) equal to the full group mean F−1 plus O(e^(−cτN)), which is o(1) under literal fixed τ. Thus all originally normalized weighted Half clock sums on a fixed positive compact band vanish, even with arbitrary bounded clock-dependent factors; multiplying at most O(N) terms by the canonical N^−2 normalization certainly preserves o(1). If Half normalization uses the stronger all-h band with h=o(N) endpoints, treat those separately with the actual existing endpoint bounds rather than silently extending this argument to h< aN. No conclusion on the distinct primitive J₂ sum is inferred.

## 5. Fundamental boundary

The missing premise is the quantitative gap (G) on the true mixed traceless-traceless paired holonomies at ALL bases. The general cyclic group argument here is robust once (G) holds; crucially its weight/trace scale is N⁴, not exp(Hh). Neither the exponential entropy-size sparse return subset theorem nor the relative scalar weighted anti-fiber block contraction afforded this normalization. However a one-copy expander or a phase-uniform crossed TWO-leg gap alone does not force the FOUR-leg adjoint tensor gap; high-rank correlated invariants can persist. The proof intentionally leaves the real remaining science at that paired gap, and does not present it as proved. The group structure, localized actual shifts, all-base translated cocycle, fractional deck/swap exactness, and genuine physical trace identity are explicit. This is a sufficient actual-native Half bridge, not a proof of (G), J₂, or actual BGS universality.
