# Canonical Stieltjes fields exist automatically for every finite-intensity stationary positive point measure

**Scope and attribution.** This is an application of the classical symmetric ergodic Hilbert transform theorem, not a new Hilbert-transform theorem. It removes the canonical principal-value state-space hypothesis from the fixed- and independent-random-level bead rigidity theorems of this research cycle. Spatial translation stationarity and prescribed positive component density remain hypotheses in the invariant-measure uniqueness statement; no statement about arbitrary nonstationary configurations is made.

The classical result of M. Cotlar, *A unified theory of Hilbert transforms and ergodic theorems*, Rev. Mat. Cuyana **1** (1955), 105–167, is stated and directly proved by K. Petersen, *Another proof of the existence of the ergodic Hilbert transform*, Proc. Amer. Math. Soc. **88** (1983), no. 1, 39–43, DOI [10.1090/S0002-9939-1983-0691275-2](https://doi.org/10.1090/S0002-9939-1983-0691275-2), JSTOR 2045106. The theorem is on printed p.39 (first page), with maximal inequality Lemma 1 and proof following. For any invertible measure-preserving transformation T of a measure space, and f in L¹, the symmetric sum ∑_{0<|j|≤n} f(T^jω)/j converges to a finite limit almost everywhere. The primary article's author text, title, page and theorem were inspected in the full article text at https://www.academia.edu/165224566/Another_Proof_of_the_Existence_of_the_Ergodic_Hilbert_Transform . Direct publisher PDF endpoint returned HTTP 403; independent exact DOI and primary-paper p.39 theorem verified, rather than representing an unacquired PDF as a local authenticated receipt.

## Theorem

Let μ be a stationary random nonnegative locally finite Radon measure on R with finite mean mass λ=E μ([0,1)). For almost every μ, the uncentered canonical spatial symmetric principal value

    F_μ(z)=lim_{R→∞} ∫_{[-R,R]} (z−p)^−1 μ(dp)

exists locally uniformly on the upper and lower open half-planes, with no count-variance rate or second moment. If μ is supported on a locally finite set of points, then convergence is locally uniform on the whole complex plane off that discrete support (including real gaps), and the usual meromorphic field is obtained. The field is spatially translation covariant. If μ has a two-sided asymptotic density Λ, its vertical limit is −iπΛ at each fixed real root. All these assertions apply also to independently positively marked stationary point measures of finite mean mark, which are stationary and have mean intensity λ times the mean mark.

Proof. Let b_j=μ([j,j+1)), j∈Z. The counting-measure law is invariant under the invertible translation T moving the bin j to bin 0, so b_j=f(T^j μ) with f=b_0∈L¹. Cotlar–Petersen gives almost sure convergence of

    ∑_{0<|j|≤n} b_j/j.                                        (1)

Tonelli and stationarity give almost surely

    ∑_{|j|≥2} b_j/j² < ∞,

since its expectation is λ∑j^−2. For p in [j,j+1), |j|≥2, the difference |1/p−1/j|≤2/j². Hence the integral of 1/p over each full remote bin differs from b_j/j by an absolutely summable remainder. Symmetric full-bin truncations therefore converge by (1).

The genuine cutoff [-R,R] differs from such full-bin truncations by at most a fixed number of endpoint bins. For each ε>0,

    ∑_{j≥1} P(b_j>ε j)=∑_{j≥1} P(b_0>ε j) ≤ E b_0/ε < ∞,

and the same for negative bins. Borel–Cantelli and countable rational ε imply b_j/|j|→0 a.s. Thus every edge-bin difference at real R, bounded by C b_j/|j|, vanishes, and the canonical spatial PV of 1/p outside a fixed compact interval exists, through ALL real radii. The law of μ has diffuse mean measure λ dx; this also justifies fixed endpoint conventions almost surely, although edge-bin bounds do not require them.

Now on a fixed compact z-domain in either half-plane, or away from the support for the discrete case, for |p|≥2 sup|z|+2,

    |(z−p)^−1 + 1/p| ≤ C_K/p².

The absolute integral of this compensator is finite almost surely by the previous bin bound. Hence adjoining the finite local integral gives the asserted locally uniform PV convergence and holomorphy off the support. A countable exhaustion of compact sets gives a single probability-one event. At a pole p with finite mass m, its explicit term is m/(z−p), with analytic remaining field in a neighborhood; at real gaps the field is real. For any fixed real translation a, shifting the center of the cutoff changes at most O(|a|+1) endpoint bins, each mass o(R), divided by a denominator of order R. On the probability-one bin event this argument holds for every a pointwise, with fixed a, so the limit is exactly translation covariant, not merely modulo an arbitrary real additive field.

Finally, if μ([-t,0)) /t and μ([0,t])/t both tend to finite Λ, integration by parts of the Poisson kernel gives −Im F(iR)→πΛ. For clarity write μ on both signs separately; after scaling p/R the measures R^−1 μ(R·) converge vaguely to Λ Lebesgue by the two-sided density, and the tail ∫_{|u|>M}(1+u²)^−1 R^−1 μ(R du) ≤ C/M uniformly for R large by dyadic use of the linear bound. The real part is −∫_{remote} [p²/(R²+p²)] dL(|p|), plus the local term tending zero, where L(t) denotes the convergent signed cumulative ∫1/p μ(dp) over the remote truncated set. Integration by parts yields −L(∞)+∫ H_R'(t)L(t)dt with H_R=t²/(R²+t²). Its positive derivative has asymptotic mass one at t→∞, so cancellation yields zero. This proves the vertical limit. A stationary law of positive component density has finite intensity equal to that density if the component density is prescribed: first use bounded truncations of bin count and Birkhoff to bound E b_0 by the pathwise density, followed by Fatou for the reverse. For iid positive independent marks, conditional mark strong law along either infinite point ordering gives the same density scaled by mean mark; even without this, the marked field exists directly by applying the theorem to the marked stationary measure. This concludes the proof.

## Consequence for general bead dynamics

On any stationary simple point law of prescribed positive finite two-sided component density and iid positive finite-mean marks, the canonical marked and unmarked fields therefore exist automatically, jointly. In every gap the marked field strictly decreases from +∞ to −∞, so any finite real level gives a unique interlacing root. Its covariance is exact, it defines a stationary output if the input is stationary, and the component density is unchanged by interlacing. Thus the preceding automatic logarithmic count-variance theorem needs no separately imposed principal-value state-space condition in the spatially stationary class. With the uniform independent-random-level coercivity companion, and conservative Palm–Huber uniqueness, normalized Gamma marks for every β>0 give uniqueness of Sine_β under the canonical one-level or arbitrary independent finite-level distribution among all spatially stationary simple point laws of that fixed positive component density. The multiplicity-aware companion can separately remove simplicity by the monotone duplicate-excess argument. This is a genuine unconditional classification WITHIN the spatially stationary class. It does not show that an invariant law on unrestricted nonstationary configurations is translation invariant, nor does it establish native BGS reflection stationarity.

