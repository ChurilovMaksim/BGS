# Convex contour cancellation on all identified open paths of the literal kicked cat

**BGS-TRACE-443 (scoped).**

Keep U_N=exp(iNτA_N)M_N at the **fixed** τ=10⁻⁸⁰, all sufficiently large odd N. This is a uniform theorem about *signed sums over actual coordinate histories*. No independent phases, closing quadratic surrogate, or Egorov through the total time is assumed. The companion [polynomial-clock consequence](physical_native_polynomial_contact_suppression.md) applies it to genuine microscopic-to-mesoscopic encounter constraints.

Let x_0,…,x_r∈ℤ/N be the positions of an r-step open path, r≥1, with amplitude ∏_{a=1}^r U_(x_a,x_(a−1)). A **prescribed consistent affine identification** partitions the n=r+1 positions into k blocks and writes x_i=y_(B(i))+b_i modulo N for one independent variable per block, fixed offsets b_i. Requiring these relations does **not** prevent further coincidental identifications. Put j=n−k, the number of independent constraints. Form the true matrix A_π from the restricted path sum with the external coordinates x_r,x_0 specified; inconsistent external coordinates give zero. Let e∈{1,2} be the number of distinct blocks containing the two endpoints. There is a fixed C<∞, independent of all identifications, shifts, r and N, such that
~~~
 |(A_π)_(x_r,x_0)| ≤ C^r N^(−(j+e−1)/2),
 ||A_π||_F ≤ C^r N^((1−j)/2),                                      (1)
~~~
where ||·||_F²=Tr(A*A) is unnormalized. If e=1 the entries are supported on one prescribed coordinate displacement, so their maximum also bounds the operator norm. For e=2 the Frobenius estimate is not an extra N^(-1/2) saving for one collision. In particular at one prescribed coincidence there need not be a small Frobenius norm. The proof does give a factor N^(-1/2) for *each additional* independent affine identification. Optional separate integer characters exp(2πi∑_a k_a x_a/N) on the positions do not affect the estimate: after the lift they merely translate the real linear modulation in the stationary integral. This does not allow arbitrary coordinate-dependent path weights.

### Precise use of the native one-step formula and its grid periods

With h=(2πN)^(-1), L=S^(-1)=[[a,−b],[−c,a]], a=3,b=4,c=2, invoke the actual [open-chain plane-comb proof](fixed_power_plane_comb_flatness.md), its [exact analytic one-step amplitude](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md), and the [half-translated mixed kick and exact quotient](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), equations (5.2),(5.5). In particular the ordinary and modular midpoint symbols have not been interchanged. On the full N^(-1) position grid, for a scalar |ζ|=1,
~~~
 U_(x,y)=(ζ/N) Σ_{ℓ=0}^{b−1} K_1(x/N,y/N+ℓ),
 K_1(Q,q)=c_h exp(i(F₀+G)(Q,q)/h) B_h(Q,q),
 F₀(Q,q)=−(3Q²−2Qq+3q²)/8,              |c_h|=(8πh)^(-1/2).
~~~
B_h is holomorphic, uniformly bounded by 2 on a fixed spatial strip over the whole real plane. G is real on the real plane, bounded holomorphic with uniformly tiny second derivatives on a smaller fixed spatial strip at the **literal** Hamiltonian time. Only these established one-step inputs are used. They hold with one large-N threshold independent of r. Each expanded image word therefore has overall prefactor ≤C^r N^(−r/2), including the b^r choices of its images when finally summed.

It is the **full finite image sum**, not a single plane branch, that is periodic in either argument on the discrete grid. To make this explicit, V_h T_(b,a)=T_(0,1)V_h gives K_1(Q,q+b)=exp(i(Q−a q−ab/2)/h)K_1(Q,q); its factor is one at grid points. Thus y→y+N cycles the b input images. Also V_h T_(a,c)=T_(1,0)V_h by L(a,c)=(1,0); with T_(u,v)f(q)=exp(iv(q−u/2)/h)f(q−u) this gives K_1(Q+1,z)=exp(−ic(z−a/2)/h)K_1(Q,z−a). The phase is one on the grid since c is even, and ℓ−a reindexes the same b input images. This proves output periodicity too. Substitute each offset by any real representative b_i/N (and fix one representative variable for each endpoint block). For any unfixed block variable the *product of the original full entries* is periodic on its infinite grid, so period lifting is exact simultaneously in all free variables. No analytic periodicity is ascribed to an individual branch.

Let d=k−e be the number of independent internal block variables. For d=0 the entry estimate follows directly by bounding each of the r one-step entries. Otherwise set
~~~
 χ(z)=exp(−πz²) / Σ_{a∈ℤ} exp(−π(z+a)²).
