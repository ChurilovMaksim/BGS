# Reciprocal-free Palm representation with balanced logarithmic-degree chronological schedules

**Native combinatorial/analytic bridge (independent review required).** Use literal full-period W6 coefficients at proportional AN≤m≤BN, odd N, and the actual independently cyclically invariant high-occupation one-shore weight W of 2ca2f3b7. Its support has ≥q+1 visits within each radius-5r cell, q≈m/(M log³N), M≈δ^-2, r=δ/20, δ=(log^(5)N)^−1 (or the admitted fourth-log scale). The coupled factor m²/n_mutual of its exact Palm marginal can be replaced by an explicit sum of balanced chronological products, with **NO reciprocal or arbitrary orbit-dependent calibration**. The resulting local weight is pointwise polylog controlled, and each summand uses at most polylog many analytic pair factors at any given date on either shore. Rootwise truncation error is superexponentially small relative to the raw exponential W6 orbit count, so this is a genuine original signed pair bridge. The remainder is the evaluation of such coupled pair schedules; single-shore damping alone does not do it. No J₂/Half/Sine₂ claim.

## 1. Soft encounter mark and actual success floor

At each mesh center take a new smoothed heat-majority bump g_i, with scaled real plateau 1 before filtering on radius 6r, support inside radius 8r. The same ef6d1d7f §§1–2 construction gives values in [0,1], exponentially close to one within radius5r, exponentially small on exterior ≥9r, and uniform shrinking-strip polylog moments. Mesh quasi-uniform implies ∑_i g_i≤C (fixed constant) on the real slice, from bounded overlap in radius9r plus M E_N. Define the real analytic symmetric pair symbol

    χ(u,v)=C^-1 Σ_i g_i(u)g_i(v) ∈[0,1].

Its strip sup is bounded, all fixed derivatives polylog. If d(u,v)≥δ=20r, no center can be simultaneously within9r of both points; hence χ≤C M E_N there. For W(x)W(y)>0, both actual orbits have at least q+1 dates within radius5r of every i. Consequently L=m², and actual soft success mass

    μ(x,y)=Σ_(a,b∈Z_m) χ(F^a x,F^b y) ≥ C^-1 M(q+1)^2(1-E_N)^2 ≥ 2L/P_N,          (1)

where P_N=C' M(log N)^6 grows at most a fixed polylog power. For this auxiliary calculation sample independent Bernoulli success indicators on each of the L date pairs with these exact probabilities. This is simply the finite multilinear coefficient identity, not a resampling of trajectories, spectra or actual weights. The probability of fewer than L/P_N successes is ≤exp(-c L/P_N) by the elementary Chernoff bound (mean μ, lower threshold μ/2). Uniform over all support pairs.

## 2. A random *balanced cyclic ordering* of all date pairs

For the complete bipartite graph K_{m,m} of the two date sets choose an ordered 1-factorization uniformly among all ordered lists of its m disjoint perfect matchings. Such factorizations exist (cyclic offset matchings). In each round independently order its m edges uniformly; regard concatenation as cyclic. This finite law is invariant under every independent permutation of the two date sets, and under any permutation of the m matching rounds. For a fixed nonempty hard success set E, assign to each successful edge e the forward cyclic gap g_e∈{1,...,L} to the next success; if only one success, g_e=L. Deterministically Σ_(e∈E)g_e=L. Let g_e^K=min(g_e,K). For an arbitrary ordering anchored at e, write e_j for its jth successor. Exact finite identity at a success e is

    g_e^K=Σ_{k=0}^{K−1} ∏_{j=1}^k 1_{e_j∉E},                       (2)

for K≤L, with empty product1. No independence of the successive pairs in this ordering is assumed.

