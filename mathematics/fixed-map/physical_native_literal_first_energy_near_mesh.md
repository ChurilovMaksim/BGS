# Literal first return energy near the compatible mesh, including Heisenberg clocks

**BGS-TRACE-570 (scoped).**

Here t=10⁻⁸⁰ is the specified fixed physical coupling, **not** t=b/N. Let T=[[3,2],[4,3]], R=Tᵀ, λ=3+2√2, H=log λ. At any clock m, on the true compatible grid write F(θ)=|Tr V_(θ,m)^(t)|². Put Z=w λ^(m/2)/N for a lower side length w≤1. For a sufficiently large absolute Z and all odd N≥3, uniformly over rectangles I with both side lengths ≥w,

    |E_(uniform θ∈Θ_m∩I) F(θ)−1|
       ≤ C [ Z^(−1/2) + exp(3000N|t| − (log Z)/(25 H)) ].                           (1)

Here C is a fixed finite native constant; the argument actually covers all |t|≤10⁻¹⁰ in this first-adjoint estimate. In particular at the literal coupling, along odd N→∞ and m≥N, all widths w≥exp(−κm) work for every fixed

    0 < κ < H/2 − 10⁶ |t|.

For instance κ=7/8 is admissible, improving the [earlier 4/5 width exponent](physical_native_bloch_near_grid_energy.md). This is within 10⁻⁷⁴ in the exponent of the grid scale at the named coupling, not a proof of equality exactly at that exponent. For m/N→∞ every κ<H/2 works. More generally (1) only needs log Z−75000 H N|t|→+∞, no assumption on m other than this feasible resolution. The result is a **conditional first positive energy mean** in many actual fibers, not a fourth moment, not a local law for the pin, and not a uniform-in-N small-β substitution.

## The true single-adjoint Fourier transfer costs t, not Nt

The first-adjoint equivariant fiber at base v∈Z² has multiplicity one, the normalized Weyl carrier W_v (up to its harmless ordinary-half alias). The bare transfer sends v to Tv unitarily; the equivariant multiplication K sends v to v+n by the single commutator with W_n and its native coefficient c_n. Each nonzero native n satisfies ||n||∞≤9 and ||n||₁≤10, and Σ|c_n|≤117/100. The amount of frequency-dependent cancellation is exactly

    N||[W_n,W_v]|| = 2N |sin(πσ(n,v)/N)| ≤ 2π ||n||₁ ||v||∞.

This first-adjoint scalar identity fails in general higher tensor degrees. At the native weight w(v)=exp((|v₁−v₂/√2|−|v₁+v₂/√2|)/16), any one of these shifts costs at most e^(18/16)<3.1, and w(Tv)/w(v)≤exp(−||v||∞/20). Write V=L_t−L₀=(exp(iNt K)−I)L₀. Applying successive absolute Fourier column sums, the r-th weighted ℓ¹ column of (NK)^r starting at u is at most w(u) times

    250^r Π_(a=0)^(r−1) (||u||∞+9a).

Indeed at the a-th step the current norm is at most ||u||∞+9a and 2π·10·(117/100)·3.1<250. Summing the exponential divided by r! gives (1−2250|t|)^(−||u||∞/9)−1 for the nonzero orders; this follows from the rising-factorial binomial series and holds also for u=0. For |t|≤10⁻¹⁰ this is ≤exp(500|t| ||u||∞)−1. For the normalized input at v use u=Tv with ||u||∞≤7||v||∞ and apply the bare weight quotient. The weighted ℓ² column norm of V is no larger than this ℓ¹ column bound, hence ≤3500|t| k e^(−k/40), k=||v||∞; the zero column vanishes. Summing squares, with 8k sites in shell k, yields

    ||L_t−L₀|| ≤ ||L_t−L₀||_(HS,w)
      ≤ 3500|t| (8 Σ_(k≥1) k³ e^(−k/20))^(1/2) < 2·10⁷ |t|.

For example e^(−1/20)≤20/21 and Σ k³ r^k≤6/(1−r)^4. All constants are independent of N, and the exponential is the actual true commutator evolution, not a finite-order Taylor approximation. The origin is a reducing eigenvector (identity), and on its complementary Q-space the native bare norm is ≤20/21. Thus ||L_t|_Q||≤20/21+2·10⁷|t|≤24/25 throughout the stated interval. It follows directly that complementary power p costs at most exp(−p/25), without an N-dependent prefactor or a nonnormal spectral extrapolation. This proof supplies an independently checkable true transfer contraction; it does not purport to improve the already much sharper global (untested) first-moment trace estimate.

## A literal-cost contour and a mean-proportional box comparison

Use the [mean trace-norm sandwich](hyperbolic_weyl_mean_sandwich_near_mesh.md) in degree one, retaining the numerical dependence on Nt. With u=(1,1/√2) and s₀=(1,−1/√2) as linear rows and α=1/16, its imaginary midpoint t'=(α/π) λ^(−q)(a uᵀ+b s₀ᵀ) has |a|,|b|≤1. At all −q≤j<q,

    ||R^j t'||∞ ≤ (α/π) λ^(−q)(λ^j+λ^(−j)) < .04,
    Σ_(j=−q)^(q−1)||R^j t'||∞ ≤ (α/π)(λ+1)/(λ−1) < 1.

The analytic first-adjoint multiplier obeys ||K(x+iy)−K(x)||≤4π·(117/100)·10 e^(2π·10·.04)||y||∞ <3000||y||∞. This follows directly by bounding each shifted scalar e(n·(x+iy)) difference and using ||ad W_n||≤2. Real-fiber evolution is unitary; the analytic product on the shifted path costs at most exp(3000 N|t|), independent of m,q. The mean-norm bound for degree-one h and q≥q₀, N B λ^(−q)≤1 is therefore C exp(3000 N|t|)||h||₁, since each equivariant fiber has rank one. The other absolute constants in (1) of that theorem are independent of Nt.

Take the true pointwise interval brackets of the [optimal resolution theorem](physical_native_optimal_conditional_twist_mesh.md), with b=ceil(sqrt Z/w), bandwidth 2b and q=max(q₀,ceil(log_λ(2+2Nb))). For Z sufficiently large their means differ from the area by relative O(Z^(−1/2)), their L¹ norms are O(|I|), the counting means are exact, and m−2q≥(log Z)/H−O(1). The genuine weighted trace with a bracket has error at most C||h||₁ exp(3000N|t|−(m−2q)/25) from its invariant mean ∫h. Positivity of F and division by the grid count, which is within a fixed positive multiple of its expected area, prove (1).

If m≥N→∞ and w≥exp(−κm), then log Z≥(H/2−κ)m−log m. If H/2−κ>10⁶|t| then (H/2−κ)/(25H)>3000|t| (H<2); this proves the claimed all-center convergence even at literal Heisenberg clocks m∼N. For κ=7/8 use H>1.76, giving H/2−7/8>.005. At m≥uN for a different specified fixed u>0 the same argument needs H/2−κ>10⁶|t|/u, or use (1) directly. At m/N→∞ no positive fixed deficit is lost. No claim is made for one grid cell or the exact pinned trace F(0).
