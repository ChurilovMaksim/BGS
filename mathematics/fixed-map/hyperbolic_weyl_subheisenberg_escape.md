# Escape before wrapping: a sub-Heisenberg compatible fourth-moment horizon

**BGS-TRACE-549 (scoped).**

Let T,U,k, the finite graph A(f), D=D_T, and pointwise and mean constraints be as in the [finite Weyl routing theorem](hyperbolic_weyl_fourier_uncertainty_and_routing.md). There are c,c'>0 (depending on T,U,k) such that, for every odd N≥3, |ζ|=1 and normalized f on Λ_N with f(0)=0 and Σf=0, writing l=log(2N),

    A(f) > c/[N^(2/3) l²]       or       ||Df−ζ f|| > c'/l³.                         (1)

The gain beyond N⁻¹ comes from showing Fourier confinement in a *macroscopic* safe box is already impossible under transport; one need not squeeze that Fourier mass all the way back inside the smaller screened box. This is a finite uncertainty estimate, not based on a continuum-time asymptotic or a finite quotient expander.

Consequently, for the actual [modular Weyl compatible fourth moment and orbit-sum score class](hyperbolic_modular_weyl_orbit_sum_damping.md), with constants depending on the fixed data, all odd N≥3 and all real 0<|β|≤β_*,

    | |Θ_m|⁻¹ Σ_(θ∈Θ_m)|Tr V_(θ,m)|⁴ −2| ≤ C N² exp(−c β² (m−1)/[N^(2/3) l²]).      (2)

The same qualitative bound holds for the **unchanged native compatible-twist cocycle** in its independently verified relative-kick window, e.g. 0<|β=Nt|≤10⁻³²: apply its [actual finite relative Schur inequalities](physical_native_bloch_uniform_fourth_mixing.md) and [its eight native routes](physical_native_fgr_hyperbolic_fourier_uncertainty.md). In both settings, for a fixed sufficiently small nonzero β, any m/(N^(2/3)l³)→∞, or a sufficiently large constant multiple of N^(2/3)l³, suffices; in particular this includes m∼uN for every u>0 and clocks strictly below N. This is the fourth moment of the **full clock-compatible twist average**, not the return of a fixed pinned twist, not a local eigenphase law and not a claim for a fixed physical t=10⁻⁸⁰ as N→∞.

## A central screen from a logarithmic number of radius classes

Conjugating T and changing coordinates by U preserves the hypotheses, so use the unimodular routing chart and write m(v)=max(|x|,|y|) for centered coordinates. Let μ(X)=Σ_(v∈X)|f(v)|², δ=||Df−ζf||. Fix the two real linear forms u,s with absolute expansion/contraction by λ>1 under T. For either cone of width |u(v)|≤m(v)/K or |s(v)|≤m(v)/K, restricted to a fixed annulus a₁N≤m(v)≤a₂N with suitable 0<a₁<a₂≪1 and C_T≤K≤N, we have

    μ(cone ∩ annulus) ≤ C_T (1+N√A)/K.                                               (3)

Indeed in that cone the horizontal transverse row coordinate |y| is comparable to N: the two eigendirections of an integral hyperbolic unimodular matrix are not horizontal. On each row there are at most C_T(N/K+1) points of the cone, and all lie away from the horizontal boundaries of the centered grid (decrease a₂ if necessary). Even on the whole cyclic row of length N, each squared value is bounded by the row's mass divided by N plus 2√(row mass × row horizontal gradient energy); start at a row minimum, telescope squared values, and use Cauchy. On these rows the horizontal graph step has sine weight bounded below by a T-dependent positive constant (since |y| is comparable to N and less than N/2). Sum rows, using Cauchy and K≤N, to obtain (3). The constants accommodate either cone and the two signs of y. This is the only angular-density bound needed.

