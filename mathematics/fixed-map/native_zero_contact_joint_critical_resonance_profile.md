# Exact zero-contact resonance representation of the complete critical gap profile

**Stable claim:** BGS-TRACE-1183

**Scope.** Original literal U_N on N=41^n, its exact split arithmetic coordinate basis. Let Q=Ad(U_N) on the N²-dimensional matrix Hilbert space, remove its normalized scalar invariant, and let P be the centered equality projection onto the diagonal coordinate algebra of that split basis, rank r=N−1. On the complement define the actual zero-equality compression C_N=(I-P)Q(I-P), with ordinary dimension N²−N. Its m-th trace is the genuine signed zero-contact path-pair sum at one prescribed temporal alignment, not a weak cut of the physical U. We derive the exact critical gap-profile law in terms of the joint angular and radial empirical measure of the eigenvalues of this actual compression, on the sharp H/N² scale. This is distinct from TRACE-1073, which studies the Ward bulk survival density of physical U weak-cut apertures at 1/N. It does not evaluate the native critical mass or canonical Heisenberg V_N.

Let H∼log N and L=N²/H be the previously fixed critical profile parameters (TRACE-113 and complete critical-clock profile), and write δ_N=1/L=H/N² in circle **turns**, not radians. All resonance eigenvalues below include algebraic multiplicity. Unit-circle eigenvalues of C are allowed in the proof; zero eigenvalues use uniform Poisson measure and may have arbitrary angular center for the joint measure (their scaled radial depth L escapes).

## 1. Exact rank spectral-shift discrepancy (actual zero-contact compression)

Let Q_0=Q restricted to the scalar-free space, D=N²−1, and R(z)=P(I-zQ_0)^−1P on ran P. By the standard exact Schur determinant relation of TRACE-1123,
  ℒ(z)=log det R(z)=log det(I-z C_N)−log det(I-zQ_0),  |z|<1,
with the branch ℒ(0)=0 and |Im ℒ(z)|≤π r/2 because Re R>I/2. No matrix normality is used for R or C. Define the circular measure μ_Q of the D eigenangles of Q_0 (angles here negated to match the pole locations), and μ_C as the sum over C_N roots of their harmonic measures on the circle: a root ρ e^{−2π i a} contributes P_ρ(t−a) dt, P_ρ(s)=(1−ρ²)/(1+ρ²−2ρ cos 2πs); for ρ=1 it contributes δ_a, for ρ=0 Lebesgue measure. Total masses D and D−r.

For 0<b<1, differentiating the imaginary logdet along z=b e^{iθ}, θ radians, gives exactly
 d_θ Im ℒ(be^{iθ}) =
  (Σ_Q P_b(θ+arg λ)−Σ_C P_(b|λ|)(θ+arg λ)−r)/2 ,
where the kernels on this line are viewed as angular densities of integral 2π. Indeed d_θ arg(1-bλ e^{iθ})=(1−P_(b|λ|)(θ+arg λ))/2. Thus for every smooth circular test g (turn coordinates t=θ/(2π)), integrate by parts and let b↑1 in the Poisson measures, to obtain
 |∫ g d(μ_Q−μ_C)| ≤ r∫|g(t)|dt + (r/2) TV(g).             (1)
This follows directly from |Im ℒ|≤πr/2 uniformly; no boundary smoothness or density of C roots assumed. In particular, for any open arc J of turn length |J|,
 |μ_Q(J)−μ_C(J)|≤ r|J|+r .
Use bounded monotone smooth indicator approximants for positive measures; closed arcs similarly from above. Add the omitted scalar Q eigenvalue at zero (mass one) if using the full ordered gap measure. The additional error for any test is ≤||g||∞. For compactly supported continuous scaled tests, the same convergence conclusions below follow by smooth approximation and the uniform local positive mass bounds; it suffices first to use smooth g of fixed BV.

The actual full Q eigenvalues are e^{2πi(x_j−x_k)/N}, x_j the unfolded eigenangles. Reflection of signs does not change this measure (ordered differences). Thus
 η_N = (H/N²) (t→L t)_*(μ_Q+δ_0) ,   with t centered in [-1/2,1/2).
Let ζ_N=(H/N²)(t→L t)_*μ_C. By (1), tests f supported in any fixed compact real interval have
 ∫ f d(η_N−ζ_N)→0
