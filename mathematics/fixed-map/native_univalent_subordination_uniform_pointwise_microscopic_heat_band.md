# Univalent subordination gives an unconditional dimension-free POINTWISE microscopic heat trace-energy bound

For an arbitrary deterministic N×N unitary U, with any multiplicities, use the actual circular Dyson heat V_s=B_{4π²s/N}U, normalized E B_t=e^{-t/2}I. The literal fixed native odd family is an admissible starting spectrum. Fix 0<s₀≤s≤s₁<∞ and a compact clock band [u₀,u₁]⊂(0,∞). We prove

 sup_{N,U,s∈[s₀,s₁]} N^-2 Σ_{u₀≤p/N≤u₁} E|Tr V_s^p|² < ∞.             (1)

This strengthens the preceding unconditional O(log² N) pointwise bound (`native_microscopic_heat_positive_band_transport_radial_holder.md`) to a dimension-free constant, without a time average, an unheated Poisson variance cap, or any count UI. It is an actual upper bound on the physical compact band, NOT the CUE value, weak Sine₂, or original J₂. The classical univalent subordination construction and Lagrange inversion are used as exact tools; no priority claim is made for those ingredients.

## 1. Exact genuine coefficient as a moving subordination coefficient

Let D(z)=det(I−zU), a_N=[z^N]D, and B_a(z)=overline(a_N)e^{-a}D(e^{a/N}z)/D(e^{-a/N}z)=Σ_{p≥0}β_p(a)z^p be the genuine ordinary finite Blaschke with positive radial parameter a. Put k=2π²s and a_p=k p/N. The separately established exact heated-character grouping gives at every p≥1

 E|Tr V_s^p|² = |β_p(a_p)|²/[4sinh²(a_p/N)] + N∫min(p/N,v) μ_{N,a_p}(dv), (2)

where μ_{N,a}=Σ|β_j(a)|²δ_{j/N} has mass and mean one. The second term is at most N min(p/N,1). It suffices to bound the moving diagonal Σ_{p in band}|β_p(a_p)|² uniformly.

Choose a fixed A>k u₁ (uniformly for s in the given compact interval, or choose A=k(u₁+1) for each s). For any complex h with Re h>0 define the normalized analytic Herglotz

 H_h(z)=N^-1 Σ_{λ∈spec U}(1+e^{-h/N}zλ)/(1−e^{-h/N}zλ), |z|<1.

Its real part is positive and H_h(0)=1, even for complex h because |e^{-h/N}|<1. For complex a with |Re a|<A set

 C_a(z)= (1/2)∫_{−1}^1 H_{A+a v}(z) dv.

It is jointly holomorphic in (a,z), has positive real part, and C_a(0)=1. Expanding D logarithms in the disk (all arguments interior for real 0<a<A) gives exactly

 B_a(e^{-A/N}z)=overline(a_N) exp[−a C_a(z)].                         (3)

Indeed log ratio =−Σ_{m≥1} p_m(U)e^{-Am/N} z^m (e^{am/N}−e^{-am/N})/m, and the averaged Herglotz has coefficients (2/N)p_m e^{-Am/N} sinh(am/N)/(am/N); its constant term is 1. Both sides of (3) have the same normalized determinant phase. Define for every p≥1 and complex a in the strip

 b_p(a)=[z^p] exp[−(kp/N) C_a(z)].                                    (4)

Then exactly |β_p(a_p)|=e^{A p/N}|b_p(a_p)| whenever p/N is in the band.

## 2. A dimension-free weighted coefficient bound for EVERY Herglotz source

Let C be any analytic function on the unit disk with Re C>0 and C(0)=1. Set F(z)=exp[−k C(z)/N]. For each |w|<1 the equation ψ(w)=w F(ψ(w)) has a unique solution in the disk: on any radius |w|<r<1, |wF(z)|<r=|z|, and Rouché gives exactly one zero, counting multiplicity; every solution is inside |w| because |F|<1. The zero is simple and the analytic implicit function theorem gives a holomorphic ψ everywhere. It is an injective self-map, since w=ψ(w)/F(ψ(w)), and ψ(0)=0, ψ'(0)=e^{-k/N}. Define φ(w)=ψ(w)/w with the nonzero value e^{-k/N} at zero. It is a nowhere-zero holomorphic function.

Carathéodory's elementary bound for normalized Herglotz functions, Re C(z)≤(1+|z|)/(1−|z|), follows by applying Schwarz's lemma to (C−1)/(C+1). At z=ψ(w), set x=Re C(ψ(w))>0. The defining equation gives |ψ(w)|≤e^{-kx/N}; thus

 x ≤ coth(kx/(2N)) ≤ 1+2N/(kx), hence x≤1+sqrt(2N/k).

