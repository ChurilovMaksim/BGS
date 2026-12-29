# Weak Sine-two necessarily escapes the reciprocal clock-energy scale

Let the simple odd deterministic circular spectra have reciprocal edge energy E_N from TRACE2243, and let their actual counting configurations be unfolded at a single uniform spatial origin. **If these point processes converge weakly (vague topology) to Sine_2 at intensity one, then necessarily N²E_N→∞.** More generally, a bounded subsequence of N²E_N can only have stationary weak limits whose ordinary centered interval counts are tight *uniformly in interval length*, with a uniform fractional moment (and the stronger explicit Cauchy-smoothed bound below). This is a general implication for the unmarked process, not an actual native energy bound nor a converse.

Suppose N²E_N≤C along a subsequence. Write q_r(z)=∏_j(1-r exp(−i t_j)z) and f_r=1/q_r. From the corrected exact reciprocal identity (1), or (8) integrated with the same radial weight, one has

    N² E_N = (4/π) ∫₀^∞ a e^(−a) ||f_{exp(−a/N)}||²_H² da.

The norm integrand is nonincreasing a by its nonnegative squared-coefficient series. Hence for each fixed a>0, the norm at r=exp(−a/N) is bounded by (πC/4)/(∫₀^a u e^(−u)du), uniformly in N. Use the analytic logarithm log q_r normalized to zero at z=0. Its boundary real part u and imaginary part v have angular means zero. The negative part of u is log_+|f_r|≤(1/2)log(1+|f_r|²), so Jensen gives ∥u∥₁≤log(1+∥f_r∥²_H²). This also records the quantitative dependence on the energy.

For clarity the fractional bound on v requires no external Hilbert transform estimate. Split u=u⁺−u⁻ and define holomorphic Herglotz functions F± on the disk with real parts the Poisson extensions of u± and imaginary parts zero at the center. Then log q_r=F⁺−F⁻. Unless identically zero each F± has positive real part; for 0<α<1 its analytic fractional power satisfies Re F±^α≥cos(πα/2)|F±|^α. The mean-value identity on every internal circle gives ∫|F±|^α≤sec(πα/2)(∫u±)^α there. Since |Im(F⁺−F⁻)|^α≤|F⁺|^α+|F⁻|^α, pass to the boundary using continuity of log q_r on the closed disk. Thus v has a uniform angular fractional α moment, bounded in fact by a constant times ∥u∥₁^α.

In unfolded coordinates y_j=Nt_j/(2π), differentiate the analytic log along the real angular circle. With P_r(t)=(1−r²)/|1−r exp(it)|²,

    (d/dx) v(2π(X+x)/N) = π(1−ρ_{N,a}(x)),
    ρ_{N,a}(x) = N⁻¹∑_j P_r(2π(X+x−y_j)/N).

The first identity is the imaginary part of −i r exp(it)/(1−r exp(it)); its sign and the factor π follow from P_r=1+2Re(r exp(it)/(1−r exp(it))). The second is exactly the convolution of the periodized actual process with K_a(x)=2a/(a²+4π²x²), whose Fourier transform in the exp(−2πiξx) convention is exp(−a|ξ|). Indeed periodization of K_a with period N has coefficients N⁻¹ exp(−a|m|/N), the displayed Poisson series divided by N. There is no random mark or choice of a moving origin besides the one uniform X. Integrating between 0 and L, stationarity of X and subadditivity of α powers give

    E_X | ∫₀ᴸ (ρ_{N,a}(x)−1) dx |^α ≤ C_α [log(1+C_a N²E_N)]^α.  (∗)

In particular this is uniform in N,L on a bounded-energy subsequence. Inequality (∗) is a direct finite deterministic unmarked bound, valid for every simple odd spectrum and every L>0; it may be inverted to force a quantitative reciprocal-energy lower bound from any observed large smoothed-count fractional moment.

