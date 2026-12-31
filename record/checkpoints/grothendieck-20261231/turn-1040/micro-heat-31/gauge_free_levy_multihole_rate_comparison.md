# Exact all-hole cot-level eigenvalues and uniform compact-clock comparison with Dyson rates

Let S={0,...,N−1}, and let A be any distinct N-set of integers with sum A=sum S. Write H=S\A, L=A∩(-infty,0), U=A∩[N,infty), l=|H|=|L|+|U|. The finite neutral irreducible character χ_A has normalized first-coordinate character f(z)=E z^W, where W is an integer random weight, E W=0, and the cot-level gauge-free central generator J has eigenvalue −2π E|W|. The exact two-hole harmonic mean and the repository's full fixed-product bounded-excitation-depth theorem motivate the following generalization. No estimate on the signed native character amplitudes is assumed.

## 1. Exact all-hole rate

The confluent alternating formula is

    f(z)=(N−1)! (z−1)^−(N−1) Σ_{a∈A} z^a / ∏_{b∈A\{a}}(a−b).

As in the two-hole proof, E|W|=2[z^−1](f(z)−1)/(z−1)^2. Only a=v∈L contributes, with coefficient (−1)^(N+1) binom(N−v−1,−v−1). Divide the denominator into the ground-set product minus the l holes, and the added particles other than v. Cancellation of the rising factorial gives the exact rational result

    E|W| = (2/N) Σ_{v∈L}
      ∏_{i∈H}(i−v) /
      [ ∏_{u∈U}(u−v) ∏_{w∈L\{v}}(w−v) ].                     (1)

The signs are retained in the last product. In nontrivial neutral states L and U are both nonempty: if all exterior particles were on one side, their substitutions would strictly increase or decrease the sum of exponents. The empty ground state has W=0. Individual summands of (1) need not be positive, but the result is nonnegative by its exact character origin. For one upper and one lower replacing i,j=i+M−n, (1) reduces to 2Mn/[N(M+n)].

## 2. Distributional Dirichlet representation and moment cancellation

Put c=(N−1)/2, A_i=a_i−c, S_i=i−c (i=0,...,N−1). Both centered lists sum to zero. For p≥1 write Q_p=Σ A_i^p, Q_{p,0}=Σ S_i^p, Δ_p=Q_p−Q_{p,0}. Let D be uniform on the (N−1)-simplex (Dirichlet parameters all one). The confluent divided difference identity gives

    E exp(t Σ A_i D_i)
      = f(e^t) (sinh(t/2)/(t/2))^(N−1),                      (2)

with the value at zero given by continuity. For completeness, one direct proof of the identity is to expand the exponential and use E ∏ D_i^{k_i}=(N−1)!∏k_i!/(N−1+Σk_i)!, from elementary simplex integration. On the other hand the partial fraction identity for ∏(1−A_i z)^−1 gives Σ A_i^(N−1+k)/∏_{j≠i}(A_i−A_j)=h_k(A), the complete homogeneous polynomial, and Σ A_i^m/∏(A_i−A_j)=0 for m<N−1 by interpolation (continuous extension if one A_i=0). This reproduces the same exponential series including the t^(N−1) factor. The ground list f=1 fixes the factor in (2), and direct substitution z=e^t gives the centered hyperbolic sine expression.

The factor sinh(t/2)/(t/2) is the mgf of a uniform variable on [−1/2,1/2]. Hence (2), by uniqueness of the mgf of bounded variables, identifies the Dirichlet weighted sum in law with **W plus an independent sum of N−1 centered uniforms**. Its second and fourth moments from the elementary simplex formula are

    E Y²=Q₂/d₂,    E Y⁴=(3 Q₂²+6 Q₄)/d₄,
    d₂=N(N+1), d₄=N(N+1)(N+2)(N+3).

Indeed these are the Newton homogeneous polynomial formulas h₂=Q₂/2 and h₄=Q₂²/8+Q₄/4 for centered lists. The independent uniform sum is the same construction at the ground list. Subtracting its second moment gives E W²=Δ₂/d₂. For the fourth moment independence gives the exact

    E W⁴ = [3Δ₂²+6Δ₄]/d₄
          −6 Q_{2,0} Δ₂ (d₄/d₂²−1)/d₄.                   (3)

Here d₄/d₂²>1 and Δ₂≥0 since every exterior particle is farther from the sea center c than every hole. Thus the large mixed ground term has *negative* sign, giving the useful upper bound E W⁴≤(3Δ₂²+6Δ₄)/d₄.

## 3. Uniform comparison including low clocks

Assume l≤L_0 and |a−c|≤RN for all a∈A, R≥1 (fixed positive product probes have fixed depth, with compact exterior clocks). Pair the l removed holes and the l inserted particles arbitrarily. Each insertion increases its squared centered distance, and increases the fourth power by its square increment times the sum of its two squared distances. So

    0≤Δ₂≤L_0 R² N²,    0≤Δ₄≤2 R² N² Δ₂.

As d₄≥d₂² and N² d₂/d₄≤1, (3) yields

    E W⁴≤3(E W²)²+12R² E W²
           ≤(3L_0+12)R² E W².

Hölder interpolation E W² ≤ (E|W|)^(2/3)(E W⁴)^(1/3) gives, including the zero case,

    E W²/[R sqrt(3L_0+12)] ≤ E|W| ≤ E W².                 (4)

The upper bound uses integer weights. In particular the cot-level Lévy decay and microscopic quadratic-Casimir Dyson decay are uniformly comparable over each bounded-depth compact exterior-clock block, including rates tending to zero. This uses exact finite moments rather than fixed-clock asymptotic errors. The ratio between the two normalization factors 2π and the repository's microscopic Dyson rate 2π² C₂/N² is bounded away from zero and infinity, since C₂=Δ₂ and E W²=C₂/[N(N+1)]. For two-hole blocks (1) provides the sharper exact harmonic mean.

This comparison is on individual spectral multiplier rates, not a proof of comparison for signed pointwise native sums. Positivity or a native signed estimate would still be needed to compare their weighted character amplitudes. Equations (1)–(4) are valid for all finite neutral characters in their stated scopes and do not replace the original common-origin spectral ensemble.
