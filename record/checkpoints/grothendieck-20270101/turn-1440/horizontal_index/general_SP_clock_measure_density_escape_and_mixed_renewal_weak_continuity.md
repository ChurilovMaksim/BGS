# Weak sign-preserving clock measure, exact density-escape atom, and mixed renewal continuity

**General theorem and actual detector.** For arbitrary deterministic finite unitaries with a single uniform microscopic origin, weak convergence of rooted eigenangle point laws (even losing first intensity) gives weak vague convergence of a bounded positive sign-preserving ratio clock measure at each fixed microscopic reflection scale. Its escaped positive-clock mass at frequency zero is exactly E e^(−tΛ)−e^−t, where Λ is the invariant component intensity of the limiting stationary law. Thus absence of this one scalar SP mesoscopic-prefix escape at ANY one t>0 pins deterministic unit density, without assuming Sine-intensity mixture. The exact cot renewal identity of `general_exact_cot_mixed_clock_renewal_and_native_negative_profile.md` gives a fully positive-measure weak convolution formula and a density-dependent pointwise (a.e.) upper bound for the mixed spectral measure. It produces a concrete native prefix/lower detector; actual native prefix absence remains open.

## 1. Bounded SP ratio coefficient measure at a fixed microscopic scale

Fix t>0 (Haar phase-Beta parameter, not physical frequency) and for N>t set v=t/N, c=1−v. Let A_v(z)=D_U(z)/D_U(cz), W_p(v)=|[z^p]A_v(z)|², W_0=1. Define positive finite measure

    σ_(N,t)=Σ_{p≥0} c^N W_p(t/N) δ_(p/N),
    σtilde_(N,t)=σ_(N,t)−c^N δ_0.                            (1)

For |z|≤r<1, elementary denominator identity

    |1−c zλ|²=c |1−zλ|²+v(1−c r²)

for each unit root λ gives exactly

    c^N |A_v(z)|²=Π_i [1+ v(1−c r²)/(c|1−zλ_i|²)]^-1 ≤1.   (2)

Parseval and r↑1 imply σ total≤1, σtilde positive. This norm cap is independent N, no eigenvalue regularity. At positive radial microscopic height s, r=e^(−s/N), its Laplace transform

    ∫ e^(-2s a) dσ_(N,t)(a)=E_θ Π_i [1+v(1−c r²)/(c|1−r e^(iθ)λ_i|²)]^-1.   (3)

This is the actual old determinant ratio at one depth difference, not a local random aperture or fictitious independence of positions. For a common-origin unfolded weak limit law P on R, stationary finite mean intensity ≤1 inherited from exact finite mean, standard periodic Poisson-to-line kernel comparison gives pointwise local factor

    v(1−c r²)/(c |1−r e^(2πix/N)|²) → t(t+2s)/(s²+4π² x²),   (4)

uniform on fixed compact x,s,t positive intervals. The finite wrapped root coordinates x in [−N/2,N/2) have exact first intensity one by uniform θ. For each fixed s,t, the factor argument for |x|≥R is ≤C_(s,t)/(1+x²) uniformly N large; thus expected sum over omitted labels O(1/R). Product truncation error ≤sum omitted nonnegative factors (log bound or product telescoping), independent count UI. On fixed compact root coordinates continuous nonnegative cutoff of the factor's log and usual vague weak convergence applies via bounded continuous exp(−<f,ξ>); finite local multiplicity allowed; then remove cutoff by the same tail bound. Thus

    F_P(s,t):=E_P Π_{x∈ξ}[1+t(t+2s)/(s²+4π² x²)]^-1
          =lim_N ∫ e^(-2s a)dσ_(N,t)(a).                     (5)

Infinite product well-defined a.s. since expected sum arguments finite. All s>0; t fixed and N eventually t<N. Uniform finite measure mass cap and vague compactness on [0,∞) yield subsequential measures, Laplace transforms pass by bounded tails e^-2s R; uniqueness of positive finite Laplace transforms (e.g. polynomials in e^-a dense on [0,1] after fixed exponential weighting, tails at infinity controlled) gives a single limit σ_(P,t). σtilde_(N,t) converges vaguely to σtilde_(P,t)=σ_(P,t)−e^-t δ_0≥0. This limit may gain additional zero atom from positive frequencies p/N→0; no assumption of uniform tightness at infinity needed. The map t↦σtilde_(P,t) weakly measurable because transform (5) continuous in t on positive compacts (local and tail dominated for product), with fixed total mass ≤1; equivalently approximate continuous compact tests by exponential polynomial tests using Laplace uniqueness and tightness after weighting. This permits later integration in t.

