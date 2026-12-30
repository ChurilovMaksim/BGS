# Uniform microscopic Dyson continuity of complete positive ratio hierarchy

## Scope and theorem
For every (possibly repeated) deterministic spectrum of N×N unitary U, let P_t be bi-invariant unitary heat with generator Δ/2 for the UNNORMALIZED Hilbert--Schmidt metric. Let F_{N,f}(U)=N^{-1}∫_{R/NZ} exp[-Σ_i Σ_l f(x_i−α+lN)] dα, x_i=Nθ_i/(2π), where θ_i are radians. For fixed nonnegative f∈C_c^∞(R), there is C_f independent of N, U such that

  |P_{4π²s/N²} F_{N,f}(U)−F_{N,f}(U)|≤C_f√s,  0≤s≤1. (A)

For fixed g∈C^∞ with c(1+|x|)^−2≤g(x)≤C(1+|x|)^−2, |g^(j)(x)|≤C(1+|x|)^−2−j for j=1,2 (and smooth periodization, as for the rational g below), the right side is C_g s. This stronger bound applies to each fixed integer product of normalized positive determinant ratios at physical interior radii on the Nth microscopic scale. The statement applies to the actual literal U_N, all odd N, no eigenvalue regularity, count UI, or density control. The heat is only a comparison and never substitutes the pin. In normalized unitary Brownian convention E B_t=e^{−t/2}I, the corresponding time is 4π²s/N.

In particular any noisy weak Sine₂ result with s_N→0 transfers to the literal common-origin weak law. Likewise it suffices to establish noisy weak Sine₂ at every fixed s in any sequence s_j↓0 (first N→∞, then j→∞). The standard positive smooth compact Laplace tests determine the vague point-process law, and exact intensity one ensures local tightness in these comparisons. This is not established by existing slow Dyson relaxation theorems with Nt_N→∞, where s_N→∞.

## Proof of generator bound
Put a(t)=1+d_N(t,0), circular distance in unfolded units. Let g=f+ε/(1+x²), 0<ε≤1, and g_N its N-periodization. For each t, uniform in N≥3,

  g_N(t)≥c ε a(t)^−2, |g_N^{(j)}(t)|≤C_f a(t)^−2−j (j=0,1,2).

Indeed centered representative |t|≤N/2: its ℓ=0 term supplies the lower bound. For ℓ≠0, |t+ℓN|≥(|ℓ|−1/2)N, so summed derivative tails are O(N^−2−j)≤O(a(t)^−2−j). Compact f obeys the corresponding bounds globally, independently of ε.

For regular eigenvalue configurations, at time 4π²s/N² the radial heat generator in x coordinates is

  G_N=(1/2)Σ_i ∂_i² + Σ_{i<j} K_N(x_i−x_j)(∂_i−∂_j),
  K_N(t)=(π/N)cot(πt/N).

Indeed the Weyl density is ∏|e^{iθ_i}−e^{iθ_j}|², whose logarithmic derivative is Σ_{j≠i}cot((θ_i−θ_j)/2); the radial Δ/2 principal symbol is the Euclidean torus half-Laplacian. Scaling θ and time gives this formula. For d=d_N(t,0)>0, |K_N(t)|≤1/d and |K_N'(t)|≤C/d² by sin(πd/N)≥2d/N. Fix a smooth cutoff χ(d) zero for d≤1/4, one d≥1/2. Then K₀=χK_N is smooth periodic (constant cutoff near antipodal seam), odd, satisfying |K₀(t)|≤C/a(t), |K₀'(t)|≤C/a(t)².

