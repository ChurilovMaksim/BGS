# Actual affine displacement spectral-projector escape, rank-one split eigenbasis mixing and uniform two-time collision factorization

**Stable claim:** BGS-TRACE-1189


## 1. All affine cosets escape every shrinking spectral arc of Ad U on traceless space

Let Q=Ad(U_N) unitary on matrix space with normalized HS inner product. P_s orthogonal projection onto split displacement x−y=s, affine split-Weyl coset. Let P_scalar proj onto I (norm1), H'=I^⊥ traceless common reducing space, P'_s=P_s for s≠0, P'_0=P_0−P_scalar. All ranks≤N; partition H'. Write E'_I(Q) spectral projection of Q restricted H' for any angular circle arc I.

Claim for any deterministic δ_N→0, uniformly over s∈Z/N, arcs length≤δ_N,
||P'_s E'_I(Q) P'_s||op→0.                          (1)
Also uniform over any fixed finite union S of colors instead of s, with P'_S sum. A slowly growing number permitted by diagonalization, no uniform rate. In particular holds for exact fixed-space E'_1 (eigenphase1); take arc around0 of radius tiny.

Proof by contradiction/sequential uniformity. For any coset sequence s_N choose shortest centered Weyl integer label in it. After subsequence either this label is constant fixed nonzero u (or a finite set if finite union), all other labels escaping by lattice spacing c√N, or every label escaping; s=0 scalar excluded and high. TRACE1181 §1 gives for EVERY fixed h≥1, high-input block of Q^h between affine cosets op→0, low-to-high by ordinary fixed-mode Egorov Fourier tail, fixed low-low entries converge to classical inverse Koopman matrix on bounded Fourier modes. Thus on P'_S, for each fixed nonzero h, compression converges in norm to finite matrix (B^* T_F^{-h} B) on bounded fixed mode span B, direct-sum zero on remaining high; negative h by adjoints. h=0 compression identity everywhere. For finite union, block sum constant finite, need no long clock approximation. This is verbatim established TRACE1181 decomposition, now used for spectral projectors not contact return.

