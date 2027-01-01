# Mixed-corner logarithmic density refinement removes the local radial Schur logarithms

**Analytic candidate and fixed-proportion selected application.** In the actual normalized product charts of TRACE599, exact log density is the four-corner unstable multiplier cocycle D_φ. Using the exact log-Lipschitz derivative of φ furnished by 655d7612, its *rescaled stable modulus* on a chart of width δ is O(δ² h(log²(e/δ)+log²(e/h))), much smaller than the generic chart log-Lipschitz constant O(δ). This makes the genuine stable row half-density divided by its area derivative nearly constant with a quantitatively small oscillatory remainder. With smooth membership masks and a pure-unstable **bare** radial product pulse, the true local row envelope has bounded L1 Schur mass and a small tail at δ=(log N)^−a, a>2. Two forced separated edges of every nontrivial relative cycle then yield an all-q summed proper-loop pressure tending to zero at a sufficiently small FIXED t=p/N, not merely shrinking t. Combining the actual open-flight canonical weighted class and local word polymer transfer would give its signed direct SP subtotal o(1) even on p≤η N for some fixed η>0 (η<1/2), still a selected common-flight geometry, not full original SP. This note proves the analytic local/pressure mechanism and identifies exact additional physical pulse/row support requirements; it should be independently checked before any fixed-fraction physical claim. No classical bundle regularity novelty or BGS closure.

## 1. Mixed-corner modulus of exact density, not generic chart regularity

Write actual normalized oriented chart Ψ_a(u,s), area density q_a, frame e_u,e_s, one-step unstable multiplier r1>5, φ=log r1. By exact determinant-one axis normalization and four-corner identity TRACE599 §2(5),(7), with a=Ψ(0,0), R=Ψ(u,0), S=Ψ(0,s), b=Ψ(u,s),

    log q_a(u,s)=D_φ(a,b)
       =Σ_(n∈Z) [φ(F^n R)+φ(F^n S)−φ(F^n a)−φ(F^n b)].

Signs do not matter in estimates; q=1 on axes exactly. The true φ is C¹ with log-Lipschitz derivative by 655d7612 (frame C^{1,ω}, smooth F and first-component multiplier). Therefore W^s(z)=Dφ(z)e_s(z), W^u(z)=Dφ(z)e_u(z) have modulus ω(h)=h log(e/h), and actual chart tangent factors A(u,s),B(u,s) have the same log-Lipschitz modulus, with uniform positive bounds on a fixed local cover. These are exact chart functions, not smooth approximations.

We show for |u|,|s|,|s+h| in a sufficiently small fixed chart the mixed increment bound

    |log q_a(u,s+h)−log q_a(u,s)|
       ≤ C |u h|[log²(e/|u|)+log²(e/|h|)] .                (A)

Zero variables interpreted by continuity. Constants uniform in base a. This is obtained by treating forward and backward orbit tails asymmetrically, integrating in the *contracting* leaf variable of each tail.

For n≥0, differentiate the two φ terms at varying s along the stable leaf (the two s=0 terms cancel in the increment). For z=Ψ(u,s), z0=Ψ(0,s) on the same unstable leaf, exact frame covariance gives derivative

    ∂_s(φ(F^n z)) = B(u,s) r_n(z)^(-1) W^s(F^n z).

Compare to B(0,s)r_n(z0)^(-1)W^s(F^n z0). Let n0 be the last step before the unstable segment from z0 to z expands to a fixed small radius ρ0. For all n≤n0 exact normalized axis covariance centered on z0 (and its iterates), bounded chart derivatives give distance at time n comparable to |u| r_n(z0). The accumulated variation of log r1 along these two orbit points is bounded by geometric sum of previous distances (r_j grows≥5), hence |log(r_n(z)/r_n(z0))|≤C |u|r_n(z0). Consequently multipliers comparable, and difference of their reciprocals ≤C r_n(z0)^(-1)|u|r_n(z0). Also B(u,s)−B(0,s)=O(ω(|u|)), and W^s difference O(ω(|u|r_n(z0))). Altogether the derivative difference at n≤n0 is bounded by

    C |u| log(e/(|u| r_n(z0))) + C ω(|u|) r_n(z0)^(-1).

