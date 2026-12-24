# Actual uncorrected real and full unit-winding homoclinic phase dephasing

**Registry:** BGS-TRACE-1252.

## Part I: Complete power-law dephasing of the actual real homoclinic action correction, under Haar and native Gibbs weights

**Theorem.** Use the literal classical stationary map F, bare S=[[3,4],[2,3]], λ=3+2√2, structural conjugacy χ with Fχ=χS, exact real correction D(z)=Cτ(z,d) of H1–H5, and H(q,p)=q+D(q,p). All quantities use fixed τ=10^-80, not a parameter average. Let m0 be Haar on the bare torus, μ_A physical area, ν=χ^-1_*μ_A the native inverse-stability equilibrium on the bare torus, and R_a=d(T_a)_*ν/dν the homoclinic translation RN weight as previously audited. There are fixed C,β>0 such that for **every real frequency** ω with |ω|≥2,
    |∫ e(ω D(z)) dm0(z)| + |∫ e(ω D(z)) dν(z)|
          + |∫ e(ω D(z)) sqrt(R_-d(z)) dν(z)| ≤ C |ω|^-β.       (1)
The three scalar means actually tend to zero polynomially along the literal tower N=41^n. In addition D_*m0 and D_*ν are fully absolutely continuous (not just a positive component); the q-Stieltjes derivative of H is purely singular of mass one on the bare torus. The exact real correction's homoclinic WOT scalar coefficients therefore vanish at a power rate as |ω|→∞, with the fixed-ω Pell weak limits already established.

This is a whole real-phase law (no selected finite-dimensional or frequency averaging), not the full phase H=q+D under Haar, nor the sum including bare and subprincipal phases and exponentially many displacement directions. It supplies no full native canonical BGS limit. The positive exponent may be extremely small at the literal coupling; no numerically useful onset is asserted.

### 1. Exact physical-coordinate identity and strict Lyapunov gaps

The independently audited physical_homoclinic_weights.md W4,W5,W7,W8 provide the following actual identities and regularity:
  - χ is the structural stationary conjugacy Fχ=χS and is a homeomorphism homotopic to the identity. In fixed adapted charts both physical stable and unstable slopes are C^(1,1/2), uniformly transverse to one another and bounded near their bare constant slopes. Local leaf intersections therefore give C¹ charts with bounded derivatives/inverses. In particular two sufficiently close physical points can be joined by an unstable leg from the first point and a stable leg to the second, of initial lengths O(their distance), with uniform constants.
  - For the exact source-interpolated phase H, H=B∘χ on the real lifts, with B∈C^(1,1/2), B(q+1,p)=B(q,p)+1, B(q,p+1)=B(q,p), and ∂q B≥1/2 on the physical torus. This is W7's exact integral of the physical stable/unstable leaf intersection for each source s∈[0,1], not an approximation by the unkicked map.
  - The physical homoclinic translation Ψ_d=χ T_d χ^-1 is a C^(1,1/2) diffeomorphism with positive Jacobian (W8).

Let φ(x)=log ||DF|_{E^u}(x)||, h0=logλ. For actual F (forward stationary convention, or equivalent inverse/conjugate as in the audited source), φ is Hölder. FM-006 proves P_F(−φ)=0, P_F(0)=h0, smooth area is the equilibrium for −φ, and the unstable multiplier differs at the actual fixed points by the exact fixed-point trace formula, so φ is not cohomologous to a constant. The pressure p(t)=P_F(tφ) is differentiable with strictly positive second derivative (or use strict convexity with differentiability), by the standard Hölder Gibbs pressure theory already invoked in that proof. The zero-potential equilibrium μ_M is the maximal entropy measure χ_*m0, because Haar is the unique MME of bare S (Haar entropy h0 by the linear expansion). Put
    l_A=∫φ dμ_A, l_M=∫φ dμ_M.
The pressure derivative formula yields p'(-1)=l_A, p'(0)=l_M. Strict convexity and the secant slope p(0)−p(-1)=h0 show
    0 < l_A < h0 < l_M.                                        (2)