For a small fixed b>0 define R=floor(bN/√K). For every nonzero centered v of size r≤R choose forward transport if |u(v)|≥|s(v)|, otherwise backward transport. Choose j≥0 with aN/λ≤λ^j r≤aN, for a sufficiently small fixed a. This is possible for all sufficiently large K by decreasing b. On the *integer* image v'=T^(±j)v one has c_Tλ^j r≤m(v')≤C_Tλ^j r, and the magnitude of the contracting eigencoordinate divided by m(v') is at most C_Tλ^(−2j)≤C_T(λ r/(aN))²≤1/K after choosing b small. With the constant annulus in (3) chosen to include [c_T a/λ,C_T a]N, the image is legitimately in that annulus and unwrapped in both coordinates. There are O_T(l) signed j's. Split the set 1≤m≤R by the chosen sign/time; for each sector its image is in one tested cone. Its squared mass differs from the image mass by at most 2|j|δ by unitary telescoping. Since f(0)=0, summing gives

    μ(B_R) ≤ C_T [ l (1+N√A)/K + l² δ ],                  B_R={m≤R}.                  (4)

Using radius-dependent transport times rather than a single time for all r≤K is essential: this proof does not need K²≤N.

## One macroscopic Fourier box cannot retain a transported nonzero lattice vector

Fix a small h>0 so h·max(||T||_∞,||T⁻¹||_∞,1)<1/4, using induced sup matrix norms on real vectors. No nonzero residue remains in B_(hN) under *all* signed integer times |j|≤J=C_T l with a sufficiently large constant (round J up to an integer). Otherwise each consecutive transition from a centered representative in B_(hN) would have been ordinary integer transport, since its image under the corresponding one-step T or T⁻¹ has size <N/2. Thus the whole segment lifts with no wrap. A nonzero integer v has m(v)≥1; the larger eigencoordinate has size ≥c_T. Following its expanding time direction gives size at time J ≥c'_T λ^J>hN, a contradiction. This covering statement is deterministic; it does not assert that a positive fraction of an arbitrary orbit is outside the box.

Let F be the exact symplectic unitary DFT. F commutes with transport, so its defect is still δ, and Ff(0)=0 by Σf=0. The above covering and the same squared mass telescoping imply

    1 ≤ C_T l [ ||1_(m>hN) Ff||² + l δ ].                                           (5)

To estimate that high-frequency tail, cut f to g=χ f, with χ=0 for m≤R/2, χ=1 for m≥R and Lipschitz ≤2/R across axis edges. Then ||f−g||²≤μ(B_R). The [axis routing comparison](hyperbolic_weyl_fourier_uncertainty_and_routing.md) yields

    Σ_(e=e₁,e₂)||Δ_e g||² ≤ C_k [ (N² A+1)/R² ].

Indeed at a retained edge the maximum sine H(v) is ≥cR/N, whereas the derivative of the cutoff costs at most C/R² in norm squared. For large N we arrange R→∞, above the routing proof's finite lattice constant. On m(w)>hN one of the two Fourier gradient multipliers has modulus ≥c_h>0. Applying Plancherel just at this fixed macroscopic boundary and using ||f−g|| yields

    ||1_(m>hN) Ff||² ≤ C [ μ(B_R)+(N² A+1)/R² ].                                    (6)

Importantly the denominator for the Plancherel step here is a **constant**, not R²/N². The final exclusion instead uses the long two-sided survivor argument (5).

## Optimize the two costs

Suppose A≤a₀ N^(−2/3) l⁻² and δ≤d₀ l⁻³. Choose K=ceil(C₀ l²(1+N√A)) with fixed C₀ large. For all sufficiently large N, K≤N, R=floor(bN/√K)≥bN/(2√K)→∞; for example K≤C( l²+N^(2/3) l). Substitution into (4)–(6) gives

    1 ≤ C[ l²(1+N√A)/K + l³δ + l K(A+N⁻²) ]
      ≤ C/C₀ + C d₀ + C' C₀ a₀^(3/2) + o(1).                                      (7)

For the last term the only potentially nonvanishing product is l³ N A^(3/2)≤a₀^(3/2); l³ A, l³ N⁻², l³√A/N and the integer-rounding error tend to zero uniformly in the hypothesized range. Choose C₀ large, then d₀,a₀ small so the right side is strictly below one, giving (1) at large N. Finitely many small N are covered by reducing a₀ using the punctured axis graph's positive gap under the two constraints. This proves the claimed all-odd alternative with nonexplicit constants.

Finally, on a nonpermanent actual normalized Schur mode near |z|=1, the [compatible relative inequalities](hyperbolic_modular_weyl_orbit_sum_damping.md) give A≤C(1−|z|²)/β² and ||Dg−zg||≤Cβ²√A. Test η_N=c₁β² N^(−2/3)l⁻². If 1−η_N≤|z|≤1, then A≤C c₁ N^(−2/3)l⁻², whereas ||Dg−(z/|z|)g|| l³≤Cβ²√c₁ N^(−1/3)l²+η_N l³. The N-dependent factors are bounded, so choose c₁ sufficiently small uniformly and contradict (1). For the native transfer the identical interface is provided by its coefficient domination b_g²≤C I(g), A≤C I(g), and near-peripheral estimates I(g)≤C(1−|z|²)/β², ||Dg−zg||≤Cβ² b_g. Thus the whole complement has spectral radius ≤1−η_N, and summing eigenvalue powers with the O(N²) trace norm proves (2). The statement concerns the same genuine compatible returns, not an ensemble obtained by adding independent noise.
