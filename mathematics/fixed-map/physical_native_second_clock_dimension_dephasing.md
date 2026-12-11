# The genuine second-clock dimension mean and its two distinct dephasing scales

**BGS-TRACE-487 (scoped).**

**Observable and order of limits.** For the actual odd-dimensional U_N(τ)=exp(iNτA_N)M_N put D_X(τ)=avg_(odd N≤X) |Tr U_N(τ)²|² (unnormalized trace). At the literal τ=10⁻⁸⁰,
~~~
          D_X(τ) → D₂(τ),                 |D₂(τ)−3/2| < 10^(−68).           (1)
~~~
The identical limit holds on *every one* of the eight individually fixed odd residue progressions modulo 16. The exact limiting number is a finite sum of positive-amplitude group squares below, not literally 3/2 at nonzero τ. For comparison the bare operator gives exactly 1 at each odd dimension; Haar unitary second-clock expectation is 2 in dimension ≥2 (Tr U² is the difference of the two inequivalent degree-two irreducible characters). This is a fixed-time, dimension-smoothed statistic of the unchanged physical map. It neither contradicts nor proves microscopic BGS/Sine₂ or a Heisenberg-time CUE ramp.

There is a separate **varying-parameter** description. Give every odd dimension up to X the *same* coupling τ_X→0; it is not chosen independently per N. Let sinc(u)=sin(u)/u with sinc(0)=1. As X→∞,
~~~
 Xτ_X→σ finite:
     D_X(τ_X) → ∫₀¹ { ½[1−cos(4σs)] + ½ + ½ cos²(2σs/125)
                         + 2 cos²(σs/50) sin²(3√2 σs/500) } ds .           (2)

 |Xτ_X|→∞,  Xτ_X²→λ∈[0,∞]:
     D_X(τ_X) → 3/2 + (1/4) sinc(96πλ/3125),                             (3)
~~~
where sinc at +∞ means zero. Thus the first dephasing separates 1 from an intermediate 7/4 plateau, and the second separates 7/4 from 3/2. For the fixed coupling the last phase difference is of order τ², so dimensions around 10¹⁶⁰, not a feasible dense survey, enter its final dephasing. The functions in (2),(3) need not be monotone.

## The exact odd quotient and the correct two-dimensional stationary trace

Use the [exact odd quotient](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), (7.8),(8.5),(9.1)–(9.2), the [uniform one-step amplitude](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md), (4),(5),(22)–(24),(30), and the [protected action calculation](../spectral_research/proofs/research_round13_2026_10_21/orbit_correlations/protected_actions_and_one_step_trace.md), §§1–5. The [Round 7 fixed-power analysis](../spectral_research/proofs/research_round7_2026_10_21/r7_return_all_fixed_powers_phase_separation.md) likewise distinguishes original branches and aliases; its mixed-endpoint nonseparability is not a proof of closed-action separation and is not substituted for the calculation here.

Set t=τ/(2π), h=(2πN)⁻¹, L=[[3,−4],[−2,3]], F₀(Q,q)=−(3Q²−2Qq+3q²)/8. The actual ordinary-half symbol, not the unshifted modular polynomial, is
~~~
 a(q,p)=cos(14πq)+r(q)/10+r(q)sin(2πq)/100−1/10+r(q+1/2)c(p)/100,
 r(q)=(1−cos(14πq))(1+cos(2πq)),      c(p)=[−3cos(2πp)+4sin(2πp)]/5.
~~~
F_t is the generating function for Ψ_t=φ_(−a)^t L, with ∂_t F_t=a(Q,∂_Q F_t). For each n=(n_q,n_p) in ℤ²/(L²−I)ℤ², define
~~~
 Φ_n(t;x,y)=F_t(y,x)+F_t(x+n_q,y)−n_p x,       B_n(t)=Φ_n(t;x_t,y_t),
 b_n(t)= sqrt(F_(t,Qq)(y_t,x_t)F_(t,Qq)(x_t+n_q,y_t))/
                    sqrt(det[−D²_(x,y)Φ_n(t;x_t,y_t)]) ,
