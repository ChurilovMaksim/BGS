# A dimension-uniform indefinite contour extends coherent parity cancellation to the full balanced clock window

**BGS-TRACE-459 (scoped).**

Retain the notation and exact cumulant/paired-refinement expansion of [the original even-charge theorem](physical_native_even_charge_cancellation.md). For every sufficiently large odd N and m≥14 with (C m)^12/N≤1/2, the genuine coherent sum of all nonzero even charges satisfies the stronger bound
~~~
 sup_(k mod N) | Σ_(e≠0,e∈(2ℤ)^N) e^(2πi k Σ_z z e_z/N) F_m(e) |
                   ≤ C (C m)^13/N .                                        (1)
~~~
In particular the full once-counted unequal even sector is o(1) in absolute units for m=o(N^(1/13)), and o(m) in the entire m=o(N^(1/12)) balanced-sector range. The one-bit-sign averaged ramp follows in the latter range when m→∞, with no external randomization used to **define** the physical coherent sector in (1). The same upper bound holds for the ℓ² norm of all its dipole-resolved sums by discrete Parseval. Profiles containing odd entries are still missing.

The gain comes from a single joint oscillatory estimate even when selected opposite-sign saddle pairs touch several pure variables. The Hessian need not split into small-dimensional subsystems, and no fixed-dimensional orthogonal rotation with an unspecified dimension constant is invoked.

### Radial Poisson contour with a uniform ℓ² spectral gap

Here is the real-analytic ingredient in a convenient general form. Start with the [native finite-image, separately periodic grid lift](physical_native_identified_path_kernel.md) on n free vertices (bounded incidence degree). After expanding the step branches and Poisson summing, each integral has the factors ∏χ, a product of s uniformly bounded analytic amplitudes, and exp(i[Φ(z)−ℓ·z]/hbar), hbar=1/(2πN). Suppose Φ=½ zᵀH₀ z+v·z+c+g(z), with real symmetric constant H₀ and real g on ℝⁿ; on the common complex strip assume ||H₀⁻¹||_(2→2)≤K, ||H₀||_(2→2)≤K and ||D²g||_(2→2)≤ε for an ε sufficiently small depending only on K. Suppose also that the real gradient has uniformly bounded row-ℓ¹ Jacobian (as here from bounded local degree). For n≤N these integrals, summed over the integer modulations ℓ, obey
~~~
      Σ_ℓ |I_ℓ| ≤ C^(n+s) N^(-n/2).                                    (2)
~~~
The power is for the integrals; the original grid sum additionally carries Poisson's N^n. All translations and linear modulations are allowed. For n=0 there is no integral.

For each ℓ the real stationary point u is unique by the contraction z↦H₀⁻¹(ℓ−v−∇g(z)) on the complete Euclidean space. Fix a small δ>0 so that the displacement below stays in all native strips, and set
~~~
 r=||t||₂,   s₀(t)=δ/sqrt(δ²+r²),      y(t)=s₀(t) H₀⁻¹ t,
 z=u+t+i y(t).
~~~
Then ||y||₂≤Kδ, ||Dy||_(2→2)≤C(K). The graph deformation is justified by multivariable Stokes on the homotopy u+t+iλy(t), 0≤λ≤1: at fixed finite n,N the Gaussian windows over the real coordinates dominate the at-most-exponential linear growth of the quadratic phase on the side boundaries; bounded strip gradients of the native perturbing factors suffice there. Equivalently truncate the graph inside a growing cube and send it to ℝⁿ. The complex volume Jacobian is bounded by C^n using its operator norm. This is not a choice of independent coordinate shifts adapted to arbitrary dense eigenvectors.

After subtracting the real stationary linear jet, the quadratic imaginary part is tᵀH₀y=s₀r². By vertical integration followed by the strip Hessian bound, the absolute imaginary remainder is ≤ε(r+||y||₂)||y||₂≤ε C(K) s₀r². Thus it is absorbed uniformly, irrespective of the number of positive or negative eigenvalues. For the spatial χ windows use
~~~
 ∏|χ(u_i+t_i+i y_i)| ≤ C^n e^(-π||u+t||₂²)
                   ≤ C'^n e^(-α||u||₁+α√n r).
