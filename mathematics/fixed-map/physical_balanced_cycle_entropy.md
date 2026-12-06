# Sharp entropy boundary for nearly balanced physical clock cycles

This result applies to extensive numbers of canonical coordinate common chains of the fixed
odd-dimensional kicked map. It uses the [ordinary-time chart construction and centered
transfers](physical_balanced_triple_ordinary_cancellation.md) and the [target-cycle degree
assignment](physical_excess_cycle_charge_budget.md). It is not a decomposition of all primitive orbit
pairs or a result for the full pair law.

## Statements
Use the actual fixed-coupling odd-N kicked cat, ordinary N<m<2N, h=L+1, p h/N in a fixed compact subset of (0,infty), n=m−ph with β=n/N in a fixed compact subset of (0,infty). Let δ be the relative successor permutation; its d-cycles receive their own residual durations and signed difference j as in the true-budget theorem. For a common angle tilt r put z=r². Each chart below is normalized by m². Write J_N=floor(c log h) with c>0 so small a₀^{J_N}=o(h), a₀>1 the [uniform fixed-kick short-time trace bound](fixed_kick_uniform_trace_bound.md) on |Tr U^j|. Thus J_N diverges. All statements use the fixed physical coupling and the original integer time.

1. For β≤1/8−ε in the compact range the whole signed sector with all |j|≤8h is exponentially small, O(exp(−cε p)), uniformly over every relative order, true centers, all charges and neutral subdivisions. Even the sum of magnitudes of signed packets after fixing original orders and each j (not individual durations before neutral/color contractions) is small. One may additionally allow at most K unrestricted exceptional cycles with K log h=o(p); large-charge locations each counted once. This includes shared successors, with their physical singleton equal-duration veto.
2. For the sector with all per-cycle charges |j|≤J_N, the genuinely signed original-time subtotal at fixed p has exponential rate
   (1/p)log |Y_{p,N}| → log(A(z*)/z*) at n/N→β>0, where A(x)=x[(1−4x)^{−1/2}−1], B(x)=(1−sqrt(1−4x))/2−x, and z* is the unique root A(z*)−B(z*)=β in (0,1/4).
Its real part has sign (−1)^p for large N. Thus it grows exponentially for β>1/8 and decays for β<1/8. At β=1/8 the p-th-root rate is one; this does not give boundedness. At the threshold the limiting optimal type has q/p=1/3 and q_d/p=binom(2d−2,d−1)(3/16)^{d−1}/d. All phases and true centered corrections are kept. This proves nearly balanced original packets at a positive density of relative cycles need not be small. Any cancellation of this growing no-singleton subtotal at fixed p requires other sectors, for example larger charges; cancellation across p at fixed m is expressly NOT excluded. No conclusion that the whole pair law fails.

## Exact flat balanced mass and conditional probabilities
Take q_d cycles of length d≥2, p=Σd q_d, q=Σ q_d, D=p−q≥p/2. For j=0 the scalar normalized coefficient in each untouched physical trace is b_d(z)=P_{d−1}(z)/(1−z)^{d−1}, P_k(z)=Σ_{j=0}^k binom(k,j)^2 z^j; C_d=P_{d−1}(1)=binom(2d−2,d−1). Flat signed mass per chart, apart from the shared positive root factor and N^{−D}, is exactly (−1)^p [z^n]F(z), F=∏b_d(z)^{q_d}. Actual phases disappear here by exact zero-frequency projection, not an ensemble approximation. Hook and root give combined shape multiplicity Γ(p) I(δ)/∏d^{q_d}q_d!, with I=∫_0^1∏[(1−a)^d−(−a)^d]^{q_d} da. When D odd it vanishes; otherwise integrand ≥0 and c/p≤I≤1: on [0,1/(8p)] the product is ≥1−Σ(d+1)a≥1/2 via f_d≥1−(d+1)a. Chronological sign is common to all surviving types at fixed p.