For each fixed L this is the centered counting statistic of the continuous L¹ test f_{L,a}=1_[0,L]*K_a. Under a weak common-origin point-process limit the statistics converge in distribution if the limit has intensity at most one: compactly supported truncations follow by vague continuity, and expected absolute tails of the positive test are uniformly small by the exact unit intensity at each N. A limiting intensity ≤1 follows by Fatou for positive compact tests and stationarity; in particular this holds for the Sine₂ limit. Portmanteau for the fractional moment yields the same bound uniformly over fixed L in the limit. Consequently these smoothed centered counts cannot escape to infinity in probability as L grows.

There is also a sharper finite statement for the **ordinary unmarked interval count**, without assuming any moment bound on the actual local occupancy. Set J_a=2K_a−K_{2a}. The exact subtraction gives

    J_a(x)=12 a³ / [(a²+4π²x²)(4a²+4π²x²)] ≥0.

This kernel has mass one and first absolute moment a log(4)/π², by elementary partial fractions after t=4π²x². Its centered count statistic is twice the Cauchy-smoothed statistic at a minus the one at 2a, so subadditivity of α powers and (∗) bound its fractional moment by C_α[log(1+C_a N²E_N)]^α (enlarge the constants to cover both widths). The exact unit intensity at each N gives

    E_X | #Ξ_N([0,L]) − Ξ_N(1_[0,L]*J_a) |
        ≤ ||1_[0,L] − 1_[0,L]*J_a||₁
        ≤ 2 ∫ |x| J_a(x) dx = 2a log(4)/π²,

because the symmetric difference of the interval and a translate has measure ≤2|x| (endpoints occur with zero probability under X). Jensen for the fractional power and the preceding centered statistic show for every fixed a>0, 0<α<1, simultaneously all N,L>0,

    E_X |#Ξ_N([0,L])−L|^α ≤ C_α[log(1+C_a N²E_N)]^α + C_α a^α.  (∗∗)

In particular take a=1. Bounded-scale reciprocal energy controls the ordinary count discrepancy uniformly over **all** interval lengths, even with no native bin bound. Every stationary common-origin weak point-process limit has no atom at either fixed endpoint, so its ordinary interval counts inherit (∗∗) for each fixed L by Portmanteau; the bound is independent of L. The resulting limit-side tightness is genuinely unmarked, not a smoothed test requiring a priori raw factorial uniform integrability.

For Sine₂ this fails. The variance of its ordinary interval count is 2∫₀^∞ min(x,L)(sin(πx)/(πx))² dx=(1/π²)log L+O(1). The Fredholm determinant of the restricted sine projection factors as the generating function of independent Bernoulli variables with its eigenvalues as success probabilities (Soshnikov, *Determinantal random point fields*, Russian Math. Surveys 55 (2000), [arXiv:math/0002099v4](https://arxiv.org/pdf/math/0002099), §1 Theorem 2, formula (1.28), printed PDF p.10; this is also the exact count input already used in `information_rigidity.md`). These are bounded summands with total variance diverging; the elementary triangular-array Lindeberg theorem gives a standard normal limit after centering and division by the standard deviation. Cauchy smoothing changes the centered count by a random variable of uniformly bounded variance: the difference test g_L=f_{L,a}−1_[0,L] is in L¹∩L² with integral zero; the projection DPP variance is at most ∥g_L∥²₂ (from its correlation formula or the projection commutator). Parseval bounds this uniformly since

    |ĝ_L(ξ)| ≤ |exp(−a|ξ|)−1| min(L,1/(π|ξ|)) ≤ C min(a,1/|ξ|).

Thus the smoothed centered interval count has the same normal limit at the diverging standard deviation, and its distributions cannot be uniformly tight in L. This contradicts the fractional-moment bound. Every bounded-energy subsequence is excluded, proving the necessary divergence N²E_N→∞. No implication of raw factorial uniform integrability or of a particular divergence rate is asserted; in particular a bound N²E_N≤C for the actual fixed map would rule out weak Sine₂, but has not been proved.
