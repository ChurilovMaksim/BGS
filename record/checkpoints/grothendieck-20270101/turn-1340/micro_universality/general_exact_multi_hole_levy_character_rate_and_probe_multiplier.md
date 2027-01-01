# Exact all-order neutral multi-hole Lévy rate as a pole-free positive vertical contour multiplier

**General exact extension of the two-hole harmonic mean.** Let S={0,…,N−1}, and let A be any increasing N-set of integers with the same sum as S (center-neutral irreducible character). Remove the holes H=S\A and add exterior particles E=A\S, with |H|=|E|=r. Put

    R(z)=∏_(h∈H)(z−h)/∏_(e∈E)(z−e),    c=(N−1)/2.

For the genuine Haar rank-one symmetric cot-level Lévy generator J, the exact eigenvalue on the normalized character sector A is

    J χ_A = (4π/N) Σ_(v∈E,v<0) Res_v R · χ_A,
    −J rate = (2/N) ∫_R [1−Re R(c+it)] dt.                   (1)

The integral is absolutely convergent, entirely nonnegative, strictly positive unless A=S, and remains pole-free even for coalescing exterior frequencies on one shore after scaling. This is a finite all-order formula, not a resummation of selected matched character coefficients. It provides the exact multiplier for the COMPLETE signed ratio dual of every order, preserving all signs. It does NOT prove native generator stationarity or uniqueness from vanishing of the full probe generator core.

## 1. Exact Weyl coefficient calculation at arbitrary number of holes

