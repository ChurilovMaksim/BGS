# Actual narrow boundary optical generator transfer and scalar-feedback signed cancellation

This companion to a582847a, root d8/d3, cross c93f, and Pair optical Hardy Ward 73e8547d gives a full integrated generator equivalence for every fixed positive radial ratio list at a common boundary center. Moreover the actual legitimate narrow scalar-level average makes the scalar all-channel cot generator vanish with explicit rate O(1/L_N). Its coherent radial drift is IDENTICAL to that of the rank-one boundary cot generator. Thus the original native Haar cot generator equals the gap of two nonnegative actual short-memory scattering productions, up to o(1). The unknown comparison of those productions is not assumed. This is not a substitution of uniform random external feedback, or a proof of native stationarity.

## 1. Exact normalization and both optical identities

Use same-center ratios 0<h_j<H_j fixed, j≤q, with closed scale N and boundary scale r=aN. For any N-dimensional unitary A and dimension scale d define

    F_d(A)= exp(−(N/d)Σ_j(H_j−h_j)) Π_j |det(I−e^-h_j/d A)/det(I−e^-H_j/d A)|².

Every eigenvalue factor equals (cosh(h_j/d)−cosθ)/(cosh(H_j/d)−cosθ), so F_d∈[0,1] also for d=r≪N. This dimension normalization cannot be omitted when inactive boundary channels remain. Let A=Sχ(e^-iΘ), F=F_r(A). At each fixed Θ,χ define the external Haar rank-one generator normalized by 1/a, and the scalar all-channel generator normalized by 1/r:

    J_ext=(1/a) E_y PV ∫_[x∈R] [F_r(A K_y(x))−F_r(A)] dx,
    J_scalar=(1/r) PV ∫_[x∈R] [F_r(u(x) A)−F_r(A)] dx,

where u(x)=(x+i)/(x−i), K_y=I+(u−1)yy*, normalized complex Haar y on N channels. Haar dimension is N, not r. Left vs right rank-one pulse has identical determinant response by cyclicity. For the rank-one response ratio R_y(u)=Π_j[1−(u−1)b_Cj]/[1−(u−1)b_Aj], b_w=y* w A(I−wA)^−1 y with w=e^-height/r, the exact optical Hardy Ward (Pair73e8) has linear term −4π Re R_y'(1) times F and positive production F ∫|R_y(x)−1|²dx. For the scalar response use the equally analytic ratio

    R_sc(u)=Π_j [det(I−u e^-h_j/r A)/det(I−u e^-H_j/r A)]
                    / [det(I−e^-h_j/r A)/det(I−e^-H_j/r A)].

Its poles are strictly outside the unit disk; R_sc(1)=1, and F_r(uA)=F|R_sc(u)|². The same exact Hardy identity applies with R_sc'(1)=Σ_j Tr(B_Aj−B_Cj). Since E_y R_y'(1)=N^-1 R_sc'(1), the two normalized linear drifts are EXACTLY equal:

    −(4π/a) F Re E_y R_y'(1)=−(4π/r)F Re R_sc'(1)
             =2π (∂/∂t)|0 F_r(A; h_j+t,H_j+t).                 (1)

Consequently

    J_ext−J_scalar = P_ext−P_scalar,
    P_ext=(F/a)E_y ∫ |R_y(x)−1|² dx,
    P_scalar=(F/r)∫ |R_sc(x)−1|² dx.                           (2)

These are exact nonnegative productions, not assumed equal. Their denominators are analytic outside poles for finite N and fixed positive heights; the optical Ward uses full coherent return response, not a phase-count identification. The scalar response degree counts all boundary scatterings, whereas the rank-one response degree counts hits on the distinguished port. The equal-count Ward deletion cannot identify these different counts.

## 2. ACTUAL signed scalar-generator cancellation on the admitted narrow window

