# Actual critical fixed-point run starts have Poisson void law in the pressure-zero periodic-source measure

Retain the literal native F, fixed nonzero tau, odd tower N=41^n, zero characteristic, and the same fixed true hyperbolic fixed point p and axis-normalized product chart used in the one-copy and fixed-k multiple fixed-point insertion constructions. Fix k>=1, r=ceil(log N/log lambda_p)+b with the same kind of sufficiently large fixed integer b, and d=m-kr asymp N for every canonical clock m. Take the forbidden-run box U in those constructions to be a sufficiently small symmetric product box

  U={|u|<a, |s|<c},   x=Psi_p(u,s),

with fixed positive a,c, lying in the true chart with one-step margins. This is a permitted choice at the start of those constructions: the insertion aperture and its shadowing tolerance can subsequently be chosen smaller to be contained in U with the required margin. We require U also small enough relative to one fixed polygonal Markov partition, as specified below. This is not a claim that one can change an already chosen source exclusion after counting its target pairs.

Let nu_d be the actual normalized positive pressure-zero stability-weighted rooted law, either on all F^d-fixed points or on the genuine least-period-d roots. Define the actual run-start count

  R_{d,N}(x)=sum_{t=0}^{d-1} 1_{E_r}(F^t x),
  E_r={x in U: F^j x in U for 0<=j<r, F^-1 x notin U}.

No random phase, random map or surrogate orbit is introduced; only the existing positive measure on the actual source roots is used. Put

  c_U=2a lambda_p integral_{c/lambda_p<=|s|<c} q_p(0,s) ds,
  z_{d,N}=d c_U lambda_p^-r .

For the axis normalization q_p(0,s)=1 this simplifies to c_U=4ac(lambda_p-1)>0. Then for every fixed positive integer h, uniformly on the canonical band,

  E_{nu_d} (R_{d,N})_h = z_{d,N}^h + o(1),                               (1)

where (R)_h=R(R-1)...(R-h+1). In particular

  nu_d{R_{d,N}=0}=exp(-z_{d,N})+o(1).                                    (2)

The Poisson mean need not converge, because the exact integer rounding of r and the clock ratio d/N are retained. The weights on primitive sources with no r-run in U and with a fixed positive aperture visit fraction K_B/d>=c0, where 0<c0<|B|, therefore satisfy

  d sum_{eta in H_d} rho_eta = exp(-z_{d,N})+o(1)                         (3)

when H_d consists of ALL such sources; optional global bad-self-track exclusions of negligible positive mass can also be retained. Here rho_eta is the actual inverse expanding multiplier as in the multi-insertion proof. This determines the retained-source mass factor in its bin-Gram normalization for the allowed setup above. No sign or order-one residual of the actual unmarked pair statistic follows.

## 1. Exact geometry of the run and its intensity

The axis-normalized product chart has true local covariance F:(u,s)->(lambda_p u,lambda_p^-1 s) on overlapping domains, as already used in TRACE1137/1141 and the insertion theorems. Choose a,c so that F^-1 of U stays in the corresponding larger chart, and similarly the one-step forward margin. Hence r consecutive dates in U are exactly |u|<a lambda_p^(-(r-1)), |s|<c. The immediately preceding date has stable label lambda_p s and unstable label u/lambda_p, so the preceding date lies outside U precisely when |s|>=c/lambda_p. Thus

  E_r={|u|<a lambda_p^(-(r-1)), c/lambda_p<=|s|<c}                      (4)

with boundary convention determined by the open U. By continuity of the actual density q_p on the compact chart,

  mu(E_r)=(c_U+o(1))lambda_p^-r                                        (5)

for the invariant pressure-zero area measure mu=dx. The expression for c_U follows by integrating the thin unstable interval and taking q_p(0,s). The coefficient remains valid with any other fixed axis density choice. Because d~N and r is critical, d lambda_p^-r is uniformly bounded above and below by positive constants, so d mu(E_r)=z_{d,N}+o(1) uniformly.

Every run start records exactly one maximal consecutive run of U of length at least r. Distinct starts cannot occur at a positive cyclic gap <=r since the predecessor date of the later start is then in the earlier run. For periodic points of least period d>1, a run covering the whole period is impossible: in the local chart periodicity gives u=s=0, hence p. Thus the absence of run starts is exactly the source-global exclusion of all r-runs. Under the all-rooted stability law, the exceptional p or other imprimitive roots have exp-small normalized weight by the positive primitive partition.

## 2. Uniform upper control of close run tuples from a physical Markov chart

