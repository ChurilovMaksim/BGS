# A Heisenberg scale times a logarithm suffices for the compatible fourth moment in the inverse-dimension kick window

**BGS-TRACE-542 (scoped).**

Let a₂(m;t) be the actual fourth trace moment over the m-th clock's full compatible boundary-twist grid, with β=Nt. For every odd N≥3, every 0<|β|≤10⁻³² and every integer m≥1,

    |a₂(m;t)−2| ≤ 7100 N² exp(−β² (m−1)/(10²⁷ N)).                       (1)

The sufficient constants are extremely conservative. In particular at the common rescaling t_N=b/N for fixed 0<|b|≤10⁻³², m/(N log N)→∞ suffices; even m≥C_b N log N with C_b>2·10²⁷/b² suffices. At the named fixed t=10⁻⁸⁰ this gives a finite range N≤10⁴⁸, not a simultaneous N→∞ result. The full compatible-twist average, the restricted kick window and the excess beyond an individual Heisenberg clock matter. This is not a trace moment for one pinned twist, a higher-moment law, or a proof at m~N. It strengthens [the earlier O(N²) diffusive scale](physical_native_fgr_sharp_axis_poincare.md) using only its uniform fourth-mixing inputs and a new position/Fourier uncertainty argument below.

## A finite hyperbolic uncertainty alternative

Use counting ℓ² norm on (Z/N)², centered coordinates v=(x,y), m(v)=max(|x|,|y|), σ(n,v)=n₁v₂−n₂v₁, and T=[[3,2],[4,3]]. Let Df(v)=f(T⁻¹v). For n define the commuting unitaries X_n f(v)=f(v+n), Z_n f(v)=exp(2πiσ(n,v)/N)f(v). Put

    S₀={±(1,0),±(0,1),±(6,1),±(7,1)},
    A(f)=Σ_(n∈S₀) ||(X_n−I)(Z_n−I) f||²
        =4Σ_(v,n∈S₀) sin²(πσ(n,v)/N)|f(v+n)−f(v)|².

All these directions are singleton Fourier orbits of the actual native symbol with modulus ≥1/800. If N≥10¹⁸, ||f||=1, f(0)=0, Σ_v f(v)=0, and some |ζ|=1 satisfies

    ||Df−ζ f|| log(2N) ≤ 1/2000,

then **A(f)>10⁻¹⁸/N**. This concerns an approximately transported vector. On unrestricted vectors the [all-vector power N⁻² is optimal](physical_native_fgr_sharp_axis_poincare.md), so a uniformly stronger Poincaré inequality on all vectors would be false.

For the proof assume B=N²A(f)≤10⁻¹⁸N. Put K=⌈1000√(1+B)⌉ and R=⌊N/(500√K)⌋. Then K≥1000, K²≤1001²(1+B)≤2.01·10⁻¹²N, and R≥N/(1000√K)≥N^(3/4)/1000. In particular all cutoff radii below exceed 1000, and no truncation of the torus near the axes in the following cone argument wraps across the boundary.

### Thin direction cones cost probability

Set u=x+y/√2 and s=x−y/√2. Consider either {|s|≤m(v)/K} or {|u|≤m(v)/K}, restricted to K≤m(v)≤N/8. In these cones |y|=m(v): if |x|≥|y| then both possible distances to y/√2 are ≥(1−1/√2)|x| and exceed m(v)/K. At fixed |y|=q, at most 2q/K+1≤3q/K integer x meet the cone constraint. All lie among the 4q+1 sites x∈[−2q,2q], which do not wrap. If U_y is the squared mass on this row interval and V_y the sum of its internal squared horizontal differences, then every single row value is at most U_y/(4q+1)+2√(U_y V_y) in squared modulus. Indeed begin at a row minimum, telescope squared moduli, and apply Cauchy with Σ(|f_i|+|f_(i+1)|)²≤4U_y. Also q²V_y≤N² E_y/16, where E_y is that row's horizontal summand of A, since 4sin²(πy/N)≥16q²/N². Summing over the rows and using Cauchy between U_y and E_y gives for **each** entire cone in this annulus

    μ(cone) ≤ (3/4+(3/2)√B)/K < 0.00225,    μ(S)=Σ_(v∈S)|f(v)|².             (2)

The anisotropic strip need not contain exactly its Euclidean area in lattice sites: the 1/q discretization term above is included, which is why the lower cutoff K matters.

### Four short transports screen the whole central box

For a nonzero centered integer v choose + if |u|≥|s| and − otherwise. Before a reduction modulo N, T^(±j) in the chosen direction expands the larger component by λ^j, λ=3+2√2<6, and contracts the other by λ⁻ʲ. Thus, writing v'=T^(±j)v,

    λ^j m(v)/3 ≤ m(v') ≤ 3 λ^j m(v),
    magnitude of smaller eigencoordinate at v' ≤ 6 λ^(−2j) m(v').           (3)

Here max(|u|,|s|) lies between m/√2 and 2m. There are only **four transport times**:
* for 1≤m(v)≤K take j=ceil(log_λ(4K)), with its chosen sign; (3) places v′ in a cone from (2) at radius between K and 72K²≤N/8;
* for K<m(v)≤R take j=ceil(log_λ(3√K)), again with chosen sign; the radius is between K and 54√K R≤N/8, in the same kind of cone.

These estimates concern ordinary integer matrix powers and explicitly rule out a modular wrap at the target. For every set S and positive or negative integer k, |μ(T^k S)−μ(S)|≤2|k| ||Df−ζ f||, by telescoping the unitary norms. The four |k| above are ≤2log(2N). Applying (2) to each image, using f(0)=0, gives

    μ({m(v)≤R}) < 4(0.00225+0.002) < 1/50.                                (4)