The first sum over n≤n0 is O(|u| log²(e/|u|)), since r_n grows at least 5 each step and n0=O(log1/|u|). The second sum O(ω(|u|)). At n0 actual r_n(z0) and r_n(z) are ≳1/|u| and comparable, thereafter each grows at least5 per step even if unstable pair far apart, so the sum of derivative magnitudes in remaining tail is O(|u|). This argument is uniform in s in fixed small chart (the initial unstable gap along that leaf comparable to |u| and the local lens radius fixed). Integrating derivative difference between s and s+h gives forward contribution O(|u h| log²(e/|u|)). Termwise integration is valid because the bound on SUM of absolute derivative differences is uniform along intervening segment; individual terms C¹ in leaf coordinates.

For n<0 apply EXACTLY the counterpart with F^-1 and integrate derivative in unstable coordinate u instead. The compared points Ψ(r,s),Ψ(r,s+h) are on a common stable leaf of F, hence expanding leaf of inverse; their initial gap comparable to |h|. Its true inverse expansion is R_m(z)=r_m(F^-m z)>5^m, and the unstable (of F) differentiation at F^-m z gives A(r,s)/R_m(z) times W^u. Swap stable and unstable in the preceding derivative sum, replacing |u| by |h|; use the actual Lipschitz log inverse one-step expansion φ∘F^-1 and same normalized reciprocal chart covariance while pair in lens. Sum differences of these u-derivatives ≤C|h| log²(e/|h|), uniformly r between0,u. Integrating over r gives backward contribution O(|u h|log²(e/|h|)). This proves (A). Distortion estimates use exact pointwise cocycle growth and uniform local chart bounds until expansion exits, followed by uniform contraction of inverse derivative tail; no near-zero exponent interpolation or smooth transverse second derivative is assumed.

In particular at |u|,|s|≤L δ, |
log q|≤C δ² log²(e/δ) by comparing s=0 and (A), and for scaled stable difference h=δ h' with |h'|≤C,

    |q_a(u,s+δ h')−q_a(u,s)|
        ≤ C δ² |h'| [log²(e/δ)+log²(e/|h'|)],              (B)

using bounded q and monotonicity of x log²(e/x) on sufficiently small interval to make the estimate uniform even tiny u. Same for any smooth function of finitely many q's and their positive interval averages in u, with constants uniform on bounded density range. This is the desired actual mixed-corner improvement; generic log-Lip first derivative of product chart alone would only give O(δ) scaled regularity and is insufficient for the two-far-edge pressure below. The proof uses the classical exact four-corner identity and classical bundle regularity (not claimed newly discovered), but supplies a directly usable mixed logarithmic bound for the actual native connector.

## 2. Exact row area change and bounded normalized Schur mass

Take normalized atlas chart of physical width Lδ, δ=(log N)^−a, fixed a>2 (will allow small extra powers for conjugacy below), K=Nδ². In scaled variables v,w for unstable labels and S stable coordinate, true row phase is the exact area difference Q(δv,δS)−Q(δw,δS). Set b=|v−w| and for b>0 define monotone scaled phase coordinate θ(S) as this difference divided by δ² b, subtract a fixed additive constant; |θ'| is the positive average q of intermediate unstable interval, bounded between fixed positives. Under exact change θ, normalized classical stable amplitude becomes

    A(v,w,θ)= [sqrt(q(δv,δS)q(δw,δS))/q_average] · m(v,w,S(θ)),

where m is a product of the smooth chart membership masks at the two respective row marks, possibly anchor atlas χ, with support strictly inside the stable chart interval. These masks originally smooth in physical coordinates at δ scale; composition with actual product chart C^{1,γ} any fixed γ<1, scaled derivative bounds uniform. θ inverse C^{1,γ} uniformly because q positive log-Lip; hence m in phase coordinate C^{1,γ} uniformly and its zero extension C^{1,γ} (smooth masks away from interval endpoints). The ratio in square brackets is (1+R(v,w,θ)), with sup≤Cδ²log²(e/δ), and stable increment modulus (B) still valid after monotone Lipschitz phase inverse. Its multiplication by m retains that small modulus and sup. Principal stable Fourier integral of m has size ≤C(1+|Kb|)^{-(1+γ)} (integrate derivative then L1 Hölder translation). Error via ONE translation at frequency Kb has size

    Cδ² log²(2+K) min(1,(Kb)^−1)