Use the unique radius z∈(0,1) solving E_z T=n; coefficient probabilities proportional to z^k[z^k]F. Factor T=G+H independently. G has negative-binomial size D (sum D geom on nonnegative integers, success 1−z), mean Dz/(1−z). H is a sum of D Bernoullis or fewer from the numerator, variance ≤D/4. Justification without assuming real stability: Rodrigues formula for the Legendre polynomial gives k distinct roots in (−1,1) by k applications of Rolle to (s²−1)^k, counting the endpoint multiplicities. Leibniz applied to Rodrigues yields P_k(z)=(1−z)^k Legendre_k((1+z)/(1−z)), so P_k has k negative roots. At tilt any numerator real-negative factor is a Bernoulli generating function. Consequently 1−z ≍1/h since 0≤E H≤D and n/D≍h in these compact windows; and
   c/(h√p) ≤ [z^n]F * z^n/F(z) ≤ C/(h√p).
Indeed |H−EH|≤2√D with probability ≥3/4; at any such H the NB mass at n−H is ≥c(1−z)/√D by Stirling on binom(l+D−1,D−1)(1−z)^D z^l for l−Dz/(1−z)=O(√D). Its global maximum is ≤C(1−z)/√D by the same formula at the mode. These bounds are uniform over all no-singleton shapes, including lengths of order p. Furthermore the univariate coefficient with any collection of L original geometric factors, L≥1, has normalized maximum ≤C/(h√L); additional independent positive polynomial factors cannot enlarge the maximum.

At common x=y=r, q(x,y;λ) on the unit circle is the positive Poisson kernel. Every single-charge
generating coefficient F_{d,j} of q^d in λ has nonnegative combinatorial coefficients before
multiplication by the actual t_j; |F_{d,j}(r,r)|≤b_d(r²). At an opposite-angle pair the same upper holds
for the charge-projected coefficient by positivity/multihomogeneity. At arbitrary clock angles bound
using the nonnegative coefficient majorant. At r the total over ALL j before t_j is q_r^d,
q_r=(1+r)/(1−r). A uniform useful bound is q_r^d/b_d(r²) ≤ C h√d: integrate the d-th power of the
positive Poisson kernel on |θ|≤(1−r)/√d, where it is ≥q_r/(1+1/d). For d=1 choose the fake positive
baseline b₁=1, with exact j=0 forbidden in the flat singleton.

## Relative error for the growing J_N band (part 2)
A_s=Σ_{0<|j|≤J_N}|t_j|=O(a₀^{J_N}/N), so p A_s=o(1). Within one no-singleton shape, compare its strictly positive fully balanced mass to ALL the flat j-not-all-zero terms. If a subset of k cycles is charged, total unrestricted norm at the tilted torus relative to F(r²) is ≤A_s^k. For fixed charges, ∑j must vanish to reach (n,n), so k≥2 for a genuine correction. Strip out mandatory unmatched x or y powers in each charged factor. What is left is a univariate z-series with nonnegative coefficients apart from a single complex scalar per charge. Uncharged cycles yield negative-binomial smoothing of order D_rem=Σ_{uncharged}(d−1)≥q−k, so when 1≤k≤q/2 the remaining normalized single-degree coefficient is ≤C/(h√q). Compared to the true fully balanced coefficient this costs ≤C√(p/q). Summing those subsets costs O(√(p/q) q A_s e^{q A_s})=o(1), uniformly even for q small. For k>q/2 use the unsmoothed h√p polynomial loss; if q≤log N then k≥2 gives O(h√p (A_s log N)^2)=o(1); if q>log N the tail (q A_s)^{q/2} e^{q A_s} absorbs it. Thus the entire growing-charge-band flat coefficient is (1+o(1)) times the real zero-charge signed term, uniformly in shape.