Let χ have smooth nonnegative normalized periodic density ω_b(χ), from a fixed C∞ compactly supported profile scaled to width b=L_N/r (as in legitimate c93f, L_N→∞ slowly, b→0). Write E over independent uniform physical Θ and this narrow χ, not full-circle external random feedback. For each fixed Θ, P(χ)=F_r(e^(iχ) S(e^-iΘ)) is periodic and 0≤P≤1. Since scalar feedback shifts χ by φ, and dx=dφ/[2 sin²(φ/2)] in absolute value, symmetric PV and periodic shift under the χ integral move the generator from P onto the narrow window:

    ∫ ω_b(χ) J_scalar(Θ,χ) dχ = (1/r) ∫ P(χ) L_cot ω_b(χ) dχ.

The exact scalar operator is L_cot ω=∫_0^π [ω(χ+φ)+ω(χ−φ)−2ω(χ)]/[2 sin²(φ/2)] dφ. Its L¹ norm is bounded by the integral of min(4||ω||_1, φ²||ω''||_1) against that kernel; since ||ω_b''||_1=O(b^-2), split at φ=b to obtain ||L_cot ω_b||_1≤C/b. This justifies absolute integration after symmetric cancellation and proves, without any spectral UI, uniformly in the actual S,

    |E_(Θ,χ) J_scalar| ≤ C/(r b)=C/L_N=o(1).                 (3)

This is a genuine signed scalar-feedback generator estimate on the allowed narrow level ensemble. No such estimate follows for J_ext by replacing its phase count with the scalar one. From (1) and the bounded radial damping below, the averaged scalar production is bounded, but not assumed termwise equal to rank-one production.

## 3. Full external optical generator transfer to closed Haar at each narrow level

Use a582847a: for A=Sχ and zUχ the actual F_r(A), F_N(zUχ) match in probability uniformly χ, and the scaled external Haar marks H_w(A,y)/a match the closed Haar marks H_w(zUχ,v) jointly, including absolute gauge, at corresponding same-center heights. Here H_w=1+2b_w is the weighted Herglotz. For normalized t=factor cot, determinant response is R_y(x)=Π_j (x−i H_Cj)/(x−i H_Aj). Change x=a ξ EXACTLY in J_ext or its production: normalization 1/a cancels dx and each scaled field becomes H^S/a. Thus the boundary generator is precisely the same optical functional of F0 and these scaled marked fields as the usual closed Haar generator of Uχ is of F_N and its marks. There is no assumption of independent phase counts, no actual unitary spectral perturbation approximated by a determinant zero, and no loss from effective rank normalization.

For rigor in taking the full integral, define the positive reference unmarked scalar Q0=Tr Re H_ref(A)/r for boundary (replace r by N for closed). The exact cosh ratio factor gives F0≤exp(−cQ0): the derivative of log(cosh(s/d)−cosθ) in s is Re H_s(θ)/d; integrate from h_j to H_j and use elementary positive Poisson height comparability on the fixed compact height interval. The corresponding scaled marked reference R_y=Re H_ref(A,y)/a has E_y R_y²≤2 Q0² by the exact Haar moment of a positive quadratic form; for closed use unscaled mark. In particular E F0 R_y²≤C uniformly in all actual Θ,χ,N. The real differences in the optical drift and the centered imaginary differences at fixed heights are bounded by C R_y using the exact Poisson/derivative-kernel estimates (the absolute imaginary field is not needed for this tail bound). Translate the real cot level by the common imaginary reference; this leaves the positive production integral unchanged. On the centered interval |ξ|>C R_y, the expansion of the finite ratio product gives |R−1|≤C R_y/|ξ|. Globally |R−1|≤C_q by rank-one eigenangle interlacing: the logarithm of each positive radial determinant factor is monotone on each half-circle, with total variation bounded by C log(H/h) independent of d, so a rank-one interlacing perturbation changes its sum by at most this variation. The same assertion holds on the external N-channel spectrum despite scale r. Hence the expected production outside a centered interval [-M,M] is O(1/M), by splitting R_y≤M/C and its complement and using E F0 R_y²≤C. The drift tail under |R_y|>M is O(1/M). These are uniform absolute tail bounds and do not rely on pair UI or count convergence.

