# Actual native cyclic ramp is polynomially diffuse across all nonidentity alignments; exact rotational baseline for every fixed collision moment

**Stable claim:** BGS-TRACE-1187


## 1. Notation and native established inputs

Write U' actual split-basis conjugate, B(x,y)=|U'_{xy}|² doubly stochastic, J uniform projection. TRACE-1168 gives max entry q_N≤C_τ N^−2γ for some γ>0; TRACE-1173 gives ρ_N=||B−J||op→0. Thus B^h=J+(B−J)^h, |(B^h)_{xy}−1/N|≤ρ_N^h, and max entry B^h≤q_N for every h≥1 by stochastic columns/rows. For a cyclic rooted path x=(x_0,...,x_{m−1}), A(x)=∏_j U'_{x_{j+1},x_j}, x_m=x_0. Positive cyclic mass μ_m(x)=|A(x)|², total Tr B^m=1+O(Nρ_N^m)=1+o(1), uniformly m in any fixed compact positive Heisenberg band. Its least cyclic period d(x) divides m. Once-counted exact cyclic rotation signed subtotal D_m=Σ_x d(x) μ_m(x)=m+O(mNρ_N^m+m²N q_N^{m/2}) from TRACE-1171. Indeed y=rotation of x gives exactly same product A and weight μ_m. Proper period duplicate contribution bounded by same exponential bound. These are actual native facts, not classical replacement.

## 2. Polynomial diffuse relative displacements uniformly over every nonidentity rotation

For any r∈{1,...,m−1}, s∈Z/N, define n_{r,s}(x)=#{j:x_j−x_{j+r}=s modN}. Choose any fixed 0<δ<γ, k_N=ceil(m N^−δ). Claim
Σ_{x:exists r≠0,s with n_{r,s}≥k_N} μ_m(x)
  ≤ exp(−c m N^−δ log N)
uniformly m∼N, large N (constants δ and τ). Proof fix r,s and k_N selected dates I on event. Directed constraints x_j−x_{j+r}=s for j∈I form a directed subgraph of the permutation j→j+r on time residues mod m. Every component is path or full cycle, full cycles length≥2 (r≠0). If constraints inconsistent (e.g. nonzero sum around cycle), no paths. Otherwise each affine connected component has exactly one freely chosen coordinate, others fixed by its value modulo N; number of independent prescribed variables = edges−#full cycles≥k_N/2, including two-cycles and duplicated opposite constraints. In chronological reveal x_0,...,x_{m−1}, first occurrence of each component free, subsequent occurrences prescribed by earlier coordinate plus fixed affine constant; every one of ≥k_N/2 prescriptions occurs after first overall label. Drop closing B edge ≤1; first coordinate sum N; along chronological transitions unconstrained sums1, each prescribed next label costs ≤q_N. This sequential summation follows by backward induction on remaining coordinates, uniform in earlier values, no independence assumption. Thus positive weight of constraints≤N q_N^{k_N/2}. Union over masks binom(m,k_N)≤(e m/k_N)^{k_N}, m−1 shifts, N offsets. Log upper ≤ O(logN)+k_N[(δ−γ)logN+O(1)]≤−c k_N logN. This proves claim.

For all good paths (complement event) and every nonidentity aligned rotation pair (x,y) with y_j=x_{j+r}, the relative displacement distribution has maximum n_{r,s}/m<k_N/m=O(N^−δ). All such rotation pairs therefore belong to fixed-alignment diffuse sector for any fixed positive threshold ε, or any slowly decreasing threshold larger than 2N^−δ. The lost total rotation weight is ≤m times bad path mass super-small above. Removing identity rotation contributes Tr B^m=1+o(1); duplicate shifts on proper-period paths negligible by prior ramp estimate. Hence exact once-counted cyclic contribution in the fixed-alignment polynomial-diffuse sector is
m−1+o(1)
uniformly positive Heisenberg band. This holds simultaneously across every nonidentity rotation; no union estimate for arbitrary nonrotational pair alignments is implied. It identifies the known ramp inside the diffuse complement left open by TRACE-1181. The nonrotational diffuse signed part must supply any cancellation from diagonal ramp ∫tw=4 down to purported canonical ∫w=8/3.