All are constants at the one fixed nonlinear map; strictness is not inferred from a discarded small-τ remainder. Equivalently if either derivative equaled the secant, uniqueness of the two equilibrium states and the nonconstant fixed-point multipliers would be contradicted.

Define the backward stable expansion potential ψ(x)=log ||DF^-1|_{E^s}(x)||. It is Hölder and has the same integrals l_A,l_M as φ: area preservation gives J_u(y)J_s(y) a(Fy)=a(y), where a(y)>0 is the sine of the stable/unstable angle. Thus ψ(x)=φ(F^-1x)+log a(x)−log a(F^-1x). Its backward time sums measure exact stable arc expansion under F^-k.

**Exponential deviation input.** For either of the Hölder Gibbs measures μ_A,μ_M and either of the Hölder potentials φ (forward) or ψ (backward), for each fixed η>0,
    μ{|Σ_(j=0)^(k−1) φ(F^j x)−k∫φ dμ|>η k} ≤ C_η e^-c_η k,       (3)
and the equivalent ψ backwards version. To recall the precise source-level derivation, on a common mixing Markov coding the Gibbs cylinder estimates and uniform bounded distortion imply for any fixed real t near zero
    ∫ exp(t Σ_k (f−μ f)) dμ ≤ C_t exp[k(P(V+t f)−P(V)−t μ f)].
Indeed estimate by the product of the Gibbs cylinder weight for V and the bounded-distortion exponential for t f, and then compare the resulting partition sum to the Gibbs weights of V+t f. The pressure derivative at zero is μf, so take t>0 small enough that the displayed exponent is < tη/2 per step. Chernoff gives the upper tail and negative t the lower; invariance converts a backward sum to a translated forward sum. This is the same classical Hölder Gibbs/pressure framework in FM-006 and weighted_periodic_equidistribution. Nothing about high-time quantum statistics enters (3).

### 2. Quantitative flattening of χ at the maximal entropy measure

Choose c_M with 1/l_M<c_M<1/h0 and then fixed η>0 so c_M(l_M−2η)>1 (shrinking slightly if needed). For a small radius δ>0 put n=floor(c_M log(1/δ)). By (3) the complement of the good set of physical x satisfying
    Σ_(j=0)^(n−1) φ(F^j x) ≥ (l_M−η)n,
    Σ_(j=0)^(n−1) ψ(F^-j x) ≥ (l_M−η)n
has μ_M measure ≤C e^-a n for some a>0. Its preimage under χ has that same bound under m0.

At any such z=χ^-1 x and any z' with |z'−z|≤C_0δ in local bare lifts, join z to z' by the two short straight bare leaf segments, first along the unstable eigenspace, then along the stable. The entire path has length O(δ). Its S^j images at every |j|≤n are within Cδ λ^n=o(1) of S^j z, since c_M h0<1. Uniform continuity of χ implies that the two physical leaf arcs and all their F^j images for these dates lie within o(1) of F^j x, uniformly in z,z'. The physical arcs are genuine stable or unstable arcs by the conjugacy characterization of these leaves. Each such arc inside a sufficiently small lift box has length bounded by a fixed chart constant: a physical oriented tangent has one fixed dominant coordinate bounded away from zero by W5, so the coordinate is monotone along the connected local arc and bounds its length within that box. This applies to the whole arc, not just endpoints, because the entire bare segment stays inside the above tracking bound.

For sufficiently small δ, continuity of φ,ψ gives at most η discrepancy per step between their values on any such arc and at F^j x. Hence the total expansion along the unstable arc under F^n is pointwise at least exp[(l_M−2η)n]; along the stable arc under F^-n the same bound holds. Arc-length change is the integral of the corresponding tangent expansions over the initial arc. The terminal lengths are O(1) as just explained, so the initial lengths are both O(exp[−(l_M−2η)n]). Summing them gives the pointwise uniform estimate
    |χ(z')−χ(z)| ≤ C exp[−(l_M−2η)n] ≤ C δ^(1+γ_M),            (4)
where γ_M=c_M(l_M−2η)−1>0. Local lift signs are unambiguous because the path and its image stay in their small boxes. Since H=B∘χ is a C¹ function of the physical coordinate, the same estimate holds for its real lift difference.

### 3. First phase law: robust translation sign flip

Take δ=1/(2|ω|), and z'=z+δ e_q with the degree-one lift of H. Then
    D(z')−D(z)=[H(z')−H(z)]−δ.