The compact integrated production is a bounded continuous function of the finite centered-field list after clipping |R−1|² at the uniform true interlacing bound; at possible limiting real poles exclude finitely many integration points and use dominated convergence exactly as in Pair73e8. Drift can be clipped similarly. By a582847a coupling and reference field tightness, the compact expectation difference tends to zero uniformly in χ; remove the cutoffs by the preceding uniform tails. Thus

    sup_|χ|≤b | E_Θ J_ext(Sχ) − J_Haar^closed(Uχ) |→0.         (4)

Here J_Haar^closed includes full common-origin averaging, exact original closed scale N, and whole cot-level PV. This is a true full integrated generator transfer, not only weak point-process equivalence or finite-return crossing matching. No output stationarity is used.

## 4. Continuity under the actual weak scalar transport, no pair UI

We record why one can replace Uχ by original U in the right side of (4), despite the unbounded optical production before damping. For two sequences of deterministic N-dimensional unitaries whose common-origin weak local point-process laws have equal subsequential limits, their fixed same-center positive-ratio Haar cot generators agree asymptotically (when both have the usual exact intensity bound, automatic for finite unitaries). Indeed for any fixed micro cutoff R, the local unmarked process count is tight. The finite Haar squared coordinate weights, multiplied by N, have representation N E_i/Σ E_j with independent standard exponentials E_j, so on this tight finite window the marks converge to independent exponentials conditional on the original eigenangles, even with repeated angles (count each multiplicity). Their conditional marked weak local process is determined continuously by the unmarked one: for compact continuous mark-angle tests use the product conditional mark Laplace functional, or truncate counts and integrate the finite iid mark law against the continuous symmetric tests. The normalization ΣE_j/N→1 in probability; the rank cutoff removes any growing local-label issue. Fixed micro window boundaries may be smoothed, or choose R avoiding boundary atoms of any weak subsequence. The exact mean intensity controls deterministic boundary errors as usual.

The scalar F_N product is approximated by its compact spectral product with averaged absolute error O(1/R): the negative log individual positive radial factors are bounded by C/(1+|x_i|²) in unfolded x_i, and the omitted nonnegative sum has mean O(1/R) by exact common-origin intensity. The normalized real and imaginary-difference marked fields have the same averaged L¹ tail, by the integrable kernel bounds and exact Haar mark expectation one after microscopic scaling. Thus joint weak law of F_N and the finite gauge-free marked fields follows from the original weak local process, with no assertion on absolute imaginary tails or higher moments. For compact clipped integrated production (and clipped drift), this gives weak expectation continuity. The uniform F0 damping and Haar marked second-moment bound of §3 control the production/drift tails universally, hence the FULL Haar cot generator is continuous under this weak local transport. An argument by contradicting subsequences gives the same conclusion for uniform families with weak-law closeness and exact intensity; no pointwise spectral eigenvalue pairing at all χ is required.

Apply the actual scalar feedback transport 257e554d/c93f: uniformly |χ|≤b, the common-origin weak local laws of Uχ and the literal frozen U agree asymptotically after the irrelevant deterministic common angular shift. Therefore (4) and this continuity imply

    E_χ E_Θ J_ext(Sχ) = J_Haar^closed(U)+o(1).                 (5)

Together (2), (3), (5) establish the actual signed boundary production-gap criterion

    J_Haar^closed(U) = E_(Θ,χ)[P_ext−P_scalar]+o(1).            (6)

Both productions use the genuine finite-memory boundary scattering matrix, with the original same physical origin and allowed narrow scalar-level ensemble. Their common radial drift has canceled EXACTLY; there is a real signed cancellation of the scalar-feedback generator by (3). Equation (6) does not bound the gap of positive productions. In particular the known induced relative clock variance does not equate rank-one port-feedback counts with scalar total scattering counts, and the actual unmatched coherent production difference remains the missing microscopic signed statement. The scalar production is not an ensemble of uniform random feedback matrices. This theorem leaves original J2/Sine2 open and states no unproved finite-return-polynomial perturbation stability of the production function itself.
