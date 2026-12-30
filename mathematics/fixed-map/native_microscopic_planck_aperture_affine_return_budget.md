# The undamped, physically Planck-weighted microscopic angle mass: bare saturation and actual affine-kick comparison

Let p=41, N=p^n, T=5N/p. Use the genuine same-level two-shore Gram contact B on HS, diagonal with coefficients b_N(d)=N⁻¹(q_N*q_N)(d) in the raw periodic Weyl basis W_d/√N, where q_N(d)=|〈g,W_dg〉|² for the actual normalized periodized Gaussian at zero characteristic. Write Q=Ad U, U=e^{isA}M, s=Nτ, τ=10⁻⁸⁰, and Q₀=Ad M. All sums/traces are unnormalized. We control the *original closed* spectral projector, not eigenvalues of (I−B)Q. For every radian arc I of length at most 1/N (any center), on every actual level 1≤n≤25,
\[
\operatorname{Tr}\!\left[B\,\mathbf{1}_I(Q)\right]<10.7. \tag{1}
\]
No eigenspace matching or derivative bound on simple eigenvalues is used. This is a true physical marked cap, not the existing unweighted finite cluster counts of TRACE1013. It does **not** extend this numerical bound to the high fixed-τ tower. More generally the full estimate below is uniform in n and all relative Weyl coefficient shifts, and gives an O(1) Planck-weighted bound throughout any regime with bounded total kick Wiener action as measured by (4). The exact bare maximum on this arc scale tends to 42/5+1/2=8.9, not the trace divided by the full pair dimension.

## 1. Exact positive-definite coset majorant

In the unitary symplectic Fourier convention Ff(u)=N⁻¹Σ_d e_N(ω(u,d))f(d), Fq_N=q_N by rank-one Weyl Parseval. Hence Fb_N=q_N²≥0. For every subgroup H of X=(ℤ/N)² and coset x+H,
\[
0\le \sum_{d\in x+H} b_N(d)\le\sum_{d\in H} b_N(d). \tag{2}
\]
Fourier expand, summing over H; only H^⊥ remains, with character factors of modulus one. At x=0 all are positive. Positivity on labels and in Fourier space are separate ingredients. The bare rotation is Q₀W_d=W_{S d} with S=[[3,4],[2,3]] (or a consistently conjugated convention). Set K_m=ker(S^m−I), B_m⁰=Σ_{d∈K_m}b_N(d)=Tr(BQ₀^m)≥0. For any raw left and right Weyl multipliers,
\[
|\operatorname{Tr}[B\,(X\mapsto W_x\,Q_0^m(X)\,W_y^*)]|\le B_m^0. \tag{3}
\]
Its diagonal in the Weyl basis is supported on the affine congruence (S^m−I)d=y−x; it is empty or a single coset of K_m. Coefficients there are unit phases, not all replaced by one in the mathematical identity. Apply (2) to their absolute majorant. This is the weighted matrix-trace counterpart to the primitive-endpoint arithmetic of TRACE786, not an estimate of the number of unweighted solutions.

For the literal U write its echo U^m M^{-m} as a product of the m conjugates of e^{isA}. Each conjugation by M exactly permutes Weyls. The native Wiener coefficient sum a=Σ|A_u|<1.151 is the actual bound of TRACE813. Expanding absolutely, explicitly including chronological orders and excluding only the all-constant Taylor term, gives
\[
|\operatorname{Tr}[B(Q^m-Q_0^m)]|\le(e^{2a|s|m}-1)B_m^0,\qquad |\operatorname{Tr}(B Q^m)|\le e^{2a|s|m} B_m^0. \tag{4}
\]
The two shores expand separately, so the factor two is required. There is also the exact coefficient-norm version of the second bound with e^{2a|s|m} replaced by the squared actual Wiener norm of U^m M^{-m}. For a nonstationary prescribed sequence U_j=e^{iA_j}M the same estimate applies to the m-step comparison with action Σ_{j≤m}‖A_j‖_W; only the autonomous result is used for the spectral-projector conclusion. No temporal phase cancellation is assumed in the nonzero perturbative terms.

## 2. Microscopic Fejér and the bare zero mode

The known native split arithmetic is exact on this tower: each nonzero raw Weyl label of common coordinate valuation v has orbit length T/p^v; the zero label is fixed. The spectral support of Q₀ is the T-grid, and its largest B-weighted atom is its zero-angle atom
\[
D_N^0=b_N(0)+T^{-1}\sum_{d\ne0}p^{v(d)}b_N(d). \tag{5}
\]
In each unphased orbit, its spectral projector for any available grid angle has diagonal 1/orbit length, and the zero angle occurs in every orbit. Different grid angles are >1/N apart, so this is also the exact maximum bare mass over the stated arcs. At any center θ, F=T⁻¹Σ_{j=0}^{T-1}e^{-ijθ}Q^j has squared modulus at least h² on I with h=sinc(5/164), from its geometric sum and T=N·5/41. Because B≥0, the trace of BF*F bounds h² times the desired mass. Use (4) and conjugation symmetry of the two signs of m, treating m=0 separately. For the bare kernel at angle zero the full-period Fejér average is *exactly* (5). Since Tr B=N, one gets
\[
\operatorname{Tr}(B\mathbf{1}_I(Q))\le h^{-2}\!\left[\frac{41}{5}+e^{2a|s|(T-1)}\!\left(D_N^0-\frac{41}{5}\right)\right]. \tag{6}
\]
Separating the untouched diagonal 41/5 from the perturbative error materially improves the finite quoted number. Zero-frequency averaged time alone contributes 41/5; the main maximum 8.9 is not an assumption of uncorrelated phases. Standard label scalar centering B−I/N need not be positive on physical HS, so (1) is for B itself.

