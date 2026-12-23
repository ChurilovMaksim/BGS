# Exact high-entropy Weyl offset holonomy and two-seam near echoes

**BGS-TRACE-1063.**

Literal U=KM, fixed tau=10^-80, zero characteristic, N=41^n, b=40, m=br asymptotically in the canonical band, 41∤m. The results here sum all offset profiles in a holonomy chamber coherently, not a preset profile library. They give a native high-entropy aggregate and an exact near-rotation subtraction in that aggregate. They do not evaluate the true FAR/no-common remainder.

Use ordinary Weyl D_v, with D_vD_w=e_N(σ(v,w)/2)D_{v+w}; write χ_ξ(w)=e_N(σ(ξ,w)) and normalized Hilbert--Schmidt inner product. The cat satisfies M D_v M*=D_{Sv}. A word is the chronological product W_{u_0}⋯W_{u_{m-1}}, so set
 A(u)=Σ_{j=0}^{m-1} S^j u_j,   D=A(v)−A(u).
The opposite convention merely reverses the weights consistently. For a fixed offset δ=v_j−u_j the doubled transfer K_δ sends grade w to Sw−δ times the exact native coefficient. Thus at a fixed pair profile, its product has a nonzero diagonal only at (S^m−I)w=D. At the good clocks S^m−I=41J with J invertible over Z/N, so possible D are precisely 41G, and K=ker(S^m−I)=(N/41)G has R=41² elements. For each fixed D its complete class has N^{2m−2} profiles before native coefficient zeros, because the total offset sum linear map onto G has one identity coefficient; the D outside 41G have zero trace score.

## 1. Complete signed holonomy chamber, with no profile census

Sum all profiles at a given holonomy before absolute. At every Weyl start grade w all terms in its diagonal return have the same D=(S^m−I)w, and summing all offsets gives the actual adjoint U⊗bar U. Hence the exact ordinary signed chamber score is
 H_D=Σ_{w:(S^m−I) w=D} ⟨D_w,Ad(U)^m D_w⟩.
Let P_m(x)=|k_x(U^m)|² where U^m=Σ_x k_x(U^m)D_x in the normalized orthonormal Weyl basis, not the incoherent m-kick law. Orthogonality gives ⟨D_w,Ad(U)^m D_w⟩=Σ_x P_m(x) χ_x(w). If w_D is any solution, summing over K=w−w_D gives
 H_D=R Σ_{x∈41G} P_m(x) χ_x(w_D).
In particular H_0=R Σ_{x∈41G}P_m(x)≥0. The chamber l² norm under counting measure is exactly
 Σ_{D∈41G}|H_D|² = R N² Σ_{x∈41G} P_m(x)²,
by Fourier orthogonality on G/K and its dual 41G. Summing all H_D returns N² P_m(0)=|Tr U^m|². The latter is not controlled by merely bounding residue moments P_m on a finite quotient or applying the small per-profile contractions after count. This chamber decomposition is a finite Fourier transform, so without the actual coherent deck of U^m phase cancellation across chambers is still required. In particular full independent-offset integration does not retain the per-profile scalar contraction: it becomes the unitary adjoint on all traceless grades.

## 2. Two exact seam insertions for a near physical rotation

Fix h∈{0,…,m−1} and write the lower word in the cyclically aligned array w, so v_j=w_{j+h mod m}. A mismatch mask E is the set of aligned dates with w_j≠u_j. On an equal date use T_j=K_0; on an unequal date use T_j=B_0=Ad(U)−K_0, the actual sum of all nonzero offset transfers. These are exact matrices before any estimate. Let A=[0,h), B=[h,m) and T_A,T_B their chronological mask products (empty product I). In the Fourier-weighted sum multiply each original trace pair by χ_ξ(D), where D always uses the same fixed original roots. Put e=(I−S^(−m))ξ and let L_{−e},R_e be left/right multiplication by D_{−e},D_e on Hilbert--Schmidt space respectively. Then the exact weighted score of this mask is
             Tr_HS( T_A R_e T_B L_{−e} ).                        (1)

Here are both seam phases. Use gauges Γ_j(X)=D_{x_j} X D_{y_j}*, with x_j=−S^(−j)ξ and y_j=−S^(h−j−m)ξ for j<h, y_j=−S^(h−j)ξ for j≥h. On each segment independently extend its formula to its terminal boundary. Within a segment x_{j+1}=S^-1x_j, y_{j+1}=S^-1y_j; hence Γ_jT_jΓ_(j+1)^-1 implements exactly χ_{x_j}(u_j)overline(χ_{y_j}(w_j)) via Weyl conjugation at each letter. The product of these positional weights is χ_ξ(A(v)−A(u)). The lower physical root has been rotated in the trace, legally even after attaching these scalar weights to its letters. Cancelling internal gauges leaves Γ_{h,-}^-1 Γ_{h,+} (right Weyl grade e) and Γ_m^-1 Γ_0 (left Weyl grade −e) after cyclicity. Their ordinary Weyl scalar factors are e_N(−σ(ξ,S^-mξ)/2) and its inverse. This proves (1), including h=0 by assigning the coincident seam factors to the empty segment.

K_0 fixes the identity-grade vector Ω and has norm ≤q_tau<1 on Ω⊥ by the actual one-kick Weyl gap. B_0 annihilates Ω, preserves Ω⊥ and has norm ≤2. Choose a fixed δ>0 sufficiently small that
 H(δ)+δ log 2+(1/2−δ)log q_tau < 0
