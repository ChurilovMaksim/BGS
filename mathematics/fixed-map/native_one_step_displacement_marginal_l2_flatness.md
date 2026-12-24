# Actual one-step relative L² flatness of the complete split displacement marginal

**Stable claim:** BGS-TRACE-1196

Literal native U_N, N=41^n, τ=10^−80, actual split basis. Write D_{N,s}=N^−1Σ_x |(U'_N)_{x,x−s}|², Σ_s D_s=1. Then for some c>0 (nonexplicit) and C<∞ independent N,
    N Σ_s (D_{N,s}−1/N)² ≤ C N^−c.                         (1)
This is relative L² flatness of the full displacement profile, stronger than max block norm o(1) or local one-step individual transition bounds. Immediate randomized-character statement: Σ_{a≠0}|tr_N((Z^a)^* U'_N Z^a U_N'^*)|² = O(N^−c), total across all N−1 nonzero split modulations, not merely decay of each. One step only; no full canonical sign or O(1) S₂ claim. Uses audited original mixed one-step WKB and every-shift chord regularity.

## 1. Exact diagonal matching and alias convention

Set Q=Ad U_N. In split coordinates Z^a is multiplication by e_N(ax). Up to a scalar each is ordinary native Weyl W_u for u in the affine zero line P_0 of TRACE1181. Centered lifts u of nonzero a form N−1 distinct integer points of mutual Euclidean separation ≥c_0√N, and |u|≥c_0√N, by exact arithmetic reduced-lattice property. With v=u/N, exact Parseval uses
    χ(a)=〈Z^a,Q Z^a〉_{2,N}=tr_N((Z^a)^* U_N' Z^a U_N'^*)
        =Σ_s e_N(−as) D_s,
where the sign can be reversed by convention; χ(0)=1. Thus (1) equivalent to Σ_{a≠0}|χ(a)|²=O(N^−c).

Use the audited one-step symbol expansion (all-fixed-power split mixing §3 formula (2), TRACE1188 §1), uniformly over all centered v in fixed compact box:
  Q W_{Nv}=Op_N(e^{iN φ(v,z)} a_N(v,z))+R_{N,v},
  φ(v,z)=2π (Cv)·z+T(Cv,z), ||R_{N,v}||_{2,N}=O_K(N^−K).
C is the physical bare covector map, hyperbolic with C−I invertible. T periodic in z, real analytic with uniform fixed derivatives over fixed compact lift box, T(0,z)=0; all fixed derivatives of T in v,z are O(τ) at the literal tiny fixed τ (one-step short Hamiltonian flow/mixed action). In particular
   ||D_vD_z T(Cv,z)|| ≤ ε_* < π σ_min(C−I)                (2)
uniformly on convex enlarged centered box and all z; verify numerical literal derivative margin from short-stage estimates or ordinary compact analytic flow perturbation bounds, see §4. No growing-time graph asserted.

The diagonal entry 〈W_{Nv},QW_{Nv}〉 is a sum of ordinary torus Fourier alias integrals
 I_{N,u,ℓ}=σ_{u,ℓ} ∫_{T²} a_N(v,z) exp(iN[φ(v,z)−2π(v+ℓ)·z]) dz
plus O_K(N^−K), where |σ_{u,ℓ}|=1 includes exact parity aliases of §3 formula (3). All phases exponentials periodic for actual u integers; smooth torus partitions may alternatively be used chartwise. Alias signs independent of z. Only a fixed finite set of ℓ needs retention: outside a fixed box, phase z-gradient magnitude ≥c|ℓ|, derivatives uniformly bounded after scaling |ℓ|, so arbitrarily repeated integration by parts bounds tails O_M(N^−M) uniformly u. WKB remainder (and alias tails) contributes o(N^−A) to the total squared ℓ² sum for any desired fixed A by sufficient expansion order.

## 2. Uniform near-stationary volumes with polynomial cutoff

For a retained fixed ℓ define
     G_ℓ(v,z)=[D_z φ(v,z)−2π(v+ℓ)]/|v|, v≠0.
When ℓ=0 this extends to a compact real analytic family at radial boundary v=0 by analytic divided differences, since φ(0,z) is constant and D_zφ(0,z)=0. At nonzero v, D_zφ is the outgoing chord as a function of outgoing mixed center, obtained from the exact classical doubled graph. For every v≠0 its Jacobian in z is not identically zero: audited every-shift chord regularity and one-step invertible center change (TRACE1181/1188). For radial limit v→0 this remains true by the directional chord theorem. Consequently at no parameter is the vector G_0(v,⋅) identically zero; the same for any ℓ on |v|≥const. For ℓ≠0 and |v| sufficiently small, |D_zφ|=O(|v|) gives |G_ℓ|≫1, so there is no near-stationary region there.

Uniform sublevel bound for retained finite aliases:
  |{z: |G_ℓ(v,z)|≤2δ}| ≤C δ^γ, 0<δ<1, v≠0.            (3)
Proof is elementary analytic compact finite type (as TRACE1188): at any parameter/base point some z derivative, possibly order zero, of a component of G is nonzero; otherwise analytic identity in z contradicts nontriviality. Compactness gives finite derivative order and positive lower margins, choose a finite set of directional derivatives by polarization. Uniform derivative bounds and finite cover ensure a fixed nonzero derivative on each patch. One-dimensional divided-difference sublevel estimate along the direction (order k gives O(δ^{1/k})), transverse integration and finite sum prove (3). Restrict ℓ≠0 to compact |v|≥v0, since small v has empty sublevel. For smooth cutoff b_δ(v,z)=β(|G_ℓ(v,z)|²/δ²) with β=1 on [0,1], 0 above 4, all fixed spatial derivatives of b_δ bounded by powers of δ^−1; on small v ℓ≠0 cutoff identically zero. No parameter derivatives of the cutoff are required.

Split I_{N,u,ℓ} into near term ∫ f_{N,u,ℓ} and off term, where
 f_{N,u,ℓ}(z)=σ_{u,ℓ} b_δ(v,z) a_N(v,z) exp(iN[φ(v,z)−2π(v+ℓ)·z]).
By (3), ||f_{N,u,ℓ}||²_{L²}≤C δ^γ. Off support gradient of normalized phase is ≥δ. Integrate by parts repeatedly using phase gradient vector divided by squared gradient, with large parameter Λ=N|v|=|u|≥c_0√N. Spatial derivative bounds of normalized phase are uniform for ℓ=0 to radial boundary; for ℓ≠0 small v the gradient of phase itself bounded below independently v and use parameter N instead. Thus uniformly
 |I_off|≤C_M δ^−C_M N^−M/2.                              (4)

## 3. Bessel across all nonzero arithmetic modulation labels

For two distinct u,u', put Φ(v,z)=φ(v,z)−2π(v+ℓ)·z. Same alias ℓ cancels in their z-gradient difference. From (2) and mean-value integration along segment between v,v',
 |D_zΦ(v',z)−D_zΦ(v,z)| ≥ π σ_min(C−I)|v'−v|,
and all higher z derivatives of the difference bounded by C_r |v'−v|. Thus spatially the phase of 〈f_{N,u,ℓ},f_{N,u',ℓ}〉 has everywhere nonstationary gradient at scale N|v'−v|=|u'−u|≥c_0√N. Ordinary nonstationary integration by parts gives
  |〈f_u,f_{u'}〉|≤C_M δ^−C_M |u−u'|^−M
              ≤C'_M δ^−C_M N^−M/2.                      (5)
No dynamical irreducibility, random phases, or regular stationary Hessian estimates needed for this Gram step. The endpoint parity phases are constants in z, harmless. Whole torus integration by parts legitimate because exponential and cutoff amplitudes periodic; alternatively finite smooth coordinate partition, each pair estimate with cutoff derivatives, same result.

There are at most N−1 columns. Schur plus diagonal (3) gives Gram op norm ≤C δ^γ+C_M δ^−C_M N^{1−M/2}. Bessel of this family against constant function 1 of L² norm1 yields
 Σ_{a≠0}|∫ f_{N,u(a),ℓ}|² ≤C δ^γ+C_M δ^−C_M N^{1−M/2}. (6)
The squared ℓ² contribution of all off integrals in (4) is at most C_M δ^−2C_M N^{1−M}. Choose fixed M large, then δ=N^−ε with ε sufficiently small relative to fixed powers in (4)–(6). The first term decays as N^−εγ, the remaining terms as positive inverse powers. Sum the finitely many aliases by Cauchy, add negligible WKB remainder, proving Σ_{a≠0}|χ(a)|²=O(N^−c), hence (1). This exact improvement depends crucially on matching identical physical input/output labels and the invertible C−I; arbitrary affine blocks require larger Gram/Frobenius estimates and this assertion does not follow from only individual entry smallness.

## 4. Verify short-stage mixed derivative and scope

For fixed real centered covectors, one-step kick mixed graph is a Hamiltonian flow on doubled coordinates with analytic generator from ordinary midpoint difference g(z+J_s v/2)−g(z−J_s v/2). At τ=0 its mixed phase exactly 2π(Cv)·z. The established native short-stage analytic bounds for g (finite Fourier support |u|_∞≤9, ||A||≤2, literal τ=10^−80) give elementary uniform first/second flow derivative perturbation O(τ) on a fixed enlarged bounded v box: real torus derivatives of g through e.g. order 4 bounded by a fixed finite number from Fourier degree and coefficient sum; Gronwall for derivative ODE gives ≤Cτ exp(Cτ) with C no larger than ordinary finite Fourier polynomial bound (e.g. 10^20 ample). Invertibility of center derivative around bare map then gives mixed derivative difference O(C τ) by implicit differentiation, still far below σ_min(C−I); C is fixed 2×2 Pell matrix (integer entries of magnitude at most4). To express via phase derivative, outgoing chord W(z_in,v)=Cv+O(τ) with D_v W=C+O(τ), D_{z_in}W=O(τ); outgoing center Z similarly bare linear map plus O(τ) with D_{z_in}Z uniformly invertible. Holding outgoing z=Z fixed, implicit D_v z_in bounded, so D_v W|_{Z}=C+O(τ). Since D_zφ=2πW, (2) follows. No unknown tiny coupling threshold inferred merely from continuity.

For a fixed other linear matching w=Bv+b with C−B invertible and same uniform short-stage gap, same Gram reasoning if input representatives separated ≥c√N and w representatives chosen as Bv+b with bounded lifts (unit modular aliases absorbed), and if stationary-gradient family nontrivial at every parameter including radial limits. This is a portability observation, not asserted for arbitrary B_N or growing clocks. The relative L² claim concerns the native U one step; earlier all-time coset diffusion gives only qualitative small maximum after scalar subtraction and does not imply uniform L² at scale 1/N.

Actual collision edge consequence: for L_{m,1}=N^−1Σ_a|Tr(Z^a U' (Z^a)^* U'^{m−1})|², exact Parseval and Cauchy in displacement give
 L_{m,1}/N² ≤ Σ_s D_{N,s}(U') D_{N,−s}(U'^{m−1})
            ≤1/N + O(N^{−(1+c)/2}) ||D_N(U'^{m−1})−1/N||_2.
Uniform all m. For B=U'^{m−1}, exact scalar removal gives D_N(B)=|q_{m−1}|²δ_0+e_B, with e_B nonnegative and ||e_B||₂≤√δ_N(1−|q_{m−1}|²), where δ_N→0 comes from the affine commutant compression. Thus ||D_N(B)−1/N||₂≤|q_{m−1}|²+√δ_N+N^−1/2 (or simply ≤1). It need not tend to zero uniformly without control of scalar q. This is stronger than earlier log-rate normalized edge bound but still not order-one unnormalized S₂ and does not control bulk h~N. Main theorem is the exact full one-step displacement L² flatness and all-modulation trace suppression (1), not a full BGS estimate.