Choose b=ceil(B P_N log²(m+2)), K=(b+2)m (B sufficiently large fixed). For large N, b≪m/P_N (hence K<L). If every cyclic run of b complete matching rounds contains at least one success, every gap g_e≤K. Each prefix of at most K successors of a fixed edge intersects at most b+3 matching rounds, even across a cyclic seam. Since each is a perfect matching, **maximum incidence at each date on either shore is b+3**. Adding the first witness increases this by at most one. This is deterministic, not a concentration approximation discarding a rare date overload. It is the reason to use balanced rounds rather than independent with-replacement time samples.

## 3. Uniform probability of a large empty round block

Fix E⊂[m]^2 with n=|E|≥m²/P_N. We prove that under the above complete uniform ordered factorization the chance that some b cyclic consecutive rounds avoid E is ≤exp(-c m log²m), by increasing B once.

Use the classical van der Waerden permanent theorem (Egorychev–Falikman: permanent of doubly stochastic m×m matrix ≥m!/m^m) and Brégman's theorem (0–1 matrix with row degrees d_i has permanent ≤∏(d_i!)^(1/d_i), with zero if a row is empty). These standard finite permanent bounds apply to every residual regular bipartite graph, no graph expansion assumed. For D-regular graph on m+m put

    l_D=m!(D/m)^m,     u_D=(D!)^(m/D).

Its number of matchings is between l_D and u_D. Removing any perfect matching leaves a (D−1)-regular graph. Therefore its number of ORDERED complete factorization continuations is between Π_{j=1}^D l_j and Π_{j=1}^D u_j. Elementary factorial estimates (integral comparison of log, or Stirling) give

    log u_D−log l_D ≤ C m log(D+1)/D + C log(m+2),
    Σ_{D=1}^m [log u_D−log l_D] ≤ C m log²(m+2).                     (3)

The second term can be omitted from the first using a lower integral bound for log m!, but is harmless in the sum.

Compare the law of the first b matchings of a uniformly completed ordered factorization with a sequential process that at every round chooses uniformly among all matchings available in the residual graph. For every fixed valid prefix p, the uniform-completion prefix probability is number of completions after p divided by total factorizations of K; the sequential prefix probability is reciprocal of the product of numbers of available matchings along p. Applying the just-derived product upper to remaining completions, product lower to total, and product upper to the sequential denominators yields their likelihood ratio ≤Π_{j=1}^m u_j/l_j≤exp(C m log²m). This holds for *every* prefix p, so for any event on the first b rounds, with no counting of a favored graph.