Using the expanding time direction separately for each sector is essential. Treating every vector by forward iteration would unnecessarily lose a dimension power near the stable direction.

### The same screen works after the finite Fourier transform

Take the unitary symplectic DFT, Ff(w)=N⁻¹Σ_v exp(−2πiσ(w,v)/N)f(v). It commutes with D exactly (det T=1). It sends X_n to Z_n⁻¹ and Z_n to X_(−n). The two output factors commute and can be changed back from their inverses by a unitary, so A(Ff)=A(f), with every individual n retained. The hypotheses f(0)=0 and Σf=0 exchange under F. Hence (4) also holds for Ff:

    Σ_(m(w)≤R) |Ff(w)|² < 1/50.                                             (5)

### Native mixed spatial steps fill both unit directions

Write s_N(k)=|sin(π k/N)| and H(v)=max(s_N(x),s_N(y)). For any v with H(v)≥100π/N, both of its positive unit coordinate edges can be routed along S₀ with length ≤8, intermediate displacement ≤7 in the sup metric, and each used edge (w,n) satisfies s_N(σ(n,w))≥H(v)/20. The following explicit cases use |s_N(a+b)−s_N(a)|≤s_N(b):
* For the horizontal edge, take the direct horizontal step if s_N(y)≥H/20. Otherwise H=s_N(x); take (7,1),(−6,−1). Their sine weights are evaluated at 7y−x and x−6y+1, and are at least H−7s_N(y) and H−6s_N(y)−π/N.
* For the vertical edge, take the direct vertical step if s_N(x)≥H/20. Otherwise H=s_N(y). At least one of s_N(6y−x),s_N(7y−x) is ≥H/2 because the two arguments differ by y. Take that (j,1), j=6 or 7, then j negative horizontal steps at height y+1, whose weight is ≥H−π/N.

A directed used edge can come from at most 2·15² initial choices of unit edge (the direction and its nearby origin), with at most 8 occurrences per route. Cauchy costs length 8 and replacing H² by the used sine-square costs 20². The factor 4 in A gives the useful comparison

    Σ_(H(v)≥100π/N, e=e₁,e₂) H(v)² |f(v+e)−f(v)|² ≤ 3·10⁶ A(f).            (6)

In particular axis degeneracies outside the central box do not require discarding a long thin coordinate strip. Using only two axis steps in (6) without the actual (6,1) and (7,1) singleton directions would not justify this argument.

### Local smoothing contradicts the opposite screen

Let χ=0 at m(v)≤R/2, χ=1 at m(v)≥R, with linear interpolation and 0≤χ≤1. It is 2/R-Lipschitz across each nearest-neighbor torus edge, including the wrap. Put g=χ f, so ||f−g||²<1/50 by (4). In Δ_e g=χ(v+e)Δ_e f+(χ(v+e)−χ(v))f(v), the first term can be nonzero only if m(v)≥R/3, hence H(v)≥2R/(3N)≥100π/N. By (6), summing both unit directions,

    Σ_e ||Δ_e g||² ≤ [ (9/2)·3·10⁶ B+16]/R² ≤ 2·10⁷(1+B)/R².

Discrete Plancherel bounds the Fourier mass of g at m(w)>R by N²/(16R²) times this gradient sum. Using R≥N/(1000√K) and K²≤1001²(1+B), this is ≤1.3·10²⁴((1+B)/N)²<10⁻¹⁰. Thus the high-frequency norm of Ff is at most √(1/50)+10⁻⁵, whereas (5) requires its square to be >49/50. This contradiction proves the uncertainty alternative uniformly for N≥10¹⁸. No approximation by a continuum cat map, expansion theorem for finite groups, or limiting regularity is needed.

## Return to the genuine relative Schur estimate

Use β=Nt, the constants and notation of [the relative fourth-mixing theorem](physical_native_bloch_uniform_fourth_mixing.md), and η=β²/(10²⁷ N). The 30/50 resolvent bounds hold unchanged in 1−η≤|z|≤1, and 2·10²¹(30000η+2·10⁶|β|+4·10⁸β²)<1/2 for |β|≤10⁻³². A nonpermanent eigenmode with z in this annulus would, for its normalized constant-fiber amplitude g=Df₀, have

    I(g) ≤ 2(1−|z|²)/β² ≤ 4·10⁻²⁷/N,
    b_g²:=||Kg||² ≤ 2·10²¹ I(g) ≤ 8·10⁻⁶/N,
    ||Df₀−z f₀|| ≤ 20000 β² b_g.

In the last line K denotes the native kick differential as in the relative proof, not the integer cone scale used above. Since D is unitary the same last norm bound holds for g in place of f₀, and changing z to ζ=z/|z| costs at most η. Therefore ||Dg−ζ g||≤60β²/√N+η, whose product with log(2N) is <1/2000 (for example log(2N)/√N≤2). The native directions in S₀ have moduli ≥1/800, so their unweighted A(g)≤640000 I(g)<10⁻¹⁸/N. The zero-site and zero-mean constraints follow from orthogonality to the two invariant constants (identity and swap). The uncertainty alternative excludes z for N≥10¹⁸. For N≤10¹⁸ the previously proved dyadic bound β²/(10⁹N²)≥η gives the same conclusion. Spectrum outside the unit circle was excluded independently by the bounded flat trace. Applying the same <7100 N² trace-class norm estimate to the complement yields (1).

A finite simulation of the invariant-sector quadratic matrices is only a scale sanity check; the proof above supplies the uniform gap, and does not infer a mixing rate from short numerical time series.
