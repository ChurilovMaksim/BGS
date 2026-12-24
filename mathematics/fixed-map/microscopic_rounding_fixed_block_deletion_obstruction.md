# Microscopic stability obstruction: fixed-block mixing and every-lag deletion do not bound the full unmarked Heisenberg moments

**Stable claim:** BGS-TRACE-1207

On the actual literal unitary U_N (no alteration to its theorem), its fixed-power translated affine block estimates and all joint signed recurrence deletion theorems do NOT by themselves imply any uniform order-one upper bound for the complete unmarked canonical V_N. There are explicit unitary comparison sequences \widetilde U_N with the SAME eigenvectors as U_N, determinant matched, spectral phases projectively rationally independent and simple spectrum, with arbitrarily small o(1) operator-norm perturbation (as small as g(N)/N for any prescribed slowly divergent g), still satisfying all these structural fixed-block hypotheses and qualitative all-fixed-lag signed deletion, yet
    \widetilde V_N >= c g(N) -> infinity.
Analogous complete higher even moments diverge. These are nonnative comparisons, not counterexamples to original BGS nor evidence the literal map diverges. Their purpose is to delimit a genuine information barrier, including ordinary semiclassical norm closeness and absence of exact phase resonances; the missing input must be metric control at long clocks/microscopic phase scale.

## 1. Spectral construction with simple and projectively independent phases

Fix integers L_N→infinity with L_N=o(N); e.g. L_N=floor(N/g(N)) for any g(N)→infinity, g(N)=o(N), so L_N→infinity and N/L_N asymptotic g(N). Diagonalize the literal unitary
    U_N=V_N diag(exp(i theta_j)) V_N*.
Round each theta_j modulo 2pi to nearest angle 2pi a_j/L_N (a_j integer mod L_N), with circular error <=pi/L_N. Common phase gamma_N chosen with |gamma_N|<=pi/N matches the determinant of U_N to that of the rounded sequence: exp(i N gamma_N)=det(U_N)/prod_j exp(2pi i a_j/L_N). Then choose real corrections delta_j with sum_j delta_j=0, |delta_j|<=N^-3, such that the resulting corrected phases
    phi_j=2pi a_j/L_N+gamma_N+delta_j
have no rational phase relation except the determinant direction: for any integer k vector not proportional to all-ones, sum k_j phi_j not in 2pi Z. Such delta exist in the open small zero-sum box, since each prohibited relation is a countable union of proper affine hyperplanes in the (N−1)-dimensional zero-sum subspace and their union has Lebesgue measure zero. This also makes spectrum simple (k=e_i−e_j); if det U_N is root of unity as native, the sole allowed integer phase-direction relation is precisely that determinant direction. More generally this statement excludes every relation involving a coordinate vector not proportional to all-ones, without requiring determinant itself rational.

Set
    \widetilde U_N=V_N diag(exp(i phi_j)) V_N*.
It is exactly unitary, shares literal eigenbasis and determinant, and
    ||\widetilde U_N−U_N|| <= pi/L_N+pi/N+N^-3 = O(1/L_N).
No changed coupling, generator or quantized classical formula asserted; this is an explicitly nonnative spectral comparator. If desired, in the same small zero-sum box avoid all nontrivial algebraic Laurent polynomial relations on eigenvalues over any fixed countable coefficient field, except those identically implied by matched determinant: substitute last eigenvalue from determinant product, and any remaining nonzero Laurent polynomial restricts to a nonzero real-analytic function on the independent (N−1)-torus coordinates. Its zero set has measure zero; countable union still avoidable. The phase-relation conclusion above alone suffices.

## 2. Full unmarked Heisenberg moments blow up in this comparison

At any integer m divisible by L_N,
    Tr \widetilde U_N^m = exp(i m gamma_N) sum_j exp(i m delta_j).
For m in fixed positive compact Heisenberg band, m=O(N), the real part of each exp(i m delta_j) is >=1−O(N^-4), uniformly. Thus |Tr \widetilde U_N^m| >=N(1−O(N^-4)). The canonical real weight w(t)=16(1−4|t−1.5|)_+² is bounded below by 4 on t in [11/8,13/8]. There are >=c N/L_N such multiples in this interval for all large N, since L_N=o(N). Therefore
    \widetilde V_N = N^-2 sum_m w(m/N) |Tr \widetilde U_N^m|²
                    >= c' N/L_N -> infinity.