For fixed integer H≥1 and center θ_N of shrinking arc I, define positive operator Fejér filter
F_{H,θ_N}(Q)=H^{-2} (sum_{j=0}^{H−1} e^{-ijθ_N}Q^j)^*(sum_{j=0}^{H−1} e^{-ijθ_N}Q^j).
Spectrum multiplier f_H(φ−θ_N)=|H^{-1}Σ_j e^{ij(φ−θ_N)}|²≥0, equals 1 at center. Uniform on I, f_H≥1−o_N(1) for H fixed via δ_N→0. Hence (E'_I≤(1+o_N) F_{H,θ_N}(Q)) on H'. Take further θ_N→θ modulo circle. Compress P'_S and use fixed h Fourier blocks above. High component limit H^-1 I (h=0 only); bounded finite span compression of classical F_{H,θ}(T_F^{-1}) with same filter. Therefore
limsup_N ||P'_S E'_I P'_S|| ≤max(1/H, ||B^*F_{H,θ}(T_F^{-1})B||).
Classical native F exponentially mixing (or weak mixing enough) for Haar, all nonzero fixed Fourier modes centered; each diagonal scalar spectral measure for such mode has no atoms since correlations→0 (Wiener Cesàro or standard mixing spectral characterization; direct Fejér expectation tends to0 by H^-2 Σ_{j,k} correlations, bounded Cesàro absolute means→0). In fact uniform in θ follows latter triangle bound independent θ. Each finite-span matrix positive, norm ≤trace, diagonals→0. Thus as H→∞ limsup zero. If uniform claim failed, a subsequence with bounded/escaping labels and moving centers as above would contradict. Finite union same. Slowly growing union cardinality follows diagonal choice K_N→∞ with bounds for each fixed K (and chosen δ_N sequence), no numerical rate asserted.

This differs from previously audited physical position/maximal-color quasimode escape: here Q spectral arcs of EIGENPHASE DIFFERENCES on full matrix space, each arithmetic affine displacement color, scalar removed, not just U eigenvectors. It is an exact native consequence of all-fixed-power FIO plus classical mixing.

## 2. Entire spectral-to-split position transition is asymptotically rank one

Let ψ_j any orthonormal eigenbasis of actual U', C_N(x,j)=|ψ_j(x)|², doubly stochastic. Let P_D=P_0 split diagonal matrix algebra and P_Ψ projection onto eigenbasis-diagonal matrix algebra span {√N |ψ_j><ψ_j|} in normalized HS. Their orthonormal change Gram entries against {√N |x><x|} exactly C_N(x,j). Scalar common; centered compression (P'_0 P_Ψ P'_0) matrix ((C_N-J_N)(C_N-J_N)^T) on centered ℓ², where J_N all entries1/N. Even if multiplicities, P_Ψ−P_scalar≤E'_1(Q) since all eigenbasis-diagonal matrices commute with U (actual simple spectrum makes equality but not needed). Hence (1) yields
[
  ||C_N-J_N||_{op}^2=||P'_0 P_Ψ P'_0||≤||P'_0 E'_1(Q)P'_0||→0.
	ag2
]
This is full global basis-mixing norm, stronger than max individual |ψ_j(x)|²=o(1), and uniform any eigenbasis if degeneracy. For any vector v of spectral labels (e.g. spectral phase interval indicator), ||C v−Jv||₂ ≤o(1)||v−mean v||₂. Same for transpose, actual position-to-spectral transition. Do not interpret as rate O(N^−a), local cluster exclusion or random matrix eigenbasis.

## 3. Every actual long unitary power has diffuse traceless displacement mass

Put q_m=tr_N U'^m, Y_m=U'^m−q_m I. Exactly Y_m∈E'_1(Q) for every integer m, ||Y_m||²_{2,N}=1−|q_m|². Let
δ_N=sup_s ||P'_s E'_1(Q)P'_s||→0.
Then for all signed m, s,
||P_s Y_m||²_{2,N} ≤ δ_N(1−|q_m|²),                 (3)
since ||P_s' E'_1||²=compression norm and Y traceless. Sum over s exact residual norm. This includes uniform diffuse over slowly growing sets if use finite-union version above. For s=0, Y orthogonal scalar, norm decomposition
N^−1Σ_x |(U'^m)_{xx}|² = |q_m|² + O(δ_N(1−|q_m|²)).
For s≠0, N^−1Σ_x |(U'^m)_{x,x−s}|²≤δ_N(1−|q_m|²). Hence actual long powers' entire diagonal return excess over coherent scalar tends zero uniformly; off-diagonal displacement color weights diffuse even at early Pell clocks and arbitrary late clocks. This result concerns HS powers matrix displacement mass, not path displacement empirical distribution and not unmarked spectral pair mass.

## 4. Exact uniform normalized two-time collision moment factorization

For actual S₂ target in polynomial diffuse collision note, define per pair times m,h
L_{m,h}=N^−1Σ_{a modN}|Tr(Z^a U'^h Z^{-a} U'^{m-h})|².
This is the exact nonnegative displacement repeated-color subtotal at those two dates. Modulation diagonalizes P_s, so normalized Parseval gives
L_{m,h}/N² = Σ_s |〈P_s U'^{h-m},P_s U'^h〉_{2,N}|².
Indeed trace/N =〈U'^{h-m},Ad(Z^a)U'^h〉, character e_N(as). Set r_s=〈P_s Y_{h-m},P_s Y_h〉. For s=0 scalar orthogonal and coefficient (b_0=\bar q_{h-m} q_h+r_0). For s≠0 coefficient=r_s. Bounds by (3) and sum over s:
|r_0|≤δ_N sqrt[(1−|q_{m-h}|²)(1−|q_h|²)],
Σ_s |r_s|²≤δ_N(1−|q_{m-h}|²)(1−|q_h|²).
Therefore uniformly all integers m,h,
[
  L_{m,h}/N² = |q_h q_{m-h}|² + E_{m,h},qquad |E_{m,h}|≤3δ_N→0.
	ag4
]
More precise error (2δ_N|q_h q_{m-h}|sqrt{(1−|q_h|²)(1−|q_{m-h}|²)}+δ_N(1−|q_h|²)(1−|q_{m-h}|²)). This is complete actual two-time collision factorization at normalized scale, from intrinsic commutant diffuse structure; not independent-phase assumption or replacement of long Q by classical.

For m~N, full S_{2,m}=(m−1)^−1Σ_{h=1}^{m−1}L_{m,h}. Native all-start short trace Bessel/Fejér cap gives averaged |q_h|²=O(1/log N), hence
S_{2,m}/N²≤O(1/log N)+3δ_N=o(1)
uniform m in compact positive Heisenberg band. (This is meaningful relative bound on full collision moment but not order-one unnormalized S2.) Exact positivity S2≥|p_m|²/N remains too weak after this bound: p_m normalization gives |q_m|²≤N ×[o(1)] which may exceed1. To reach full canonical O(1), need cancellation/estimates at finer scales, especially error (O(N^{-2})) for S2, not available. We do NOT claim form factor improvement from (4) alone. This identifies how scalar revival amplitudes q_h q_{m−h} enter collision statistics and separates residual diffuse matrix color mass.

Priority note: block Fejér spectral-concentration/quantum-ergodicity argument standard technique; actual new application uses all affine split-Weyl coset FIO on Q plus mixing to obtain global centered C op norm and uniform long-power collision factorization. Existing native one-step B rank-one and entropy did not address C. No first-ever claim. Audit requested on uniform bounded/escaping spectral projector proof and exact normalized twirl; all inputs TRACE1181 already audited.
