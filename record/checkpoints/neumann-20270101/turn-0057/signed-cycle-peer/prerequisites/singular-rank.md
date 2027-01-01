# The full-fiber physical anti-return bridge needs only a sublinear near-unit singular rank, not a full paired gap

This companion uses the exact full-fiber physical construction `native_anti_periodic_paired_holonomy_full_fiber_signed_trace_bridge.md`, SHA04f42149d3ec8cda649b9f629240b00deef1940384dfdcacf29d9d5bf38f9b0a. The true signed Half normalization is N^−2 times an O(N)-length clock sum. Thus the relevant target is o(N) per proportional h, rather than the stronger mean F−1=o(1). The stronger gap premise (G) there can be weakened to a **near-unit singular rank cap of o(N)** in the physical mixed traceless-traceless pair channel. This permits many high-rank collective residual modes and does not require the entire paired holonomy group to mix at a uniform rate. It does NOT prove that cap on native broad squares, nor native Half unconditionally.

## 1. General dimension-independent product principle

Let A_j, j=1,…,r, be arbitrary contractions between consecutive complex Hilbert spaces of the same finite dimension D. Let s_i(A_j) be descending singular values. Suppose on a subset I⊂{1,…,r}, for each j∈I at most k_j singular values exceed 1−γ_j, where 0<γ_j≤1. No normality, self-adjointness, independence, common invariant eigenspace or alignment is assumed. By the elementary singular value decomposition in the exterior power, for every 1≤k≤D

    ||∧^k A_j|| = ∏_(i≤k) s_i(A_j)
                 ≤ (1−γ_j)^((k−k_j)_+)       (j∈I),
    ||∧^k A_j||≤1 otherwise.

Exterior powers respect composition. Thus for the ordered product P=A_r…A_1,

    s_k(P)^k ≤ ∏_(i≤k) s_i(P)=||∧^k P||
             ≤ exp[−Σ_(j∈I) γ_j (k−k_j)_+].                   (1)

The first inequality uses descending order and remains valid when rank is <k (then both products zero and s_k=0). If all qualifying k_j≤k_* and γ_j≥γ, then for every k≥max(1,2k_*)

    s_k(P) ≤ exp(−γ |I|/2).

The first at most 2k_* singular values are ≤1, giving the unconditional trace-norm bound

    ||P||_1 ≤ 2k_* + D exp(−γ |I|/2).                          (2)

When k_*=0 one may use the stronger direct exp(−γ |I|) bound; (2) also holds. This is a purely finite matrix estimate for varying source and target singular spaces. It does not sum pointwise off-diagonal matrix elements, and no dimension factor enters the loss term except D in the final trace count.

## 2. Application on the entire actual anti-root Haar fiber

Keep blocks and labels from the exact source. For each fixed starting θ in the whole genuine anti group Θ_(2h,h), the expected transported paired return is approximated in op norm to any prescribed fixed inverse power by the ordered product of true physical mean loop blocks

    A_j(θ)=Q_j(θ) Φ_(B^c_j θ) P_j(θ),
    Φ_ξ=E_d[ Ad W_(Zd)(Zξ) tensor Ad W_(−Zd)(−Zξ) ],

on E_pair^00 of dimension D_N=(N²−1)² < N⁴. Here the exact loop dictionary, opposite labels, actual closing swap, and all auxiliary labels are precisely as in the pinned source. Each P_j,Q_j is unitary between the appropriate actual fibers, so its singular values are exactly those of Φ. The operator approximation cost was uniform before averaging; choose K_0 fixed large enough for trace error N^−D (any fixed D>0), and keep r∼h/(K_0 log N).

Assume there exist k_N=o(N), γ_N>0 with Nγ_N/log²N→∞, such that for every relevant θ a fixed positive fraction of its block centers j (or at least c h/log N with fixed c>0) satisfy

    #{singular values of Φ_(B^c_j θ) > 1−γ_N} ≤ k_N.            (R)

A sufficient simpler premise is the same bound at EVERY base ξ. No gap is required for the first k_N singular directions. Apply (2) to the physical mean product, with nonqualifying blocks of contraction norm1. Because the closing swap is unitary, the absolute value of its trace with this product is ≤the trace norm. By the exact scalar-sector subtraction and auxiliary translation averaging in the parent bridge this gives

    |E_{d_j}[F_(2h)(θ+Σ δ_j)−1]|
      ≤ 2k_N + N⁴ exp(−cγ_N h/log N) + N^−D = o(N),            (3)

uniform θ and h in fixed positive compact h/N band. In the exponent the assumed γ_N dominates log²N/N, so the exponentially written second term is in fact o(1). Exact finite Haar invariance under the sum of all allowed labels, and relay (19.5), give the desired actual signed Half per-clock estimate o(N). Hence the original N^−2 normalized clock sum, with arbitrary bounded clock weights on this band, tends to zero. This uses full physical root normalization, no positive exponential orbit-pair mass and no sparse subset substitution.

More generally, make the qualification trajectory-dependent. Let I_θ be the qualifying blocks and (\Lambda_θ(k)=\sum_j γ_j(θ)(k−k_j(θ))_+\). Exact (1) gives a per-trajectory upper bound \(\sum_{k≤D_N}\exp(−\Lambda_θ(k)/k)+N^{−D}\). Independently of this bound one always has \(|E_d(F−1)|≤N²+1\) since it is an average of genuine physical trace squares (not a surrogate operator trace). Thus the minimum of these two bounds can be averaged over the exact anti group. In particular (3) need hold only outside anti-root Haar proportion o(1/N); the exceptional contribution is o(N) by the true N² cap. A merely positive global frequency of good bases, without a quantitative orbit-frequency estimate on this anti group, does not justify such an exception bound. No claim is made for low-h seams without existing endpoint estimates.

## 3. Remaining actual premise

The maintained scalar four-leg moment estimates give polynomially many near-unit directions but presently at the larger scale O(N^{2−c}), not o(N). A projected low-rank small-set expansion alone does not bound the number of near-unit singular values of this complete physical channel. In particular exact all-base joint projective group generation (a qualitative fixed-dimension assertion) supplies no dimension-polynomial rank or rate. The new sufficient rank target (R) is strictly weaker than a full gap (G) but still genuinely requires new native analysis. It aligns the full-fiber trace normalization with the actual half-clock survivor rank program. This result is not a claim that the principal native signed sum or Sine₂ is resolved.