Write t_i=x_i−α, a_i=a(t_i), g_i=g_N(t_i), S=Σg_i, R=Σa_i^−2, H=e^-S. The diffusion term G_NH is H/2 Σ_i[(g_i')²−g_i''], bounded by C_f HR. The drift is minus H Σ_{i<j} K_N(t_i−t_j)(g_i'−g_j'). Introduce B(α)=Σ_j K₀(−t_j). Its product with Σ_i g_i' equals the sum of corresponding ordered-pair terms and self terms. The exact drift remainder after subtracting BΣ_i g_i' is

  Σ_{i<j} T_ij − Σ_i g_i'K₀(−t_i),
  T_ij=K_N(t_i−t_j)(g_i'−g_j')−g_i'K₀(−t_j)−g_j'K₀(−t_i).

Claim |T_ij|≤C_f a_i^−2 a_j^−2, uniformly over all distinct points. Suppose a_i≤a_j.

(1) If a_j≤2a_i (comparable), the last two terms are O(a_i^-4). If d_ij≥a_i/4, bound K_N by 4/a_i and g_i', g_j' by C a_i^-3. If d_ij<a_i/4, a(t)≥a_i−d_ij≥3a_i/4 along a shortest geodesic between t_i,t_j by the triangle inequality. Hence |g_i'−g_j'|≤C_f d_ij a_i^-4, canceling the cot singularity. Both cases give O(a_i^-4)≤4C a_i^-2 a_j^-2.

(2) If a_j>2a_i, a_j>2, d_ij≥d_j−d_i=a_j−a_i>a_j/2>1. Also d_j=a_j−1>1, hence K₀(−t_j)=K_N(−t_j). Travel from −t_j to t_i−t_j along the shortest t_i displacement path; its distance from zero is at least d_j−d_i>a_j/2. The derivative estimate gives |K_N(t_i−t_j)−K₀(−t_j)|≤C a_i/a_j². The other grouped term has multiplier |K_N(t_i−t_j)+K₀(−t_i)|≤C/a_i. Therefore T_ij is bounded by C_f(a_i^-2 a_j^-2+a_i^-1 a_j^-3)≤2C_f a_i^-2 a_j^-2.

Self terms |g_i'K₀(−t_i)|≤C_f a_i^-4, so the complete signed remainder is bounded by C_f R². Crucially the far common field does not need an absolute summability bound: ∂_α H=HΣg_i', so periodic integration by parts gives

  N^-1∫ H B Σ_i g_i' dα=−N^-1∫ H B'(α)dα,

and |B'|≤CR. No global angular regularity or moment of local counts is assumed. The residual bound with S≥c εR gives HR²≤C ε^-1 R (since R e^{-c εR}≤(c e ε)^−1); diffusion and integrated bulk bounded directly by average R. The exact origin change of variables yields N^-1∫R dα=∫_{−N/2}^{N/2}(1+|t|)^−2dt≤2. Thus ∥G_N F_{N,g}∥∞≤C_f/ε, uniformly on regular spectra. The class function F_{N,g} is smooth across repeated eigenvalues: smooth g_N Fourier series and all derivatives converge absolutely for fixed N, so Tr g_N(U) is a smooth function of U via matrix power Fourier series, and exponentiation and compact α integration preserve smoothness. Since regular spectra are dense, the generator bound extends to all unitaries. Heat contraction (or Dynkin identity) then gives

  |P_{4π²s/N²}F_{N,g}−F_{N,g}|≤C_f s/ε.

For any spectrum, |F_{N,g}−F_{N,f}|≤ε∫(1+x²)^−1dx=πε, by positivity, Lipschitz e^{-x} on [0,∞), and exact first intensity one under uniform origin; applies equally after heat averaging. Choosing ε=√s proves (A). For a fixed positive g satisfying the stated bounds use its fixed lower constant instead of ε, yielding Lipschitz O_g(s).

## Exact positive determinant ratio character consequence
For A=e^{−(b+a)/N}, C=e^{−(b−a)/N}, 0<a<b, define normalized ratio expectation

  Z_N(U)=e^{-2a}∫_{|z|=1}|det(I−CzU)/det(I−AzU)|² dz.

It exactly equals F_{N,g}(U), g(x)=log(((b+a)²+4π²x²)/((b−a)²+4π²x²)). In fact g_N(t)=log[(cosh((b+a)/N)−cos(2πt/N))/(cosh((b−a)/N)−cos(2πt/N))] by integrating the periodized Cauchy kernel

  Σ_ℓ 2κ/(κ²+4π²(t+ℓN)²)=N^-1 sinh(κ/N)/(cosh(κ/N)−cos(2πt/N))

from κ=b−a to κ=b+a. This identity follows directly by Fourier coefficients: the Cauchy kernel Fourier transform at line frequency ξ is e^{−κ|ξ|}, so coefficients are N^-1 e^{−κ|m|/N}, and summing the geometric cosine series gives RHS. For each individual ratio factor, 2a/N+log[(1−2A cos+A²)/(1−2C cos+C²)] equals g_N because factoring 2A and 2C contributes −2a/N. Thus the product of normalized ratios is exactly exp[−Σ g_N]. A fixed collection of shifts and positive radii replaces g by a sum of translates, preserving positive lower and derivative upper bounds. The full common-origin expectation is therefore uniformly Lipschitz in microscopic heat s.

Combining with the existing exact bounded-hole character expansion, each heat eigencharacter is multiplied by e^{-2π²s C₂/N²}; no partial terms are removed. Consequently the entire signed character sum of coefficients times χ_M(U)(1−e^{-2π²s C₂(M)/N²}) is bounded by C_probes s, uniformly for the actual native pin and all U. Equivalently ∥ΔZ_N∥∞≤C N². This is a pointwise global complete signed cancellation, unlike the existing Haar character norm and local truncation bounds. It controls bounded positive ratios, not the unbounded pair energy V_N. Need an additional actual heat-relaxed weak or ratio universality theorem at s_N→0, or arbitrary fixed s_j→0, to close BGS; prior slow heat relaxation only addresses divergent s_N. No full residual value, native J₂ limit, or unweighted BGS proof claimed.

## Exact finite probe dual differential equation

This second result is algebraic on the same full unmeasured probe hierarchy. Write c=π/N, k(t)=c cot(ct). Take an even number d of complex probe parameters w_a off the real circle and charges σ_a∈{−1,+1}, Σ_aσ_a=0. Define

  Q(x;w)=∏_{i=1}^N∏_{a=1}^d sin(c(x_i−w_a))^{σ_a}.

Conjugate aligned pairs with σ=+1 at numerator heights ±i(b−a)/(2π), σ=−1 at denominator heights ±i(b+a)/(2π), translated by any fixed real centers, produce exactly the normalized positive ratios already discussed (derive by |sin(c(x−i h))|²=(cosh(2ch)−cos(2cx))/2). Denominator probes stay off the real axis. The exact identity, initially at distinct regular positions and distinct probes without zeros in factors, is

  G_x Q = D_{N,w}Q,
  D_{N,w}=−(1/2)Σ_a σ_a ∂_{w_a}²
       +Σ_{a<b} k(w_a−w_b)(σ_a∂_{w_b}−σ_b∂_{w_a}).  (B)

Proof: set k_ia=k(x_i−w_a), H_a=Σ_i k_ia, L_i=Σ_a σ_a k_ia. Logarithmic derivatives are ∂_i log Q=L_i, ∂_{w_a}log Q=−σ_a H_a, k'=−k²−c². The elementary cot identities with their actual signs are

  k(x_i−x_j)(k_ia−k_ja)=−k_ia k_ja−c²,
  k_ia k_ib=k(w_a−w_b)(k_ia−k_ib)−c².

From the x-generator, division by Q and expansion results in

  −(1/2)Σ_a σ_a H_a² + (1/2)Σ_{ia} k_ia²
   +Σ_{a<b} σ_aσ_b k(w_a−w_b)(H_a−H_b)
   −(c²/2)N²Σ_aσ_a−Nc²Σ_{a<b}σ_aσ_b.

From the w-operator, division by Q gives the same first three terms plus Nc²d/2. Their difference is −(c²/2)[N²Σσ+N(Σσ)²], exactly zero for balanced charges. This calculation uses complete interaction sums, not pair selections. All x-collision singularities are removable by permutation symmetry; same-charge probe coincidence is removable by probe permutation symmetry, but we need only distinguish probes (opposite-charge coincidences can be excluded). Holomorphic continuation handles any admissible degeneracy for which both sides are defined.

After common-origin integration, physical heat and D_{N,w} commute with the integral, so G_x F_N=D_{N,w}F_N on the entire admissible probe family. At microscopic time s, define F_N(s,w)=P_{4π²s/N²} F_N(U_N;w). Then ∂_sF_N=D_{N,w}F_N exactly. No heat has been inserted in the unperturbed target. On compact sets avoiding probe coincidences the coefficients converge to

  D_{∞,w}=−(1/2)Σ_aσ_a∂_{w_a}²
           +Σ_{a<b}(σ_a∂_{w_b}−σ_b∂_{w_a})/(w_a−w_b).

The principal symbol is mixed; this is not a usual positive diffusion in real probe variables.

### Uniform holomorphic domain and signed-centroid descent

For each fixed aligned positive probe configuration w⁰ with distinct positions, let L(w)=Σσ_a w_a. It has L(w⁰)=0. The domain L(w)=0 admits a small complex neighborhood of w⁰ on which the full F_N(s,w) is holomorphic bounded by 1 uniformly every N and every s≥0. Indeed for each real x the base one-particle factor has modulus exp[-g_N(x)] with g_N≥c₀(1+d_N(x,0))^-2, shifting or summing probes only modifies fixed constants. Along a short segment w=w⁰+δ in the signed-centroid hyperplane, log factor change is an integral of −Σ σ_a δ_a k(x−w_a(t)). As Σσ_a δ_a=0, subtract a fixed reference from each k. If x is within a fixed neighborhood of the bounded probe centers, every off-real probe has |k| bounded uniformly: |sin(c(x−w))|≥sinh(c|Im w|)≥c|Im w| and |cos| bounded. If x is far, all probe-to-reference segments stay at circular distance ≳1+d_N(x,0) from any real seam, and |k'|≤C(1+d_N(x,0))^-2 by the same complex sine modulus bound. Hence in both regimes the log modulus change is O(∥δ∥(1+d_N(x,0))^-2). Choose δ small enough relative c₀ so modulus remains ≤1 for each real x. This argument also covers bounded N, by enlarging fixed constants. Product and uniform origin integral preserve modulus ≤1, as does real heat expectation. All estimates are in a fixed complex neighborhood, not an assertion of boundedness for arbitrary unbalanced perturbed probes.

The differential operator intrinsically descends to L=0 modulo common translation. Indeed D_N L=0 (pairwise drift cancellations), and D_N[(L−L₀)F]=(L−L₀)D_NF−Σ_a ∂_{w_a}F. Common-origin observables are invariant under simultaneous real translation of probes, so the holomorphic derivative sum vanishes. Thus replacing any invariant holomorphic extension from the signed-centroid hyperplane leaves the restricted operator unchanged. More explicitly the principal conormal σ is null since Σσ_a³=Σσ_a=0; the corresponding mixed direction is minus ordinary simultaneous translation, and the drift pairing with σ is zero pairwise.

Consequently Cauchy estimates on fixed smaller complex neighborhoods give uniform bounds for finitely many probe derivatives at all s≥0. The finite dual PDE then gives uniform first time derivative on smaller neighborhoods. Montel and Arzelà–Ascoli with diagonal subsequences yield locally uniform in (s,w) subsequential limits on compact s intervals. Cauchy estimates and the integrated equation give the limiting rational dual PDE on the signed-centroid quotient. This establishes exact closed holomorphic local-probe evolution at the weak-law scale without a count bound. It does NOT establish a normal family in complex time or retrospective uniqueness at positive real time; a concrete obstruction follows.

## One-ratio global Fourier domain, exact heat transport and its injectivity limitation

For a single ratio retain the established two-hole expansion of `native_full_positive_ratio_finite_hole_character_cancellation.md`. The Casimir 2Mn for each block also follows directly for every clock: two holes at i,i+M−n are replaced by i+M,i−n, preserving the total exponent. The balanced highest-weight Casimir is the difference of the sums of squared sea/excited exponents; this difference is M²+n²−(M−n)²=2Mn. Denote the signed coefficient block E_{M,n}(U), M>n≥1, M−n<N, and the radial scalar coefficient

  k_N=(A−C)²(1−AC)²/[AC(1−A²)(1−C²)].

Use the entire signed atomic distribution (finite geometric sums after radial weighting)

  μ_N=N^-2 Σ_{M>n, M−n<N} E_{M,n}(U) [δ_(M/N,n/N)−δ_(n/N,M/N)].

Write (m,ν) for coordinates of this distribution and W_{N,s}(a,b)=(heat-smoothed Z_N−Haar Z_N)/(N² k_N). Exact character expansion gives

  W_{N,s}(a,b)=∫exp[−2b m−2a ν−4π²s mν] dμ_N(m,ν).  (C)

At fixed N this is justified by radial geometric decay and polynomial character growth. For complex b, Z_N denotes the analytic continuation of the real positive ratio formula (the two reflected factors have the same complex radial parameters), not a nonholomorphic complex absolute square. It implies the special one-ratio PDE ∂_s W=−π² ∂_a∂_b W. Crucially, for each fixed REAL a>0 and b complex Re b>a, (C) has a global imaginary-b bound uniform N and s≥0. For one real particle at angle t, set u=(Re b+a)/N, v=(Re b−a)/N and B=Im b/N. The exact modulus calculation

 |cosh(r+iB)−C₀|²=cosh²r−2 C₀ cosB cosh r+C₀²−sin²B,  −1≤C₀≤1,

is increasing in cosh r≥1. Hence the numerator cosine factor with v≤u has modulus at most the denominator with u, and |Z_N|≤1 for arbitrary Im b, including after heat averaging and Haar averaging. Also N²|k_N| is bounded above and below uniformly on a fixed vertical line Re b=B₀>a, uniformly on compact a subintervals of (0,B₀). Indeed N²(A−C)²/(AC)=4N² sinh²(a/N), while the remaining factors are comparable by |1−r e^{iβ}|²=(1−r)²+2r(1−cosβ), for r=e^-2(B₀±a)/N or e^-2B₀/N. Therefore W_{N,s} bounded uniformly on such full vertical lines.

Define a distribution in a>0 and m>0 by ν_{N,s}(a,dm)=∫ e^{-2aν-4π²s mν} dμ_N(m,ν). The Fourier transform of e^-2B₀m ν_{N,s}(a,dm) is W_{N,s}(a,B₀+iβ/2) with convention exp(−iβm), hence the uniform bound proves uniform local distribution bounds after integration over a; for compact a region choose B₀ larger than it, and multiply the compact m test by e^{2B₀m}. For example the distribution bound is controlled by an L¹ norm of the partial Fourier transform in m, integrated over a, of the weighted test, finite for all smooth compact tests. Subsequential weak distribution extraction on all compact sets follows from these bounds (or negative Sobolev compactness after choosing one further derivative). Exact heat filtering is a translation in this distribution coordinate:

  ν_{N,s}(a,m)=ν_{N,0}(a+2π²s m,m).  (D)

Assume hypothetically noisy weak Sine₂ at one fixed s₀>0 for all N. For each fixed positive ratio real 0<a<b, the full bounded observable converges to Sine reference; this follows by uniform integrable inverse-square tails and the exact first intensity, so W_{N,s₀}→0. For each real a fixed, the uniform complex-b holomorphic bound and identity theorem imply W_{N,s₀}(a,b)→0 on the full half-plane Re b>a. Dominated Fourier inversion against compact smooth tests (uniform on compact a intervals, all imaginary b) gives ν_{N,s₀}→0 as distributions. Passing (D) to subsequences shows that every limit of ν_{N,0} vanishes on the wedge a>2π²s₀m. The missing step is extending this wedge vanishing to all a,m>0. Holomorphic normality on small probe neighborhoods does not suffice for distribution-valued analytic continuation in a: the complex-a positivity neighborhood shrinks with large imaginary b. For instance in the line formula |(b+a)²+X²|≥|(b−a)²+X²| for all real X would require Re(ab)≥0 and Re(a conjugate(b))≥0; any fixed Im a≠0 with real parts fixed violates one inequality as |Im b| grows. No uniform full two-dimensional Fourier control or stable exponential type in the difference variable has been proved here.

### Explicit analytic comparator excluding PDE-only backward uniqueness

Fix s*>0, shifts u≠v≥0, and for 0≤s<s* define λ(s)=1/[π²(s*−s)], A(s)=s*/(s*−s). The antisymmetric function

  W_s(a,b)=A(s)[exp(−λ(s)(a+u)(b+v))−exp(−λ(s)(a+v)(b+u))]

extended identically zero for s≥s*, is a nonzero solution of ∂_sW=−π²∂_a∂_bW. Indeed λ'=π²λ² and A'/A=π²λ; differentiating each shifted term proves exact identity. On the domain Re a,Re b>0 and Re(ab)>0 it is holomorphic in a,b, and at s=s* all derivatives tend to zero uniformly on compact probe domains: real parts of each shifted product are uniformly positive on such compacts, so exp(−λ c) dominates all finite inverse powers of s*−s. For real a>0 and arbitrary b on fixed vertical line Re b>a it is uniformly bounded as s varies, independently of Im b, since exp decay controls A. Thus even the special reduced dual PDE, antisymmetry, local holomorphic normality and the full one-axis complex Fourier bound cannot on their own establish retrospective injectivity. This is explicitly an analytic comparator, NOT an actual spectral sequence. Its v=b−a dependence is generally of order two and may violate exponential type inherited from the finite strip |m−ν|<1; no passage of that type bound to limit has been proved. None of these arguments rules out injectivity for actual spectra under additional constraints. The strongest unconditional new transfer remains (A) or Lipschitz for each positive ratio at s↓0, not at a single fixed s₀ or at s_N→∞.

## Verification and scope

The finite replay `heat-transfer-global-check.py` checks complete complex dual identity, global vertical-line modulus, symbolic time-flat comparator PDE, and screened force pair stress including small collisions and periodic seams. Finite checks are supplementary, not the proof. The Lean file `NativeMicroscopicDysonDualFinite.lean` addresses finite real-algebra identities only; it does not formalize radial differential operators, complex analyticity, stochastic processes, singular-force estimates, or the limiting argument. Existing project sources `native_full_positive_ratio_finite_hole_character_cancellation.md`, `native_high_clock_exact_two_particle_hole_heat_and_cross_covariance.md`, `native_rational_character_casimir_shell_microscopic_heat_scale.md`, `circular_dyson_actual_start.md` provide the previously established character expansion, Casimir convention, and actual slow heat relaxation. The standard radial Weyl formula and trigonometric identities are not new. The screened uniform generator estimate and exact balanced probe dual calculation are proved here; no priority claim for general ratio duality in integrable random matrices.

Optional β-generator scope: the screening proof of the first uniform generator bound applies verbatim when the cotangent drift in G_N is multiplied by β/2 for any fixed real β≥0, with constants enlarged by a factor O(1+β). It is therefore an operator estimate on regular configurations, and gives (A) for any specified Feller circular β-Dyson semigroup on which the smooth symmetric test and Dynkin extension are justified. No collision existence, domain identification, or general β semigroup theorem is asserted here. The full β=2 unitary-group heat statement is unconditional, with all collisions handled by smooth class extension.
