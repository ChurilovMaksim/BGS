# Exact four-point graph-memory robustness and the inverse-clock stationary degeneracy

The independently reviewed Dirac source 53dd4fabc6003811e96db78a0470afe7b08923127534dbe2bfe403171b787875 (review in BGS commit545dbdb6, path record/checkpoints/dirac-20270102/turn-1918/planck_defect/review/peer_fourpoint_graph_equality.md) gives a positive four-point graph memory of trace O(1/N), exact invariant-compressed drift identity and equal phase-label canonical contribution 8/3. Its review is recoverable; the source itself was not present among the changed paths of checkpoint/dirac-20270102-turn-1900 compared to main (seven ahead at inspection). The following argument reconstructs and isolates the relevant EXACT four-point kernel algebra and proves a robust obstruction specifically for these memory inputs. It does not claim the literal comparator is the native map or solve its signed distinct-label problem.

## 1. Four-point memory: a rank-one vector kernel, not multiplication by a graph symbol

Let H be the ordinary physical Hilbert–Schmidt space with its usual vector norm. Put v_m=vec(U^m)/√N, e0=vec(I)/√N, q_m=Tr(U^m)/N. Let W:H→L²(X) be the actual doubled coherent isometric analysis, with any fixed choice of physical phase convention, and P the unitary pullback of the fixed classical measure-preserving graph dynamics T=F×F. The four-point analysis of a vector v is the rank-one integral kernel |Wv><Wv|. Define
    K_d=W* P^d W,                      ||K_d||≤1,
    B_d(v)=W* P^d |Wv><Wv| P^{-d} W = |K_d v><K_d v|,
    B(v)=B_0(v)=|v><v|,
    C_H(v)=H^-1 sum_(d=1)^H B_d(v).
This is exactly the four-point reanalysis structure of the reviewed result. In particular it is not the positive quantization W*M_(a∘T^d)W of a single-position scalar mark. Both are legitimate but distinct. A harmless sign reversal of pullback convention simply reverses d throughout.

For the literal one-step amplitude v=v_1 the reviewed result establishes Tr C_H(v)≤C/N for H comparable to N. This is equivalent to the mean squared reanalysis norm bound. The obstruction below uses only this trace conclusion of the genuine graph localization proof, not a purported preservation of its stronger pointwise graph tube premises.

Let Q=Ad U on H and Γ its fixed projector. Define the four-point classical kernel potential
    G_H(v)=sum_(d=0)^(H-1) (1-d/H) P^d |Wv><Wv| P^(-d).
Set D_H(v)=Q^{-1} W*G_H(v)W Q − W*P G_H(v)P*W.
Direct telescoping gives
    Γ D_H(v) Γ = Γ[B(v)−C_H(v)]Γ.                          (1)
Indeed subtracting the translated triangular kernel leaves the zero-th term and weight −1/H on each d=1,...,H, and ΓQ^{±1}=Γ. The same algebra holds for any other physical unitary Q' induced by U', keeping the very same W,P. No dynamical covariance of the four-point kernel under Q has been used or inferred.

## 2. Stability of the EXACT memory trace and clock error at microscopic operator surgery

Suppose U' is any unitary with ||U'−U||op≤C/N. For normalized one-step v'=vec(U')/√N,
    ||v'−v||≤||U'−U||op≤C/N.