## 3. Uniform control of the finite bare maximum, with explicit Gaussian errors

For n=1, Tr B=41 and b_N(0)≤1 (q_N≤1 and Σq_N=N), so D_N⁰≤9. Assume n≥2, N≥1681. In centered representatives put K_t(d)=Σ_{k∈ℤ²}exp(−πt|d+Nk|²/N). We first justify the intentionally loose explicit bound
\[
\sup_d|b_N(d)-\tfrac12K_{1/2}(d)|\le \delta_N:=10^6N^2e^{-N/8}. \tag{7}
\]
In the normalized overlap formula of the actual periodized seed, unfold position, complete the real square and apply one-dimensional Gaussian Poisson summation (the direct derivation of b74c239b §1). The principal image has modulus exp(−π|d|²/(2N)); all image phases have modulus one, and the denominator is the same sum at d=0 with principal image 1. In one axis, for a centered coordinate, the sum off its principal image at this amplitude is at most 2Σ_{j≥1}exp(−π N (j−1/2)²/2)≤3exp(−πN/8). In both axes the off-principal tail is ≤10exp(−πN/8); the denominator perturbation is smaller than the same number. Squaring and comparing to K_1 shows |q_N−K_1|≤100exp(−πN/8). Both are ≤2. Their normalized cyclic convolution differs by at most 400N exp(−πN/8). The normalized square convolution of K_1, completing the square and unfolding images, equals Σ_k exp(−π|d+Nk|²/(2N)) times the corresponding shifted sum N⁻¹Σ_{l∈ℤ²} exp(−2π |l-(d+Nk)/2|²/N) inside the k-sum. By Poisson, this latter factor differs from 1/2 by ≤5exp(−πN/2), uniformly in the shift, from the nonzero dual images. Their total contribution is ≤10exp(−πN/2). These estimates imply (7) with ample margin. In particular |b_N(0)−1/2|≤2δ_N.

Let A_j=Σ_{d∈p^j X} b_N(d). Exactly A_0=N. For j≥1 the periodized Gaussian sum in (7) unfolds to (1/2)Σ_{k∈ℤ²}exp(−πp^{2j}|k|²/(2N)). The one-dimensional integral test gives Σ_{l∈ℤ}exp(−πu²l²)≤1+1/u and hence
\[
A_j-b_N(0)\le Np^{-2j}+\sqrt{2N}\,p^{-j}+(N^2+2)\delta_N. \tag{8}
\]
The reverse asymptotic is sufficient in fixed j: the dual Gaussian sum shows A_j/N→p^{-2j}. In (5) use p^v=1+(p−1)Σ_{j=1}^v p^{j-1} and Σ_{j≥1}(p−1)p^{-j-1}=1/p. The positive layer formula, (8) and Σ_{j≤n-1}(p−1)p^{j-1}<N/p imply
\[
D_N^0\le8.9+\frac{8\sqrt{2}(n-1)}{\sqrt{N}}+(N^2+4)\delta_N,\qquad D_N^0\longrightarrow 8.9. \tag{9}
\]
For the lower limit retain any finite number of positive layers and then let it tend to infinity. The prefactor of the explicit error uses T=5N/41. At N≥1681 the last error is <10⁻⁵ and decreases; the (n−1)/√N term is largest at n=2; thus D_N⁰<9.18 throughout, and <8.901 at n=25. Formula (6), h⁻²<1.001, 2aT|s|=(2a·5/41)τ N² <.001 for n≤24 and <1.224 at n=25, and e^{1.224}<3.402, yield (1). For n≤24 the argument actually gives a uniform bound <9.2.

**Scope and prior work.** Exact raw permutation/valuation periods: TRACE786 and TRACE1449. Native kick Wiener norm: TRACE813 §1. True Gram and its physical diagonal: b74c239b §1. The positive affine thermal coset domination (2)–(4) and its use for the *closed* microscopic B mass, not the weighted raw scalar power of TRACE786, are the relevant additions. A smooth conjugacy to the bare cat cannot be assumed: the separately computed native G₁(τ) differs from its bare value although this periodic Jacobian sum would be invariant under a smooth conjugacy. The absolute-value expansion costs exp(C τ N²); this finite positive theorem is not a limit proof for the literal fixed nonzero τ, a fixed-microtime Sine law or J₂.