More generally for any fixed k>=1, with usual even-moment normalization N^(-(k+1)) times the O(N)-clock weighted sum,
    N^(-(k+1)) sum_m w(m/N)|Tr \widetilde U_N^m|^{2k}
                                          >= c_k N^k/L_N -> infinity.
Qualitative projective phase independence and fixed-N eventual time equidistribution are compatible with this early Heisenberg collective revival; the tiny delta_j remove exact resonances without disrupting it on m~N.

## 3. All structural fixed translated-block inputs and deletion transfer

Write Q_N=Ad U_N, \widetilde Q_N=Ad \widetilde U_N on normalized HS. For matrices A,B unitary, operator norm on HS obeys ||Ad A−Ad B||<=2||A−B|| by telescoping left/right factors. Global phase gamma cancels. Thus ||\widetilde Q_N−Q_N||=O(1/L_N). For any fixed r, any exact center-translation unitaries interspersed at r steps, telescoping unitary products gives
    ||\widetilde Q_{a,N}^{(r)}−Q_{a,N}^{(r)}|| <= C r/L_N,
uniform over arbitrary grid translations, ordinary centered Fourier embeddings and affine projections. This proves every fixed translated-block qualitative high-input affine theorem and high-output compactness/two-stage tails for the comparator with original split-basis projections: add O(r/L_N). Every fixed-column strong limit and adjoint strong limit is same as actual (in particular actual weighted forward classical Koopman on nonzero Fourier modes, its q contraction and column tails). If L_N is a fixed positive power N^alpha, previously established polynomial high-block estimates for fixed r also transfer, with their decay exponents replaced by min(original exponent,alpha). No claim of identical large-r quantitative constants or exact nonlinear symbol.

All time-dependent vertex/edge joint growth, augmented lag-two and all-fixed-lag subset-marginal proofs use precisely these fixed-block qualitative compact/strong inputs, exact displacement-projection algebra and character translations, ordinary unitary bounds, and the limiting weighted forward contraction. They do not require the actual nonlinear FIO at a growing number of steps or any finite-N algebraic generator relation; this was the explicit logic of their fixed block/weak escape comparisons. The comparator retains all these hypotheses: same split state-unit basis, displacement projections, exact Weyl modulation/conjugation identities (pure kinematics), and a unitary HS adjoint with same scalar fixed/reducing line. Hence those fixed-threshold signed once-counted recurrence deletion theorems transfer verbatim to \widetilde U_N, including arbitrary fixed arithmetic lags, time-dependent labels, all mixed intersections and tensor higher-moment analogues. The same slowly staged diagonal growing family can be obtained for the comparator (not asserting a uniform common rate). In particular all the explicit structurally recurrent signed sectors removed in the literal argument can be removed here too; remaining genuinely diffuse signed sector must nonetheless carry the divergent full canonical amount. This demonstrates that their removal alone, even when complemented by exact rational-independent phases, cannot imply full unmarked order-one upper.

## 4. Phase resolution boundary and scope

Choosing L_N=N/g(N) with arbitrarily slowly diverging g makes the operator perturbation O(g(N)/N), still sufficient to produce unbounded canonical values. Classical-symbol leading information and every fixed quantum clock's norm asymptotics therefore do not resolve the Heisenberg statistic: one must control metric phase differences at least on the 1/N scale or use actual growing-clock phase dynamics, not solely more fixed-lag deletion. For comparison, a direct uniform perturbation transfer estimate for two unitaries on this band is
    |sqrt(V_N(U))−sqrt(V_N(\widetilde U))|
       <= (sum_m w(m/N)|tr_N(U^m−\widetilde U^m)|²)^(1/2)
       <= C N^(3/2)||U−\widetilde U||,
using normalized trace, unitary telescoping and O(N) clocks. Thus o(N^-3/2) norm would suffice for this naive transfer, not merely o(1). The construction establishes a stronger explicit instability above 1/N scale without claiming that 1/N is sufficient for general convergence.