Since K_d is a contraction for every d, including d~N, we have
    Tr C_H(v') = average_d ||K_d v'||²
                ≤2 Tr C_H(v)+2||v'−v||² = O(1/N).           (2)
This uses precisely the rank-one four-point construction. It does not assume U' has the original classical graph tube localization; that stronger input is not needed to preserve the resulting memory cap. The fixed coherent isometry and true classical T are unchanged.

The actual short-clock Bessel estimate used in the review is that on any consecutive block of K=⌊c log N⌋ clocks the Gram operator of the normalized physical clock vectors is bounded uniformly. Equivalently a sufficient input is the actual short normalized trace bound sum_(1≤d≤K)|q_d|≤C; it follows from the native short coherent autocorrelation estimate by coherent trace averaging. Translation of a clock block changes no Gram entry. The same bound holds for U': by exact unitary power telescoping,
    ||(U')^d−U^d||op≤|d|C/N,    |q'_d−q_d|≤|d|C/N.
Thus the short Gram absolute row sum changes by O(K²/N)=o(1). Subdividing any O(N) calendar into O(N/K) short consecutive blocks proves
    ||sum_(m in calendar) α_m |v'_m><v'_m|||≤ C N/K
for every uniformly bounded nonnegative weight α, where here v'_m=vec((U')^m)/√N. Compressing each vector by P_c=I−|e0><e0| cannot increase the operator bound. Pairing this positive operator with C_H(v') and using (2) costs O(1/K). This is precisely the trace-times-clock-Bessel mechanism of the original review, robust at the relevant scale. If the literal |q_1|=O(1/N), its comparator value also is O(1/N).

For v'_{m+1}, exact inner product with v' is q'_m (up to a common harmless conjugation convention). After identity removal the difference in squared modulus is at most
    2 |q'_1| |q'_m| |q'_{m+1}| + |q'_1|² |q'_{m+1}|².
Summing the fixed bounded weight over O(N) dates and applying Cauchy and the same clock Bessel bound to e0 yields O(1/K). Thus the traceless drift readout (1) with v' and Q'=Ad U' recovers the comparator canonical V'_N, with the same o(1) memory/identity-removal errors as in the actual native argument. This is an exact algebraic comparison with the same genuine coherent and classical objects; it is not a substitution for the original fixed physical U in the conclusion.

## 3. Equal-label contribution remains 8/3, but the canonical value can be wrong

Assume a simple unitary or use a chosen orthonormal eigenbasis, w_i=vec(P_i) its normalized rank-one eigenprojector vectors. Write z_i=e^(i theta_i). The equal-phase-label part of the uncompressed clock outer product v_{m+1}v_{m+1}* is
    N^-1 sum_i |w_i><w_i|,
independent of m. After identity compression use P_c on both sides; do not identify this diagonal with the diagonal of an independently renormalized centered vector. On a simple comparator Π=Σ_i |w_i><w_i| is exactly Γ' and commutes with P_c. The equal-label contribution to the weighted drift readout is therefore
    (N^-1 sum_m w(m/N)) Tr[P_c Γ' D_H(v') Γ' P_c].
Using (1), v' fixed by Γ', (2), and |q'_1|=O(1/N), the trace equals
    ||P_c v'||² − Tr[P_c Γ' C_H(v') Γ' P_c] = 1+O(1/N).
Since the actual canonical weight is w(t)=16(1−4|t−3/2|)_+², its integral is 8/3. Thus exactly the same equal-label limit 8/3 survives on every such simple comparator which preserves the reviewed input estimates.

Choose M_N nearest integer to 3N/2, and round each genuine eigenangle to the nearest point of the M_N-clock (angular error at most π/M_N). If several phases round to the same point, choose distinct additional offsets of absolute value ≤N^-3 radians, preserving the original eigenbasis. The resulting U_N^sharp is simple and ||U_N^sharp−U_N||op=O(1/N). At the single actual integer clock M_N each rounded eigenphase has M_N-th power 1 before the tiny offset; its offset costs O(N^-2), uniformly. Hence |q^sharp_(M_N)|≥1−O(N^-2). The canonical nonnegative sum therefore satisfies
    liminf_N V_N(U_N^sharp) ≥16,
whereas the equal-label drift contribution is still 8/3 and the memory/centering errors are o(1). In particular the distinct-label compressed drift contribution on this family is ≥40/3+o(1) in liminf. The earlier nearby-surgery spike result already establishes spectral countermodels; the new point here is the explicit preservation of the reviewed FOUR-POINT graph kernel memory trace and telescoping drift, with the SAME physical W,T and robust Bessel readout. Even if the original graph tube assumptions distinguish U from U^sharp, their resulting four-point cap plus the exact drift structure do not. Any additional sufficient estimate for the actual distinct-label term must use non-robust signed phase information beyond these conclusions.

## 4. Why forward nondegenerate stationary sewing does not directly evaluate the pair target

There is a separate exact obstruction to importing the newly proved complete forward opposite-Weyl stationary sewing as a direct evaluation of the canonical pair. Orthogonality of ordinary physical Weyls gives the exact identity, for any matrices A,B,
    (1/N) sum_k Tr(W_k A W_k* B) = Tr(A)Tr(B).
Thus |p_m|² is the complete one-trace Weyl twirl with A=U^m, B=U^{-m}, not the product-of-two-forward-traces opposite insertion whose nondegenerate joined target has positive total clock.

In the latter forward stationary geometry, the exact stationary Hessian factor is
    I+(A_cl−I)^(-1)+(B_cl−I)^(-1),
where A_cl,B_cl are the actual segment linearized maps, and its nondegeneracy follows from the exact identity with A_cl B_cl−I for a true hyperbolic joined forward root. Attempting to use this factor for positive/negative equal clocks at the cancelling joined trajectory gives B_cl=A_cl^-1, and
    (A_cl^-1−I)^(-1) = −(A_cl−I)^(-1) A_cl,
    I+(A_cl−I)^(-1)+(A_cl^-1−I)^(-1)=0
whenever the single segment inverse exists. If it does not, the antecedent already fails. Hence the ordinary two-dimensional stationary Hessian is identically zero at the exact cancelling joined branch; the zero-total-clock join is a fixed manifold, not a hyperbolic isolated root. Neither the finite-divergence stationary Ward nor the Gaussian stationary remainder theorem upgrades this degenerate case by analytic continuation. A separate clean/flat stationary law, or a genuine positive-clock secular reflection with its remaining signed terms, is needed. This is a geometric reason the forward sewing advances do not yet bound the direct canonical distinct-label scalar.

## 5. Scope

This proves an obstruction to sufficiency of a SPECIFIC exact four-point memory cap and drift argument, not an obstruction to the literal native map satisfying Sine₂. The comparator retains a true common-origin spectral measure and the genuine eigenbasis/coherent analysis/classical map in these formulas, but changes the unitary at microscopic operator scale. No comparator is presented as the actual fixed-tau map. The actual unknown distinct-label contribution and the flat inverse-clock signed stationary mechanism remain open.
