# A polylogarithmic compatible fourth-moment horizon from wrapped irrational strips

**BGS-TRACE-550 (scoped).**

For the lattice Weyl graph, two zero constraints and D=D_T of the [hyperbolic routing theorem](hyperbolic_weyl_fourier_uncertainty_and_routing.md), put l=log(2N). For each fixed hyperbolic integral unimodular T, fixed routing chart U and fixed k≥1 there exist c,d>0 such that, for every odd N≥3, ||f||=1, f(0)=0, Σf=0 and |ζ|=1,

    A(f) > c l⁻¹²       or       ||Df−ζ f|| > d l⁻⁴.                                  (1)

The angular power-law screen in the [sub-Heisenberg escape theorem](hyperbolic_weyl_subheisenberg_escape.md) used only unwrapped targets. Here images may wrap many times: the lifts on each discrete row have separated cluster centers because the expanding slope is quadratic irrational. This lets a dyadic central-mass estimate propagate additively from the origin to almost macroscopic scales. No expansion property of T modulo N and no semiclassical expansion to these times is assumed.

In particular the true native compatible-boundary return fourth moment, in the independently verified relative window 0<|β=Nt|≤10⁻³², satisfies for some C,c>0 independent of odd N and β in this window,

    | |Θ_m|⁻¹ Σ_(θ∈Θ_m)|Tr V^(t)_(θ,m)|⁴ −2| ≤ C N² exp(−c β² (m−1)/l¹²).             (2)

The same holds for the [specified modular Weyl analytic-score class](hyperbolic_modular_weyl_orbit_sum_damping.md), in its score-dependent small fixed β window. For fixed allowed β, m≫l¹³ suffices, even m≥C_β l¹³ for a sufficiently large constant. The exponent 13 is sufficient, not claimed optimal. At fixed literal t=10⁻⁸⁰ the displayed native window includes N≤10⁴⁸, not every growing N. This is a genuine all-compatible-twist fourth moment for one clock at a time; it does not estimate the pinned twist, its pair statistics, or the complete Haar law.

## Irrational strip geometry after taking the integral quotient

Conjugate by U and work in routing coordinates. Use centered lattice sup norm m(v) and B_r={m(v)≤r} for real r≥0. Write T=[[a,b],[c₀,d]], and let λ>1 be the expanding eigenvalue's absolute value. Both eigenlines are irrational and nonhorizontal. Write x=α y for the expanding line. The quadratic c₀α²+(d−a)α−b=0 has conjugate root α' (c₀≠0); neither root is rational. For all nonzero integers h the nearest-integer distance satisfies

    ||α h||_(R/Z) ≥ 1/(C_T|h|).                                                        (3)

Indeed at p/h, p nearest to αh, the nonzero integer |c₀p²+(d−a)ph−bh²| is ≥1. Since |p/h−α'|≤|α−α'|+1/2, factorization proves (3), e.g. with C_T=|tr T|+|c₀|+1. This also covers negative eigenvalues.

For each integer j≥0 and each centered v in B_r, the *unreduced* (x',y')=T^j v satisfies

    |y'|≤C_T λ^j r,                 |x'−α y'|≤C_T r λ^(−j).                          (4)