In the sequential process, at any round j<b, the residual graph has degree D=m-j≥m/2 and contains at least n-jm≥n/2 success edges, because b≪m/P_N. Denote by e_i the count of these remaining success edges in row i. If any row of the graph with E removed has degree 0 the conditional probability of an E-free matching is 0. Otherwise by Brégman its matching count has log ≤Σ_i F(D-e_i), F(k)=k^-1 log(k!). There is a fixed c>0 such that F(k+1)−F(k)≥c/(k+1): its numerator is log(k+1)−F(k), bounded below uniformly since at least a fixed positive fraction of the integers ≤k lie ≤(k+1)/2. Thus F(D-e)≤F(D)−c e/D. By the one-degree version of (3) at D≥m/2, the conditional E-free probability is at most

    exp(m F(D)−c Σe_i/D−log l_D) ≤ exp(C log m−c n/m) ≤ exp(−c' m/P_N).

Consequently first b rounds empty costs ≤exp(−c' b m/P_N) under sequential choice, hence ≤exp(C m log²m−c' b m/P_N) under uniform completion. With B large enough this is ≤exp(−c m log²m). Round exchangeability means any particular cyclic run of b rounds has the same bound; union over m starts preserves exponent. No independence between uniform completed rounds is asserted. This supplies tail probability stronger than exponential in m, unlike a crude geometric gap estimate based just on the occupied-round count.

Optional additional pointwise control: the expected gap at a given successful edge is O(P_N²), even without truncation. Conditional on its round, that matching is a uniform random matching containing e, by independent vertex permutation symmetry of uniform ordered factorization. The other m−1 paired rows/columns therefore form uniform permutation, with expected number of further successes ≥(n−2m)/(m−1)≥m/(2P_N). Revealing permutation values, the Doob martingale for the count has bounded increments ≤2 (couple choices by a transposition), so probability total s0 in the witness round is <m/(4P_N) is ≤exp(−c m/P_N²). Thus E(1/s0)≤4P_N/m+exp(−c m/P_N²). Conditional on unordered matchings, their order is uniform. At least n/m≥m/P_N rounds are occupied. Given witness round, expected number of further rounds to next occupied is ≤C P_N (sampling without replacement); independent internal edge order has probability 1/s0 that witness is last among its round's successes, and expectation of forward length to next success or end ≤C m/s0 (uniform order statistics). Therefore conditional expected gap ≤C mP_N/s0. Averaging proves O(P_N²). After Bernoulli averaging the rare success-count failure costs at most L exp(−c L/P_N), so the local expected weight remains pointwise polylog on W support.

## 4. Exact local representation with bounded-degree schedules

Condition on x,y and average first the Bernoulli choices and the balanced ordering. The equality Σ_success g_e=L when E is nonempty, Chernoff failure bound, and empty-block estimate imply

    Σ_e E[1_{e∈E} g_e^K] = L + O(L exp(−c m log²m))

uniformly on W(x)W(y)>0 (the failure exp(−cL/P_N) is stronger for large m). By (2), and independence of the auxiliary Bernoulli pair variables on DISTINCT edges, the e-term is exactly

    χ(x_a,y_b) Σ_{k=0}^{K−1} E_order[∏_{j=1}^k (1−χ(x_{a_j},y_{b_j}))],         (4)

where x_a=F^a x and e=(a,b), the successors are distinct because K<L. Independent cyclic rerooting of actual geometric roots is bijective (proper repeats retained) and preserves their literal coefficients, W, and the law of the orderings. Thus on summing all roots with their signed β product the e-terms in (4) are all equal to the one for e=(0,0). Divide by L. We obtain the genuine complete signed pair identity, up to super-exponentially small canonical error (raw absolute orbit pair mass ≤e^{Cm} absorbs the above failure):

    Σ_(x,y) β_x conjugate(β_y) W(x)W(y)
       = Σ_(x,y) β_x conjugate(β_y) W(x)W(y) χ(x,y)
           Σ_(0≤k<K) E_order Π_(j=1)^k [1−χ(F^{a_j}x,F^{b_j}y)] + negligible. (5)

Here the witness index e=(0,0) anchors the successor list in each random cyclic order. This identity is for the unmarked pair (marked characters would require their genuine reroot updates). The expectation is a finite deterministic positive mixture; the auxiliary Bernoulli variables are fully integrated out via exact algebra (4). It does not change the underlying fixed spectrum or origin. χ witness in (5) may additionally be restricted to physical d(x,y)<δ by a hard exterior patch: χ≤C M E_N outside, sum of nonnegative factors ≤K, raw half-density mass again beats the patch. All later factors remain actual smooth analytic symbols.

At each date the product contains at most b+4 incident pair factors. For a fixed opposite shore path these form a one-shore analytic contraction, with nonuniform strip Fourier budgets polylog: each individual pair factor real [0,1], analytic close to its real value at strip width C√h, fixed derivatives polylog by the verified plateau bounds, and at most polylog factors use the same near-unit/finite Leibniz argument as ef6d1d7f. The whole schedule is a genuine two-body scalar coupling of many dates, not a product of unrelated opposite root weights. One-body conditional contraction estimates cannot be summed over the other unsigned orbit population to evaluate (5). The new gain is absence of any uncontrolled inverse count or exponentially high per-date multiplicity, plus superexponential tail control and polylog pointwise expected weight, in an exact representation of the original weighted signed pair. Actual signed near-encounter evaluation still requires a genuine two-shore mechanism.
