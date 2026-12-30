# Positive radial regularity and compact-band time transport of the actual microscopic Dyson trace energy

## Scope and input

Let U be any N-dimensional unitary, including repeated eigenvalues, and let V_s=B_{4π²s/N}U be circular unitary heat, normalized E B_t=e^{-t/2}I. The literal fixed native odd family is an admissible initial U without changing its pin. Put c=2π², u_p=p/N, D(z)=det(I−zU), r=e^{-a/N}, and choose the genuine Blaschke B_a(z)=overline([z^N]D) r^N D(z/r)/D(rz)=Σ_{k≥0}β_k(a)z^k with the same determinant phase for all positive a. Write μ_{N,a}=Σ_k|β_k(a)|²δ_{k/N}. Parseval gives mass one and winding gives mean one. The exact already established full heated lower/upper character grouping, in `positive_blaschke_moving_diagonal_time_average_and_radial_flux.md` equations (1)–(3), gives at every positive s and p≥1 (a_p=c s u_p)

 E|Tr V_s^p|² = |β_p(a_p)|²/[4 sinh²(a_p/N)] + N∫min(u_p,v) μ_{N,a_p}(dv).                         (1)

Indeed its second term is p−Σ_{k<p}(p−k)|β_k|². The finite identity applies to each single p by the arbitrary compact weight version of that grouping. No trace moment estimate is assumed. The second term is between zero and N min(u_p,1) by mass/mean one. Below we prove genuinely unconditional improved bounds on the FIRST term, not just its fixed-height Parseval mass. For w≥0 write V_{N,w}(s)=N^-2Σ_{p≥1}w(u_p)E|Tr V_s^p|².

## 1. Uniform radial H² modulus from an elementary Herglotz estimate

For a>0 let H_a(z)=(1/N)Σ_j (1+r z u_j)/(1−r z u_j), where u_j are the unit eigenvalues. It has positive real part on the disk, continuous on its closed boundary, and H_a(0)=1. Self-inversivity or the ordinary phase derivative gives, on |z|=1,

 ∂_a log B_a(z)=−i Im H_a(z).                                         (2)

This means B'_a/B_a, independent of logarithm choice. For example, putting A(w)=wD'(w)/D(w), self-inversion yields A(z/r)=N−overline(A(rz)), and B'_a/B_a=[A(rz)−overline(A(rz))]/N=−i Im H_a. If 0<a<b, δ=b−a, write H=δ^-1∫_a^b H_h dh. Then H again has positive real part and H(0)=1, and B_b/B_a=exp(−iδ Im H) on the boundary. All derivatives and integrals are legitimate on compact positive a intervals (for fixed N all denominators have zeros outside the closed disk).

For any such H and T>0, the analytic function H/(H+T) has nonnegative real part. On the boundary event |H|≥T,

 Re[H/(H+T)]=(|H|²+T Re H)/|H+T|²≥|H|²/(|H|+T)²≥1/4.

Its real-part boundary mean is its value at zero, 1/(1+T). Thus normalized boundary measure of {|H|≥T} is at most 4/(1+T). Layer cake and |e^{ix}−1|²≤min(4,x²) show

 ||B_b−B_a||_{H²}² ≤ E min(4,δ²|H|²) ≤ 4δ∫_0^4 t^-1/2 dt =16δ.         (3)

This estimate is dimension-, spectrum- and height-uniform (positive heights only). Parseval is the exact equivalent ℓ² estimate on β vectors. In particular for every index set J and a,b>0,

 Σ_{p∈J}|β_p(a)|² ≤ 2Σ_{p∈J}|β_p(b)|²+32|a−b|.                        (4)

The constant phase in B_a must be common across heights; the specified normalization ensures that.

## 2. Unconditional pointwise compact clock band bound

Fix 0<s₀≤s≤s₁<∞ and a clock band r≤p/N≤2r, r>0 (here r denotes the clock-band scale, not the Blaschke radius in §1). Let I be its n positive integer indices, assumed nonempty; n≤Nr+2 and r≥1/(2N). Their heights a_p range in [A,B]=[cs r,2cs r]. At dyadic depth j partition that interval into 2^j half-open cells, assign each p to its cell and use its left endpoint a_{j,p} (at B use the last cell). At depth zero all reps equal A. For J=ceil(log₂ max(1,n)), telescope β_p(a_p) through these reps down to depth J. The vector at depth zero has ℓ²(I) norm² ≤Σ_{k≥1}|β_k(A)|²=1−e^-2A≤2A. At each depth j≥1 the ℓ²(I) increment norm² is at most the sum, over cells with indices, of the FULL ℓ² coefficient differences of the child/parent reps. By (3) this is ≤16·2^j·(B−A)/2^j=16(B−A). The last residual ℓ²(I) norm² is at most 16 n (B−A)2^-J≤16(B−A). The triangle inequality in ℓ² now gives

 Σ_{p∈I}|β_p(a_p)|² ≤ C s r [1+log(2+Nr)]².                            (5)

