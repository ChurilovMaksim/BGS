# Sparse-kick zero-atom extraction cannot be proved by an operator norm upper bound alone

Registered scope: **BGS-TRACE-907**.

Let Y=Ad_U on the centered Hilbert–Schmidt space of dimension D=N²−1, for any unitary U, in particular the literal fixed map. Let B_ε be a random diagonal momentum modulation channel that is the identity with probability p0=1−ε (zero mod N) and otherwise has probability law q_n on nonzero integers modulo N. Its diagonal multiplier on difference a is d(a)=p0+εφ(a), φ(a)=Σ_(n≠0)q_n e(an/N). Let S be the product of such contractions and arbitrary unitary adjoint steps, with ε_t possibly varying, each <1/3. The exact no-kick history in the corresponding nonnegative averaged squared trace has weight P0=Π_t p0,t. This is the intended route for extracting a bound on the unmarked trace.

However ||S|| is at least the geometric mean of its singular values, and the trace norm at least D times the same geometric mean. Since the uniform average φ is zero and |φ|≤1, elementary Taylor of Re log(1+(ε/p0)φ) gives
`N^-1 Σ_a log|d(a)| ≥ log p0 − C ε² Σ_n q_n²`
by finite Parseval. The chord multiplicity is N, and the omitted identity direction has eigenvalue one. Unitary adjoint steps have determinant modulus one. Thus
`|det S|^(1/D) ≥ P0 exp(−C Σ_t ε_t² Σ_n q_(t,n)² − C Σ_t ε_t/N²)`.
If both losses tend to zero, every dimension-times-operator-norm upper estimate (or Schatten trace-norm upper estimate) for the nonnegative noisy squared trace, divided by P0, has a right side at least (1−o(1))N². It yields no asymptotic improvement over the trivial unmarked bound. This is an obstruction to that proof method, not a lower bound for the actual noisy scalar trace or an exclusion of signed channel trace cancellation.

For symmetric ±1 kicks, d=1−ε(1−cos(2πa/N)), and the average log is −ε−(3/4)ε²+O(ε³) for N>2. At m comparable to N and ε=C logN/N the small-loss condition holds. The existing Gaussian raw-channel norm mechanism cannot by itself yield the unmarked plateau after division by this zero-kick history. No density of states, independence of time phases, or physical sign is claimed.
