# Many robust fastest gates on the actual relative-independent joining without a four-leg Gibbs or mixing theorem

**Actual classical result.** For the literal map τ=10^-80, actual physical-area Gibbs μ in structural coordinates and exact all-distinct relatively independent same-sum joining ν of TRACE1293, let n~c log N be the common start length of the fastest gate. Let m be a linear Heisenberg segment, and choose J=floor(c_D m/n) disjoint sampled windows of signed radius O(n), separated by fixed multiples of n. There are fixed c,C>0 such that, for p_N=exp(-C sqrt(n)), the ν-probability of fewer than c p_N J robust same-fastest windows is at most
\[
        C e^{-cJ}+e^{-c p_N J}.\tag{1}
\]
Thus on m~N, this true non-Haar, all-distinct joining has N^{1-o(1)} disjoint good windows outside probability exp(-N^{1-o(1)}). This strengthens the single-window occurrence theorem SHAcd2b241e without asserting that ν is a joint Gibbs, equilibrium, or even mixing measure. The method is a **weighted quasi-invariant local edit** and ordinary one-leg Gibbs counting. It does not show quantum state capture by the selected gate spaces or control the signed half-clock trace. In particular it cannot be transferred to an arbitrary invariant joining or to an N-dependent Husimi sequence without further control of the measure comparison.

## 1. Soft bounded tests in separated windows

Keep f,χ,∆, n and the four actual fixed corners p_i from SHAcd2b241e. Define k=floor(K sqrt(n)), K>0 fixed sufficiently large; fix M large to be chosen, then K∆>4M+40. For one endpoint define the following real nonnegative test quantities: the absolute centered expansion logs at time n in either direction divided by sqrt(n); the absolute centered logs at k divided by sqrt(n); the maximum over |j−n|≤C_1 sqrt(n) of absolute centered increments from n to j divided by sqrt(n) (each direction). Choose C_1 large from the fixed marginal bounded-increment constants and a value M_1 which includes the worst possible shift O(K||f−χ||∞) of the long logs, as in the original edit theorem. All these quantities are continuous and finite maxima of sums of Hölder functions along a window [-R_n,R_n], R_n=n+O(sqrt(n)); K and C_1 are fixed, possibly huge. Choose continuous piecewise linear cutoffs of each quantity, between 0 and 1, equal one up to inner thresholds M/2,1/2,1/2 respectively and zero at outer thresholds M,1,1. Take their product d_{i} and d=∏_{i=1}^4 d_i. Then d>0 implies the corresponding strict-outer typical conditions T from SHAcd2b241e (with margins chosen stronger as here). The probability under the single μ of d_i=1 with all conditions strictly inside the inner thresholds is ≥1−ε for large n: choose M sufficiently large for arbitrarily small fixed ε and then use the true marginal FCLT for the k=o(n) short window and the small increment modulus near n. M_1,C_1 may depend on M,K; the FCLT modulus remains valid for any such fixed constants.

Define a soft good test b∈[0,1] in the same window, using piecewise linear cutoffs of all six directed gaps (winner endpoint 1 vs competitors in both directions), the eight centered logs at n, the eight moduli near n and the four middle structural distances to their fixed corners. Choose b=1 when directed gaps ≥15sqrt(n), centered logs ≤M_1 sqrt(n), moduli ≤(3/2)sqrt(n), and centers in a smaller fixed neighborhood of their respective corners; b=0 if any gap falls to 12sqrt(n), centered log reaches (M_1+1)sqrt(n), modulus reaches 2sqrt(n), or center exits a larger but still disjoint fixed neighborhood. Take product of the finitely many ramps. Increase M_1 appropriately to leave slack for the O(1) constants. Every b>0 implies the actual robust fastest condition at the two true hitting times: those dates lie in the C_1 sqrt(n) deterministic window, and the difference of moduli can cost at most 4sqrt(n), leaving a margin ≥8sqrt(n). The displacement center neighborhoods guarantee fixed macro separation. The edit argument (8),(9) of SHAcd2b241e, with K enlarged as above, maps every d>0 center by one of its finite exact homoclinic edits to b=1: long gaps gain ≥20sqrt(n), long bounds obey M_1, and increment moduli retain ≤sqrt(n)+O(1) because the final window is far from the edited central block. The uniform near-fixed corner image ensures the smaller neighborhood. These choices do not demand a new stochastic limit for four coordinates.