first for smooth f (take g(t)=f(Lt), TV fixed, discrepancy O(H/N)), then continuous f by local mass bounds. In fact the rescaled arc discrepancy at every interval is O(H/N) uniformly. From TRACE-113's uniform unfolded gap cap, for every fixed D_0>0,
 sup_c μ_Q({dist_T(t,c)≤D_0/N}) ≤ (1+o_{D_0}(1)) N²/H.
By (1) the identical upper bound holds for μ_C, uniformly c, because r~N≪ N²/H. This transferred local cap is crucial to obtain the **sharp** scale in the next section.

## 2. Sharp radial and angular tail truncation

For a C eigenvalue denote h=1−|λ| and a=dist_T(center,0)∈[0,1/2] (center=−arg λ/(2π)); let d=h+a. Fix critical test arc I_R={|t|≤Rδ_N}, R>0. We prove, uniformly for A≥2R fixed and N→∞,
 (H/N²) Σ_(C roots with h+a>Aδ_N) μ_λ(I_R) ≤ C_R/A + o(1).          (2)
The constants may depend on R but not N,A (for each A fixed in the eventual N condition). At λ=0 use uniform measure; endpoints ρ=1 are atoms.

Divide roots into d≤1/N and d>1/N. If d≤1/N, every root has a fixed positive fraction of its harmonic mass in centered J={|t|≤2/N}: for h>0 the arc of radius h centered at its angle lies inside J, and since |λ|≥1−1/N≥1/2 its Poisson mass there is at least 2/(1+4π²) (use 1−ρ²≥h and denominator ≤h²+4π²t²). If h=0 its atom is inside J. Hence their number ≤ C μ_C(J) ≤ C N²/H by the transferred cap. For any such root with d>Aδ_N, and t∈I_R,
 h+dist_T(t,center)≥d−Rδ_N≥d/2.
For ρ≥1/2 and h>0 the elementary kernel bound P_ρ(s)≤C/(h+dist_T(s,0)) gives μ_λ(I_R)≤C Rδ_N/d≤C R/A. This follows from 1−ρ²≤2h and denominator ≥h²+8 dist². For h=0 the center lies outside I_R and its atom contributes zero. Multiplying by the just established local root-count cap yields the near-group contribution C_R/A.

For d>1/N take J_0={|t|≤1/(4N)}, containing I_R for large N. For any t∈J_0, h+dist_T(t,center) lies between 3d/4 and 5d/4. If 1/2≤ρ<1 the Poisson density is comparable, with absolute constants, to h/(h+dist_T(t,center))² throughout J_0, so its supremum and infimum there are within a fixed multiplicative constant. If ρ<1/2 its density is between 1/3 and 3, still uniform. If ρ=1 its center outside J_0 gives zero on both arcs. Therefore each far root satisfies
 μ_λ(I_R) ≤ C (|I_R|/|J_0|) μ_λ(J_0) ≤ C_R (H/N) μ_λ(J_0).
Sum and apply the local μ_C cap on J_0 (contained in fixed radius1/N). After multiplying H/N² this is O_R(H/N)=o(1). This proves (2).

The local cap improves the naive far-root bound from H²/N² to the correct sharper depth-and-angle H/N². No radial decay of the actual compression is assumed. In particular arbitrarily broad or far resonances cannot hide critical mass by accumulating their small tails over all N² roots.

## 3. Compact joint resonance measure and exact Cauchy mixture representation

For each root let a_λ be its signed centered harmonic center. Define the positive joint measure on R×[0,∞)
 ξ_N = (H/N²) Σ_{λ∈σ(C_N)} δ_{(L a_λ, L(1−|λ|))}.             (3)
Its total mass can diverge like H, but every compact subset has mass ≤1+o(1). Indeed for any fixed A, roots with |L a_λ|+Lh≤A put 1−O_A(H/N) of their harmonic mass in the centered arc J={|t|≤1/N}: the center distance is ≤Aδ_N≪1/N, and the Poisson mass outside a radius comparable to1/N about the center is O(hN)=O_A(H/N) by integrating h/(h²+t²); h=0 contributes exactly its atom inside. The transferred μ_C cap on J then bounds their compact count by (1+o)N²/H. Thus diagonal vague compactness gives along any subsequence a further subsequence ξ_N⇢ξ, a positive subprobability on R×[0,∞). Compact-supported nonnegative tests bounded by 1 have integral ≤1; exhaustion gives total mass≤1.