Set L=λ^j r, w=r λ^(−j). On a fixed centered row y mod N, each possible y' equals y+hN with |h|≤C_T(1+L/N). The corresponding x mod N are in the circular interval centered at α y+Nαh mod N of radius C_T w. If w≤1, each interval contains at most C_T integer sites. Two distinct lift labels h,h' in this range have centers at circular distance

    N ||α(h−h')||_(R/Z) ≥ c_T N/(1+L/N).                                              (5)

This is a spacing of real circle centers, before rounding to lattice sites. It is not inferred from continuum area, modular primality or separation of arbitrary entries of a matrix. For d₁:=N/(1+L/N) larger than a T-dependent constant, each nonempty cluster therefore fits into a circular interval of lattice sites of length ≥c_T d₁, these intervals can be chosen pairwise disjoint within each row, and each contains its cluster. For example take integer sites at circular distance <c_T d₁/4 around each center, decreasing c_T so their intervals are disjoint, and require c_T d₁/4>C_T+2. The single-center case uses an interval of the same order. No boundary cluster is split by a choice of fundamental row coordinates.

## A wrapped image is sparse outside a small central box

Let X≥C(T,k) be a radius with X≤h₀N for a fixed sufficiently small h₀. Cut f to g=χ f, with χ=0 on B_(X/2), χ=1 on the complement of B_X and nearest-neighbor Lipschitz ≤2/X. The [axis comparison from the eight genuine routes](hyperbolic_weyl_fourier_uncertainty_and_routing.md) gives, with absolutely no bound on μ(B_X) needed here,

    ||g||≤1,       (Σ_e||Δ_e g||²)^(1/2) ≤ C (1+N√A)/X,       μ(S)=Σ_(v∈S)|f(v)|².  (6)

Indeed at retained edges the larger sine is ≥c X/N, while the cutoff derivative costs at most C/X. On any cyclic row interval I, each squared |g| value is bounded by U_I/|I|+2√(U_I V_I), where U_I is its squared mass and V_I its sum of squared horizontal differences along its internal edges: start at a minimum and telescope. For the disjoint neighborhoods in (5), count at most C_T tested sites per neighborhood, then sum this bound by Cauchy over intervals and over rows. The internal gradient edges are disjoint, including across cyclic seams. Thus for w≤1 and d₁ sufficiently large,

    μ(T^j B_r \ B_X) ≤ C [ (1+λ^j r/N)/N + (1+N√A)/X ].                             (7)

Exterior equality g=f is required here; we have not inserted arbitrary path weights or claimed the mass of the full wrapped image is small.

## Additive propagation from the single origin

Let δ=||Df−ζ f||. The unitary bound |μ(T^n E)−μ(E)|≤2|n|δ holds for every set and signed time. Fix large constants M,B to be chosen, let D₁=M l³, and X=N/(B l³). For large N, X→∞ and X≤h₀N. Choose h₀ so max(||T||_∞,||T⁻¹||_∞)h₀<1/4. We propagate through radii 1/2≤R≤r≤min(2R,X).

Take j₀=ceil(log_λ N), so N≤λ^j₀≤λ N (here and below λ^j₀ means λ raised to j₀). Let J=ceil(log_λ(C₀ X/R)) for a fixed C₀(T)>1. If a centered point z lies outside B_R it must, in some time |i|≤J, lie outside B_X. This is instantaneous if already outside. Otherwise, if its full signed interval stayed in B_X, it would lift as honest integer transport at every transition: each single T or T⁻¹ image from B_X has sup norm <N/2, so the centered representative cannot wrap. One of the two eigendirections of z has magnitude ≥c_T m(z)>c_T R, and grows in its chosen time direction until its sup norm at time J is ≥c'_T λ^J R >X by choosing C₀ large. This contradicts full survival.

Now for all |i|≤J, set j=j₀+i. Since r≤2R and λ^J≤λ C₀ X/R,

    r λ^(−j) ≤ 2λ C₀ X/N,                    λ^j r ≤ 2λ² C₀ N X.                      (8)

At the smallest R≥1/2, j₀−J≥0 for all sufficiently large N since X/N→0. All |j| and 2J+1 are O_T(l). Choose B sufficiently large in terms of T and M. By (8) the widths are ≤1 and d₁≥c_T D₁ for all these j (e.g. bound N⁻¹+λ^j r/N² ≤ N⁻¹+2λ²C₀/(B l³)). Thus (7) gives an exterior cost C[D₁⁻¹+(1+N√A)/X] for every time.

Here is the exact set covering that prevents multiplication of the previous mass bound at each doubling:

    B_r ⊂ ( B_r ∩ T^(−j₀) B_R )
          ∪ ⋃_(|i|≤J) ( B_r ∩ T^(−j₀−i)(Λ_N \ B_X) ).                              (9)

Indeed apply the signed escape just proved to the midpoint T^j₀ v if it is not in B_R. The **single** first set has mass ≤μ(B_R)+2j₀δ. Each other term's image at time j=j₀+i lies in T^j B_r \ B_X, so by (7) and transport it costs at most C[D₁⁻¹+(1+N√A)/X]+2|j|δ. Consequently

    μ(B_r) ≤ μ(B_R)+C l[D₁⁻¹+(1+N√A)/X]+C l²δ.                                     (10)

The coefficient of μ(B_R) is exactly one, independent of how many sectors are needed for escape. Beginning with B_(1/2)={0}, of mass zero, successively double the radius and take the final partial step to X. There are O(l) steps. Therefore

    μ(B_X) ≤ C l²[D₁⁻¹+(1+N√A)/X]+ C l³δ.                                            (11)

## Fourier escape closes the estimate

Use again g=χ f from (6). From ||f−g||²≤μ(B_X) and Plancherel, the squared mass of Ff outside B_(h₀N) is at most C[μ(B_X)+(1+N² A)/X²]. Here F is the exact symplectic DFT in routing coordinates; each Fourier mode outside the box has at least one of the two coordinate gradient multipliers bounded away from zero. The DFT commutes with D, and Ff(0)=0. Every nonzero v exits B_(h₀N) in some signed time of modulus ≤C_T l: the same unwrapped survivor argument applies, starting with m(v)≥1. Transporting its mass yields the exact-cover estimate

    1 ≤ C l [ μ(B_X)+(1+N² A)/X² + l δ ].                                            (12)

With X=N/(B l³), D₁=M l³, (11)–(12) give, with constants in front independent of M,B chosen sufficiently large in the stated order,

    1 ≤ C/M + C B l⁶ √A + C B² l⁷ A + C l⁴δ + o(1).                                 (13)

The vanishing terms are O(B l⁶/N + B² l⁷/N²) for fixed B. Choose first M large, then B large enough to guarantee (8)–(10), then c,d small. Under A≤c l⁻¹² and δ≤d l⁻⁴, (13) is impossible for all sufficiently large N. Finitely many small odd dimensions are absorbed by the strictly positive punctured-axis gap on the two-constraint subspace, without assuming δ small there. This proves (1).

In the exact modular orbit-sum or native relative Schur application, a purported near-peripheral complementary eigenvalue |z|≥1−c₁β²l⁻¹² gives normalized A≤C c₁ l⁻¹² and ||Dg−(z/|z|)g||≤Cβ²√A+c₁β²l⁻¹². For uniformly sufficiently small c₁ the latter times l⁴ and the former times l¹² violate (1). The O(N²) trace norm, unit-disk spectral inclusion and the exact two fixed vectors then give (2) as in the [preceding escape theorem](hyperbolic_weyl_subheisenberg_escape.md). The elapsed clocks in (2) are powers of the genuine transfer; the proof uses the bare frequency transport only inside the justified relative Schur estimates and finite uncertainty argument.
