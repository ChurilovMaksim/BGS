# Actual global adjoint Weyl fourth moment below N and center Kraus power purity

**Theorem (literal frozen finite Fourier map).** Let K_N=exp(iNτ Op_N(g)) (the immaterial consistent sign of τ may be reversed), τ=10^-80, and q_{v,a}=tr_N(W_v* Ad(K_N)(W_a)) in ordinary Weyl convention. For all odd N tending to infinity,

    Σ_{a,v mod N}|q_{v,a}|⁴ ≤ C_τ N^{1−d_*}

for some fixed d_*>0. The same holds for the full bare-kick map and inverse adjoint by label permutation/transposition. Consequently the ACTUAL center-relative Kraus coefficients of K_N⊗K_N satisfy

    Γ_center=Σ_d tr_N[(R_d*R_d)²] ≤ C_τ N^{-1−d_*}.

This global adjoint IPR is not the previously registered stronger individual one-/two-kick Weyl coefficient IPR; it controls all SHIFTED adjoint echo columns jointly. It is an actual new input for correlated parity short series. It is not alone the full signed trace.

## 1. Exact centered WKB and invariant rail factors

Use TRACE1027 `native_vertical_caustic_weyl_moments.md`, its centered physical Weyl eikonal, normalized HS approximation O_τ(N^-1) and invariant-line statement. In angular (q,p) coordinates, g=V(q)+a(q)cos(p−α), a(q)=.01(1+cos7q)(1−cos q)=.04 cos²(7q/2)sin²(q/2). The leading ordinary symbol is B_0(z) exp(iN S(z)), smooth bounded amplitude, analytic center action S=τg+O(τ²). The small fixed time characteristic Hamiltonian is g(z+πJξ) in angular scaled coordinates. Finite support ≤9, coefficient sum bounded, on complex strip .03 and |ξ|≤10^-4 its first two derivatives bounded by 10^5. Starting in strip .02 with ξ=0, complex characteristic displacement/ξ ≤C10^5τ; inverse endpoint map is a contraction perturbation of identity on strip .01. The action integral h−ξ·h_ξ differs from τ g(endpoint) by at most 10^10τ² on this strip (fixed absolute constants can be inflated safely). Cauchy with radius .005 through eight derivatives gives ||S/τ−g||_{C^8}<10^-46 for literal τ, and gradient far below a fixed small alias threshold. This analytic argument concerns ONLY actual fixed small time scalar eikonal, not growing-clock WKB.

At each double rail q=q0 with a=a'=0 (q0=0 or odd π/7 mod 2π), the classical/eikonal characteristic stays q=q0, ξ_p=0, ξ_q=t V'(q0) and p shifts by a constant; both S(q0,p)=τV(q0) and S_q(q0,p)=τV'(q0) are exactly independent of p (in consistent sign). This ensures exact order of vanishing:

    H(z)=(S_pp,S_qp)/τ = (x² U(x,p), x Ṽ(x,p)), x=q−q0,

with smooth analytic divided functions. Differences of U,Ṽ and their C¹ derivatives from leading g are bounded by C||S/τ−g||_{C^5} by Taylor with integral remainders (no division by a tiny x in the error). We use this actual rail invariance, not perturbation of arbitrary smooth phases.

## 2. Hessian projection has an L^p density, p<3/2