Choose a fixed sufficiently small polygonal Markov partition of the bare toral automorphism and transport it by the actual structural conjugacy. This is the same polygonal coding type used in `native_uniform_near_peripheral_holonomy_bounds_and_obstructions.md` and the weighted periodic equidistribution boundary comparison. Its finitely many local boundary sides are segments of actual stable or unstable leaves. Reduce U, and then choose the insertion aperture small enough relative to U, so that no partition boundary side not itself containing p meets U. This is possible since the sides are finitely many compact arcs. Each side that contains p is locally in the stable or unstable plaque through p, hence lies on one of the coordinate axes of the product chart. Every open sign quadrant of U away from the axes is connected and disjoint from partition boundaries, and therefore lies wholly in the interior of a single Markov rectangle. If a quadrant is not separated from another by a boundary, their labels may coincide; this only reduces the number of labels. Since local covariance preserves both coordinate signs throughout a run, every run of r dates in U off the two axes forces one of at most four constant symbol blocks of length r. A periodic point in the local stable or unstable leaf of p is p itself if periodic (take common multiples and exponential convergence), so true primitive source points of d large lie off both axes. Hence all runs relevant to primitive source tuples satisfy the symbolic condition. For area or symbolic measures the two axes have zero pressure-zero weight. Boundary exceptions of the periodic Markov correspondence have exponentially small total positive weight, as in the audited weighted periodic equidistribution theorem; they can be excluded in any bounded fixed-order tuple estimate at a cost d^h exp(-cd)=o(1).

For any of those constant symbols s, the constant symbolic fixed point s^infty is admissible and maps to p. Indeed the rectangle closure contains p (the sign quadrant accumulates at p); an interior point sufficiently near p with its next iterate in the same quadrant gives the allowed self-transition. The constant code corresponds to the unique point whose entire orbit is in that rectangle closure by the small Markov expansivity diameter, and p has that orbit. The pressure-zero symbolic Gibbs weight of the length-r word s^r is consequently O(exp(-r phi(p)))=O(lambda_p^-r), using the bounded distortion Gibbs property at the coding of p. Equivalently in the future-normalized potential the one-period sum for that code is -phi(p) by cohomology. The same constant does not grow with r.

For a fixed h and any prescribed h run start dates whose cyclic gaps are all >=r, the corresponding length-r words are disjoint (possibly adjacent). Rotate the first start to zero so all these words lie in a length-d linear word without crossing its end; positive periodic weight is invariant under that rotation. The Gibbs upper quasi-Bernoulli inequality for any concatenated admissible words, mu([uv])<=C mu([u])mu([v]), gives a uniform product upper bound for h prescribed disjoint cylinder words even with unspecified gaps: apply it successively and sum over all unspecified intervening words (equivalently condition on the preceding prefix). Fixed h only costs a constant. Sum over the at most 4^h constant-word choices. In addition every symbolic length-d periodic word has weight at most C times the Gibbs probability of its length-d cylinder, by pressure-zero Gibbs bounded distortion applied to its periodic representative. Since each length-d periodic word has a distinct cylinder, the same product upper bound holds for their normalized periodic mass. Consequently

  nu_d{h specified run starts with cyclic gaps>=r} <= C_h lambda_p^(-rh)+O(e^-c d) .        (6)

The additive exception covers the geometric-symbolic boundary mass, independent of the dates; primitive restriction/normalization and the true rho_d-vs-inverse-determinant comparison change only fixed constants. No probability of independence of neighboring runs has been assumed. This bound, not a naive independence claim at small lags, is what controls close tuples. Any cyclic start gap <r gives zero by the exact run-start geometry.

## 3. Far tuple factorization under the actual rooted periodic law

For each fixed h and D>0 there exists C_{h,D} with the following estimate when all cyclic gaps of h distinct prescribed dates are >=C_{h,D}log N:

  nu_d{run starts at all those dates}=mu(E_r)^h+O_{h,D}(N^-D).           (7)

We detail the positive periodic Markov proof, so that a full-period Holder iterate test is not silently assumed. Smooth the exact rectangle indicator (4) in boundary strips of width N^-D' for a sufficiently large fixed D'. The rectangle perimeter is uniformly bounded, including its unstable width shrinking at rate O(1/N), so the smoothing difference is dominated by a positive majorant with area O(N^-D') and polynomial fixed Holder norm (use cutoffs separately at its chart-coordinate endpoints, fixed chart derivatives). Actual one-mark weighted periodic equidistribution and root invariance give O(N^-D') plus exp-small weighted error on each marked date. Product error is bounded by the sum of those h errors because all factors lie in [0,1]. Same error holds in area means. Thus use a smoothed [0,1] test with polynomial fixed Holder norm.