## 2. Component density is exactly the zero-frequency escaped atom

Let Λ be the invariant spatial component density of P: ergodic conditional expected number per unit length, equivalently a.s. limit of count in large intervals divided length by stationary ergodic theorem. Nonnegative Λ and EΛ≤1; no ergodic assumption on law or count UI at microscopic scale. For unmarked line Poisson kernel k_s(x)=2s/(s²+4π²x²), normalized integral over R=1, stationary finite first moment gives

    R_P(s)=Σ_{x∈ξ} k_s(x) → Λ in L¹ as s→∞.              (6)

Proof sketch with all low-density cases: approximate integrable scaled profile k_1 by step functions on finite interval with L1 error small; exact stationary first moment bounds expected error of the sums by intensity×L1 error uniformly s. For each step interval [a s,b s], a,b fixed, count/s→(b−a)Λ in L1 via stationary ergodic mean: for integer intervals use averages of integrable unit interval counts (L1 convergence by truncation of bounded functions, stationarity), and endpoints rounding contributes o(1) expected; intervals away origin are differences of two anchored interval counts, including negative direction. Sum fixed simple step weights, then approximate k_1, EΛ finite. This also handles atom multiplicities and vacuum components. No a.s. convergence of every s needed.

Log product in (5) is Σ log(1+b_s(x)), b_s=t(t+2s)/(s²+4π²x²) = (t+t²/(2s))k_s(x). Since max b_s≤t(t+2s)/s²→0 and EΣ b_s≤t+t²/(2s), the difference from Σ b_s has nonnegative absolute expectation ≤(max b_s) EΣ b_s/2→0. By (6), log sum →tΛ in L1, hence bounded exponent convergence gives F_P(s,t)→E e^-tΛ. Laplace transform limit as s↑∞ picks exactly σ_(P,t)({0}). Consequently

    σtilde_(P,t)({0})=E e^-tΛ−e^-t ≥0.                     (7)

For any single t>0, equality holds iff Λ=1 a.s.: by strict convexity of e^-t x, E e^-tΛ≥e^-t EΛ≥e^-t, equality first iff Λ constant, second iff EΛ=1. Thus the **extra positive-clock mass escaping to microscopic zero frequency** in the bounded SP clock measure is an exact density-loss / density-mixture detector, not merely an unbounded square-count moment or a vacuum-only criterion. More concretely

    lim_{ε↓0} limsup_N Σ_{1≤p≤εN} (1−t/N)^N |A_(p,t/N)|²
      = E e^-tΛ−e^-t                                      (8)

along a sequence with rooted weak law P, and same liminf with outer ε limit. Indeed Portmanteau on compact near-zero intervals in [0,∞) for positive σtilde converging vaguely (use continuity points of ε and continuous approximants); atom at0 included in limit, though finite-N p=0 removed. A native proof that (8) left is zero at one t (e.g. t=1) for every subsequence forces deterministic unit density without Sine-mixture premise. No such native bound yet proved. Merely vanishing fixed-p coefficients is insufficient: positive mass may escape on p_N→∞, p_N/N→0.

Sufficient actual raw trace condition: Re log A_v(z)≤−(N/2)log(1−v)≤C_t uniformly disk by (2), and |e^w−1|≤e^{max(Re w,0)}|w| from integral along segment. Since log A_v(z)=−Σ_{m≥1} (1−c^m) p_m z^m/m and 1−c^m≤m v, Parseval gives

    Σ_{p≥1} r^(2p) W_p(t/N) ≤ C_t Σ_{m≥1} r^(2m)|p_m|²/N².  (9)

Use r=e^(−s/N), first N→∞ and s→∞. If raw low-clock pair mass lim_{ε↓0} limsup_N N^-2 Σ_{1≤m≤εN}|p_m|²=0 AND a uniform positive-height trace energy tail bound to remove higher scaled clocks, (9) yields SP prefix absence. Without a high tail bound, one can also prove directly with finite coefficient recurrence or de la Vallée Poussin only if additional Hardy control; no such assertion here. Existing short logarithmic clock trace estimates do not alone bound the entire mesoscopic range 1≪m≪N. In particular rigid q_N-spaced clusters (q_N→∞, q_N=o(N), all eigenvalues concentrated on q_N locations with equal multiplicity) have fixed-m p_m/N→0 but vacuum limit, hence (8) extra mass 1−e^-t. The new detector identifies the necessary low-frequency SP failure in all such countermodels; not a claim old short-time estimates suffice.

