# First conditional output-mark renewal across a phase interval already forces the Sine₂/vacuum mixture

**General theorem, not an actual native evaluation.** Consider any sequence of circular spectra of N-dimensional unitaries, one common uniform spatial origin, and the SAME independent Haar rank-one aperture vector v across all phase reflections V_φ=(I+(e^{iφ}−1) vv*)U. For a countable dense set of phases in ANY nonempty open interior arc J⊂(0,2π), suppose every joint subsequential outgoing local law has only the following first-mark property: conditional on its OWN unweighted spectrum, the SAME aperture marked measure has conditional expectation equal to that spectrum (labels counted). No conditional independence, exponential law, higher marked moments, spectral stationarity or density-one hypothesis is imposed. Then every original common-origin weak subsequential law is a mixture of ordinary unit Sine₂ and vacuum. The vacuum is removed by either preservation of first unweighted intensity or ONE bounded positive ratio detector ≤ its unit Sine₂ reference. Thus a first-moment relative-to-output renewal on a dense phase arc is sufficient for full weak Sine₂. The native actual first-mark hypothesis has NOT been established.

This criterion differs from `general_central_same_aperture_mark_regaussianization_forces_sine2.md` (one phase, full iid mark law) and from the tagged stationarity detector (one phase, unweighted law equality). Here there is no assumption of output equality across phases: that will follow by phase velocities and the conditional first-mark property. The key density argument uses an analytic Cauchy transform of the escaped Hilbert gauge, not a pathwise independence assumption for outgoing marks.

## 1. Conditional first-mark property and joint limiting setup

Write X_N for the original unweighted periodic root law, and Y_(N,φ), M_(N,φ) for the actual reflected unweighted and SAME aperture marked measures: at each distinct outgoing eigenangle the mark is N times squared norm of the projection of v onto the whole eigenspace. These are positive measures, both of exact mass N per period and exact first intensity one after common-root averaging. At multiple atoms the mark is aggregate and unweighted count includes multiplicity. Input marks similarly viewed; actual initial weights are Haar Dirichlet with uniform conditional label moments. Let J_0 be a countable dense subset of J. The hypothesis on every outgoing joint weak limit (Y_φ,M_φ) at each φ∈J_0 is

    E[M_φ | Y_φ] = Y_φ                                      (A)

as locally finite measures. Equivalently test compact nonnegative continuous f and bounded measurable G(Y_φ) by E[G∫ f dM_φ]=E[G∫ f dY_φ]. The equality can be verified on a countable determining test family. A prelimit sufficient implementation is the vanishing mixed first-mark residual for those tests together with ordinary first-mass UI of the relevant outgoing marked and unmarked local counts, so it passes to all subsequences. In the theorem itself (A) is stated at weak-limit level and no such prelimit UI is presumed. We do not infer (A) from mere first *unconditional* intensity equality (always true prelimit) or incoming independent Haar weights relative to U.

Fix an arbitrary subsequence with original weak law P. All unweighted and marked laws are tight from exact first intensities. Extract jointly the original X, its iid mean-one exponential incoming marks, and the real escaped broad Hilbert tag G as in the maintained tagged construction `late_levy_escaped_gauge_tag_full_sine_mixture_relaxation.md` §3 (SHA03faaf0f…). The canonical spatial PV exists automatically for finite-intensity stationary point laws by the root ergodic Hilbert transform proof SHA42362744…. The incoming conditional iid marks are independent also of G by uniform actual fixed-label Dirichlet limits. Its analytic Herglotz field, in line normalization, is H_X^can(z)+iG, with canonical vertical limit Λ (real, component count density) and therefore

    H_in(iy) → Λ+iG,        y→∞.                             (1)