with a strict margin; d=floor(δm). In any mask with at most d mismatches and at least one mismatch in the longer segment (length ℓ≥m/2), the longer segment annihilates Ω, and its norm is at most 2^{j_long}q_tau^{ℓ−j_long}. The other segment has norm ≤2^{j_short}; the seam factors are unitary. Sum the ordinary trace bound N² times this product over all masks: at most N² exp(−c_tau m), uniformly in ξ and h. This is an aggregate over all native offset values at every allowed mismatch, and uses no profile count. In the remaining masks the longer segment is entirely equal, and K_0^ℓ may be replaced by P_Ω at cost again N² exp(−c_tau m) after summing mask factors. Let k=min(h,m−h), and define H_{k,d} to be the sum of all chronological products of K_0 and B_0 of length k with at most d occurrences of B_0. Then the complete fixed-h near Fourier observable is, uniformly,
 ⟨D_e,H_{k,d}D_e⟩+O_tau(N²e^(−c_tau m)) for h≤m/2,
 ⟨D_{−e},H_{k,d}D_{−e}⟩+O_tau(N²e^(−c_tau m)) for h≥m/2.
At h=m/2 either representation is valid with the same error. Fourier inversion on ξ gives the corresponding uniform chamber-wise errors with the normalized counting transform.

If k≤d, H_{k,d}=Ad(U)^k exactly. The near-h chamber score is then the nonnegative pushforward of P_k by x↦+(S^m−I)x for h≤m/2, by the negative map for h≥m/2, up to the displayed exponential error. This sums *all* short-arc mismatch offset profiles and is often highly nonuniform; there is no need to assert that P_k is flat. Positivity is only for the main term in this range. If k≥C_tauδ m for a sufficiently large constant C_tau and δ chosen still smaller so that C_tauδ<1/2, the usual entropy plus q contraction of all k-segment masks with a defect yields
 H_{k,d}=P_Ω+O_tau(exp(−c_tau k))
in operator norm. This follows by requiring d/k≤1/C_tau so H(d/k)+(d/k)log 2+(1−d/k)log q_tau<0. Since e=0 iff ξ∈K, its chamber main term in this interior range is uniform on 41G. The transition δm<k<C_tauδm is an exact truncated two-copy echo, not an ordinary adjoint or a positive measure in general. No step discards it.

## 3. True no-common restricted near law, with exact all-root union validity

Aligned h≡0 mod b has a tuple-grid shared long word whenever the longer segment is entirely equal: it has length ≥m/2 and contains a b-grid interval of length bL. Thus in true no-common the near masks at aligned h necessarily have a defect on the longer segment, and all their weighted scores are exponentially small uniformly in ξ if only this own-alignment veto is imposed. That admissibility depends only on the fine mismatch mask, so may be applied before estimating (1).

At nonaligned h the own tuple-grid common test is absent. Any genuinely foreign common tuple witness at a distinct shift uses a nonidentity cyclic comparison of iid matched original p grades away from the ≤d defect positions. Fix the primary exact mask, ignore its inequalities in absolute bounds, and drop at most 2d comparisons incident on mismatched positions. There remain bL−2d nonloop permutation equations with rank at least one-half that number (even one-quarter is enough). Free defect endpoints cost at most N^{2d} in total by (Σ|κ|)^(2d); trace moduli ≤N². With a further fixed reduction of δ relative to bL/m≈.07 and p_*≤N^-3/4, the resulting absolute error is exp(−cN log N), even summing all proposed starts, h and masks. The same argument for two distinct near roots needs m−O(d) nonloop equations, so the exact once-counted union over h differs by an absolute superpoly amount. Multiplying by any unit character χ_ξ(D) or restricting the absolute errors to a chamber leaves these bounds unchanged. No signed error is restricted to no-common after the fact. Therefore the exact near subset of true fine-b no-common has holonomy measure equal, up to superpoly per chamber, to the sum of the above two-seam echoes over h not divisible by b. It has a uniform middle range, positive pushforwards of genuine early return deck probabilities at the two ends, and the explicit truncated-echo transition. It does not claim uniformity in every chamber for the whole near subset.

## 4. In particular, exact rotations are asymptotically uniform per chamber

An explicit plain iid proof also handles zero mismatches at all h, without any phase decorrelation. Let B_h=Σ_{j<h} S^j u_j and C_h=Σ_{j≥h}S^j u_j, so A(u)=B_h+C_h. Under exact rotation v_j=u_{j+h}, the original physical metaplectic trace support is A∈41G and the ordinary signed word-pair weight is exactly 41² ∏p_{u_j} times this support. The holonomy is
 D=(S^{m−h}−I)B_h+(S^{−h}−I)C_h
   =(S^{−h}−I)A+S^{−h}(S^m−I)B_h.
If h and m−h are at least C_tau,D log N, both independent net laws are TV-close to uniform by the q_tau Fourier gap. Under uniform law and conditional support, B_h remains uniform independent of A, so the second term ranges uniformly over 41G. Thus each internal h contributes |41G|^-1 to every chamber, with arbitrarily high power error. At the O(log N) end h away from zero, the long arc is still uniform up to arbitrary power error; fixing the short arc and the support residue, its long-arc coefficient is S^{±k}−I with k=min(h,m−h)≤C log N. This is a unit if 5∤k, otherwise valuation 1+v_41(k) by the 41-adic lifting formula for λ^5, both axes same valuation. On a given residue fibre a D value therefore has probability at most polylog(N)/N². The h=0 chamber is a point mass, but it is excluded by true no-common. Actual off-grid perfect rotations eligible for true no-common and their once-count thus contribute exactly
                 (b−1)r/|41G| + o(N^-1)
uniformly per D∈41G. This is a positive selected sharp-scale chamber subtotal, not the whole near subtraction or FAR sign.