The maintained source `gauge_free_levy_two_hole_harmonic_mean.md` §1 gives the normalized one-coordinate character Laurent polynomial

    f_A(z)=(N−1)! (z−1)^(−(N−1)) Σ_(a∈A) z^a / ∏_(a'∈A,a'≠a)(a−a').

Its coefficients are probabilities of an integer W, the first-coordinate weight under the normalized trace of the representation. Neutrality gives E W=0, so E|W|=2 E[−W 1_(W<0)]. The latter is exactly [z^−1](f_A(z)−1)/(1−z)^2 in the Laurent expansion at zero: the constant1 contributes nothing, and a monomial z^w with w<0 contributes −w. The cot-level generator eigenvalue is −2π E|W| by the exact prior Fejér integral; this also follows directly by integrating f_A(e^(iφ))−1 against dφ/(2 sin²(φ/2)).

Only negative exterior frequencies v∈E_- contribute to the coefficient. For v=−D<0, multiplying f_A by (1−z)^−2 gives the binomial coefficient (−1)^(N−1) binom(N+D−1,D−1). Its reciprocal denominator is exactly

    ∏_(a'∈A,a'≠v)(v−a') = [∏_(s∈S)(v−s)] / Res_v R.

Indeed start with all sea factors, delete H and add E\{v}. Since ∏_(s∈S)(v−s)=(-1)^N∏_(s=0)^(N−1)(D+s), the contribution of v to E[−W 1_(W<0)] equals

    −Res_v R · (N−1)! binom(N+D−1,D−1) / ∏_(s=0)^(N−1)(D+s)
      = −Res_v R / N.

The last identity is pure factorial cancellation: the rising product is (N+D−1)!/(D−1)!, whereas the binomial uses N! in its denominator. Summing over ALL negative exterior v and multiplying by −4π gives the first identity (1). Neutrality gives equal left/right first moments; equivalently the total residues of R vanish since R−1=O(z^-2) at infinity. For r=2 with the earlier hole parameters, Res_v R=−nM/(M+n), recovering exactly the prior harmonic mean with no position-dependent correction. For r=0 both sides are zero.

## 2. Positive vertical contour, strict positivity, and normalization

Every h∈H lies inside the sea, so |h−c|≤(N−1)/2. Every e∈E lies strictly outside, so |e−c|≥(N+1)/2. Since cardinalities match, on the line z=c+it,

    |R(c+it)|=∏_h sqrt(t²+(h−c)²) / ∏_e sqrt(t²+(e−c)²)≤1,

with strict inequality at each finite t if r>0. This needs no separation of E within its own shore. The closed left half-plane contour with vertical side oriented upward encloses exactly the negative exterior E_-; the arc contribution from R−1 tends to zero because neutrality makes its Laurent leading correction order z^-2. By the residue theorem,

    Σ_(v∈E_-) Res_v R = (2π)^−1 ∫_R [R(c+it)−1] dt.

The integral is absolutely convergent (R−1=O(t^-2)), and its imaginary part is zero by real-coefficient conjugation at opposite t. Combining with the first identity yields the second normalized formula (1). This expression has no poles on the integration line, where each denominator has modulus ≥(N+1)/2. The nonnegative integrand is strictly positive when r>0, hence the finite generator multiplier is strictly negative on every nontrivial balanced character. This does not assert a uniform finite lower bound on the rate as N grows (near-edge excitations can have tiny rate).

Scaled variables h̃=(h−c)/N, ẽ=(e−c)/N, t=N s give the directly microscopic formula

    −rate = 2∫_R [1−Re r_A(is)] ds,
    r_A(is)=∏(is−h̃)/∏(is−ẽ).                              (2)

The algebraic cancellation in numerator/denominator and the integral representation have no artificial same-shore pole collision. If a sequence of scaled holes/exterior frequencies remains in a fixed bounded set, neutral sums held, then (2) extends continuously even when repeated scaled exterior frequencies coalesce: denominator is at least sqrt(s²+1/4) per exterior factor, and integrand has uniform O(1/s²) tails (neutrality cancels first order). This continuity requires no character pointwise limit; it concerns only the scalar spectral multiplier.

For a fixed r and compact |ẽ|≤B (holes automatically |h̃|≤1/2), the rate has an explicit excitation-depth lower bound. Pair holes and exterior factors arbitrarily, put Δ_i=|ẽ_i|−|h̃_i|≥0. For s∈[1,2], each ratio a_i=sqrt((s²+h̃_i²)/(s²+ẽ_i²))≤1 and

    1−a_i ≥ (ẽ_i²−h̃_i²)/(2(s²+ẽ_i²)) ≥ c_B Δ_i,

because |ẽ_i|+|h̃_i|≥1/2. For these t, 1−∏a_i≥max_i(1−a_i)≥r^−1Σ_i(1−a_i). Integrating over s∈[1,2] in (2) gives −rate≥c_(B,r)Σ_i Δ_i. This normalized lower bound is positive away from zero-depth edge configurations. In the compact scaled limit with all holes inside [−1/2,1/2] and all particles outside its interior plus neutral sums, a zero rate requires every |h̃|=|ẽ|=1/2; neutrality then matches the number on each sign, giving r_A≡1. Conversely such edge-zero configurations have zero limiting rate. No distributional control of possible limiting signed masses supported on these boundary sets is asserted.

## 3. Exact ALL-order signed probe frequency multiplier

Use the maintained Cauchy–Vandermonde expansion from the fixed-phase Jacobi differential dual. Center the sea by subtracting c. On nested strict radii for the p numerator and p denominator probes, the Laurent expansion of the denominator columns adds a size-p distinct external frequency set E_ext, disjoint from S. In the N particle-row Laplace expansion choose A⊂S∪E_ext of size N, and let B=(S∪E_ext)\A be the complement p-set of numerator probe frequencies; restrict by the common origin to neutral A (sum A=sum S). The denominator probes have negative added frequencies in their exponent, as in the maintained proof. The actual hole/exterior sets of A are H=B∩S, E=E_ext\B. Thus for every such term

    R(z)=∏_(b∈B)(z−b)/∏_(e∈E_ext)(z−e).

Any common members of B and E_ext cancel EXACTLY. Therefore the multiplier (1)/(2) is a fixed-dimensional explicit rational Fourier multiplier on the COMPLETE finite signed ratio expansion, with b from actual numerator frequencies and e from actual denominator frequencies, not individual physical orbit windings. The character expansion is absolutely convergent for fixed N on nested strict radii as in the prior dual; applying J termwise there is legitimate by polynomial growth of the finite-dimensional rate (alternatively the fixed finite rank-one character formula and the same exponential convergence). To see a polynomial bound directly for fixed N across these terms, |W|≤max(|λ_1|,|λ_N|) on each representation's first-coordinate weights by the Weyl extreme-weight bound, or use (2), where for p fixed normalized external height M, the integral is O_p(1+M²) by the unit bound on |s|≤M+1 and the O_p(M²/s²) neutral tail outside. This is enough for termwise dominated summation in the finite nested domain. Analytic extension recovers the finite identity in regular probe neighborhoods.

In particular the radius-continuation dual can be written formally as replacing centered b/N by the corresponding numerator Fourier derivative, and centered e/N by the negative denominator Fourier derivative, in the ratio r_A(is), and integrating the *complete* neutral difference. External frequencies satisfy |ẽ|≥1/2, so the individual denominator inverses have no vertical singularity. For upper denominator probes with negative ẽ their inverse has a forward imaginary-height Laplace representation; for lower probes with positive ẽ it has the counterpart outward shift. This identifies the prospective fixed-dimensional probe operator, but the infinite weak-law domain and multiplier inversion have NOT been established here. In particular compact frequency support of the nontrivial path sector, possible spectator cycles, transverse signed-centroid holomorphy, and the zero-depth edge modes require separate control. Do not conclude full J-stationarity uniqueness merely from finite positivity of these spectral rates.

## 4. Actual native boundary

The prior complete projected Schur matched calibration yields the CUE selected reference; the central generator kills true CUE character averages. Formula (1) retains the exact signed frequencies and may be easier than evaluating every separate outgoing phase Fourier coefficient; r=2 loses the translated hole coordinate in precisely the known harmonic mean. At r>2 the full rational residue expression depends on all hole/exterior frequencies, so there is no universal cancellation across the unmatched terms supplied by the existing diagonal/positive torsion return laws. Actual weighted signed `Σ rate_A · χ_A(U_N)` in the complete microscopic ratio expansion of the literal BGS pin remains unevaluated. This finite multiplier theorem does not prove native J stationarity, full weak Sine₂, or J₂.