using (B) for |b|≤C and |θ|-shift 1/(2Kb), and trivial sup when Kb≤1. This is an upper; no sign cancellation from approximate density omitted. The true actual finite-atom endpoint and literal scalar feedback row corrections have sup ε_N=O(J/N²+δ^β/N+N^-2 log N) (as in c17250ed), bounded absolutely within a single stable integral, yielding additional normalized kernel K ε_N≪δ² log²K under J≤N^c with c<1. Thus the exact normalized Gram row, after stable integration and incorporating its Nδ² factor from both coordinates, has envelope

    G_K(b) ≤ C K min(1,(Kb)^(-1−γ))
             + C δ² log²(2+K) min(K,1/b) + C K ε_N .       (C)

Stable masks are fully smooth with plateau in the allowed chart interior; a hard chart endpoint cutting the stable integration at nonzero amplitude would introduce a leading 1/b term with no δ² prefactor, so this hypothesis is essential. The canonical atlas/product-pulse construction can use exactly these smooth membership gates (as in local-word polymer draft), not hard outer chart edges. If radial gate depends on anchor stable coordinate, its leading variation may create a larger Oδ error; here we use the exact BARE conjugacy radial product pulse of prior TRACE1512/1515, which depends ONLY on unstable labels in a true product chart (inverse conjugacy sends stable leaves to bare stable leaves). Hence no stable dependence of radial pulse on any row, and its u masks remain bounded for the later path estimates. Anchor χ smooth physical partition does not break (C).

From (C), integrate normalized b over a fixed bounded range: first term uniform O(1), second term O(δ²log³ K), third Kε_N=o(1). Since a>2, row absolute Schur L1 bounded by C independent N. This is an elementary row bound with no unsupported rough FIO operator-norm theorem. At b≥b0>0 (possibly polylog-small), far sup and far L1 are bounded respectively by

    S(b0)≤C[K^-γ b0^(-1−γ)+δ²log²K/b0+Kε_N],
    T(b0)≤C[K^-γ b0^-γ+δ²log²K log(C/b0)+Kε_N].        (D)

Every bound retains the actual scalar correction through its sup estimate inside the stable integration; do not throw N^q global amplitude errors at the final sum.

## 3. Two far edges give vanishing low-cycle pressure at fixed small t

Choose pure-unstable BARE exit radius tildeδ=δ^(1/α_c), where α_c=.98 is a fixed bi-Hölder exponent of actual conjugacy and inverse as used in TRACE1512. The actual physical unstable span of supported marks ≤C δ by inverse-conjugacy bound. Enlarge true atlas rectangles by a fixed safety constant as usual. Conversely pulse support some bare span≥c tildeδ, hence corresponding physical unstable span≥c δ^(1/α_c²) by the forward conjugacy Hölder bound, with exact stable labels independent of stable coordinate. Closed q-cycle of unstable edges must have at least TWO distinct directed edges of magnitude ≥c δ^(1/α_c²)/q²: path from anchor to far mark has a large edge ≥span/q, and closure balancing that edge in the signed sum forces another of magnitude≥span/q². Thus in normalized b variables two forced edges have b≥b0=c δ^ζ/q², ζ=α_c^(-2)−1<.05. This is a conservative lower scale; no linear equivalence of bare and true coordinates asserted.

After independent exact stable row integrations, pulse and chart masks bound unstable-domain product by1 and ensure these forced edges (sum q² possible ordered choices). Drop first forced edge with sup S(b0); remaining path use independent L1 integration row by row, using T(b0) on second forced edge and uniform Schur C on the rest. Number of atlas charts O(δ^-2), remaining final variable bounded range. Hence for q≥2 (q=2 two directed edges on same variables, still one remaining after deletion)

    |Z_q| ≤ C^q q² δ^-2 S(b0) T(b0)                       (E)

up to the exponentially small or local row-defect corrections separately handled by the physical polymer expansion; for the clean exact local kernel (C) includes actual scalar/density corrections. For all q also use only ONE forced edge and path Schur to obtain |Z_q|≤C^q q^C δ^-2 max S(b0). When b0 very tiny (q large) crude b0^-1≤poly(q)δ^-ζ gives uniform

    |Z_q|≤C^q q^C [δ^(-2−ζ(1+γ)) K^-γ+δ^-ζ log²K+δ^-2 Kε_N]
          ≤ C'^q q^C (log N)^C_a .