No orthogonality of increments is needed or asserted. Inserting N²sinh²(a_p/N)≥a_p² into (1), and using n/N≤C r, proves

 V_{N,1_{[r,2r]}}(s) ≤ C_{s₀,s₁}{r min(r,1)+r^-1[1+log(2+Nr)]²}.      (6)

For any bounded compact clock weight supported away from zero this gives, uniformly all spectra and fixed positive microscopic times in a compact interval,

 V_{N,w}(s) ≤ C_{w,s₀,s₁}(1+log(2+N))².                                (7)

This is an actual pointwise high-pass trace bound, unconditional even with arbitrary multiplicities, not a time average or an unheated pair cap. In particular it holds at the literal native pin. It is not asserted O(1), and does not control the zero-frequency end of the unweighted full Poisson variance.

## 3. Uniform weak-L² microscopic time energy (stronger than just bounded time integral)

Fix E⊂[s₀,s₁] Lebesgue measurable, δ=|E|. For δ=0 the integral is zero. Assume initially δ≤1; constants can depend on the fixed time interval. Change variable a=cs u_p separately in each positive first-term integral in (1). For a clock band [r,2r], the Jacobian and N^-2/[4sinh²(a/N)] give an upper factor C_{s₀,s₁}r^-3, and all heights lie in [cs₀r,2cs₁r], of length O(r). Let J(a)={p in band: a/(c u_p)∈E}. The integral of the first term is at most Cr^-3∫Σ_{p∈J(a)}|β_p(a)|² da. Partition this height interval into O(1+δ^-1/2) cells of lengths at most η=r√δ, with left refs b. On a given cell, (4) applies pointwise even though J(a) varies. For each p, the set {a:a/(c u_p)∈E} has length c u_p δ≤2crδ. Thus

 ∫cell Σ_{p∈J(a)}|β_p(b)|² da ≤ 2crδ Σ_{p≥1}|β_p(b)|² ≤ Crδ min(1,r),

since all ref heights are O(r). Sum over cells, use min(1,r)≤r, and integrate the 32η error over the full height range. The result is O(r²√δ). The second term of (1) contributes at most Cδ r min(r,1). Consequently

 ∫_E V_{N,1_{[r,2r]}}(s)ds ≤ C_{s₀,s₁}{δ r min(r,1)+√δ/r}.           (8)

For δ>1 subdivide the time interval into finitely many sets of lengths ≤1, or use the same height partition with η=r and adjust the fixed interval constant. Compact clock weights therefore obey

 sup_{N,U} ∫_E V_{N,w}(s)ds ≤ C_{w,s₀,s₁}√|E|.                         (9)

In particular the time measure has uniformly absolutely continuous integrals, not merely bounded total mass. Applied to E={s:V_{N,w}(s)>L}, (9) yields |E|≤C²/L². Layer cake proves sup_{N,U}||V_{N,w}||_{L^q([s₀,s₁])}<∞ for every 1≤q<2. There is no uniform L² claim. This upper bound concerns Brownian expectation of a trace energy, not fourth counts of a sampled random spectrum.

Both (7) and (9) extend to noncompact weights 0≤w(u)≤C min(u^{1+ε},u^-2) for some ε>0. Sum (6),(8) over dyadic bands [r,2r), r=2^j, disregarding empty bands. At small r the singular term weighted by r^{1+ε} is O(r^ε); at large r the reference term weighted by r^-2 is O(1/r), and the singular term O(r^-3). The log²(2+Nr) in (6) is ≤C[log²(2+N)+(log_+ r)²]. These summations converge uniformly; all noncompact energies are obtained by monotone convergence. In particular the result applies to zero-mean smooth pulses with rapidly decaying Fourier weights, e.g. w(u)=u² e^-2bu. The low/high dyadic tails in (9) go to zero uniformly as their cutoff scales go to zero/infinity. It does NOT include a clock weight nonvanishing at zero.