This limit uses the two-sided density, Abel broad PV cancellation and independent positive mark strong law. The tag is translation invariant in the joint limiting law. Fix the same initial subsequence and vector for all phases in J_0. By countability we may further extract joint weak output marked/unmarked laws and their Poisson real fields for those phases. Every limit retains (A). Exact finite interlacing changes interval counts by at most one (or bounded two with cyclic conventions), so all these stationary Y_φ have the SAME component count density Λ as X, by passing to rational continuity intervals and then taking interval length→∞. Original finite intensity one gives EΛ≤1; Λ=0 components are vacuum under stationarity and finite intensity.

For each finite-dimensional aperture Herglotz transform use S=(H−1)/(H+1). The exact finite Clark formula (TRACE2025 Eq5) under the physical rank-one reflection is

    S_out=e^(−iφ) S_in,   H_out=(1+S_out)/(1−S_out).           (2)

For Λ>0, the limiting incoming Re H_in(z)>0 at every interior probe, so (2) is continuous there. The real output fields have integrable Poisson tails uniformly in N by actual exact total aperture mass and uniform origin, with no covariance assumption on outgoing marks. Therefore their limit agrees with the Poisson integrals of M_φ. At vertical infinity the latter converge in L¹ and almost surely (or in probability) to the stationary component **marked** density Λ'_φ by ordinary positive Poisson averaging and first-moment ergodicity. The conditional marked density may be random even given Y_φ: (A) alone does NOT imply Λ'_φ=Λ pathwise. But for any bounded function ψ(Λ), measurable from Y_φ, integrating (A) over a unit interval and applying stationary ergodic density, or taking conditional expectation of broad Poisson limits in L¹, gives

    E[Λ'_φ | Λ]=Λ.                                          (3)

This is exactly the amount of first-mark renewal needed for the following density calculation.

## 2. Cauchy transform of the hidden gauge pins each positive component density

On Λ>0, evaluate the real part of (2) in the limit (1). Elementary scalar algebra gives

    Λ'_φ = Λ / [(cos(φ/2)−G sin(φ/2))² + Λ² sin²(φ/2)],      (4)

up to a simultaneous harmless sign of G corresponding to the chosen orientation of the conjugate kernel. With the convention (2) one can derive (4) directly by writing H_out=(H cos(φ/2)+i sin(φ/2))/(cos(φ/2)+i H sin(φ/2)), whose real part is Re H/|cos+iH sin|². Output real-field identification above justifies this limit on positive Λ; no need to evaluate the Möbius map at possible zero-density singular components. Together (3) and (4), for almost every fixed conditional λ>0, give

    E[ ((G−h)²+λ²)^−1 | Λ=λ ] = (1+h²)^−1,                 (5)

where h=cot(φ/2), for all φ∈J_0. Use countability to choose one full conditional probability set of λ for all these equations. For such a λ, the left function in complex h is holomorphic on |Im h|<λ: each integrand has poles only at G±iλ, and on every smaller strip its absolute value is bounded by (λ−|Im h|)^−2. Dominated Morera (or uniform local holomorphic integration) applies to the probability law of G. The right function is holomorphic on |Im h|<1. Since the h-values from J_0 accumulate in a nonempty real interval, identity theorem gives (5) for every real h. Integrate over h∈R; by Tonelli the left integral is π/λ, independent of G, whereas the right integral is π. Thus λ=1. At h=0, equation (5) with λ=1 becomes E[(1+G²)^−1|Λ=1]=1; hence G=0 almost surely on that component. We have proved

    Λ∈{0,1} a.s.,      G=0 on {Λ=1}.                         (6)

No mark-density concentration or first-intensity preservation was assumed. The possible vacuum component may still carry an escaped gauge irrelevant here. If no first intensity was lost, EΛ=1 already eliminates vacuum. If all components are vacuum, the mixture conclusion is immediate and the nontrivial detector stated later rules it out.

## 3. Restrict to the positive component and transfer the first-mark hypothesis densely in phase

If P(Λ=1)>0, denote the stationary conditional unweighted law given Λ=1 by P_+, and consider the conditional output laws Q_φ and their marked companions on the same event. By (6), the incoming gauge is zero, the component density is one, and incoming label marks remain iid exponential under this restriction. Hence these conditional output laws are exactly the canonical unit-density bead/Clark transitions T_φ P_+ and their SAME-aperture marked fields, by the prior rooted weak rank-one theorem and the marked Herglotz comparison. In particular for every φ∈J_0 their conditional first-mark property survives: Λ=1 is measurable from Y_φ, and (A) may be restricted to that event.

To make variation in phase rigorous without conditioning finite roots on a hidden asymptotic event, use the standard finite realization of P_+ from this cycle: sample a long period block, edit the o(N) count discrepancy using density one, periodize, and use one common root. This gives random finite arrays (independent of fresh auxiliary Haar marks) with exact count N per period and weak law P_+. The canonical weak rank-one theorem identifies each genuine phase's unweighted output, and its marked Poisson fields are identified by the exact Clark transform on the strictly positive incoming canonical field. These output marked laws are continuous in φ on any compact interior arc: joint finite lists of interior fields are continuous by (2), and positivity, tightness from first intensity ≤1 and integrable tails determine the outgoing marked measure via the usual Poisson approximate identity. Unweighted output continuity follows by the same root-in-gap continuity. All output marked limits of this realization have component density one: incoming H_in(iy)→1, so exact scalar Clark H_out(iy)→1 for every φ; the real Poisson limit is the marked vertical density. Thus all of these limiting marked first intensities equal one. This also supplies, at every fixed φ, uniform integrability of each nonnegative compactly supported finite marked mass (finite expectations match weak-limit expectations). The unweighted counterpart follows from interlacing preserving unit component density and exact finite intensity.

Now the conditional first-mark property extends from the dense subset J_0 to every φ∈J for these canonical conditional laws. Along φ_n→φ with φ_n∈J_0, weak joint continuity and matching first intensities give UI of compact marked/unweighted masses in this sequence of laws. Hence the mixed first moment identities from (A) pass to φ. In particular for the density-one finite realization and each fixed φ∈J the expectations of the mixed first-mark residual against any bounded continuous local unweighted G and compact f converge to zero, by weak joint convergence plus UI. No claim is made that the original unconditioned arrays themselves have uniform count moments without eliminating their potential vacuum component.

## 4. Eigenphase velocity turns the first-mark condition into PHASE-INVARIANT output laws

For the above finite realization write its outgoing unfolded eigenvalue labels y_a(φ) with a fixed common root. Along the rank-one unitary path, they can be chosen continuous nondecreasing (cyclic lifts), absolutely continuous, with

    d y_a/dφ = N |<v,e_a(φ)>|² /(2π)                        (7)

at differentiable simple labels. This follows by differentiating the eigenphase equation for V_φ and V'_φ=i vv* V_φ. At degenerate labels the aggregate velocity in their eigenspace is N||(Π_φ v)||²/(2π), the trace of the compressed rank-one generator; exact finite generality also follows by approximating U by a simple spectrum and taking bounded-test limits. Thus derivative formulas for symmetric smooth local statistics use the same aggregate M_(N,φ) as in (A); crossings and periodic seams do not change the integrated symmetric statistic. For any fixed nonnegative smooth compact function f on the unfolded real line, use its periodicization and the bounded Laplace test L_f(Y)=exp(−∫f dY). Its finite mean is absolutely continuous in φ and for a.e. phase

    d/dφ E L_f(Y_(N,φ))=−(2π)^−1 E[L_f(Y_(N,φ)) ∫ f' dM_(N,φ)].

The derivative absolute value is ≤ (2π)^−1∫|f'| by exact unit marked intensity, uniformly in N and φ, independent of eigenvalue crowding. Moreover for uniformly random common origin,

    E[L_f(Y_(N,φ)) ∫ f' dY_(N,φ)]=0

exactly: it is the average over the full origin period of the derivative of the same periodic unweighted statistic under translating the common origin. By §3 the difference between the two weighted expressions tends to zero at each fixed φ∈J where the velocity formula is being integrated; the continuous expectations of the fields can be used as a version for the derivative a.e. (its bounded integral identity suffices). The derivative bound and dominated convergence over a compact phase subinterval therefore imply that the limiting expected L_f(Q_φ) has the SAME value at every φ in that subinterval. This holds for every f in a determining smooth nonnegative family, hence

    Q_φ = Q       for all φ∈J.                              (8)

This proves actual phase-independence of the conditional output laws from first conditional mark renewal alone. It uses no re-drawn aperture weights on the output; (7) specifically uses the same v that generated the reflected unitary.

## 5. The leading Jacobi-dual coefficient identifies input and common output

Both P_+ and Q have unit component density. For each φ∈J, the exact finite cyclic Jacobi duality to the complete signed ratio hierarchy (`general_fixed_phase_jacobi_dual_stationarity.md` §§2–3, using primary Kieburg et al. Prop13) passes on the bounded real-centroid slice precisely as in that proof, now with different input and output laws. Indeed finite tilted Jacobi phase distributions concentrate at φ and the underlying weak rank-one transition is the true T_φ; their common output law is Q by (8). With c=−πcot(φ/2), probe Vandermonde J_p, and the usual signed balanced product expectations F_P(u,v),F_Q(u,v), for every fixed number p of numerator and p of denominator probes the exact limiting distribution identity on Re(Σu−Σv)=0 is

    ∏_β(c−∂v_β)(J_p F_Q) = ∏_α(c+∂u_α)(J_p F_P).          (9)

All bounded-slice canonical Hilbert and Cauchy–Riemann distribution derivative arguments are the same as the prior theorem; no moment of an unbounded transverse real-centroid direction is requested. Since (9) holds for a real interval of distinct c, every distribution coefficient of this degree-p polynomial identity vanishes (test against a compact smooth probe test, then polynomial uniqueness). Its LEADING coefficient c^p is simply J_p(F_Q−F_P). On distinct regular positive probes J_p≠0, so positive product expectations coincide; these determine the full weak stationary law. Thus P_+=Q. In particular P_+ is invariant under at least one actual fixed-level canonical bead transition T_φ, and the separately audited stationary uniqueness theorem of this cycle forces P_+=unit Sine₂. Together (6) proves that each original subsequential P is a mixture of unit Sine₂ and vacuum.

If EΛ=1 (first-intensity preservation), the vacuum probability is zero. Alternatively pick ONE fixed positive aligned determinant ratio Z_{a,b}, 0<a<b, with limsup finite actual expectation ≤Z_{Sine₂}(a,b)<1 as in the maintained exact detector. Its value on the mixture with vacuum weight p is p+(1−p)Z_{Sine₂}; positive ratio weak-law continuity with integrable tails gives the finite expectations' subsequential limit equal to this value. Hence the detector forces p=0. Either hypothesis yields full original weak Sine₂ along the sequence by the subsequence criterion. Pair UI and canonical J₂ still require the maintained separate UI transfer, not furnished by (A).

**Actual new target, exact limitations.** It is enough to establish the first conditional aperture mark balance (A) for the actual native rotated finite rank-one spectra across a dense phase arc, plus one first-intensity/no-vacuum pin. No higher output mark independence or unweighted reflected sine law is required. In a direct native formulation the mixed insertion ∫ f' dM can be measured by the real Poisson marked field with adjusted probe derivatives or as the exact phase velocity of the outgoing positive ratio statistic. The score remains an ACTUAL signed native observable at microscopic scales. Initial Haar/design aperture in the original eigenbasis, phase symmetry of a rigid clock, or unconditional trace/mass identities do not establish this conditional first-mark requirement. No native estimate, Sine result, or J₂ conclusion is claimed.