For b marked true arcs use positive proxy F(r²), not actual lower on each marked factor. Pin both colors
before bounding as in the physical true-budget packet. Each of ≤2b touched cycles loses its diagonal
projection saving by replacing b_d with q_r^d: cost ≤Ch√p. Its restricted charge projection costs ≤4N+1
even if all charges allowed because the target ordinary degree m≤2N (truncate projections outside the
achievable range); use opposite-phase Fourier inversion of norm 1 per charge. This includes touched
singletons with the genuine rank-one bridge subtraction and source/target incidence distinction. Relative
to the norm envelope q_r^d the additional terminal, pin and true centered cost is at most C N⁴ epsilon_N
per mark, epsilon_N≤N^{−18+o(1)} (at these radii 1−r≍1/h the established unmarked norms are ≤q_r, marked
bridge ≤Ch² and color summation ≤N² per mark). All untouched near-balanced cycles cost ≤(1+A_s)b_d.
Relative analytic marked error is ≤(1+A_s)^p [(1+N^{7+o(1)}epsilon_N)^p−1]. The integer-degree comparison
h√p is harmless. Uniform signed value incl all real centered transfers thus has relative error o(1) from
the balanced flat value after summing any chosen chart orders with identical type. Because the
zero-charge signs agree for all no-singleton shapes, summing all shapes does NOT require cross-shape
cancellation or uniform lower bounds on any nonzero anomalous trace.

## Entropy and the exact boundary
Let x_d=q_d/p, s=Σx, u=D/p=1−s, ∑d x_d=1. Apart from shape multiplicity, the coefficient's exponential rate is that obtained by replacing P_{d−1}(z) by C_d: for 0<z<1, z^{d−1} C_d≤P_{d−1}(z)≤C_d. Hence [z^n]F lies between (∏C_d^{q_d})binom(n−D+D−1,D−1) and (∏C_d^{q_d})binom(n+D−1,D−1), for n≥D. This follows by shifting each positive numerator monomial between 0 and D in coefficient space. Both binomials have log D[1+log(n/D)]+o(p) uniformly because D≍p and p/n≍1/h. Stirling in Γ(p)/∏q_d! incurs O(√p log p) uniformly: there are at most O(√p) distinct occupied integer lengths. Thus the total normalized balanced signed mass of each admissible shape is exp{p F_β(x)+o(p)} in modulus, where
 F_β=u log(β/u)+Σ x_d log(C_d/(d x_d)).
The number of indistinct types is exp(o(p)): choose O(√p) occupied lengths and multiplicities from 1..p. For z*=s_β solving A−B=β, a strictly increasing bijection from (0,1/4) onto (0,infty), take y_d=C_d s_β^d/(d A), v=β/A. Then Σd y_d=1, Σy_d=B/A, v+Σy=1. Direct expansion yields
   F_β=log(A/s_β)−KL((u,(x_d))||(v,(y_d))).
Equivalently, writing u=√(1−4z*), β=(1−u)²/(4u), so the sharp rate is log[2(β+√(β(1+β)))]. The maximum is achieved in the limit. To approximate y, truncate at fixed d_max and renormalize the retained x_d so ∑d x_d=1. Relative entropy tends to 0 by exponential decay. For all p large round these finitely many q_d and adjust the positive 2- and 3-cycle counts by O(1) to attain exactly p labels. If D parity is odd the replacement 3 copies of length 2 by 2 copies of length 3 toggles it. Thus actual admissible shapes approach the supremum along every p. This proves part 2 for the no-singleton part with relative error o(1); the last step treats singletons. At critical A=s_β, hence s_β=3/16, B=1/16, β=1/8; A(z)/z is strictly increasing.