Pull back to the fixed mixing two-sided Markov code. The -phi potential (pressure zero, equilibrium law projecting to invariant area) admits a fixed Holder future-cohomologous normalized representative g with L1=1 and an exponential Holder gap on future observables; these are the precise maintained inputs of `weighted_periodic_equidistribution.md` and the explicit periodic interpolation in TRACE1221. Approximate the pulled-back smoothed test uniformly by a centered (2q+1)-word representative, choosing q=C_1 log N to make error O(N^-D'), then shift all marks identically by q to get a future-local test G depending on its first 2q+1 letters. Root law and Gibbs measure are invariant, and the shift keeps all cyclic gaps. G has bounded sup and polynomial fixed Holder norm.

Cyclically rotate the first marked date to zero. Write the ordered dates 0=t_1<t_2<...<t_h<d, with gaps g_i=t_{i+1}-t_i for i<h and g_h=d-t_h. For the normalized symbolic periodic partition choose j=C_2 log N>=2q+1, one representative future z_w per admissible length-j cylinder [w], and replace each periodic word u^infty of length d starting prefix w by u z_w. The first d+j symbols agree, so all future-local marks are exactly unchanged, including the last one if it meets the end of the word. Standard Holder distortion gives relative O(theta^j) weight error, with bounded total positive periodic partition. The cyclic predecessor condition is exact because z_w starts with u's initial symbol and prefix. The marked periodic partition therefore equals, up to O(theta^j),

  sum_w L^(g_h)( G L^(g_{h-1})( G ... L^(g_2)( G L^(g_1)(1_[w] G)) ... ))(z_w).      (8)

For h=1 this is L^d(1_w G). The expression follows by splitting the exact predecessor sum at marked dates (L^a(f·h∘sigma^a)=h L^a f). To evaluate it, use the fixed exponential gap on the innermost application L^(g_1)(1_[w]G), replacing it by mu(1_[w]G), with sup error <=C theta_1^g1 ||1_[w]G||_Holder. Positivity and L1=1 imply every outer L operation contracts sup; multiplying by bounded G does not enlarge beyond a fixed factor. For the main term successively replace each of the remaining L^(g_i)G by its constant mean mu(G), using the same fixed exponential gap and contraction for its error. Thus the aggregate error after summing cylinders is bounded by a polynomial in N times sum_i theta_1^g_i, since j=O(log N), cylinder count <=A^j and indicator norms polynomial. Main term is mu(G)^(h-1)sum_w mu(1_w G)=mu(G)^h. All gap bounds can absorb the polynomial costs for the fixed h,D. Choose j,q,D' sufficiently large to control interpolation, cylinder and smoothing errors. Undo geometric boundary transfer and primitive-root restriction with their exponential total mass errors. This proves (7) for every fixed h,D uniformly d~N. It is not a claim of independent run starts at all lags.

## 4. Poisson factorial moments and exact retained weight

For h=1 combine (5) with one-mark equidistribution (or (7)). For h>=2 expand the exact factorial moment as the sum over ordered distinct starts. Split tuples whose every cyclic gap is >=C_{h,D}log N from the rest. The first group has d^h+O_h(d^(h-1)log N) entries; use (7) with D>h+1. Its summed value is (d mu E_r)^h+o(1) because mu E_r=O(1/d). The remaining group has O_h(d^(h-1)log N) entries; those with gap <r are impossible, and every other such tuple is bounded by (6). Since lambda^-r=Theta(1/N) and d~N, its total is O_h(log N/N)+exp-small=o(1). This proves (1), including the exact oscillatory mean sequence z_{d,N}.

For a nonnegative integer run count W, finite Bonferroni sums of its factorial moments give alternating upper/lower bounds for Pr(W=0) using E(W)_h/h!. (The exact inclusion-exclusion follows by expanding the union of the d possible start events.) For each fixed truncation order, (1) gives the corresponding partial series for exp(-z_{d,N}) up to o(1). Since z_{d,N} is uniformly bounded, the alternating remainder can be made uniformly small by taking the truncation order arbitrarily large (or use the elementary exponential-series absolute tail). This proves (2) without a subsequence assumption on z. The same argument can identify fixed count probabilities along subsequences with limiting mean, but the uniform void law is all we need here.

Finally use the actual aperture visit fraction K_B/d. For the fixed piecewise smooth aperture its mean-square distance from |B| tends to zero under the true periodic law: the same cutoff, area exponential mixing, and sublinear centered block periodic comparison used in the audited internal cross-bin theorem (or (7)'s underlying multi-mark argument for two B marks) apply with fixed amplitude 1. Thus the weight of sources with K_B/d<c0 for fixed c0<|B| tends to zero. Its intersection with the no-run event costs at most this vanishing total weight. Any independently maintained global bad-self-track exclusion with O(N^-20) positive weight likewise costs o(1). Choose H_d as the complete family satisfying no r-run and this aperture threshold (plus optional negligible exclusions), rather than an arbitrary subfamily satisfying only a positive lower mass. Conversion from normalized primitive rooted law to geometric source weight is exactly d rho_eta per geometric primitive, with total 1+o(1) by the true pressure-zero partition. Equations (2) and (5) yield (3).

In particular the fixed-k bin Gram normalization of the earlier theorem, for this explicitly allowed original forbidden-run box, is now expressible asymptotically by the true local constant c_U and the exact rounding parameter:

  W_{k,N}=N^-2 sum_m w(m/N)m² d^(2k-1) lambda_p^(-kr)
                    [exp(-c_U d lambda_p^-r)+o(1)] .

The error is uniform and relative o(1) since the exponent stays bounded. Writing h_N=N lambda_p^-r (bounded above/below), d/N=t+o(1) uniformly t=m/N, the Riemann sum yields

  W_{k,N}/N^k = h_N^k integral_{5/4}^{7/4} t^(2k+1) w(t) exp(-c_U h_N t) dt +o(1).

This evaluation does not assume convergence of h_N and concerns only the physically specified insertion Gram normalization. The fixed nonlinear source density q_p, fixed point multiplier, and exact integer rounding are retained. No order-one J2 limit follows.