## 3. Exact mixed renewal weak measure formula and density-dependent upper bound

Write ν_N^mix=Σ_{m≥1}(Q_m^mix/m²)δ_(m/N). The exact renewal of the companion gives

    Q_m^mix/m²=4π/(N+m) − Σ_{p=1}^{m−1}(4π/N)(m−p)
                  ∫_0^1 (1−v)^(N+m−p−1) W_p(v)dv.

Use v=t/N and c=1−t/N in positive transfer term; for n=m−p≥1 its integrated mass on compact continuous nonnegative output test f is

    4π∫_0^N ∫_{a≥0} [ Σ_{n≥1} (n/N)/N ·(1−t/N)^(n−1) f(a+n/N) ] dσtilde_(N,t)(a) dt.   (10)

Here a=p/N, positive p only. For each fixed t∈(0,∞), bracket is Riemann sum converging uniformly in a on its relevant compact support to ∫_{l>0} l e^(−t l) f(a+l) dl. With σtilde weak convergence and mass cap≤1, integrated against a for fixed t converges (uniform support a≤max supp f); f continuous on [0,∞), extend zero outside positive compact if desired. Near t=0 in finite bounded t interval, bracket absolute≤||f||∞ C_b (n/N≤b) independent N,t, so dominated convergence there. For t≥T up to N, even sum over ALL n gives exact bound

    Σ_{n≥1} (n/N)/N (1−t/N)^(n−1)=1/t²,

thus tail of (10) ≤4π||f||∞/T uniformly N. The corresponding limiting kernel ∫_0∞ l e^-t l dl=1/t² also bounds limiting tail. Hence full actual renewal transfer converges on every fixed continuous compact output test; no signed convergence inference or count UI required. Universal zero-clock source sum tends Riemann density 4π/(1+l). We obtain EXACT weak mixed measure formula (consistent with independent positive Laplace transform of spectral_positive):

    ν_P^mix(dl)= [ 4π/(1+l) −4π∫_0∞∫_{0≤a<l} (l−a)e^(−t(l−a)) dσtilde_(P,t)(a) dt ] dl.    (11)

Fubini for positive transfer and uniform compact mass justifies density a.e. It is nonnegative a.e. because finite Q_mix≥0, not because arbitrary input σ would satisfy it. The p=0 extra atom from (7) alone consumes incoming mass density

    4π l ∫_0∞ e^-tl (E e^-tΛ−e^-t)dt
      =4π l [E(1/(l+Λ))−1/(l+1)].                         (12)

For l>0 integrals finite; Jensen ensures nonnegative. Dropping all other positive transfers yields general density cap

    0≤ dν_P^mix/dl ≤4π E[ Λ/(l+Λ) ] ≤4π/(l+1), a.e. l>0. (13)

The last inequality by concavity in Λ and EΛ≤1. This covers ANY stationary weak law (including partial vacuum), no Sine mixture assumption. Equality with final universal cap at any fixed l where density defined requires deterministic Λ=1 by strict concavity/increase; not asserted sufficient since other transfer mass may consume it. For pure vacuum Λ=0 all mixed output mass vanishes as known. This is compatible with unit-sine reference density not achieving universal cap, so a lower comparison to cap is stronger than Sine and not expected generally. The useful density criterion is zero extra SP atom (7),(8), not claim mixed cap must saturate. Formula (11) also identifies how mesoscopic-prefix escape at p/N≈0 is converted by negative renewal into a whole absolutely continuous output deficit (12), rather than invoking weak Laplace transform sign heuristics.

**Actual native target remains sharp:** demonstrate (8) left vanishes for one fixed t, or evaluate old positive bounded mixed detector lower enough for independently classified intensity mixture. Renewal alone cannot disprove vacuum since general deterministic clustered clocks satisfying coarse short trace constraints saturate zero-clock renewal loss. Complete native sign-preserving coefficients and low-clock raw energy still lack the needed estimate; no actual Sine2 or J2 closure inferred.