For leading g, Jacobian of H_g=(−a cos(p−α),−a' sin(p−α)) is

    J_g=a'^2 cos²(p−α)+a a'' sin²(p−α).

At a rail write a=x² A(q). Quadratic coefficient A(q0)≥.01; |A'|≤||a'''||∞/6 and |A''|≤||a''''||∞/12, elementary finite Fourier bounds (a'''≤20.48 conservative, a''''≤51). On |x|≤10^-4 both (2A+xA')² and A(2A+4xA'+x²A'') have a fixed positive lower bound. Equivalently a'^2,a a''≥c x². Exact factored H_S gives

    det DH_S=x²[(2U+xU_x)Ṽ_p−U_p(Ṽ+xṼ_x)].

C^5 eikonal comparison shows the bracket differs from the leading positive factor by tiny fixed error, hence |det DH_S|≥c x² near all rails. Away from the rail neighborhoods, a≥10^-11 by splitting |q|≤π/14 vs complement and the elementary sin/cos distance lower bounds. On any interval where a>0, (log a)''=−(49/2)sec²(7q/2)−(1/2)csc²(q/2)≤−25, so a'^2−a a''≥25 a². As J_g=(u+v)/2+(u−v)cos(2(p−α))/2 with u=a'^2,v=a a'', we have max(|∂_p J_g|,|∂²_p J_g|)≥c a²≥c 10^-22 uniformly off rails. The actual C²-Jacobian perturbation is much smaller (eikonal C^5 bound above). Uniform finite-type sublevel in p by fixed 1st/2nd derivative charts gives area{|det DH_S|≤s}≤C s^1/2 off rails and the same near rails by x². Therefore ∫ |det DH_S|^-q dz<∞ for q<1/2.

For uniform regular-fiber multiplicity and threshold interval complexity we use the elementary consequence of o-minimal uniform finiteness for restricted analytic functions on compact charts: van den Dries & Miller, *Geometric categories and o-minimal structures*, Duke Math J 84 (1996) 497–540, revised author PDF https://people.math.osu.edu/miller.1987/newg.pdf (2001 revision, Theorem 1.14 printed p4, and 4.4 printed p13); the latter uniformly bounds connected components of definable fibers, so regular-point fibers here (discrete) have uniformly finite cardinality. Same theorem controls finitely many connected intervals of threshold sets on lines. No additional stratification assertion used.

The area formula and regular-fiber bound M yield for H_S pushforward density ρ,

    ∫ρ^p ≤ M^{p−1} ∫ |det DH_S|^{1−p} <∞,   1<p<3/2.

The critical set null by sublevel, hence no singular mass. For p∈(4/3,3/2), Young convolution and Hölder give pair collision probability

    area{(z,z'): |H_S(z')−H_S(z)|≤t} ≤ C t^α,
    α=4(1−1/p)>1.

For the difference action Φ_w(z)=(S(z+w)−S(z))/τ the full Hessian sublevel is contained in this projection collision. Discrete average over BOTH z,w on any fixed half-shifted N grids obeys ≤C(t+N^-1)^α by thickening each grid cell and fixed Hessian Lipschitz bounds. This is a true joint averaged transversality at all scales, not a local Jacobian witness.

The joint 2D Hessian determinant det D² Φ_w(z) is analytic nonidentically zero: e.g. angular q=π/2,p=α,w=(0,π), a=.01,a''=.14, leading difference Hessian diag(−.28,.02), determinant−.0056; tiny actual C² error preserves nonzero. Compactness and analyticity give finite derivative order witness cover for this nonzero analytic function on the joint 4-torus (if all derivatives at a point vanished it would vanish identically); on each box one directional derivative bounded below, sublevel slicing gives area{|det H|≤ε}≤C ε^β for some β>0. Discrete mass likewise ≤C(ε+N^-1)^β.

## 3. Averaged Fourier fourth moment, with power gain

For the grid or continuum relative symbol g_w(z)=B_0(z+w)bar B_0(z) exp(iNτ Φ_w(z)), decompose by dyadic Hessian norm t. Choose finitely many integer unimodular slice directions e1,e2,e1+e2, one with |∂²_v Φ_w|≥c||Hess Φ_w||, and partition disjointly by first such direction in each shell t/2<||Hess||≤t. Restricted analytic cell decomposition gives uniformly bounded interval count for these threshold sets on each line, even with the parameters w,t and det cutoff; on the support of a fixed line shell second derivative between ct and Ct. Smooth amplitude bounded BV uniformly along intervals, and sharp interval boundaries have finite total variation. The discrete second-derivative van der Corput estimate applies along j→z+jv/N since phase second derivative ≍τ t/N (linear Fourier test contributes zero), giving normalized Fourier sup≤C_τ/(Nt)^1/2 for t≥1/N. The continuum vdC version with same bound also works; one need not sum aliases of SHARP cuts. Discrete Parseval yields shell Fourier ℓ² mass ≤C m_w(t). Average over w and use grid sublevel:

    E_w Σ_n |ĝ_{w,t}(n)|⁴ ≤ C_τ N^-1 t^{α−1}, t≥1/N.

Minkowski in mixed L⁴(w,ℓ⁴_n) and geometric dyadic sum t≤δ gives O(N^-1 δ^{α−1}); bottom t≤1/N bounded by its average mass O(N^-α). On Hess≥δ but det≤2ε use the same rank-one estimate plus joint determinant power sublevel; total ≤C N^-1 δ^-1 (ε+1/N)^β (dyadic sum geometric). Monotone smooth det cutoffs have uniformly bounded line BV by the same uniform component theorem; no δ^-K derivative loss in rank-one line estimate.

For the smooth good det≥ε part one can avoid any undocumented quantitative stationary-phase constants as follows. Compact torus, Hess bounded, min singular≥cε on support. Cover by O(ε^-2) balls radius cε, gradient of phase minus any linear Fourier frequency bi-Lipschitz lower cε on each (compare Hess at center, third derivatives uniformly bounded). Therefore measure on support with |gradient|≤σ is ≤C ε^-4 σ². Smooth gradient cutoff at σ, far integral integrate by parts three times with vector field gradient/|gradient|², giving O(C ε^-M N^-3 σ^-6) for fixed finite M; derivatives of cutoff and amplitude polynomial in ε^-1. Choose σ=N^-3/8 to get Fourier sup O(C ε^-M N^-3/4) uniformly arbitrary linear mode. Normalize τ fixed in constants. For grid good part Poisson aliases with noncentral frequencies are estimated by repeated integration by parts because ||∇S|| is tiny; ≥4 fixed derivatives give summable N^-k(1+|alias|)^-k ε^-M_k. Take ε=N^-b with b sufficiently small so negligible. Thus good IPR ≤C ε^-2M N^-3/2 by Parseval. Take δ=N^-u, ε=N^-b, with b>0 small, 0<u<bβ/2, u,b<1. The preceding three estimates have a fixed positive power margin below N^-1. Mixed L⁴ Minkowski yields

    E_w Σ_n |ĝ_w(n)|⁴ = O(N^-1−d_*)

with d_*>0 (reduce d_* below 1/4 if desired). All grids of the four possible half shifts satisfy the same constants. Discrete vdC and cell thickening avoid needing to control N-dependent alias tails of sharp small-Hessian shell cutoffs.

## 4. Exact ordinary finite Weyl echo shear and approximation error

Use ordinary centered Weyl coefficients c_v of K. First truncate to central |v|∞≤cN≪N/4, using the tiny eikonal gradient and ordinary WKB normalized HS error O(N^-1); discarded ℓ²=O(N^-1). The centered finite Weyl polynomial K_c differs in unnormalized HS by O(N^-1/2); ||K_c||F≤sqrt N+o1. Hence full matrix of Ad(K) minus K_c⊗bar K_c in the HS basis has Frobenius O(1), so its entry ℓ⁴ norm is O(1), negligible versus desired total fourth-power bound N^{1−d_*}.

For two retained labels v,v+u no wrapping; Weyl multiplication gives (up to unit scalar in a,u)

    q_{a+u,a}=Σ_v c_{v+u} bar c_v exp(2πi σ(a−u/2,v)/N)

or equivalent sign/plus orientation. Periodic inverse2 sign cancels the ordinary-to-periodic (-1)^{v1v2} cross phase, so the real half shift, not a parity-chirped smooth symbol, is the operative expression. For fixed u, a↦w=J(a−u/2)/N samples one of four half-shifted actual N² grids according to parity of u. The expression is exactly a Fourier coefficient of f(z+w)bar f(z) for truncated ordinary symbol (possible unit phase). Sum over u parity classes bounded by full mode sum on corresponding shifted grids. WKB approximation of f by B_0 e^{iNS} in normalized grid L² is O(N^-1) on ANY such grid by finite DFT orthogonality of central coefficients and nonstationary tails of the smooth approximant; sup error O(N·N^-1)=O(1). Product echo errors normalized L² O(N^-1) uniformly w, Fourier ℓ⁴≤ℓ² gives total negligible error in combined ℓ⁴. Alternatively exact mixed-column transform gives shift w=(-v_q/N,a_p/N) and full Fourier grid in remaining coordinates; do not identify the ordinary signed periodic symbol with a smooth WKB function without the convention check.

Thus §3 yields Σ_{a,v}|q_{v,a}|⁴≤C N^{1−d_*}. Bare metaplectic relabel and adjoint inverse leave matrix-entry fourth sum invariant. Finally exact center-relative E_a(I) coefficient at c is q_{a+c,a} overline(q_{a−c,a}) (bare label reindex). Fourier Parseval gives

    Γ_center = N^-2 Σ_a ||E_a(I)||²_{2,N}
       ≤N^-2 Σ_{a,v}|q_{v,a}|⁴ ≤C N^-1−d_*,

using Cauchy in c and symmetry. Same for E_a* on I. This is the needed actual endpoint purity with power margin, not an independence approximation.

Independent reconciliation analytic PASS on density, rails, joint finite-type power, exact shear conventions, grid-vdC and error propagation; prior WKB phase from TRACE1027. Two workers independently derived the central density and power argument. Finite 240 direct half-grid ordinary matrix/shear checks (max error 3.09e−14), additional exact symbolic derivative and grid tests reported. Classical source for uniform components directly checked (vdD–Miller 2001 revision Theorems 1.14/4.4); this explicit new external application should be registered on promotion. No full sharp Half or J₂ conclusion; the actual correlated parity-sector theorem uses this and the separate relative-character polynomial envelope.