All q≥2, not just fixed q; polynomial chart and q factors absorbed. For low q≤C0 loglog N, (D) and δ=log^-a give from two far edges

    δ^-2 S T ≤ poly(q) [o(1)_polynomial_N + C δ^(2−ζ) log^4 N log(C q/δ)
                                + C δ^small correction],

where K^-γ terms polynomially small in N with only polylog multipliers, scalar Kε_N=O(δ^(2+β)+Jδ²/N) harmless against δ²log²K. Choose fixed a sufficiently large, e.g a=4 for ζ<.05, so δ^(2−ζ) log^4N loglogN→0 polynomially in log N. This is why the mixed-corner δ² remainder is critical: generic δ logδ error in (C) would leave no small factor after atlas δ^-2 and two far edges. Consequently for every fixed sufficiently small η>0 with C' η<1/2, split the proper log pressure Σ |Z_q| (Ct)^q/q at q0=C0 loglog N, t≤η. Low part tends zero by (E) with uniform polynomial q times geometric weight; high part tends zero by choosing C0 enough to beat fixed log^C N factor. All q≥2 and arbitrary true physical degree ceiling included. On a slightly larger small t disk same bound. Thus true clean canonical class generator ratio H(u)/H(−v)−1 and its Euler derivatives are o(1) in coefficient ℓ1 on the actual Beta simplex of a small fixed t≤η. Then exact Beta principal/cutoff (e1304926/090eb0c8) yield complete clean class |F_p|≤o(1) b p (for supported p≤ηN), normalized sum O(η²)o(1), after actual L_N; relative local word polymer defects, if verified for this geometry and uniformly small pressure majorant, likewise negligible coefficients. This would give actual canonical weighted selected low-SP deletion for a fixed positive fraction, stronger than b3f5f12b. No engineered area cap.

## 4. Physical prerequisites and caveats for the fixed-fraction application

Bare unstable radial product pulse telescopes exactly under synchronized slide (prior TRACE1512/1515 and c17250ed) using actual bare edge covariance; common-chart span at admitted endpoints and monotone stable/unstable components ensure physical local validity as in prior proof. Raw Planck proper chart cover still advances O(logN) until exit; choose δ=log^-a with a>2, so the older simple union exclusion over O(logN) raw center iterates with margin Cδ R^C is already o(1), no need stopped-map comparison to bare threshold. Actual normalized unstable span at pulse is ≤Cδ even though the lower bound is weaker; exact true anchor covariance bounds center spread by Cδ R^C via initial proper gap and ensures safe atlas and buffers. All membership masks smooth plateau inside enlarged charts, actual cut weights depend only local marks, preserve raw weight1; this can use the local word polymer8ac1aa90/6b1efb12 and exact physical locality1094cfd6 (must be checked for q-specific forced edge estimate and actual masks). For r-word defect-corrupted stable rows one pays polynomial factor even for (C): the positive **chosen majorant** may be enlarged by a baseline K ε'_N ≥N^-C (small enough no pressure loss) to retain lower bound, then each missing row costs N^C; losing two forced-edge constraints on an affected cycle similarly ≤N^{O(1)} relative to a numerical upper bound enlarged by N^-C. Untouched clean cycles retain both distinct far edges, product pressure majorant (E) small at t≤η; correlated endpoint multiplier class sum can be bounded by exact cycle count as root polymer b4eb2c60 rather than crude max when A_q polynomial q and log factors. Thus no clear spectral-algebra obstruction to carrying local defects through this fixed-fraction improvement, provided all exact physical local expansion prerequisites hold.

No finite reflection is needed for p≤ηN with η<1/2. If extending to p~N, one must separately control original finite triangular projection and reflected numerator variables (do not use current evaluated real positive ratio argument there). The radial weighted canonical ensemble still only contains good genuinely common-flight linked profiles and its buffered raw coverage, not arbitrary unmatched primitive records. A complete primitive partition or direct remaining signed positivity estimate is required for actual density/Kac and Sine₂. The analytic estimate (A)–(E) should be independently checked; until the fixed-fraction physical applicability combined with endpoint/mask defects is checked, treat this final application as a candidate, not an admitted theorem.