## Full 8h band below the threshold (part 1), including rare exceptions and all shared successors
Write a_small=Σ_{0<|j|≤8h}|t_j|≪h N^{−γ} for some γ>0 by TRACE-113. Use η=exp(−√(log h)), deliberately tending to zero slowly. At positive radius a regular unmarked d≥2 cycle costs b_d(1+a_small); regular physical singleton costs only η b₁, by exactly zero constant mode. If K cycles are allowed arbitrary j, replace these on that subset by q_r^d≤Ch√d b_d. Total exception charges sum via positivity at r and |t_j|≤1, not by multiplying N per untouched exception. Restoring proxy η^{q₁} costs at most η^{−K}; arithmetic-geometric mean gives ∏_{exceptional}√d≤(p/k)^{k/2}. Sum over their placements with binom(p,k); k≤K, K log h=o(p): all these losses including η^{−k} give exp(o(p)) since k log(p/k)=o(p). Marks, all individual signed projections and count conditioning cost the previous N^{7+o(1)}ε per mark with extra η^{−2b}; still negligible. This handles the exact 'at most K high charges' predicate by partitioning according to their exact locations and using the upper bound for unrestricted large projections. It does NOT claim all large-charge sectors.

When q₁≥p/2 use fixed r=e^{−1/h}, giving b_d≤C^d h^{d−1}. The crude positive sum over all types of
Γ(p)N^{q−p}h^{p−q}/∏d^{q_d}q_d! is exp(O(p)) (generating function (1−t)^{−N/h} at t=1/2 and
Γ(p)(h/N)^p≤2^p). Cauchy r^{−2n}=exp(O(p)). Thus η^{p/2} wins over this and all exception/mark costs. If
q₁<p/2 then D>p/4; select z=r²=n/(n+D) so Cauchy positive coefficient cost
z^{−n}(1−z)^{−D}=exp{D(1+log(n/D))+o(p)}. Include species x₁ with C₁ artificially η (b₁=1), and get the
same variational upper rate, now with nonprobability reference at critical
(y₁=η,y_{d≥2}=C_d(3/16)^{d−1}/d,v=2/3). The log-sum inequality gives F_{β,η}≤log(1+η)+u log(8β). As
u>1/4, this is strictly negative for β≤1/8−ε. This bound is uniform across all shapes; subexponential
counting and restoring m² or summing O(N) original p do not change the result. Scope is β bounded away
from 0 as stated; more crowded smaller scales have their independent estimates.

## Singleton sectors in the sharp rate
It remains to show that singleton cycles do not change the leading signed value in statement 2. This paragraph concerns the divergent narrow band |j|≤J_N with p Σ_{0<|j|≤J_N}|t_j|=o(1), not every |j|≤8h above the threshold. In particular at every fixed p in the compact time regime the entire physical low-charge chart, after summing all chronological orders, neutral subdivisions and true centers, still has the same exponential growth/decay, with real part sign (−1)^p. An actual cancellation for β>1/8 over this chart must couple to another p, or to the complement of the low-charge chart at fixed p; there may indeed be such cancellation.