~~~
The resulting radial integral has decay e^(-cN min(r²,r)). On r≤1 absorb α√n r by half the quadratic decay plus O(n/N), then integrate a Euclidean Gaussian. On r≥1 and n≤N absorb the linear growth into half the −cN r decay for large N. The radial integral on this tail is at most
~~~
 (2π^(n/2)/Γ(n/2)) Γ(n) (c'N)^(-n) ≤ (C√n/N)^n ≤ (C/√N)^n.
~~~
The gamma inequality follows, for example, by the duplication formula and Stirling's bounds, with n=1 handled directly. Consequently each integral costs C^(n+s) N^(-n/2) e^(-α||u||₁). Group centers u into unit cubes in the original coordinates. The bounded row-ℓ¹ derivatives allow only C^n integer ℓ per cube, and the sum of the separate exponentials over cubes costs C^n. This proves (2). A uniform Euclidean gap, not diagonal dominance per signed coordinate, is the critical input.

### The actual coupled pure/mixed Hessian

Fix a real pairing with h pure-pair variables of each sign, a coarsening of rank t, and its W=w_p+w_m≤2t base variables in nontrivial groups, kept fixed as in the preceding theorem. Given the compressed cycles on M=m−2h mixed variables with M≥14, remove the at most 2h virtual positive edge candidates and the at most 2w_m≤4t candidates hitting a fixed mixed variable. **Do not exclude neighbors of pure variables.** Apply the 12-color packing to the remaining positive exclusive edges. It gives
~~~
                    ν ≥ ceil((d−2h−4t)_+/12).                          (3)
~~~
Compressing the negative cycle preserved every genuine negative ordinary adjacency, so a chosen exclusive pair has no second direct native edge between its two endpoints. The induced matching also precludes a direct edge between different chosen pairs. All chosen edges are positive and ordinary. If M<14, no matching is required.

Jointly integrate every unfixed pure variable and the 2ν selected mixed endpoints, keeping all other coordinates fixed. On these n=2h−w_p+2ν≤2m≤N variables the **bare** Hessian has the following block structure. Its selected-to-selected block D is the direct sum of 2×2 swaps with entries ±1/4; the diagonal is zero because each mixed vertex has exactly two genuine incidences of each sign. The pure-to-pure blocks have opposite signs and absolute matrices
~~~
                   P_±=3I−A_(pp,±)/4.
~~~
Here A is the nonnegative same-sign free pure adjacency, including loops twice and counting parallel one-step factors. Four incidences meet each pure variable before boundary arguments are fixed. Thus 2I≤P_±≤4I in quadratic form and P_±⁻¹ is entrywise nonnegative by the convergent Neumann series. The nonzero pure-to-selected blocks have, up to an overall sign, the nonnegative matrices B_±=A_(ps,±)/4. If a_i,b_i count respectively the pure and selected neighboring incidences of one pure vertex, a_i+b_i≤4. Hence
~~~
 (P_± (1/3)·1)_i=1−a_i/12 ≥ b_i/4=(B_±1)_i,
              P_±⁻¹ B_±1 ≤ (1/3)·1 .
~~~
Set K_±=B_±ᵀ P_±⁻¹ B_±; these are positive semidefinite, symmetric and entrywise nonnegative. A selected vertex is on a prescribed genuine PLUS edge, so it has at most one remaining positive edge reaching a pure variable and at most two negative ones. The row-sum estimate above therefore gives ||K_+||≤1/12 and ||K_-||≤1/6. In the signed Schur complement these occur with **opposite signs**. By the positive-semidefinite orders, ||K_+−K_-||≤max(||K_+||,||K_-||)≤1/6, not their sum. Thus the Schur complement of the pure blocks differs from D by operator norm ≤1/6 and has smallest singular value ≥1/4−1/6=1/12. If ν=0 the pure blocks alone are already invertible; if one pure sign is absent its correction is zero. The full block matrix and its inverse have universal bounds by the Schur inversion formula, the uniform pure block bounds and the bounded row/column degrees of B. For clarity, ||B_±||≤1 and each pure inverse has norm ≤1/2, so a universal inverse bound 100 suffices, far within the margin of the actual τ=10⁻⁸⁰ strip-Hessian error.

On the full complex strip each true one-step perturbation involves at most two coordinates. Its Hessian is uniformly tiny for the pinned map; four incidences per free vertex bound the total perturbation Hessian's row and column norms by the same small numerical constant even when the graph grows with N. This supplies the Euclidean hypothesis of (2) without assuming the classical iterate itself is close to the bare map. The count of affected one-step factors is O(h+ν): the same factor touching a pure variable and a selected endpoint belongs to their **union only once**.

### Restoring rank and summing the clock

Let a be the number of distinct signed original factors in the affected union. Then 2m=a+s+2c, where s and c denote unaffected single and common edges. Estimate (2) costs C^(1+h+ν) N^(n/2−a/2) including Poisson and native prefactors. After the integration its output is only used in absolute value; all opaque dependencies on remaining coordinates are bounded uniformly. The common paths on M−2ν remaining mixed vertices give at most C^(1+w_m) N^(M−2ν−c−w_m), all s singles cost C^s N^(-s/2), and the fixed coarsening labels sum over at most N^(W−t) assignments. The same forest, intact-cycle and small-M arguments as in the preceding theorem apply. In total the exponent is
~~~
 n/2 −a/2 −s/2 +M−2ν−c−w_m +W−t
              =−h−t+w_p/2−ν ≤ −max(h,t)−ν .
~~~
This equality uses the union of affected factors; adding the old disjoint counts would double-count shared genuine edges.

By (3) the defect sum costs at most C(Cm)^(2h+4t) when (Cm)^12/N≤1/2. The number of original internal-slot pairings still costs m^(4h)/(h!)² and the absolute weight of rank-t coarsenings costs (Cm²)^t/t!. Thus after division by m the full sum of nonbase diagrams is bounded by
~~~
 C Σ_(h+t>0) C^(h+t) m^(6h+6t) N^(-max(h,t))/[(h!)²t!]
                    ≤ C (Cm)^12/N .
~~~
The h=t=0 oriented Wick base differs from the true once-counted balanced charge by O((Cm)^7/N), as before. All the character twists add only linear modulations already covered by (2). This proves (1). The existence of a uniform coupled Hessian for these diagrams does not assert a Hessian gap for arbitrary unselected opposite-sign configurations, or control any excluded odd charge.