For scaled parameters (a,h) in a fixed compact subset, the associated rescaled harmonic measure in u=L t converges to the Cauchy probability kernel centered at a with scale h/(2π):
 κ_{a,h}(du) = [2h/(h²+4π²(u−a)²)] du   if h>0,
 κ_{a,0}=δ_a.                                                   (4)
This is the direct Poisson formula: for ρ=1−h/L the scaled density is (1/L)P_ρ((u−a)/L), tending to the displayed density for h>0. The convergence against each fixed compact continuous test is uniform over compact parameters including h=0. For h away from zero use uniform convergence on bounded u. Near h=0, for scaled circular distance |u−a|>ε the tail is O(h/ε) uniformly for large L, from the Poisson estimate h/(h²+u²) after scaling and the lower bound sinπs≥2|s| on centered circle distances; then use uniform continuity of the test. This also covers unit-circle atoms and the identifications on the growing ±L/2 seam, far away from compact a.

Let f∈C_c(R) supported in I_R scaled. Restrict (3) with a continuous compact cutoff χ_A(a,h)=1 when |a|+h≤A. On that compact the uniform Poisson convergence and weak convergence of ξ_N give the limit of the corresponding harmonic test as ∫ χ_A(a,h) κ_{a,h}(f)dξ. The remainder from roots outside the compact is bounded by ||f||∞(C_R/A+o(1)) by (2). Since ξ is a finite positive measure, dominated convergence as A→∞ proves along the chosen subsequence
 ζ_N ⇢ η,       η(du)=∫ κ_{a,h}(du) dξ(a,h).                   (5)
By §1 this is EXACTLY the same subsequential η as the critical gap profile of the full native U (refined subsequence if needed). Fubini gives η(R)=ξ(R×[0,∞)) ≤1. Thus the entire mass budget, not only individual interval tests, transfers. Reflection is immaterial for the Q gap profile; the sign of centers in (3) agrees with (1). The zero-equality compression is real on the Hermitian traceless representation, so conjugate roots are paired as well, although (5) would still be valid without using that.

In particular the earlier complete critical clock Fourier profile is
 F(t)=∫ cos(2πtu)dη(u)= ∫ e^{-h |t|} cos(2π t a) dξ(a,h).         (6)
The first equality uses the even ordered-gap measure; the second is the Fourier transform of the Cauchy probability (4), including the delta at h=0. The existing nonnegative profile bounds 0≤F≤1 remain; here we have an actual resonance interpretation with damping parameter h. A limit with all ξ on h>0 gives an absolutely continuous Cauchy mixture, while h=0 may support singular gap measures; no prior regularity of ξ is assumed.

Equivalently the native critical near-gap mass vanishes along the entire dimension tower if and only if for every fixed A>0
  # {λ∈σ(C_N): L(|a_λ|+1−|λ|)≤A} = o(N²/H).                  (7)
If all those counts are negligible, every vaguely convergent ξ is zero by compact tests, hence every η zero. Conversely a non-negligible compact count subsequence, after taking a continuous bump equal one there and a vague further limit, gives nonzero ξ and hence nonzero η by (5). More quantitatively if some limit η has mass ≥γ>0, then for some fixed R and A depending on that limit, at least c γ N²/H actual zero-contact roots must have both angular distance (in turns) and radial depth O(H/N²) along the subsequence. Indeed take positive compact f≤1 with η(f)≥γ/2, remove at most γ/4 by (2) for sufficiently large fixed A, and each of the remaining roots contributes at most unit harmonic mass. This is a **necessary actual resonant concentration** for the nonzero critical profile, not a bound excluding it.

No decay/radial gap for C has been proved here. Even very shallow resonances of this exact zero-contact compression may exist. In particular (5) does not determine η mass or the critical signed profile, and the canonical m~N limit remains open. The mathematical gain is a sharp joint angular-radial representation and count equivalence for the actual zero-contact compression, obtained without unmeasured long-time stochastic replacement or prior weak-cut survival estimates.