## 4. Weak initial law determines the complete compact-band time-averaged heated trace energy

Suppose a sequence of initial deterministic spectra, with a single common uniform unfolded origin, converges weakly to a stationary counting process ξ (intensity at most one). The maintained TRACE2419 ordinary genuine Blaschke Fourier criterion (`native_single_radius_blaschke_fourier_full_weak_criterion_and_schur_shape.md`, Theorem B) gives μ_{N,a}⇒μ_{ξ,a} at EVERY fixed a>0, with no count UI. The limit is a probability on [0,∞); its mean can be strictly below one. This does not obstruct (1), which uses only min(u,v), a bounded function of v for u compact. The same proof applies to random initial spectra after averaging their μ_{N,a} and conditioning (only expected initial intensity one is needed).

Define the nonnegative spacetime trace measure on (0,∞)^2

 ν_N(ds,du)=N^-2 Σ_{p≥1} E|Tr V_s^p|² δ_{u_p}(du) ds.

For every continuous compactly supported ψ(s,u) on this open quadrant, changing variable a=csu in (1) gives exactly ν_N(ψ)=∫da [Σ_{p≥1} ψ(a/(c u_p),u_p)/(c u_p)·|β_p(a)|²/[4N² sinh²(a/N)] +(1/N)Σ_{p≥1} ψ(a/(c u_p),u_p)/(c u_p)·∫min(u_p,v)μ_{N,a}(dv)]. All relevant heights and clocks range in fixed compact positive intervals. The first term converges at fixed a by weak μ convergence and N²sinh²(a/N)→a². For the second, the Riemann sum in u converges uniformly in v≥0: min(u,v) is bounded and uniformly Lipschitz in the compact u interval, and ψ is uniformly continuous. The resulting u integral is a bounded continuous function of v, so fixed-a weak convergence applies again. All integrands are bounded by a fixed constant and vanish outside a fixed compact height interval; dominated convergence now proves the exact limit formula

 ν_ξ(ψ)=∫_0^∞ da { ∫_{u>0} [ψ(a/(cu),u)/(4 c u a²)] μ_{ξ,a}(du)
                    +∫_{u>0} [ψ(a/(cu),u)/(c u)] [∫min(u,v)μ_{ξ,a}(dv)] du }.  (10)

Every test coefficient in the first integral is extended by zero to u=0. Measurability follows either by the phase-increment characteristic formula of TRACE2419 or by pointwise weak limits of the measurable finite probabilities. In particular (10) gives a positive locally finite Radon measure, possibly with singular components in the u coordinate. It is the push-forward of the indicated positive measures by (a,u)↦(a/(cu),u). It is not assumed to be a smooth function. By (9), its time marginal on any compact clock band has the same absolute continuity bound: approximate interval indicators from below by continuous test functions, and use outer regularity for measurable sets. Thus (10) holds also for ψ=1_E(s)w(u) with bounded measurable time set in a fixed compact positive interval and continuous compact clock weight. Approximation by continuous time cutoffs and (9) controls the discarded measure uniformly (for general measurable E use Lebesgue regularity and bounded weight). This is a genuine weak continuity of an otherwise unbounded trace energy AFTER fixed positive time averaging, with no initial/terminal count UI and no assumed moment convergence. It does not assert weak continuity of the unheated trace energy.

With the previous dyadic tails, the same time-averaged conclusion extends to continuous noncompact clock weights under the growth/decay envelope of §3. Also for any compact smooth ψ, the map ξ↦ν_ξ(ψ) uses only bounded initial phase characteristic functions integrated against finite test kernels, as made explicit below.

## 5. Exact Sine₂ consequence, no fourth-count hypothesis

The maintained TRACE2441 explicit Sine reference is μ_{Sine,a}=e^-2a δ_0+f_a(v)dv, f_a(v)=a(e^-2a|v−1|−e^-2a(v+1)) for v>0. Its survival g_a(v) is 1−e^-2a cosh(2av) on 0≤v≤1 and (1−e^-4a)e^-2a(v−1)/2 for v≥1. Elementary integration on the two intervals gives for every u>0

 f_a(u)/(4a²)+∫min(u,v)μ_{Sine,a}(dv)=min(u,1).                        (11)

Use a=csu in (10). Thus ν_{Sine}(ds,du)=min(u,1) ds du, exactly the CUE ramp/plateau. If the ORIGINAL spectra converge weakly Sine₂, then for every bounded time interval [s₀,s₁]⊂(0,∞) and compact continuous clock w away from zero,

 ∫_{s₀}^{s₁} V_{N,w}(s)ds → (s₁−s₀)∫w(u)min(u,1)du.                  (12)

