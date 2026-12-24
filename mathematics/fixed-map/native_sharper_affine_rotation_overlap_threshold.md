# Actual once-counted near-affine-rotation union across every time alignment and every spatial offset

**Stable claim:** BGS-TRACE-1190


## 1. Statement

Write A(x)=∏ U'_{x_{j+1},x_j} for m-period rooted split-state paths, B=|U'|², max entry q_N≤C N^−2γ with fixed γ>0 (reduce γ<1/2 without loss). Fix θ with 1/(1+γ)<θ<1, l=ceil θm, m in any fixed compact positive Heisenberg band. For r∈Z/m,s∈Z/N define event E_{r,s}={#{j:x_j−y_{j+r}=s modN}≥l}. Then the actual COMPLETE once-counted signed union of near-affine cyclic rotations satisfies
Σ_{(x,y)∈∪_{r,s}E_{r,s}} A(x)overline{A(y)} = D_m+O(exp(−cN)) = m+O(exp(−c'N)),
where D_m exact cyclic ramp (TRACE-1171/1173). In particular nonzero affine translations do not create any new signed ramp beyond true cyclic rotations; all their intersections counted once. This new threshold allows ε=1−θ<γ/(1+γ), with no separate tiny-entropy condition needed thanks to TRACE-1181 exact recurrence theorem. Errors uniform in fixed band.

## 2. Exact single-event signed totals

For fixed r rotate rooting of y (cyclic trace invariance, same product A(y)), then E_{r,s} becomes recurrence of prescribed displacement s at original alignment. TRACE-1181 marked first-return count proof with arbitrary equality allowed, scalar extraction for s=0, gives full signed subtotal 1+O(exp(−cN)) if s=0 and O(exp(−cN)) otherwise, uniformly s. More explicitly its Cauchy estimate controls exact n_s≥l strata, sum≤m counts; scalar channel contributes exactly1 at s=0 with all dates, never at s≠0. Thus sum of individual event subtotals over all mN events = m+O(exp(−c'N)). This alone does not handle signed overlaps; next absolute argument does.

## 3. Exact overlap estimate for two distinct alignments, affine graph rank

Same r and different s impossible simultaneous because each event matches >m/2 dates (θ>1/(1+γ)>2/3 since γ<1/2, so disjoint date sets cannot both fit). Thus only r≠r' need compare, arbitrary s,s' including zeros and equal.

If E_{r,s} and E_{r',s'} both occur, select witnesses I,J of exactly l matching dates each (there are ≤binom(m,l)²≤4^m choices). Fix these masks. Constraints:
x_j−y_{j+r}=s, j∈I;
x_k−y_{k+r'}=s', k∈J.
All time indices mod m. Let L_y=|(I+r)∩(J+r')|, so |(I+r)∪(J+r')|=2l−L_y≤m and L_y≤l.

Every overlap y_t receives two prescriptions from x_{t−r} and x_{t−r'}, requiring
x_{t−r}−x_{t−r'}=s−s'.
As t ranges over L_y distinct overlap vertices, these are edges of the fixed nonzero time-shift permutation r−r' on x labels. At most one directed edge per source, graph union of paths/full permutation cycles, each cycle length≥2. If inconsistent affine constants no solutions. Otherwise independent affine relations rank≥L_y/2, same exact graph argument as polynomial diffuse rotations: each connected component one freely chosen modular label, others fixed by offsets. Chronological reveal of x, drop closing B edge≤1, first label free sum N, each independently forced later label costs q_N, other label transitions stochastic sum1, so total eligible x positive path mass Σ |A(x)|²≤N q_N^{L_y/2}.

For each eligible x, constraints uniquely prescribe y on union of 2l−L_y dates. Thus at most N^{m−2l+L_y} possible y (no requirement on unprescribed labels). Consequently fixed-mask intersection weighted square sum satisfies
Σ_{(x,y) matching masks}|A(x)|² ≤ N q_N^{L_y/2} N^{m−2l+L_y}
≤ N C^{m/2} N^{m−2l+(1−γ)L_y}
≤ N C^{m/2} N^{m−(1+γ)l}.
Last inequality uses 1−γ>0 and L_y≤l. Since l≥θm, exponent≤−c_θ m, c_θ=(1+γ)θ−1>0. For weighted |A(y)|², symmetric argument with overlap on x side L_x=|I∩J| gives SAME bound (y time shift r−r' nonzero). Cauchy-Schwarz on the actual pair set yields absolute signed mass ≤N C^{m/2} N^{-c_θ m}. Summing witness masks 4^m keeps super-exponential exp(−c m logN). Uniform all r≠r',s,s'. No cancellation or restriction of small signed total used; direct positive path estimate.

## 4. Once-counted union and full complement

Number distinct events ≤mN, pair intersections ≤(mN)². For each path pair belonging to k events, difference between sum of individual indicators k and union indicator1 is k−1≤binom(k,2) for k≥1. Thus absolute error summed ≤sum of absolute pair-weight intersections; by §3 super-exponentially small. Union signed subtotal=m+O(exp(−cN)) from §2, hence equal D_m+O(exp(−c'N)) using proven dense cyclic ramp. Summing canonical nonnegative weights w(m/N)/N² yields limit ∫ t w(t)dt=4 for this complete near-affine rotation shell, including every time alignment and every spatial offset once.

The complement is now pairs with every affine temporal alignment agreeing at <θm dates; within that one can independently delete fixed-alignment recurrent offsets at lower density via TRACE-1181, but cannot infer deletion of intersections from small signed totals. For arbitrary positive matching fraction θ<1/(1+γ), overlap bound exponent may nonnegative, so no all-shift generalization beyond this threshold. Signed full far complement still must produce difference between ramp4 and target 8/3, not evaluated here. This is an actual unconditional full selected-sector result, not a condition on unknown spectral mass.

Audit requested: graph ranks for directed two-cycles, exact mask free label bound and weighted reveal, scalar event totals from TRACE-1181, union once-counted inequality. No priority claim.