~~~
The denominator is entire and 1-periodic, strictly positive on the compact real period, hence bounded away from zero in a sufficiently narrow fixed strip. Uniformly there |χ(z)|≤C exp(−π(Re z)²) and ∑_a χ(x+a)=1 for real x. Insert χ on each independent internal coordinate and extend its grid sum to ℤ^d **before** expanding the finite image choices. At every original residue the extension sums to exactly one. After image expansion, ordinary Poisson summation in the d variables gives N^d times a sum over ℓ∈ℤ^d of integrals
~~~
 I_ℓ=∫_{ℝ^d} (∏_i χ(z_i))(∏_edges B_h(edge(z)))
                      exp(i[Φ(z)−ℓ·z]/h) dz,                       (2)
~~~
with Φ a sum of r phases F₀+G on affine-shifted edges, including any fixed endpoint arguments. Phases may additionally have an arbitrary linear modulation. Every integral and Poisson summation is initially justified with this Gaussian window: for fixed r,N all differentiated amplitudes times the real oscillatory factor are Schwartz. Constants in this initial justification need not be uniform.

### Incidence-weighted stationary cancellation survives every identification

For each free vertex i let n_i≥1 be its number of edge-end incidences, counting a loop twice; ∑ n_i≤2r. The negative Hessian of F₀ on its two arguments has eigenvalues 1/2,1. Restrict its quadratic form after repeating coordinates, fixing endpoint increments to zero. The sum dominates (1/2)∑ n_i v_i². The perturbing Hessians are sufficiently small on the common strip to preserve a fixed positive multiple uniformly in r and all degrees. Thus Φ(z)−ℓ·z is strictly concave, coercive up to sign, and has a unique real maximizer u=u(ℓ) with ∇Φ(u)=ℓ. Coercivity follows from the quadratic part and bounded real perturbations (and fixed real linear terms) for each finite word. Spatial offsets and image labels do not change the Hessian argument.

Center coordinates at u, writing z_i=u_i+t_i, and deform to u_i+t_i−iψ(t_i) with the same fixed odd smooth monotone saturation as the native open-chain proof: |ψ| lies in all strips, 0≤ψ'≤1, and tψ(t)≥c min(t²,|t|). The Gaussian windows dominate the linear-in-real-coordinate growth on all vertical sides when performing the individual contour deformations for fixed ℓ,r,N; the bounded imaginary coordinates keep all edge factors in their holomorphy strips. No further analytic continuation of a discretely periodic trace is being performed.

Subtract constant and linear jets at u, whose linear sum including the −ℓ·z modulation is zero. For any one quadratic edge with increments v,w, either allowed to equal the other or to be fixed at zero, its imaginary part is
~~~
  (3/4)[vψ(v)+wψ(w)] −(1/4)[vψ(w)+wψ(v)]
         ≥ (1/2)[vψ(v)+wψ(w)].
~~~
Use (v−w)(ψ(v)−ψ(w))≥0. On a perturbed edge the centered imaginary remainder is bounded by the strip Hessian norm times a numerical factor times (|v|+|w|)(|ψ(v)|+|ψ(w)|). Indeed integrate its gradient vertically from the real point and subtract the real gradient at the center; |ψ(v)|≤|v|. Monotonicity of |ψ| as a function of |v| absorbs the mixed products into the same diagonal sum. The available Hessian margin thus gives a total lower bound c∑ n_i t_i ψ(t_i), also in graphs with loops or repeated vertices at high degree. The r amplitude bounds, d Jacobians and χ bounds cost at most C^r. For a fixed small α>0 the one-dimensional absolute integral is bounded by
~~~
 ∫ exp(−π(u+t)²) exp(−c n_i tψ(t)/h) dt
       ≤ C exp(−α|u|) √h .
~~~
For example replace the Gaussian by C exp(−α|u|+α|t|), integrate the remaining small-|t| Gaussian and large-|t| exponential, uniformly for n_i≥1 and small h. Consequently |I_ℓ|≤C^r N^(−d/2)exp(−α∑_i|u_i(ℓ)|).

Finally group critical centers into unit cubes of ℝ^d. On any one cube each gradient component varies by at most C n_i: its row of mixed derivatives has ℓ¹ norm at most C n_i from the individual two-argument edges. The number of integer ℓ whose real stationary center lies in that cube is ≤∏_i(1+C n_i)≤C^r since ∑n_i≤2r. This is independent of the cube, the modulations, the offsets and the number of identified coordinates. Summation of the separate exp(−α|u_i|) factors over all unit cubes costs C^d only. Thus in (2), after Poisson's N^d, the entire internal sum is bounded by C^r N^(d/2), rather than N^d. Restoring N^(−r/2) yields N^((d−r)/2)=N^(−(j+e−1)/2). There are at most N^e nonzero endpoint pairs, proving (1).

The same proof with a cyclic path of r labelled sites (closing edge included) and no fixed endpoint variables gives the unnormalized signed trace on a prescribed cyclic affine partition of rank j at most C^r N^(−j/2). Here k=r−j free block coordinates, and all edges and variables are counted cyclically, even for one loop. Large C^r at j=0 is not a square-root cancellation estimate for the actual unmarked long trace.