## 3. Exact collision kernels, positivity and two-mark twisted trace

For ordered path pair x,y let d_j=x_j−y_j modN. For fixed l with 2≤l≤m define
K_l(d)=(1/binom(m,l)) Σ_{I⊂{0,...,m−1},|I|=l} Σ_{s∈Z/N}∏_{i∈I}1_{d_i=s}
=Σ_s binom(n_s,l)/binom(m,l), where n_s=#{j:d_j=s}.
This is the probability that l sampled DISTINCT dates share one displacement. 0≤K_l≤1; positive definite on group (Z/N)^m because each indicator summand over s is indicator of subgroup (equal coordinates on I). Define complete signed collision moment S_{l,m}=Σ_{x,y} A(x)overline{A(y)} K_l(x−y). By Fourier expansion it is real nonnegative and
S_{l,m}≥N^{1−l}|p_m|², p_m=Tr U^m.
Indeed subgroup equal on I has fraction N^{1−l} of all d, Fourier coeff exactly N^{1−l} times indicator that ξ supported in I with Σ_{i∈I} ξ_i=0. For unnormalized Fourier phases (mathscr A(ξ)=Σ_x A(x)e_N(−ξ·x)), exact formula
S_{l,m}=N^{1−l} Σ_{ξ:Σ ξ_i=0, |supp ξ|≤l} [binom(m−|supp|,l−|supp|)/binom(m,l)] |mathscr A(ξ)|².
Zero frequency gives claimed lower; all terms nonnegative. (mathscr A(ξ)) is exact trace of U' cyclic product with position modulation Z^{-ξ_i} inserted at selected vertices (order from path multiplication), so collision moments average squared sparse-twisted traces without any phase surrogate.

For l=2, by cyclic root averaging and Q=Ad U' representation, P_s displacement projection in TRACE-1181,
S_{2,m}=(m−1)^−1 Σ_{h=1}^{m−1}Σ_s Tr(P_s Q^h P_s Q^{m−h}).
Unitary modulation twirl yields exact
S_{2,m}=1/[N(m−1)] Σ_{h=1}^{m−1}Σ_{a modN} |Tr(Z^a U'^h Z^{−a} U'^{m−h})|².
Proof D_a=Ad(Z^a) acts on E_{x,y} by e_N(a(x−y)), dephasing Σ_s P_s X P_s = N^−1Σ_a D_a X D_a^*. Trace of Ad(V) = |Tr V|². In particular each h-sum nonnegative; the a=0 term is |p_m|²/N after h average. If full S_{2,m} uniformly O(1) (or average bounded over m~N) one obtains full canonical V_N=O(1) directly. This bound is not presently proved; identity identifies sparse-twisted trace target.

## 4. Exact actual cyclic baseline S_{l,m}^{rot} for every fixed l≥2

Restrict collision moment to ordered pairs y cyclic rotation of x, counted once. Then weight μ_m(x) nonnegative. Up to o(1) from proper periods (duplicate rotations cost ≤m times their exponential mass), one may sum over r=0,..,m−1. Identity shift contributes Tr B^m=1+o(1). For r≠0, choose an ordered l-tuple of pairwise distinct sampled dates j_1,...,j_l uniformly; collision event x_{j_i}−x_{j_i+r} all equal modulo N. K_l exactly this sampling probability.

Choose integer L_N≥1, L_N=o(log N), Nρ_N^{L_N}→0, e.g. max(1,ceil(4 logN/log(1/ρ_N))) when 0<ρ_N<1, L_N=1 if ρ_N=0. Since ρ_N→0 this choice satisfies upper and decay (if ceil yields1, ρ_N≤N^-4). For generic shifts/dates, the 2l cyclic time indices {j_i,j_i+r} are distinct and every circular pair distance≥L_N. Uniform exceptional fraction among r∈{1,..,m−1} and ordered distinct dates is O_l(L_N/m): same-index pair close iff r within L_N of0 modm (O(L_N) shifts); for different indices fixed r and all but one date, each forbidden closeness j_i−j_k plus one of 0,±r within L_N modm excludes O(L_N) choices out of m−l+1. Union finite pairs. This includes overlaps and all wrap cases.

