# Intensity-preserving weak initial spectra determine every positive microscopic-time compact-band pair energy

**Theorem and scope.** Let U_N and U'_N be any deterministic unitary spectra, or random unitary spectra independent of subsequent heat, of the same dimensions N→∞ (multiplicities allowed). Root each by one independent uniform circular origin and unfold by N/(2π). Suppose their original rooted point processes tend weakly to the same stationary locally finite law μ of **intensity exactly one**. For every fixed s>0 and bounded continuous real compactly supported clock weight w on (0,∞),

 N^-2 Σ_{p≥1} w(p/N) [E|Tr(B_{4π²s/N}U_N)^p|²−E|Tr(B_{4π²s/N}U'_N)^p|²] →0.          (1)

In fact each of the two compact-band energies has a limit determined by μ, s and w. No original or heated second-count UI hypothesis is used. In particular if original weak law is Sine₂, comparison to independent Haar matrices gives every **pointwise** positive microscopic-time compact-band CUE pair value ∫ w(t)min(t,1)dt, including canonical 8/3. Combined with the independently audited fixed-positive-microscopic-time retrospective Sine₂ theorem, hypothetical weak Sine₂ at any one fixed positive microscopic time entails this compact-band pair value at every fixed positive microscopic time, without fourth-count UI. It does NOT entail unheated original pair UI or J₂. The native actual weak Sine₂ premise remains unknown.

New mechanism: the positive moving secular diagonal is controlled by a local real Poisson field and its derivative under exact univalent subordination, with cancellation of the angular change-of-variables denominator. A truncation of overloaded spatial bins converts exact first-count intensity preservation into uniform integrability of the subordinate radial coordinate. The proof uses the independently established dimension-free holomorphic vector subordination cap of `native_univalent_subordination_uniform_pointwise_microscopic_heat_band.md` (source SHA 356d69d0…); no new general claim of first weak→pair transfer at time zero is made.

## 1. Complete character energy and analytic coefficients

Write k=2π²s>0, a_p=kp/N, D(z)=det(I−zU_N), a_N^{det}=[z^N]D, and B_a(z)=overline(a_N^{det})e^-a D(e^{a/N}z)/D(e^{-a/N}z)=Σ β_p(a)z^p. The Blaschke probability ν_{N,a}=Σ|β_j(a)|²δ_{j/N} has exact mass and mean one. The complete finite heat identity, with expectation conditional on the initial spectrum (and averaged over it afterwards if random), is

 E|Tr(B_{4π²s/N}U_N)^p|² = |β_p(a_p)|²/[4 sinh²(a_p/N)]
                             +N ∫min(p/N,v)ν_{N,a_p}(dv).     (2)

First prove (1) for nonnegative continuous w with compact support [u_0,u_1]⊂(0,∞), then extend by positive/negative parts. Fix A>ku_1, and define Herglotz sources

 H_h(z)=N^-1 Σ_{λ∈spec U_N}(1+e^{-h/N}zλ)/(1−e^{-h/N}zλ),
 C_a(z)= (1/2)∫_{−1}^1 H_{A+a v}(z)dv.

For complex a with |Re a|<A these have Re C_a>0, C_a(0)=1 and are jointly analytic. For real a set

 b_p(k,a)=[z^p] exp[−kp C_a(z)/N].

The exact coefficient identity yields |β_p(a_p)|=e^{A p/N}|b_p(k,a_p)| on the band. The prior univalent-subordination cap gives both (i) Σ_{p≥1}|b_p(k,a)|²/p≤C_k/N for every a in that complex strip, and (ii) bounded ℓ² norm and uniformly bounded a-derivative ℓ² norm on the band I={p:u_0≤p/N≤u_1}, for real a∈[ku_0,ku_1] (from the holomorphic vector Cauchy bound). The moving diagonal ℓ² norm on I is also uniformly bounded by that theorem. Constants depend only on k,A,u_0,u_1 and their positive margin, never on spectrum or N. We will freeze the **shape parameter a**, keeping the amplitude kp/N exact, and determine the resulting coefficient measures by Laplace tests.

## 2. Fixed-shape univalent energy becomes a local source-coordinate observable

Fix real a∈[ku_0,ku_1], let C=C_a, and let ψ:D→D be the unique injective analytic self-map solving ψ(w)=w exp[−k C(ψ(w))/N] (established by Rouché as in prior cap). Let G(w)=C(ψ(w)). Lagrange–Bürmann identity for L=log(ψ(w)/w)=−kG(w)/N gives, for p≥1,

 b_p(k,a)/p=[w^p]L=−(k/N)[w^p]G.                            (3)

Fix Laplace test height b>0. For each source angle θ in radians define x=x_N(θ)>0 by

 x=b+k Re C(e^{-x/N+iθ}).                                     (4)

Use D_1=(z/N)C'(z) with z=e^{-x/N+iθ}. The standard Herglotz Schwarz-Pick derivative estimate (apply Schwarz-Pick to (C−1)/(C+1)) gives

 |D_1|≤ [2|z|/(N(1−|z|²))] Re C(z)≤ Re C(z)/x.              (5)

The same estimate holds for nonnegative Herglotz sources with any mass by rescaling (zero mass is trivial). For every θ, f(x)=x−b−k Re C(e^{-x/N+iθ}) is negative at or just below x=b and positive for x large. At EVERY root its derivative is 1+k Re D_1≥1−k Re C/x=b/x>0 by (4),(5). It has a unique root (two distinct roots would require a crossing from positive to nonpositive in between, contradictory to every root being strictly upwards crossing); the implicit theorem makes x(θ) smooth. When the source is zero mass, x=b directly. The curve z=e^{-x(θ)/N+iθ} is exactly ψ applied to the circle |w|=e^-b/N, since w=z exp(kC(z)/N) lies on that circle and the defining root of ψ is unique. The angular map θ↦φ=arg(w), modulo 2π, is bijective, and direct differentiation of log w=log z+kC(z)/N along the source contour yields the strictly positive Jacobian

 dφ/dθ = |1+k D_1|²/(1+k Re D_1).                             (6)

Indeed its real derivative is zero along the contour, giving −x'/N=Im(1+kD_1)/Re(1+kD_1), and the imaginary derivative is (6). The orientation is preserved. On the other hand at fixed output angle φ differentiation of log w in b gives

 ∂_b G(e^{-b/N+iφ})=−D_1/(1+k D_1).                          (7)

Now Parseval in radian angular convention and (3), followed by change of variables (6), give the key identity

 Σ_{p≥1}|b_p(k,a)|²e^{-2bp/N}
     = k² ∫ |∂_b G(e^{-b/N+iφ})|² dφ/(2π)
     = k² ∫ |D_1|²/(1+k Re D_1) dθ/(2π).                     (8)

The denominator is positive and the final integrand including k² is bounded by x/b, since |D_1|≤(x−b)/(kx) and 1+k Re D_1≥b/x. No potentially nonlocal additive imaginary value of C occurs in that integrand. This avoids the far-field phase issue in directly comparing ψ's output-angle values from a weak local law.

## 3. Uniform integrability of x from original first-intensity preservation

Here and below probability includes uniform θ and any initial spectral randomness. We prove x_N(θ) uniformly integrable along the given weak-convergent sequence, for each fixed b,k,A,a as above. Original intensity is exactly one at each N. A weak stationary limit of intensity one means the count X_N on a fixed unit interval converges in law to X with E X=1, and E X_N=1. Deterministic endpoints have no atoms in law since intensity is Lebesgue. Nonnegative count weak convergence with mean convergence implies uniform integrability (truncate by min(X,L), then use convergence of expectations). In particular

 lim_{J→∞} limsup_N E[X_N 1_{X_N>J}]=0.                      (9)

Partition the original unfolded circle of length N into unit intervals using an arbitrary offset in [0,1). Remove all labels in cells with >J particles, forming the bad source; the rest is good. Each source Herglotz splits additively, with C_bad(0)=δ (removed fraction) and C_good(0)=1−δ. The average over offsets of δ, also over initial spectral randomness if any, is E[X_N 1_{X_N>J}] by stationarity; no measurable choice of offset is needed.

For the good source, every unit cell contains ≤J points, so at any source angle the real Poisson sum at a fixed positive height b is ≤C_b J uniformly in N, by the elementary inverse-square kernel bound and summing cells by distance. At all larger heights this same supremum bound holds because the Poisson kernels convolve and preserve constants (multiplication of radial factors is exact). In C_a the effective height is x+A+a v≥x≥b, hence Re C_good≤C_b J whenever x≥b. Put B=b+k C_b J, fixed for fixed J. Let x_bad(B,θ) be the subordinate radial coordinate solving

 x_bad=B+k Re C_bad(e^{-x_bad/N+iθ}).

This exists and is unique by the previous argument with mass δ. Since x_total from (4) satisfies x_total−kRe C_bad(z)≤B, uniqueness and the strict upwards crossing give x_total≤x_bad(B,θ). The latter is ≥B, and the elementary normalized Herglotz real-part bound at radius e^-x/N gives

 x_bad ≤ B+kδ+√(2kδN).

Indeed C_bad real part ≤δ coth(x/(2N))≤δ(1+2N/x), and the positive root of this quadratic inequality is bounded by the displayed expression. Thus uniformly in δ∈[0,1] and θ, x_bad/N→0 as N→∞ for fixed B,k.

Use the univalent subordination map for C_bad at output radius e^-B/N (it also exists for nonnormalized positive Herglotz sources, by the same Rouché proof, including δ=0). Its image is the disk-shaped domain with star-shaped boundary e^-x_bad/N as in §2. Its area divided by π is ∫e^-2x_bad/N dθ/(2π). The map ψ_bad(e^-B/N w) has derivative e^{-(B+kδ)/N} at w=0. Parseval of the derivative/area identity for an injective analytic map gives area divided by π at least this derivative squared. Consequently

 ∫(e^-2B/N−e^-2x_bad/N) dθ/(2π) ≤ e^-2B/N(1−e^-2kδ/N) ≤2kδ/N.

For N large (depending only on B,k, not source or δ), all x_bad/N are small enough that the left integrand is ≥(x_bad−B)/N by the mean value theorem. Thus E_θ(x_bad−B)≤2kδ. As x_total≤x_bad, for x_total>2B we have x_total≤2(x_bad−B). Average over offsets and source randomness to conclude

 E[x_total 1_{x_total>2B}] ≤4k E[X_N 1_{X_N>J}].             (10)

The left side is independent of offset. Taking limsup N then J→∞ using (9) proves the asserted uniform integrability, and in particular tightness. Finite small N are irrelevant for convergence. This is stronger than the unconditional area bound on E min(x,N), which alone would not ensure UI. No bound on original second count power is needed.

## 4. Local weak convergence of the source integrand and fixed-shape coefficient measures

Under the unfolded point coordinate y=N(θ+argλ)/(2π) taken modulo N, C's real part at z=e^-x/N+iθ is the average, v∈[-1,1], of exact periodized Poisson kernels at heights H=x+A+a v. Its kernel per particle is

 (1/N)(1−e^{-2H/N})/|1−e^{-H/N} e^{2πiy/N}|²,

which tends uniformly on compact x>0 and y to 2H/(H²+4π² y²). Similarly D_1 is the average of kernels

 (2/N²)e^{-H/N}e^{2πiy/N}/(1−e^{-H/N}e^{2πiy/N})²,

which tend to 2/(H−2πiy)². For x in any fixed compact positive interval, both kernels are bounded by C/(1+d(y,0)²), where d is the centered periodic distance in unfolded units; use |1−r e^{iγ}|²=(1−r)²+4r sin²(γ/2) and the elementary sine lower bound on |γ|≤π. The same inverse-square bound applies to the averages in v. Their tails outside |y|≤R have uniform expected absolute sum O(1/R) by exact unit intensity, and the supremum over x in that compact obeys the same bound. The limit has unit intensity, so the limit tails do also.

Truncate smoothly in y. On compact x intervals the resulting continuous kernel family is uniformly continuous, and weak point-process convergence implies joint convergence in law of the real field and derivative field as random continuous functions of x (truncate and use a finite x net; the kernel derivative is uniformly bounded there times the random total count in compact y, which is tight by first intensity). Remove the tails by the stated uniform expected inverse-square estimate. This proves joint local-uniform convergence in law of the fields on every compact subinterval of x>0 to their analogues for μ. The sign of θ's origin is consistent with the original point process because the original uniform origin is −θ.

For almost every limiting μ-configuration these fields are finite and smooth on positive x, by the same locally uniform inverse-square majorant and finite expected sums. The limiting real field P(x) satisfies |P'(x)|≤P(x)/x as one sees termwise for the Poisson kernel at effective height H≥x (or passes the finite inequality on compact intervals). Also P(x)/x→0 as x→∞: after division by x each summand tends zero and is dominated by C/(b²+4π²y²) for x≥b, which is summable almost surely under intensity one. There is a unique finite solution of x=b+kP(x), by the same strictly upwards root argument; its derivative there is positive. Tightness from (10) and the local-uniform field convergence now imply convergence in law of x_N and the value of the derivative field there, to those at this unique solution. One formal route: on every continuous-field convergent subsequence use a Skorokhod coupling on the countable compact intervals, then roots lie between fixed bracketing points with opposite signs near the unique limit root; uniqueness at finite N rules out another root. Evaluations of the derivative converge by local uniform convergence. The integrand in (8) thus converges in law. Its bound x/b and UI from (10) yield convergence of its expectation.

Therefore for each fixed k,a and each b>0 the left side of (8) converges to a quantity determined ONLY by μ,k,a,b,A. Put ρ_{N,k,a}=Σ_{p≥1}|b_p(k,a)|²δ_{p/N}. These positive locally finite measures have convergent Laplace tests at every b>0. To check uniqueness and compact test convergence without assuming no atoms, fix b_0>0 and weight them by e^-2b_0 t. Their total masses are bounded, and mass beyond t≥R is at most e^-b_0R times the uniformly bounded Laplace at b_0/2. Hence they are tight finite measures on [0,∞), and any limit has the same Laplace transform by the preceding results (including its total mass). Uniqueness of Laplace transforms of finite measures gives convergence of all bounded continuous tests after weighting, hence compact continuous tests of ρ itself. No limit density or atomlessness is required.

## 5. Unfreeze the actual moving radial shape and pass the positive diagonal at one fixed s

Cover [u_0,u_1] by O(1/ε) short intervals with a smooth nonnegative partition χ_j of unity (restricted to the band), each supported where |kt−a_j|≤ε, for real a_j∈[ku_0,ku_1]. By the uniform band-vector derivative bound from §1 and elementary Cauchy-Schwarz in integration of each component,

 Σ_{p∈I} χ_j(p/N)|b_p(k,a_p)−b_p(k,a_j)|²
  ≤ ε ∫_{a_j−ε}^{a_j+ε} Σ_{p∈I}|∂_a b_p(k,a)|² da ≤ C ε².

At endpoints integrate only over [ku_0,ku_1]; bounds hold uniformly. Summing j gives O(ε) total squared error. The moving vector has bounded norm by the prior subordination cap; the resultant frozen vector with weights has bounded norm by the triangle inequality in the product Hilbert sum indexed by (p,j) and the error estimate. Thus replacing |b_p(k,a_p)|² by the partition-weighted frozen coefficients incurs O(√ε) error in any uniformly bounded weighted sum, by Cauchy-Schwarz for difference of squares. This is the actual p-dependent radial shape, not an assumed frozen-height approximation.

In the N^-2 positive part of (2) the additional weight is w(t)e^{2At}/[4N² sinh²(kt/N)], t=p/N. Uniformly on the compact band it converges to w(t)e^{2At}/(4k²t²), bounded and continuous there. For each frozen a_j, §4 gives convergence of the corresponding compact continuous weight times χ_j against ρ_{N,k,a_j}, to a limit determined by μ. For w extended by zero outside its support, these are legitimate compact continuous tests; no discontinuous cutoff at a possibly atomic spectral-measure edge is needed. The O(√ε) freeze error is uniform N and same for both sequences; taking ε→0 proves convergence of the actual positive moving diagonal to a common limit. In particular the sequence of limits of frozen approximations is Cauchy by the same error bound. This establishes pointwise positive compact-band convergence, rather than only a time integral or an a.e. time statement.

## 6. Negative/survival part and final conclusion

For each a>0, ν_{N,a} has weak limit determined by μ. Indeed its Laplace at parameter 2b is the exact positive ratio Z_N(a,b) for b>a (bounded physical product of sine ratios), which tends by original weak law and uniform inverse-square tails under first intensity. Tightness follows from exact mean one; uniqueness of Laplace transforms on b>a determines its limit ν_a. For b<a the exact self-inversive symmetry Z_N(a,b)=Z_N(b,a) gives the limit as the same bounded ratio with swapped heights. The limiting degree probability has mean exactly one: for b↓0, use the swapped product expression

 Z_μ(b,a)=E_μ ∏_{y∈ξ} [(a−b)²+4π²y²]/[(a+b)²+4π²y²].

For b<a/2 its negative log divided by b tends to Σ_y 4a/(a²+4π²y²) and is bounded by a fixed-a multiple of Σ_y(1+y²)^−1, integrable by intensity one. The latter sum has expected limiting value ∫4a/(a²+4π²y²)dy=2. Dominated convergence using (1−e^-v)≤v shows [1−Z_μ(b,a)]/(2b)→1; by the Laplace derivative characterization this equals E_{ν_a}Y. Thus exact first means converge and ν_{N,a}→ν_a in first-moment Wasserstein topology. The target a↦ν_a is continuous in that topology: compare bounded positive ratio Laplaces at b larger than the supremum of any compact a-range, then use exact limiting mean one. More directly, take any a_n→a>0, tightness from mean and dominated positive-product continuity at every fixed b>a_n,a eventually, so weak convergence and then W₁ convergence follow.

The stop-loss functions S_N(a,t)=E_{ν_{N,a}}(Y−t)_+ are 1-Lipschitz in t and nonincreasing in a by the exact established model-space radial projection flux / convex-order contraction. For random input spectra take expectations of that finite identity or monotonicity (equivalently use their average ν). Laplace/area and coefficient measures in §§4–7 are likewise averaged over the initial spectra. Pointwise first-moment convergence for all a,t, plus the continuous limiting stop-loss in (a,t), gives uniform convergence on compact positive a,t rectangles by finite grids: bracket a by nearby mesh values using monotonicity, and t by Lipschitz continuity. Therefore a=kp/N moving survival values converge uniformly in the compact band. Since E min(t,Y)=1−E(Y−t)_+ for exact mean one, the negative/survival term of (2) converges under the ordinary N^-1 Riemann sum to the same compact-band integral determined by μ. Together with §5 this proves (1).

For μ=Sine₂ the comparison to Haar is valid since the finite Haar rooted processes converge weakly to Sine₂ with exact intensity and Haar is stationary under independent unitary Brownian multiplication. E|Tr Haar^p|²=min(p,N) gives the pointwise heated reference by Riemann sum. The entire result applies also to the actual deterministic native family **if** its original weak Sine₂ is proved; or via the fixed-positive-time retrospective theorem if such a heated weak law is proved. No native weak law, pair UI or literal unheated canonical signed cancellation is established by this conditional result.

**Trust limits.** The exact finite character grouping, model-space flux and vector subordination bound are independently audited prior inputs. The new proof is the local source-coordinate Parseval/Jacobian identity with the bad-source area UI argument, followed by legitimate moving-shape freezing. It has no need for a uniform bound on the unheated absolute Hilbert-transform phase, no atomlessness assumption on fixed-shape coefficient measures, and no exchange of N with vanishing microscopic heat s.

## 7. Critical low-clock extension: all intensity-preserving laws, no hidden weighted mass at zero

The conclusion in fact holds for all continuous real w on (0,∞) with bounded upper support and |w(t)|≤C t as t↓0. This needs an additional mass identity at the source boundary and its general large-height limit, not just the unconditional weighted cap or convergence of Laplace tests on positive t. We supply these details because a hidden near-zero mass would otherwise invalidate the critical weight.

### 7.1 Source boundary and the complete weighted coefficient mass

For real a in a compact subinterval of |a|<A containing 0, write h_0=A−|a|>0. The source C_a is smoothed by at least h_0 and extends with positive real part to |z|<e^{h_0/N}. In (5) improve the component derivative bound by its smoothing height and positivity: for x≥0 each H_{A+a v} has

 |z H'_{A+a v}(z)/N| ≤ Re H_{A+a v}(z)/(x+A+a v),

and averaging gives |D_1|≤Re C/(x+h_0). Thus (4) at b=0 has unique positive root x_0(θ), with derivative 1+k Re D_1≥h_0/(x+h_0)>0 there. The zero-root case only occurs for zero source at finite N, not the full source of mass1. The limiting process may have an empty ergodic component; there x_0=0, with one-sided root stability since the limiting f(x)=x is positive for every x>0. The implicit boundary parametrization and source-angle change are valid, by the same univalence/root argument as §2 (and analytic inverse extends through each boundary point because |z|<1 and denominator nonzero). The UI proof §3 works at b=0: good source height at least h_0 bounds its Poisson field uniformly by C_{h_0}J, so use B=k C_{h_0}J>0 for the bad-only comparison. Local weak convergence of x_0 follows by §4 on compact x intervals including 0 (effective smoothing h_0>0), the unique root argument, and tightness; no derivative integrability at b=0 is assumed. Consequently E x_{N,0}→E_μ x_0.

There is an exact finite-N total weighted mass identity, stronger than an asymptotic area-minus-boundary Dirichlet estimate. At b>0 set d=1+k Re D_1>0. The angle Jacobian (6) rewrites exactly as

 J=2−1/d+k²|D_1|²/d.

Its angular integral is 1. Differentiating (4) at fixed source angle gives ∂_b x=1/d. Consequently the Laplace energy in (8) is E_θ ∂_b x−1. For fixed N and source, x_{N,b}↓x_{N,0} as b↓0 by smoothing and unique roots, and x_{N,b}−b→k uniformly in θ as b→∞ because the source radius is ≤e^-b/N and C(0)=1. Integrate the nonnegative Laplace energy in b; Tonelli then gives the EXACT identity

 Σ_{p≥1} |b_p(k,a)|²/(p/N)=2∫_0^∞ Σ_{p≥1}|b_p(k,a)|²e^-2bp/N db
                           =2k−2E_θ x_{N,0}.                 (11)

By UI and local weak convergence at b=0 proved above, the right side tends to 2k−2E_μ x_0. For random sources take expectation; 0≤2k−2E_θ x_{N,0}≤2k by the identity, so no additional integrability is needed. This is the complete weighted mass, not a local Laplace test.

### 7.2 Every unit of this mass is accounted for at positive finite clock

Let F_μ(b) denote the limiting Laplace energy in (8) and let ρ_μ be the limiting coefficient measure on [0,∞) from §4 (suppressing fixed k,a,A in notation). A further exact identity identifies its integral over all heights. By the same local field convergence and UI using ∂_b x≤x/b, the limit of the finite identity in §7.1 is

 F_μ(b)=E_μ ∂_b x_b−1.                                       (12)

The continuum roots x_b were identified in §4. For a fixed local configuration their slopes are strictly positive, by the limiting derivative bound and implicit theorem, so x_b increases with b. For b ranging over a compact positive interval [B_1,B_2], ∂_b x_b≤x_{B_2}/B_1 integrable by §3. Hence integrating (12) legitimately gives

 ∫_{B_1}^{B_2} F_μ(b) db=E x_{B_2}−E x_{B_1}−(B_2−B_1).      (13)

We have x_b↓x_0 as b↓0 by unique smooth roots (positive smoothing h_0), and dominated x_b≤x_1 for b≤1 gives E x_b→E x_0.

As b→∞ a different argument is needed; do not assume μ is ergodic. By the pointwise ergodic theorem applied to the stationary integer-shift sequence of unit-bin counts, both forward and reverse Cesàro averages tend almost surely to the same integrable conditional intensity I with E I=1. In particular for almost every configuration n([-L,L])/(2L)→I and this ratio has a finite sample-dependent bound for all L≥1. For the even Poisson kernel P_h(y)=2h/(h²+4π²y²), integration against this cumulative count shows its broad sum tends I as h→∞: after scaling y by h, cumulative counts /h tend 2I times the scaled radius on each positive radius, and integration by parts against the decreasing radial kernel gives dominated convergence using the sample linear growth bound (equivalently, first truncate the scaled radius then bound its 1/r² tail by the same growth). Any finite offset in h has no effect; the same convergence holds for the average over h=x+A+a v, uniformly v∈[-1,1]. Thus the limiting source P(x)→I as x→∞, and x_b−b=kP(x_b)→kI almost surely since x_b≥b.

At every finite N the full-source map at output radius e^-b/N has derivative e^{-(b+k)/N}; hence E e^-2x_{N,b}/N≥e^-2(b+k)/N by area. The uniform x_{N,b}≤b+k+√(2kN) and UI §3 give in the limit E x_b≤b+k for each fixed b. Together with the nonnegative x_b−b and the almost sure large-b limit having expectation k, Fatou implies liminf_{b→∞}E(x_b−b)≥k, and the area bound gives the opposite limsup. This proves E x_b−b→k, not just convergence in probability.

Taking B_1↓0 then B_2→∞ in (13) (the energies are nonnegative) yields

 2∫_0^∞ F_μ(b) db = 2k−2E_μ x_0.                            (14)

But F_μ(b)=∫e^-2bt dρ_μ(t) by §4. Tonelli and (14) imply ρ_μ({0})=0, and ∫_{t>0}t^-1 dρ_μ(t) equals exactly the right side of (14). Comparing with (11), we see **all** of the limiting weighted mass is accounted for at strictly positive finite t. Indeed λ_N(dt)=t^-1ρ_N(dt) on t>0 converges vaguely there by §4 and its total masses converge to the total mass of that vague limit. Positivity gives no lost mass at either endpoint: approximate the limiting total mass by a compact interior test between 0 and 1, use vague convergence and the total mass bound, then enlarge that compact. In particular

 lim_{η↓0} limsup_N Σ_{1≤p≤ηN}|b_p(k,a)|²/(p/N)=0.            (15)

This works for ANY stationary intensity-preserving weak limit; an ergodic Sine₂ hypothesis was never needed for the near-zero endpoint. If intensity were lost, Fatou's terminal expectation and the bad-source UI argument would not have these strengths.

### 7.3 Moving shape at zero and the critical weight

For the extension of (1), choose A as before and use frozen a=0 near the endpoint. The prior positive weighted bound from the univalent cap is Σ_{p≥1}|b_p(k,a)|²/(p/N)≤C_k for ALL complex a in |Re a|<A. Apply the vector Cauchy formula to this weighted ℓ² norm on finite coefficient truncations, uniformly in N and cutoff, and then pass by monotone convergence. This gives a uniform weighted derivative norm for real a∈[0,ηk] when η small and A fixed. Exactly as in §5, now without a partition, for p≤ηN, a_p=kp/N,

 Σ_{1≤p≤ηN} |b_p(k,a_p)−b_p(k,0)|²/(p/N)
     ≤ (kη) ∫_0^{kη} Σ_{p≥1}|∂_a b_p(k,a)|²/(p/N) da ≤ Cη².

Using (15) at a=0 and the triangle inequality, the actual moving coefficients have no weighted mass near zero either. The recovery factor e^{A p/N} is uniformly bounded there. For |w(t)|≤C t near zero, their positive diagonal contribution below η in (2), after normalization N^-2, is bounded by a fixed constant times this weighted mass (use N²sinh²(kt/N)≥k²t²). Hence it tends uniformly to zero in limsup N then η↓0. The survival part below η is bounded by N^-1Σ_{p≤ηN}|w(t)|min(t,1)=O(η³) directly. Truncate w near zero by continuous cutoffs and apply (1) on compact-away-zero support; then remove cutoff by these bounds. No continuity of w(t)/t at t=0 is required. This completes the stated stronger pointwise theorem with critical linear low-clock weight.

The extension does not cover nonvanishing weights at zero. In such tests spatially broad fluctuations and hidden low-frequency mass can alter the answer even under weak local intensity-preserving convergence. No unrestricted Poisson count-second-moment or unheated pair UI inference is made.

**Classical credit.** The univalent multiplicative Brownian subordination domain and its radial boundary geometry are classical, not claimed novel here; see Ping Zhong, *On the free convolution with a free multiplicative analogue of the normal distribution*, arXiv:1211.3160v3, Theorem 3.2 (printed p. 6) and Theorem 3.8, https://arxiv.org/pdf/1211.3160. The domain/angle calculations were also proved directly above for this finite positive source. The scoped contribution is the exact finite heat-character coefficient/energy application, local weak-intensity transfer and complete weighted endpoint identity, not a priority claim on the classical subordination map itself.