~~~
at its unique critical point. Both square roots are positive on the real slice. For odd N the original deck factors (−1)^(n_q n_p) exp(−iπN n_q n_p) cancel exactly. Thus
~~~
     Tr U_N(τ)² = ζ_N² Σ_(32 classes n) b_n(t) exp(2πiN B_n(t)) + O(N⁻¹),
           ζ_N=exp[2πi(3N−1)/8].                                        (4)
~~~
The error is uniform for all sufficiently small real t, including the fixed one. Indeed (8.5) gives the true two-coordinate Abel-integral sector, not a repeated one-dimensional trace. The bare position Hessian is [[−3/2,1/2],[1/2,−3/2]], with eigenvalues −1,−2. The real time perturbation is uniformly small, hence −Φ_n remains strongly convex and coercive, with one critical point. Away from a fixed neighborhood its gradient grows linearly and repeated integration by parts (four times suffices in two dimensions) makes the bounded-amplitude tails integrable and O(h⁴), uniformly with Gaussian Abel cutoffs. The cutoff derivatives obey the standard uniform O((1+|x|)^−j) bounds for derivatives of order j away from the origin. On a compact neighborhood real stationary phase gives (2πh)exp(−iπ/2) times the leading amplitude divided by sqrt(det(−Φ_n'')), with O(h²) remainder (equivalently apply the local Morse coordinates and Fourier inversion of a two-dimensional Gaussian). The two exact one-step prefactors are exp(iπ/4)/sqrt(8πh) each; the two principal amplitudes are 2sqrt(F_(t,Qq)). This gives precisely b_n in (4), with no orbit-independent missing factor. The uniform derivative estimates follow from the cited convergent amplitude series for small |t|; there are just 32 fixed sector representatives. In particular b_n(0)=1/sqrt(32).

## All marked actions, including the second-order split

