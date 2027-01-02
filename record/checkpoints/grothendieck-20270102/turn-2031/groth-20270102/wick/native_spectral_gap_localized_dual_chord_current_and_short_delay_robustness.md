# Actual exceptional signed chord current localizes to a shrinking spectral-gap strip

Use the native fixed U_N, actual short trace and macro discrepancy inputs (374f7e), exact off-diagonal physical chord H_α (61fb0b), and original proportional clock corridor [aN,bN]. This is a genuine signed scalar estimate on the exceptional zero split Fourier mode itself, not smoothing over split DFT samples and not estimating an HS frame. Shrinking angular strip is mesoscopic very slow; no implication at a fixed microscopic scale is asserted.

## 1. Gap-polynomial endpoint Ward

For each finite spectrum (with multiplicity) e^(iθ_i) and any periodic function f evaluated on pair gaps, put

    A_M[f]=Σ_(i,j) f(θ_i−θ_j) Σ_(m=1)^(M−1) e^(imθ_i+i(M−m)θ_j).

Thus A_M[1]=A_M. For p_l=Tr U^l including all integers l and f(θ)=Σ_k fhat_k e^(ikθ), absolute Fourier convergence gives the literal finite identity

    A_M[f]=Σ_k fhat_k Σ_(j=1+k)^(M−1+k) p_j p_(M−j).                (1)

When f(0)=0, subtract each unshifted interval using Σ_k fhat_k=0: the terms on overlapping clock ranges cancel exactly. For |k|≤K<M/2 the remaining at most 2|k| terms have either |j|≤|k| or |M−j|≤|k|, even for signed negative powers. Terms j=0,M give Np_M, and their product with overline(p_M) has exactly zero imaginary part for real Fourier coefficients. For fixed real even f of finite degree, this is a direct exceptional signed bound

    N^-3 Σ_M w_M Im[A_M[f] overline(p_M)] = O_f(1/log N),          (2)

for any bounded REAL clock weights and sufficiently large N. Indeed each positive or negative nonzero endpoint clock k'≤K has |p_(k')|≤Cρ^|k'| by the true native short trace; over M the Cauchy bound is Σ_M |p_(M−k') p_M|≤C N³/log N from actual macro discrepancy positivity. This proof includes non-simple spectra. For the common example f=2−2cosθ,

    A_M[f]=2 p_1 p_(M−1)−2N p_M

exactly, so the gap-weighted original current is short-clock only, without any local spectral-root hypotheses.

## 2. Positive Gaussian gap window at shrinking scale

Let δ=δ_N→0 with δ^-2=o(loglog N). Define the normalized heat-kernel profile

    χδ(θ)= [Σ_(k∈Z) exp(−δ² k²)e^(ikθ)] / [Σ_(k∈Z) exp(−δ² k²)],
    a_k=exp(−δ² k²)/Σ_j exp(−δ² j²).

By elementary Poisson periodization χδ is nonnegative, bounded by one, and has width O(δ) in angle. All a_k≥0, even, sum to one; χδ(0)=1. Then g=1−χδ has g(0)=0, exact real even coefficients. We claim the actual uniform signed identity

    N^-3 Σ_M w_M Im[(A_M−A_M[χδ]) overline(p_M)] = o(1).          (3)

For |k|≤c log N in (1), the unshifted difference has imaginary contribution at most C ρ1^|k|/log N after summing M, by §1 (possibly enlarge ρ1>1 to absorb the # endpoints). Weighted by a_k this is at most C exp(C'/δ²)/log N=o(1), by Gaussian completion of the square and normalization. For |k|>c log N bound each full shifted/unshifted sum by M N², uniformly even if k≫M; product with p_M at most M N³, and summing O(N) clocks then dividing N³ gives O(N²). Gaussian tail exp(−c'δ² log² N) makes this o(1). Fourier coefficient of g at zero contributes no interval difference. This proves (3). The proof localizes to a Gaussian angular gap profile, not to an arbitrary sharp cutoff and not to a shrinking hard strip with no outside tail. In particular no suppression of A_M[χδ] itself follows from positivity. The same proof applies with the exact marked t_M of 374f7e (uniform t_M=p_M+O(1)): the formerly real p0=N endpoint gives total normalized error O(Σ a_k |k| sqrt(NΣ|p_M|²)/N²)=O(δ^-1/sqrt(log N)), and the other short Cauchy bounds are unchanged. Alternatively handle only fixed polynomial g with t_M using the identical estimate.

## 3. Physical conjugated two-port loss/phase current

For the Hermitian chord H=H_α from 61fb0b define K_k=U^k H U^-k, and polarize its physical quadratic derivative (1) from that source by

    L_M(H,K)=[D_M(H+K)−D_M(H)−D_M(K)]/2.

It is an exact mixed directional response on the original U. Each H,K is a signed off-diagonal chord; if passive realizations are required, use their positive-port phase contrasts as in 61fb0b, then polarize the resulting real quadratic form. Its cyclic expansion is

    L_M(H,K)=M Im{[Σ_m Tr(HU^m K U^(M−m))+Tr(KU^m H U^(M−m))
                  +Tr((HK+KH)U^M)] overline(p_M)}.

Here Σ_m runs from 1 to M−1 over both displayed chronological terms. The two exact delays k and −k shift the corresponding indices of the split by ±k. The actual independent center/phase fourth moment therefore yields

    E L_M(H,K_k)=(2M/N²) Im{[Σ_(j=1+k)^(M−1+k)p_j p_(M−j)
                                +Σ_(j=1−k)^(M−1−k)p_j p_(M−j)
                                +p_k p_(M−k)+p_(-k) p_(M+k)] overline(p_M)}.     (4)

For k=0 this equals E D_M(H) as required, because the two zero-clock terms are real. Pairing k with −k under the positive weights a_k of §2 gives the exact filtered bulk response for A_M[χδ], plus the displayed short endpoint correction. The latter is o(1) in the normalized aggregate (1/N²)Σ_M (N/M) w_M EΣ_k a_k L_M, by the short-trace/Gaussian Cauchy proof of §2, with k=0 contribution zero. Accordingly in that same normalized aggregate

    E D_M(H)   and   E_(k∼a) L_M(H,U^k H U^-k)

have difference o(1) for the actual native U. This is genuine signed delay robustness of the original exceptional chord current, not a random delay inserted into the source clock or target root. It uses only an independent auxiliary (physical) probe delay of mean absolute order δ^-1, and is exact on the fixed spectrum. No assumption of the independence of the propagated coherent chord and its source is made. Indeed it is exactly their long-lived microscopic spectral near-gap contribution that survives. Delay scales capable of resolving gaps of order 1/N (k~N) cannot be treated by this short-trace argument. The remaining same-band signed spectral current is open.