At sample centers t_j (j=1,...,J) spaced by D n with fixed D>10 and sufficiently large to separate all windows plus coding padding, put d_j(x)=d(L^{t_j}x), b_j(x)=b(L^{t_j}x) on the true four-coordinate relation. Choose t_j so each entire window lies inside the designated segment; the count J is of order m/n. The soft maps are bounded Lipschitz in the displayed finite vector of normalized observable sums/maxima and middle distances, with constants independent of n (depending on fixed thresholds). This precise soft choice will allow conditioning by bounded **weights** even though ν itself has no established conditional cylinder mixing.

## 2. Local edit changes all earlier soft tests by a summably tiny amount

Let T be one of the finite edits from SHAcd2b241e, translated to date t_j by T^{(j)}=L^{-t_j} T L^{t_j}. It preserves the exact signed relation, and by ν's invariance its two-sided Radon–Nikodym comparison bound is exactly the same as for T, independent of t_j, not an exponentially growing height penalty from unwrapped L^{-t_j}m. The edits have original height ≤C λ^k. For an orbit date q in another window i≠j, homoclinic decay gives distance of each edited structural point to its original at most C λ^{k−|q−t_j|}. Hölder continuity of f and geometric summation over the other window yield a bound C exp[-c(|t_i−t_j|−R_n−k)] for the difference of any of its expansion sums, including sums on subintervals; differences of centered increment maxima bounded by the same uniform sum estimate. The middle distances obey an equal or stronger bound. After division by sqrt(n) if needed and soft ramp application,
\[
 |d_i(T^{(j)}x)-d_i(x)|+|b_i(T^{(j)}x)-b_i(x)|
 \le C\exp[-c' n|i-j|] \quad(i\ne j) .\tag{2}
\]
Here D fixed large and n sufficiently large ensure R_n+k≤2n, and constants depend only on fixed map and thresholds. The same estimate holds for inverse edits by the identical homoclinic bound. In particular the sum of these differences over **all previous sampled windows** is O(e^{-c'n}), independent of J. There is no need to impose actual symbol equality on other windows or assume their latent states independent.

## 3. Weighted conditional lower estimate by edit union

Let p_n=c_* exp(-C_* sqrt(n)) be small enough (constants fixed). For a weight W of the form
\[
 W(x)=\exp\left(\sum_{i<j}(a p_n d_i(x)-b_i(x))\right),\tag{3}
\]
with fixed 0<a<=1, estimate (2) gives W((T^{(j)})^{-1}x)≤2 W(x) for all these edits and all large n, uniformly in j. Each x with d_j(x)>0 is in the inverse image of {b_j=1} under at least one of the finite edits, by the local edit construction. The number of edits ≤exp(C k), and each RN comparison cost ≤exp(C' k), with k=K sqrt(n), precisely as in SHAcd2b241e. Therefore, integrating against W and using its just-proved comparability and the two-sided measure bound,
\[
 \begin{split}
 \int W d_j\,d\nu
 &\le\sum_T\int W(x)1_{\{b_j(T^{(j)}x)=1\}}d\nu(x)\\
 &\le 2\exp(C'' k)\int W1_{\{b_j=1\}}\,d\nu\le p_n^{-1}\int W b_j\,d\nu .
 \end{split}\tag{4}
\]
This is the actual needed lower conditional **weighted** estimate. It is not a claim of a pointwise conditional probability lower bound for arbitrary σ-algebras or arbitrary discontinuous previous indicator patterns.

For d,b∈[0,1] and 0≤a p≤1/2, convexity on the interval gives
\[
 e^{a p d-b}\le (1+2a p d)(1-c_0 b)\le 1+2a p d-c_0 b,
 \qquad c_0=1-e^{-1} .\tag{5}
\]
Choose a<=c_0/4, fixed. Equations (4),(5) prove ∫W e^{a p_n d_j-b_j} dν≤∫W dν at each stage. Starting W=1, induction in the true sampled chronology yields
\[
 \boxed{\ \mathbb E_\nu\exp\left(a p_n\sum_{j=1}^J d_j-\sum_{j=1}^J b_j\right)\le1.\ }\tag{6}
\]
The proof explicitly permits statistical dependence of all four endpoints and all times. The lower comparison for W, not a fictional ν-Gibbs transfer operator, generates the inequality.

## 4. Many typical windows via actual one-leg Gibbs only

A strict interior event for d_i=1 at one endpoint has μ-probability ≥1−ε as in §1. The actual mixing Markov Gibbs coding for μ has exponential Hölder cylinder variations as used in TRACE1268 §5 and TRACE1307. Fix letters on the entire deterministic window [-R_n,R_n] plus C log n on both sides, with C sufficiently large. Then every required normalized sum, maximum of sums, and centered increment changes by o(1) within any coded cylinder (length O(n), sum variations at most C'n θ^{C log n} with θ<1). Choose the strict interior test at slightly smaller thresholds, with probability still ≥1−2ε for large n; every cylinder meeting it is fully contained in d_i=1. This gives a deterministic union of good cylinders at each window, whose bad complement has marginal μ-probability ≤2ε.

Under the one-leg true Gibbs code, the earlier observed disjoint word windows and the next bad word event are separated by a gap growing with n, because D fixed large and coding padding only O(log n). The actual relative Gibbs mixing bound (TRACE1296/1878, also used in TRACE1268's block occurrence) bounds conditional probability of the bad event given any previous such word prefix by ≤C_G 2ε, with C_G fixed (or near one for large gap). This bound extends to conditioning on earlier observed success/failure events by averaging their cylinder partitions. Choose ε so this is <1/32. The usual Chernoff recursion on the bad count in that **one endpoint** then shows probability of >J/8 bad windows ≤C e^{-cJ}. The four-coordinate joining has that exact one-leg marginal in each slot; hence each individual count bound holds under ν, and a union bound (no independence across slots) shows that outside probability 4C e^{-cJ}, each slot has at most J/8 bad windows. At least J/2 of the common sample windows then have all four d_i=1, hence d_j=1, so sum d_j≥J/2. This uses only actual one-leg Gibbs estimates. It does not claim that ν's own four-leg process is Gibbs or has relative mixing.

On sum d_j≥J/2 and sum b_j≤(a/4)p_n J, the positive random variable in (6) is at least exp((a/4)p_n J). Markov's inequality and the typical-window count therefore give
\[
 \nu\left(\sum_{j=1}^J b_j\le (a/4)p_n J\right)
 \le 4C e^{-cJ}+e^{-(a/4)p_n J} .\tag{7}
\]
Since b_j≤1 and every b_j>0 yields an actual robust same-fastest gate with all its times in that selected disjoint window, the number of such windows is ≥sum b_j. With n~c log N and m~N, J~N/log N, p_n=exp(-O(sqrt(log N)))=N^-o(1), so (7) is exactly the claimed N^{1-o(1)} good windows with exp(-N^{1-o(1)}) probability failure on the genuine ν. For each selected window the actual local moving gate of SHA08c34eac applies to its own profile spaces; no theorem says an arbitrary high-rank quantum near-mode enters those spaces. No signed W6 deletion or quantum trace estimate is inferred in this companion.