This needs neither original nor heated second/fourth count UI. If instead only the HEATED weak positive-time mixture is Sine₂, the independently established retrospective mixture theorem first gives original weak Sine₂ (for a mixture interval not reduced to a point); then (12) follows. This proves conditional heated mixture compact-band pair energy agreement, including the canonical w on [5/4,7/4], without the previously extra fourth-count hypothesis. It does NOT imply original pair UI or J₂; a positive time averaging can erase rare overcrowding contributions to an unheated pair statistic. Weak Sine₂ or the heated weak mixture premise for the literal U_N is NOT proved here. Nor does (12) itself imply the weak law. The unconditional actual bounds are (7),(9).

## 6. Actual finite-band cutoff for a time-averaged unbounded trace observable

For compact smooth ψ, define for v≥0

 F(a,v)= ψ(a/(cv),v)/(4c v a²) + ∫_{u>0} ψ(a/(cu),u)/(cu) min(u,v) du,

with the first term zero at v=0. It is smooth, linear in v near zero, and constant C(a)=∫ψ(a/(cu),u)/c du for v above its compact u support. Extend F(a,v)−C(a) smoothly as a compactly supported function q(a,v) on the whole real v line: on a small negative interval use its exact linear formula near zero, multiply that formula by a smooth cutoff which is one near zero and zero below −1. Its derivatives of every fixed order are uniformly bounded on the relevant compact height interval [A₀,A₁], A₀>0. The coefficient identity preceding (10), uniform Lipschitz Riemann error O_ψ(N^-1), and N^-2sinh^-2(a/N)=a^-2+O(N^-2) there imply

 ν_N(ψ)=∫_{A₀}^{A₁}[C(a)+∫_R \widehat q(a,t) Φ_{N,a}(t)dt] da + O_ψ(N^-1), (13)

where Φ_{N,a}(t)=∫e^{2πitv}μ_{N,a}(dv), and the Fourier convention is \widehat q(a,t)=∫e^-2πitv q(a,v)dv. Fourier inversion is absolutely integrable; by at least three integrations by parts ∫(1+|t|)|\widehat q(a,t)|dt is uniformly finite. This supplies a bounded initial characteristic-function representation of the averaged unbounded heat trace observable.

On the actual literal family, the phase increment Φ_{N,a}(t) has the exact trace formula and upper/lower clock deletion estimates in TRACE2441 §§2–3 (`native_explicit_sine_blaschke_fourier_profile_and_true_clock_band.md`). Namely uniformly for a∈[A₀,A₁], choose fixed 1<a_*<√λ from TRACE113, and 0<κ<1/log a_*. Removing all original clocks m≤κ log N costs O(|t|N^{−1+κ log a_*}) in the characteristic function, by the absolute geometric prefix trace cap. Removing m>(R+1)N with the smooth Fourier cutoff equal to one until RN costs O_{A₀,A₁}(|t|e^-A₀R), R≥1, by the L¹ Cauchy-kernel tail and exact intensity one (not an assumption on unheated high-frequency energy). These inequalities hold for all real t with displayed |t| growth by oriented interval integration. Combine the two deletions in the same real phase; its exponential still has modulus one. Inserting into (13) gives the actual error bound O_ψ(N^-1+N^{−1+κ log a_*}+e^-A₀R). Thus all native logarithmic clock echoes and remote high Fourier tails can be removed from this time-averaged compact-band heated ENERGY at vanishing / arbitrarily small cost even in the absence of an unheated moment cap. All that remains to evaluate is the bounded true deterministic characteristic function of the original Heisenberg band; no independent phases or modified unitary are substituted. The estimate does not evaluate that central band.

## Evidence boundary

The exact input (1) is the separately established complete heat-character/Blaschke identity; the weak-law Fourier probability and explicit Sine density are prior TRACE2419/2441. New proofs here are the elementary Herglotz radial modulus (3), dyadic pointwise bound, arbitrary-set weak-L² time bound, full positive spacetime transport and its UI-free Sine consequence, and quantitative reduction of averaged heat energy to the actual bounded finite trace band. Finite tests and Lean kernels cover algebraic and numerical constituents only. No originality priority is claimed for the classical Herglotz weak estimate or general dyadic argument. No original weak Sine₂, original pair law or J₂ is asserted.