For generic configuration, summing intermediate cyclic path coordinates exactly gives product of 2l transition matrices B^{g_a} on marked labels, each cyclic gap g_a≥L_N. Entrywise all equal N^-1(1+o(1)) uniformly because |B^g−J|≤ρ_N^{L_N}=o(1/N); 2l fixed. With independent-uniform marked variables, displacement collision imposes l−1 independent equations: 2l distinct labels form l disjoint pairs, each pair difference any prescribed residue uniform. There are N^{l+1} assignments satisfying equality. Thus unnormalized positive cyclic mass of collision on generic configuration is
(1+o(1)) N^{-(l−1)}
uniformly. Need only additive o(1) after summing shifts; relative error above gives it.

For exceptional configuration, bound its collision mass by C q_N, uniform all overlaps. Since first two sample dates distinct and r≠0, the equation x_{j1}−x_{j1+r}−x_{j2}+x_{j2+r}=0 is nontrivial: if all four distinct coefficients ±1; if one overlap then shared coefficient ±2 and others ±1; if both overlaps (r=m/2, j2=j1+r), equation 2(x_{j1}−x_{j2})=0. Coefficients nonzero units mod odd N (±1,±2), at least two distinct marked variables in this equation. It suffices to impose only this equation. Take distinct times involved (2,3,4), order cyclically starting after their largest gap ≥m/4 so that this gap is the closing transition. Sum other positions, exact product B^gap on these times; closing entry ≤(1+o(1))/N by ρ_N^{m/4}. In open-chain sum over marked variables, last variable in the nontrivial linear equation is prescribed by earlier ones (unit coefficient), its incoming transition length≥1 hence cost ≤q_N; all others sum with stochasticity, free first variable contributes N. Multiply closing bound cancels N, giving ≤(1+o)q_N. Coincident-time reductions never make equation tautological by r≠0,j1≠j2 and odd modulus. This is uniform even when remaining sample times arbitrary (we ignore their constraints entirely).

Average over sampled dates and sum over m−1 shifts. Exceptional contribution ≤C_l m(L_N/m) q_N=O_l(L_N q_N)=o(1). Generic contribution (m−1)(1−O_l(L_N/m))(1+o)N^{−(l−1)}=(m−1)N^{−(l−1)}+o(1) for l≥2 (m=O(N), fixed l). Add identity and duplicate error. Hence exact native rotational baseline
S_{l,m}^{rot}=1+(m−1)N^{−(l−1)}+o(1)
uniform all m∼N and each fixed l≥2. In particular l=2 gives 1+m/N+o(1); l≥3 gives 1+o(1). The rotational contribution after fixed-alignment recurrence deletion is (m−1)N^{−(l−1)}+o(1) (lost polynomial-diffuse bad paths negligible because K_l≤1), so for l=2 diffuse ramp contributes m/N+o(1). This is a genuine weighted positive sector calculation, not extrapolated fixed-power Egorov or independent phase assumption.

## 5. Exact remaining challenge

Full S_{2,m} is a positive sparse-twisted trace average, and bound O(1) would imply literal V_N=O(1). Rotational baseline is now O(1) with explicit 1+t, while fixed-alignment high-contact recurrence removal gives 1 for scalar. Nonrotational diffuse contribution to S2 may have either sign (despite total positivity), not evaluated. Existing TRACE-1181 count-resolved exponential estimates control high collision order l≥εm: normalized K_l supported on repeated color, each count weight≤1 and uniform marked coefficient bound, scalar1; no mathematical extrapolation to fixed l=2. Existing fixed-power coset FIO and short mixed Bessel do not control h and m−h growing Heisenberg in twisted family. This theorem therefore exposes a concrete new target and explicit actual baseline without claiming full canonical result.

Independent audit requested: polynomial graph rank/weighted reveal and l-sample collision exceptional forcing closing gap normalization, exact Fourier and twirl signs/normalization. No priority claim.