Write a'=max(A_s,N^(−2)), so p a'→0. For a type with k=q₁ singleton cycles use a fake positive comparison factor b₁=1, with price a' per singleton. Unmarked singleton here genuinely has zero constant coefficient; all its possible charged terms total at most A_s. Marked singleton may consume the fictitious price, at most two per arc, costing (a')^(−2)≤N⁴ per mark. With the earlier generous true projection/pin loss this still leaves N^{11+o(1)} ε_N per mark and a negligible error even after polynomial loss. For a typical shape in which q₂,q₃≥c₁p and k≤c₁p/4, evaluate on ANY comparison circle 1−r²≍1/h (uniform constants). Summing all permitted j choices and genuine centers, the type's absolute signed coefficient is at most
 C Γ(p) I(δ) N^(−D) (a')^k /centralizer(δ) × r^(−2n) ∏_{d≥2}b_d(r²)^q_d / (h√p).
Reason: when at most half the non-singleton cycles are charged the remaining uncharged cycles supply ≥c p independent geometric tails, giving the factor C/(h√p) in the original coefficient at any tilt. The others have positive coefficient majorants (one scalar t_j per charge), with total activity (1+A_s)^p(a')^k. For more charged nontrivial cycles use the crude norm and (pA_s)^{c p}, negligible even after losing this local factor. For true marked terms use the previous N^{11+o(1)}ε penalty, restoring the factor h√p; actual hook multiplicity still bounds the sum of per-order maxima.

For each fixed k≥1, remove all k singletons by *comparison of type weights*, not by reidentifying individual physical trajectories. Merge k singletons + k length-two cycles into k length-three cycles. If e=k mod 2 is 1, additionally replace three 2-cycles by two 3-cycles. Valid for this typical range for large p. The new shape δ' has exactly p labels, q'=q−k−e and physically admissible even deficit. For fixed k the map δ↦δ' is injective (invert by q₂=q₂'+k+3e, q₃=q₃'−k−2e). The hook I(δ)/I(δ') is O(1): for 0≤a≤1/2, d≥2 implies |f_d(a)|≤((1−a)²+a²)^{d/2}≤e^(−ad/2), and singleton f₁=1; reflect the other half. Thus I(δ)≤C/(p−k) and I(δ')≥c/p. Put r² at the true positive balanced saddle of δ'. At that radius b₂/b₃=O(1/h) and b₂³/b₃²=O(1/h). The ratio of analytic scalar proxies is therefore ≤C^{k+1}h^(−k−e). The ratio of centralizers centralizer(δ')/centralizer(δ) is exactly
   3^{k+2e}(q₃+k+2e)!(q₂−k−3e)! / [2^{k+3e}q₃!q₂! k!]
and hence ≤C^{k+1} p^(−e)/k! (q₂−k−3e≥c₁p/2). Dimension ratio is N^{k+e}. Compare the upper bound above with the balanced lower atom c/(h√p) for δ'. Since N/h≍p, modulus ≤ C (C p a')^k/k! times the balanced flat weight at δ'. On summing k and all typical admissible shapes, injectivity per k and positivity of all balanced flat weights imply o(1) relative to their total.

For completeness bound all atypical singleton types absolutely at a strictly smaller exponential rate.
Choose c₁ smaller than one-fourth of min(y₂(s_β),y₃(s_β)), uniformly if β in a fixed compact subinterval;
these optimum masses are strictly positive. If k>c₁ p/4, fixed r=e^(−1/h) and (a')^k (all mark
corrections still charged as above) give exp(−c p log p+O(p)). If k≤c₁ p/4 and min(q₂,q₃)<c₁p then
u=D/p≥(1−k/p)/2 is compactly bounded away from zero. The same tilted Cauchy and type entropy upper bound
as before applies with species C₁ artificially replaced by a'. Relative to the optimum for this actual β,
adjoin reference mass y₁=a' s_β/A(s_β) and normalize the entire reference by 1+y₁. The exact variational
upper rate becomes log(A(s_β)/s_β)+log(1+y₁) minus the KL divergence from this normalized reference. The
latter is ≥c₂ uniformly: apply the two-cell log-sum inequality grouping whichever of coordinates 2 or 3
violates its bound and its complement; the reference coordinate exceeds 2c₁. Thus this set is
exponentially negligible relative to the balanced physical mass, whose rate was already attained. This
proves the claimed all-order extension including true singleton veto and arbitrarily many centered arcs.
Exact algebra for comparison checked independently on 1,680 admissible singleton-type mergers, including
888 odd-k parity repairs; no actual mathematical lower bound on the real full pair-law sum follows.

**Finite verification.** The [exact Node.js
replay](../../computations/verification/physical_balanced_cycle_entropy_replay.js) checks rooted
successor-order counts by direct enumeration, bivariate clock diagonals, and algebraic specializations of
the entropy formula. These finite checks are not a formal certificate of the asymptotic proof. The full
alternating sum over source orders, the general charge sector, BGS-TRACE-005 and BGS-BGS-001 remain open.