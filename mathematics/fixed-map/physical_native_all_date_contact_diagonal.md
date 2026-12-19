# A fixed-strength all-dates positive Planck test saturates the physical diagonal

Registered scope: **BGS-TRACE-892**.

Let x,y be rooted period-dividing-m physical phase-space points of the fixed literal map, m comparable to N. Write the lift F(z)=Lz+E(z) with E periodic and Lip E=O(τ) uniformly. For fixed a>0 define K_(a,N)(u)=Σ_(ell in Z²) exp(−πaN|u+ell|²). The all-dates contact weight is D_(a,N)(x,y)=∏_(t=0)^(m−1)K_(a,N)(x_t−y_t). All coefficients below are the existing exact unrestricted physical W6 coefficients.

For fixed x choose the nearest coordinate lift v_t∈[−1/2,1/2)^2 of y_t−x_t, breaking ties deterministically. This is cyclic periodic. Fix a positive sufficiently small constant δ, for example δ=.05 in sup norm. Define a date bad when ||v_t||∞≥δ. The differences obey
`v_(t+1)−L v_t=E(x_t+v_t)−E(x_t)+n_t`, `n_t∈Z²`.
The integer n_t lies in a fixed bounded alphabet and is zero if t,t+1 are both good, since ||L||∞=7 and (1+7+O(τ))δ<1. Hence for a fixed set of s bad dates, at most C^s codes n are possible (only two incident transitions per date).

For completeness the periodic hyperbolic linear difference operator Dv=v_(t+1)−Lv_t has a uniform inverse whose entries are bounded by C λ^(-dist_m(t,j)). Decompose into the stable and unstable eigenspaces of L, solve respectively by the forward past-tail and backward future-tail geometric series, and sum over repeated dates modulo m. For any λ^-1<ρ<1 the inverse has uniformly finite exponentially weighted row norm with weight ρ^(-dist_m). The periodic fixed point with any fixed code n is unique on all real arrays by contraction, since Lip(E) is tiny. More precisely write the nonlinear difference at date t as B_t v_t by integrating the edge derivative, ||B_t||≤Cτ, and invert I−D^-1 B by its series in the exponentially weighted norm (multiplicative by the cyclic triangle inequality). This gives
`|v_t|≤C Σ_(j bad) ρ^dist_m(t,j)`,
absorbing the incident shift into C. For s=0 the unique solution is zero, so y=x as rooted physical points.

The real log coefficient ratio is at most Cs+O(.22^m): coming from the uniform Hölder physical log scalar, apply (Σu)^α≤Σu^α for 0<α≤1 and sum the decaying tails from the s dates; the transverse log is bounded uniformly. Hence for fixed x, the sum of b(y) over candidates with any prescribed bad set is ≤b(x)e^{Cs}, times a fixed constant if needed. At each bad date the positive periodized Gaussian is ≤C e^(-c_a N), and at all dates its maximum at zero is 1+O(e^(-c_a N)) by the positive Fourier expansion (or direct periodized Gaussian estimates). Multiplying and summing all s≥1 binomial subsets bounds the absolute off-diagonal total by
`C (Σ_x b(x)^2) ( (1+C'e^-c_aN)^m−1 ) = O(m e^-c_aN)`.
On the diagonal D_(a,N)(x,x)=1+O(m e^-c_aN); the physical stability-weight law and exact W6 modulus comparison give Σ_x b(x)^2=1+o(1). Thus the signed all-dates *positive contact test* tends to 1, for every fixed a>0, not to zero. This demonstrates that the free unobserved block in the natural smooth-test transfer is substantive. It does not concern the canonical unmarked statistic.