The 32 bare fixed sites are exactly z=(i/4,j/8), i=0,1,2,3, j=0,…,7. Multiplication by L²−I verifies they are fixed, inequivalent initial sites give inequivalent n=(L²−I)z, and |det(L²−I)|=32. Each continues into its own sector. In the following tables rows represent bare orbits; every time start is counted (multiplicity d in (4)). Positions shown give one representative of an orbit continued at t≠0. To compute B=B_n(0) mod 1, use true lifted z,z'=Lz,z''=L²z, and F₀(q',q)+F₀(q'',q')−(p''−p)q. The slope C=B_n'(0)=a(z)+a(Lz). Cyclic rotations give equal phases modulo one for every τ, by the deck law and exact cyclic action identity, not merely by equality of two Taylor coefficients.

| Protected starts (q,p), listed separately within a row | d, per start | B (second clock, mod 1) | C |
|---|---:|---:|---:|
| (0,0), (0,1/2) | 1 | 0 | 9/5 |
| (1/2,0), (1/2,1/2) | 1 | 1/2 | −11/5 |
| (0,1/4) | 2 | 1/4 | 9/5 |
| (1/2,1/4) | 2 | 3/4 | −11/5 |
| (0,1/8), (0,7/8) | 2 | 13/16 | −1/5 |
| (0,3/8), (0,5/8) | 2 | 5/16 | −1/5 |

These sites are equilibria of the kick at both images, so B_n(t)=B_n(0)+tC **exactly** with B_n(0) taken in the continued lift (before reduction modulo one).

| Unprotected two-cycle representative (q,p) | B mod 1 | C |
|---|---:|---:|
| (1/4,0) | 3/8 | 0 |
| (1/4,1/2) | 3/8 | 0 |
| (1/4,1/4) | 5/8 | 2/125 |
| (1/4,3/4) | 5/8 | −2/125 |
| (1/4,1/8) | 11/16 | 1/50−3√2/500 |
| (1/4,3/8) | 3/16 | 1/50+3√2/500 |
| (3/4,1/8) | 11/16 | −1/50−3√2/500 |
| (3/4,3/8) | 3/16 | −1/50+3√2/500 |

The remaining repeated first slope is not a true action coincidence. Put H=[[−3/2,1/2],[1/2,−3/2]], evaluating the derivatives of a at the two consecutive torus sites i=0,1. Differentiating the stationary value and the HJ equation gives
~~~
   B''(0)=Σ_i a_p(i)[a_q(i)−3a_p(i)/4] − gᵀ H⁻¹ g,
   g_i=a_q(i)−3a_p(i)/4+a_p(i+1 mod 2)/4.                               (5)
~~~
For (1/4,0) the (a_q,a_p)/π pairs are (1518,2)/125 and (−1582,−2)/125. For (1/4,1/2) they are (1542,−2)/125 and (−1558,2)/125. With H⁻¹=[[-3,−1],[-1,−3]]/4, the respective B''(0)/π² are 2404546/15625 and 2402626/15625. Consequently their continued action difference modulo one is
~~~
        ΔB(t)=(960π²/15625)t²+O(t³)=48 τ²/3125+O(τ³).                   (6)
~~~

The following explicit error margin validates taking these jets at the literal parameter. In the complex time disk |t|≤R=10⁻¹⁴ retain the exact one-step symbol in the spatial strip; the characteristic integral extends holomorphically to this time disk by the same contraction as the real-time estimates, with ||X_(−a)||≤300, ||DX_(−a)||≤20000 on width .01. Indeed apply Picard iteration on the straight time segment in that strip; displacements ≤300R, tangent variation ≤exp(20000R)−1. The endpoint inversion Q₀↦Q (with p₀=(−3Q₀+q)/4) is a holomorphic contraction for |Im Q|,|Im q|<.003 on a surrounding margin of width .001. The HJ equation at fixed endpoints gives |F_t−F₀|≤10|t| there. Cauchy on the next .001 margin bounds each first derivative by 10⁴|t| and each second by 2·10⁷|t|. Hence solving for the two stationary displacements via −H⁻¹∇(Φ_t−Φ₀) in the spatial sup-norm is uniformly contractive (||H⁻¹||∞=1), on the ball of radius 10⁻⁵ about the bare critical point, with displacement ≤2·10⁴ R. For each of the 32 fixed lifts, |B_n(t)−B_n(0)|<1 on |t|≤R: the linear bare jet vanishes and the remaining bare quadratic is O((2·10⁴R)²), besides ≤20R from the two G terms. Cauchy's geometric tail after Taylor order j is therefore ≤2(|t|/R)^(j+1) for |t|≤R/2. At t=10⁻⁸⁰/(2π) the third-order error per difference is at most 4·10⁴² |t|³, negligible versus the coefficient 960π²/15625 of t². All distinct slopes listed above differ by >1/1000; their first-order margins also far exceed these Taylor tails. This establishes true nonresonance where asserted without any transcendence conjecture about moved periodic points.

## Dimension averaging and the two limits

For N in a fixed odd residue class s mod 16, all bare factors exp(2πi s B_n(0)) are constants. The average over that progression of two-action interference is zero unless their increments B_n(t)−B_n(0) agree mod 1/16: this is a geometric progression, not an independence assumption. The increments are uniformly tiny. The tables and the certified quadratic split therefore partition all unprotected primitive orbits into eight separate groups. For protected sites there are three slopes; the two groups (C=9/5 and −11/5) each contain two fixed repeats with the same bare B and the single two-cycle of that slope, with a bare phase difference 1/4. The relative factor is ±i for every odd s, so the real cross term of those positive amplitudes vanishes. The four mixed two-cycles with C=−1/5 come in two pairs separated by B-difference 1/2, with opposite signs for every odd s. Thus the same D₂(t) results in each progression:
* add the squares of the eight separate unprotected orbit amplitudes (each is the sum of its two time-start b_n);
* for each pure equilibrium line add separately the square of the sum of its two fixed-repeat b_n and the square of its one two-cycle amplitude;
* add the square of the difference of the summed amplitudes of the two protected B=13/16 cycles and the two B=5/16 cycles.

At b_n=b₀=1/√32 these three contributions are 8·4/32=1, 4·4/32=1/2, and 0. For the actual fixed parameter the above Cauchy derivative margins imply |b_n(t)−b₀|≤10⁸|t|: the two F_Qq differ from 1/4 by ≤2·10⁷|t| each; both eigenvalues of −Φ'' differ from 1 and 2, respectively, by ≤8·10⁷|t|. Applying the scalar mean-value bound for the positive product/square-root on these small intervals gives the stated generous 10⁸ constant. Summing square differences costs at most (32·0.2+32·0.2)(32·10⁸|t|)<10¹²|τ|. This proves (1); the strict tiny radius is valid for the fixed, nonzero τ. Quantitatively the smallest nonzero progression frequency is ≥c τ² for all sufficiently small nonzero |τ|; the proof gives D_X=D₂+O(log(2X)/X+min(1,1/(Xτ²))) with fixed constants. The logarithm is just the average of the stationary-phase O(1/N) errors. At τ=0, directly |Tr M_N²|²=1 by finite Fourier orthogonality for the nondegenerate quadratic form [[3,−1],[−1,3]] (determinant 8 is a unit at every odd N).

For (2), Xτ_X²→0 and b_n→b₀ uniformly, so only the affine jets are visible up to the cutoff. Average the eight progressions by a Riemann sum (N/X→s in each). Equivalently first group bare actions modulo 1/2, retaining the odd signs for differences of 1/2. The two protected pure-line squares together give ½[1−cos(4σs)]; the protected mixed quartet cancels. The three unprotected groups (bare residues 3/8,1/8,3/16 modulo 1/2) yield respectively ½, ½cos²(2σs/125) and 2cos²(σs/50)sin²(3√2σs/500). This proves (2). In the second regime all distinct first slopes dephase by the exact geometric-progression estimate O(1/(X|τ_X|)), without replacing a rapidly rotating phase by a low-order jet. Among equal slopes only the two formerly coincident unprotected actions in (6) remain to resolve. Their cross weight is 2(2b₀)²=1/4. For λ finite, X|τ_X|³→0, so its real average is sinc(96πλ/3125) by Riemann summation. For λ infinite use instead its exact ≥cτ_X² separation in the geometric estimate, with no Taylor truncation of the accumulated phase. This proves (3). All these limits use m=2 exactly.

## Two rigorously present Fourier lines of the pinned dimension sequence

For Z_N=|Tr U_N²|² define its dimension-frequency coefficient as the odd-dimension Cesàro mean of Z_N exp(−iωN). This is not a trace-clock Fourier transform. Fixed finite trigonometric-polynomial form (4) and its o(1) remainder give the existence of these coefficients and the centered dimension mean square. Write F₀,F₁ for the sums of the two fixed-repeat b_n on q=0,1/2 respectively, and P₀,P₁ for the two true pure-line orbit amplitudes there. Also write A₁,A₂ for the two unprotected orbit amplitudes in (6). Then
~~~
    coefficient at ω₁=4τ                         = −F₀F₁−P₀P₁ = −1/4+O(τ);
    coefficient at ω₂=2π ΔB(t)=(96π/3125)τ²+O(τ³) = A₁A₂ = 1/8+O(τ).       (7)
~~~
In the first calculation, 4 is the unique maximal difference of first slopes, between the two pure-line groups; all other differences differ from it by a fixed positive margin. On a given odd residue r mod 16 the two group amplitudes are F₀+iʳP₀ and −(F₁+iʳP₁); averaging all odd residues removes the imaginary terms. In the second calculation any unequal first slopes are separated at order |τ|; the only distinct orbit pair with identical slope and a nonzero increment difference is exactly (6). The two identical bare residues there give positive sign. No blanket independence or unverified distinctness of other action *differences* is needed to isolate these two frequencies. The four signed frequencies ±ω₁,±ω₂ are pairwise distinct modulo the odd-sampling alias π for the stated fixed τ. Cesàro orthogonality and Bessel on the centered sequence show
~~~
      lim_(X→∞) avg_(odd N≤X) (Z_N−D₂(τ))²
             ≥ 2[(F₀F₁+P₀P₁)²+(A₁A₂)²] > 5/32−10^(−65).                  (8)
~~~
The last generous numerical margin follows directly from the same |b_n−b₀|≤10⁸|t| bound. These are persistent dimension-direction fluctuations at the original map's single fixed return clock m=2, not stochastic or long-time spectral universality.