On the good set §2, (4) shows |e(ωD(z'))+e(ωD(z))|≤ C|ω|δ^(1+γ_M) because e(−ωδ)=−1. This is an exact half-period phase flip with small error, not an expansion of the full signed trace. On the exceptional set the upper bound is 2. Haar is invariant under the translation, so
    2 |∫ e(ωD) dm0| ≤ ∫ |e(ωD(z'))+e(ωD(z))| dm0
                        ≤ C (|ω|^-γ_M+e^-a n).
This proves the first term of (1) with a fixed positive exponent. Argument applies to all real ω and to seams since H's lift increments by1 when q does, while D is real periodic.

### 4. Quantitative flattening of the inverse χ^-1 at physical area

Choose c_A with 1/h0<c_A<1/l_A and choose η>0 sufficiently small that c_A(l_A+4η)<1. For δ small set n=floor(c_A log(1/δ)). We now need a uniform-in-time escape estimate, not merely endpoint Lyapunov averages. Define the physical good set by all 1≤k≤n inequalities
    Σ_(j=0)^(k−1) φ(F^j x) ≤ (l_A+η)k+η n,
    Σ_(j=0)^(k−1) ψ(F^-j x) ≤ (l_A+η)k+η n .                 (5)
Its μ_A complement has measure ≤Ce^-a' n: for k≤c_*n the inequalities hold trivially by the fixed sup norms, taking c_*>0 sufficiently small in terms of η; for k≥c_*n each violation is contained in the ordinary upper deviation of size η k, and summing (3) over the n available k gives C n e^-c_η c_*n≤Ce^-a'n.

For a good x take any physical x' with dist(x,x')≤C_0δ. The local product chart from W5 joins them by an unstable arc J_u from x to x_u and a stable arc J_s from x_u to x', each of length O(δ) uniformly. Choose once a small chart radius r>0 so whenever distance from the comparison basepoint is <r the φ and ψ values differ by at most η. Consider the unstable arc forward. As long as its images are within r of F^j x for 0≤j<k, its length after k steps is bounded by its initial length times exp[(l_A+2η)k+η n] by derivative products, (5), and continuity of φ. If a first exit occurred at k≤n, exactly that same estimate (using only earlier dates) gives length ≤Cδ exp[(l_A+3η)n]=o(1)<r, impossible because one endpoint is F^k x. Thus no exit occurs and the entire unstable arc stays uniformly o(1) close to F^j x for all these forward dates. The stable arc contracts uniformly forward, since it is a genuine local stable arc (Anosov constants fixed), and its basepoint F^j x_u is on that unstable arc, so it too stays o(1) close. For backwards dates the unstable arc contracts and x_u stays O(δ) close to F^-j x. Apply the identical first-exit argument to the stable arc under F^-1 using ψ and (5); its distances to F^-j x use the endpoint F^-j x_u whose distance is already O(δ), so the same o(1) length bound rules out an exit. We conclude all images of x' for |j|≤n remain uniformly o(1) close to F^j x. This proof uses only derivative potential comparison within the maintained small ball, not an assumed uniform upper Lyapunov bound for every orbit.

Applying continuity of χ^-1, the corresponding bare labels of x,x' have o(1) differences at all |j|≤n, uniformly. Use centered difference lifts v_j for these labels. For δ sufficiently small they satisfy v_(j+1)=S v_j as real vectors exactly: their difference is an integer vector of norm≤||S|| ||v_j||+||v_(j+1)||<1. The stable and unstable components at date zero are thus bounded by C λ^-n from their respective opposite endpoint dates. Therefore
    dist(χ^-1 x',χ^-1 x) ≤ C λ^-n ≤ C δ^(1+γ_A),            (6)
with γ_A=c_A h0−1>0, uniformly at all good x and for all |x'-x|≤C_0δ. For sufficiently small δ the resulting center lift is the local lift (no integer ambiguity). This is the inverse conjugacy estimate at the physical area equilibrium, with no uniform claim at arbitrary physical points.

### 5. Second and third phase laws via smooth physical action coordinates

Write x=(Q,P) in physical coordinates and put t=B(Q,P) mod1. By W7 this gives a global diffeomorphism T:(Q,P)→(t,P) on the torus: for each P the degree-one q-lift of B has derivative ≥1/2 and is onto and one-to-one. Its inverse is C^(1,1/2) by the implicit function theorem. Physical area becomes a probability density
    a_0(t,P)=1/∂_Q B(T^-1(t,P))
which is bounded and C^(0,1/2). The exact lifted phase identity is
    D(χ^-1 x)=B(x)−[χ^-1 x]_q .
Here the RHS is a periodic real function; the two degree-one coordinate lifts cancel their integer increments.

For the optional RN half-density in (1), the density R_-d in physical coordinates equals |det DΨ_d(x)|: χ conjugates the bare translation −d to Ψ_-d=Ψ_d^-1. Pushforward of physical area by Ψ_-d has density the absolute Jacobian of its inverse, exactly the displayed factor. Thus by W8
    a_1(t,P)=a_0(t,P) sqrt(|det DΨ_d(T^-1(t,P))|)
is bounded C^(0,1/2) as well. This identity respects RN sign, and weights are not replaced by unweighted area.

For either a=a_0 or a_1, the corresponding integral in (1) becomes
    I=∫ e(ω D(χ^-1 T^-1(t,P))) a(t,P) dt dP .
Shift t→t+δ, δ=1/(2|ω|). The physical points x=T^-1(t,P), x'=T^-1(t+δ,P) have distance ≤C_0δ uniformly by the inverse derivative bound. On the area good set from §4, (6) and the exact lift of B give phase difference
    D(χ^-1 x')−D(χ^-1 x)=δ+O(δ^(1+γ_A)).
It follows that the two unit phases have sum of modulus O(|ω|^-γ_A). The exceptional set in (t,P) coordinates has ordinary area ≤C e^-a'n because T has bounded Jacobian, and a is bounded. Writing twice I as the integral of the original and translated weighted integrands, use the sum-of-unit-phases estimate with weight a(t,P); the discrepancy of weights alone has L¹ norm O(δ^1/2). Thus
    2|I| ≤ C(|ω|^-γ_A + e^-a'n + |ω|^-1/2).
This proves the remaining two terms of (1). Take the minimum of all the positive exponents. In particular both real-correction weak Pell scalar means from the earlier operator theorem now decay as O(|ω|^-β); their squares are O(|ω|^-2β). This does not require or show nonvanishing at any specific frequency.

### 6. Absolute continuity and sharp derivative distinction

The same geometric arguments with ordinary two-sided Birkhoff convergence in place of finite-radius large deviations show that χ is Fréchet differentiable with derivative 0 at m0-a.e. label, and χ^-1 is Fréchet differentiable with derivative 0 at μ_A-a.e. physical point. For completeness, for each typical point the endpoint lower bounds of §2 hold for every large n; in §4 all inequalities (5) hold eventually because Birkhoff convergence controls the large k and a fixed finite initial prefix is swallowed by η n. The estimates (4),(6) then hold for all sufficiently small radii about that point, uniformly every nearby point, not only along a subsequence or one chosen ray. This is precisely zero Fréchet derivative in the fixed local lifts.

Consequently H=B∘χ has zero ordinary q derivative m0-a.e.; since every q fibre is monotone by phase_map_frostman, the positive q-Stieltjes measure d_q H is purely singular (its a.e. absolutely continuous density is zero by Fubini and the standard disintegration of the Stieltjes fibres). In contrast ∂_q D=−1 a.e. on the bare torus. Under physical area, the real function D∘χ^-1=B−[χ^-1]_q has q derivative ∂_Q B≥1/2 a.e. For a.e. remaining coordinate, any point where the corresponding derivative is nonzero belongs to one of countably many sets on which, within a fixed small interval radius, the inequality |D(y)−D(x)|≥c|y−x| holds for a fixed c>0 (choose rational c and reciprocal integer radius from differentiability). Subdivide into countably many intervals of smaller size; each restriction is one-to-one with Lipschitz inverse on its range. A Lipschitz inverse sends Lebesgue-null target sets to null sets, so each slice preimage of a real null B is null on these sets. Countable union and Fubini prove full absolute continuity for D_*m0 and D_*ν, with no claim of uniformly bounded densities. The RN weighted version is also fully AC since its weight is bounded. This correctly distinguishes the q-Stieltjes derivative of H from its inverse-fibre pushforward; it makes **no AC or Fourier power conclusion for H_*m0**.

All results use the actual exact physical stationary leaf-intersection identity and strict positive Lyapunov gap, rather than treating χ as a smooth small perturbation. The unit winding H retains its q-character, so the real-correction dephasing does not evaluate that full phase, the full determinant, or the other native displacement sectors.

## Part II: Power Fourier decay of the actual full unit-winding phase and uniform finite phase-only application

**Full unit-winding phase corollary.** For the native fixed actual D=D_(τ,∞), H=q+D mod1, and Haar m0 on bare labels, there is fixed ρ>0 with
    |∫ e(N H(z)) dm0(z)| ≤ C |N|^-ρ                          (1)
for every nonzero integer N. This is the full leading unit-winding phase **including the bare q-character**, not only the real correction D. It uses an external published-as-preprint theorem already admitted for the literal map in TRACE651 (no new genericity assumption or changed coupling). Consequently the exact finite-group phase-only coefficient K_(m,N) defined in winding_defect_locality.md L3/TRACE018, for the original single unit winding representative d_m=(S^m-I)^-1(0,1), obeys
    |K_(m,N)| ≤ C [|N|^-ρ+|N| 2^(-m/2)] .                    (2)
In particular uniformly on every fixed native Heisenberg band aN≤m≤bN, K_(m,N)=O(N^-ρ), with the sharper 5.8 locality base available from phase_map_frostman. This is the full finite **phase-only coefficient** for that named displacement, not the physical weighted scalar sum over every displacement, and not the canonical BGS statistic. No historical novelty claim for general Gibbs Fourier decay.

### 1. Exact prior identities and nonlinearity input

Use the actual physical Anosov forward map G=χSχ^-1 and the stationary structural conjugacy χ of physical_homoclinic_weights W4. W7 gives exact H=B∘χ mod1 where B is degree-one in q, periodic in p, C^(1,1/2) with ||B−q||_(C^(1,1/2))≤10^25δ, δ=10^30τ=10^-50, and ∂qB≥1/2. Both local invariant lines have bounded slopes near ±1/√2 (W5). Thus along either actual invariant unit vector field, |dB(E)|≥c>0 uniformly. This stronger transversality follows from the full C¹ closeness, not ∂q alone.

The literal physical map has a mixing basic set equal to the complete two-torus, smooth (real analytic), area-preserving, and at least one of its two invariant line fields not C². This last fact is already independently audited in TRACE651 physical_native_raw_leclerc_pressure_prefix.md §2; briefly, if both were C², take oriented C² fields U,V spanning unstable/stable with symplectic area ω(U,V)=1. The unique torsion-free connection preserving the two lines and ω has ∇U=ηU, ∇V=−ηV, with η∈C¹ determined by [U,V]=−η(U)V−η(V)U. Preservation by G and DG U=J·U∘G give η−G*η=d log|J|. Then dη is continuous invariant two-form and by transitivity constant multiple of area; Stokes integral zero forces dη=0. Its H¹ cohomology class fixed by G*, hence zero since S has no eigenvalue1. Thus η=df and log|J| is cohomologous to a constant, contradicting the distinct exact fixed-point multipliers of FM001/FM006. Therefore choose time orientation T=G or G^-1 so its stable distribution is not C², hence not smooth. Its equilibrium states for the appropriate Hölder potentials are the same physical invariant states after reversal (zero potential MME in particular is unchanged).

### 2. Primary theorem, explicit applicability to the actual entire phase

Read Gaétan Leclerc, *Fourier decay of equilibrium states and the Fibonacci Hamiltonian*, arXiv:2507.23731v2 (1 July 2026) https://arxiv.org/pdf/2507.23731v2, exact Theorem 3.1, printed p.21 (PDF p21), Propositions 4.1–4.2 and Theorem 4.3, pp.34–35. This version is the same external input as TRACE651 §2, not substituted providers or a different paper. Proposition 4.1 turns nonsmooth stable distribution into a failure of C¹ regularity of stable directional derivative of temporal distance on an unstable plaque; Prop.4.2 supplies the geometric-potential directional regularity; Theorem 4.3 yields quantitative nonlinearity (QNL) for **any** equilibrium state of this area-preserving surface basic set. Theorem 3.1 states: for a fixed such equilibrium μ, α∈(0,1), positive ρ_1,ρ_2 exist such that each fixed C^α amplitude b has a constant C, and
    |∫ exp(iξ ψ(x)) b(x) dμ(x)|≤C ξ^-ρ_2
for ξ≥1 and real C^(1+α) phases ψ with ||ψ||_(C^(1+α))+(inf_supp(b)|∂_u ψ|)^-1≤ξ^ρ_1. No effective exponent is needed here. This is also consistent with Corollary 3.2 after choosing the chart (B,p).

Let μ_M=χ_*m0 be physical MME. This is exactly the zero-potential equilibrium of T, because the bare Haar cat measure is MME and conjugacy preserves entropy. Choose a finite smooth partition of unity of physical torus subordinate to chart rectangles on which B has real lifts. Take smooth fixed compact extensions of these lifts agreeing near each support (we only require C^(1+α), not C∞), α<1/2. All their C^(1+α) norms and inverse unstable directional derivative bounds on supports are fixed finite numbers independent of N. The directional derivative condition holds by §1 for whichever time orientation was chosen. For ξ=2π|N| all satisfy Leclerc's allowed-phase bound once |N| exceeds a fixed threshold; enlarge constant for smaller N. For negative N change phase sign. Since N is integral the local lifts' integer discrepancies have no effect. Sum the finitely many theorem estimates to give
    |∫ e(N B(x)) dμ_M(x)|≤ C |N|^-ρ_2.
Push back by χ to prove (1).

The identical proof works for any one fixed physical Hölder equilibrium and any fixed Hölder amplitude in physical coordinates; in particular it handles the native area Gibbs and the exact RN half-density sqrt Jac Ψ_d in W8. Area Gibbs additionally has the elementary B-coordinate density in W12. We do not infer uniformity over arbitrary equilibrium potentials, nor a joint distribution law.

### 3. Finite actual named coefficient and exact scope

winding_defect_locality L3 gives the original finite phase-only identity: with the exact lattice Γ_m=Fix(S^m), \(D_m(z)=Δ_{τ,m}(z+d_m)-Δ_{τ,m}(z)\), and \(B_m(z,d_m)=q\) mod1,
    K_(m,N)= |Γ_m|^-1 ∑_(z∈Γ_m) e(N B_m(z,d_m)) e(ND_m(z))
            = ∫ e(NH(z)) dm0 + O(N 2^(-m/2)).
This estimate is uniform in m and integer N, no omission of finite aliases or angle approximation. Substitute (1), proving (2). With the audited improved β_0=5.8 weighted resolvent and quadrature of phase_map_frostman §1 replace its error by O(N 5.8^(-m/2)); either suffices uniformly at m comparable to N. This explicitly resolves the phase-only pointwise Fourier-decay question stated as open in TRACE018 L3. TRACE651 already established the Leclerc nonlinearity mechanism and growing-pulse estimates for the *half-potential equilibrium*, whereas this simple but previously unrecorded application addresses the original **unweighted/Haar entire H phase**. Repository search located TRACE018/phase_map_frostman open statement and TRACE651 prior mechanism, not an already registered unweighted pointwise H decay claim. Do not present external theorem or native nonlinearity argument as our original discovery.

This combines with the independent polynomial real D theorem to settle both D and H phase means on their specified measures. The full physical spectral form factor still requires the actual complex weighted amplitudes and summed displacement interference; no uniform bound in every displacement or canonical limit comes from (2).