The middle inequality is coth(t)=1+2/(e^{2t}−1)≤1+1/t. Consequently |φ(w)|=e^{-kx/N}≥e^{-k/N−sqrt(2k/N)}, which has a positive lower bound depending only on the fixed upper k bound, all N≥1.

The injective analytic self-map ψ satisfies the exact area inequality ∫_D |ψ'|² dA/π=area(ψ(D))/π≤1, by the change-of-variable Jacobian |ψ'|². If ψ=Σ_{j≥1}ψ_j w^j, Parseval and radial integration yield Σ j|ψ_j|²≤1. Since |ψ_1|²=e^{-2k/N}, the Dirichlet seminorm of φ is bounded by Σ_{j≥2}(j−1)|ψ_j|²≤1−e^{-2k/N}≤2k/N. For L=log φ, choose the analytic log −k C(ψ)/N (as given by the defining equation). Then L'=φ'/φ; the uniform lower bound on |φ| proves

 Σ_{p≥1} p |[w^p] L|² = ∫_D|L'|²dA/π ≤ C_k/N,                       (5)

uniformly over every C above. All area/Dirichlet identities follow first at subdisks and then by nonnegative monotone integration. Constants are uniform for k in compact positive intervals.

Classical Lagrange–Bürmann inversion at the simple root ψ(0)=0 gives, for p≥1,

 [w^p]log φ = (1/p)[z^{p−1}] (log F)' F^p
            = (1/p²)[z^{p−1}](F^p)'=(1/p)[z^p]F^p.

The local power-series identity is exact, extending to these disk-analytic functions by uniqueness of Taylor coefficients; the derivative calculation fixes all p factors. Equivalently a small contour change w=z/F(z) proves the same formula. Thus (5) yields the important uniform bound

 Σ_{p≥1} |[z^p] exp[−kp C(z)/N]|²/p ≤ C_k/N.                         (6)

This is not a fixed-height Parseval bound: the exponential already has the actual p-dependent height kp/N.

## 3. Moving the Herglotz shape with p without any logarithmic loss

Apply (6) to C_a for EVERY complex a in its strip. In particular for the finite index band I={p:u₀≤p/N≤u₁},

 Σ_{p∈I}|b_p(a)|² ≤ u₁ C_k.                                          (7)

The finite vector b_I(a) is holomorphic on |Re a|<A (coefficients of the holomorphic integrand (4)). Cauchy's formula in this finite-dimensional Hilbert space, with any fixed radius less than A−ku₁, implies sup_{real a∈[ku₀,ku₁]}||∂_a b_I(a)||₂≤C_{k,u₁,A}. There is no dimension factor: bound the entire vector norm in the Cauchy integral by (7), not each derivative separately. For any choices a_p∈[ku₀,ku₁], the componentwise fundamental theorem gives exactly

 Σ_{p∈I}|b_p(a_p)|² ≤2||b_I(ku₀)||₂²+2(ku₁−ku₀)∫_{ku₀}^{ku₁}||∂_a b_I(a)||₂²da ≤ C_{k,u₀,u₁,A}.

Specifically apply this to the actual a_p=kp/N. Recover β_p via (3),(4) with e^{A p/N}≤e^{A u₁}. We obtain the desired uniform diagonal cap. Inserting N²sinh²(a_p/N)≥a_p²≥(ku₀)² into (2) and summing its bounded reference term proves (1). All steps are uniform in k over [2π²s₀,2π²s₁] by choosing A and its positive margin once. The result holds also for random initial spectra after conditioning.

A useful low-clock refinement: for bands [u,2u] with 0<u≤1 take A=4ku, and a∈[ku,2ku]. The holomorphic strip margin is at least ku. Estimate (7) is O_k(u), derivative norm O_k(u^{-1/2}), interval length ku, and the fundamental theorem bound O_k(u); recovery factor e^{A·2u}≤e^{8k} is harmless. Hence the energy on the band is bounded by C_{s₀,s₁}(u²+1/u), uniformly N (empty bands omitted; for nonempty bands #I/N≤3u). This does NOT sum for an unweighted Poisson pulse near zero. We make no noncompact high-clock claim from this contour estimate, whose recovery exponent grows like u² at large u.

## Scope and evidence

The new mechanism avoids the real-origin Hilbert-transform transport folds by exact univalent complex subordination; a naive real transport map θ↦θ+(k/N)Im H_A(e^{iθ}) need not be monotone (an initial repeated spectrum gives explicit negative derivatives away from its cluster). The proof retains the actual moving radial source C_a, not a frozen approximation, by holomorphic vector Cauchy estimates. It uses no randomization of initial eigenphases, no trace moment assumption, and no claim that a general spectrum has the CUE compact-band value. The original signed canonical J₂ remains open. Finite tests/Lean kernels certify algebraic and numerical ingredients only; the complex analytic proof is supplied above.
