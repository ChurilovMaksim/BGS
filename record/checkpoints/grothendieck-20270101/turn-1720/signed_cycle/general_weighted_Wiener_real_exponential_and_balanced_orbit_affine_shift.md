# Polynomial weighted Wiener real exponentials and exponentially localized balanced-orbit affine shifts

**General lemma with actual application.** Let A_s(T^D) be Fourier coefficient norm Σ_n (1+|n|)^s |fhat(n)|. For bounded real f∈A_s with s>0, any fixed 0≤σ<s, uniformly t real ≥1,

    ||exp(i t f)||_(A_σ) ≤ C (1+t)^C.                  (1)

Proof: split symmetrically at K=ceil(t^(1/(s−σ))). The high-frequency part f_hi has t||f_hi||_(A_σ)≤C by weighted tail; exponential series and submultiplicativity give its exponential norm ≤e^C. Low f_lo is real trigonometric polynomial with all fixed C^j norms polynomial in K; exp(i t f_lo) has unit modulus and H^j norm polynomial in t,K by repeated differentiation. Choose integer j>σ+D/2, then Cauchy over Fourier coefficients bounds its A_σ norm by C||exp(i t f_lo)||_(H^j). Multiply the two exponential factors; they commute. No holomorphic strip for f or complex t asserted. Families with uniform A_s bounds allowed.

Actual bare structural conjugacy H=id+u, u∈A_s0 for s0≈1, from physical_native_actual_phase_encounter_array.md A4 and d2bd32f9 §1. Apply (1) to real n·u/|n|; e(n·x) contributes polynomial weight. Hence ||e(n·H)||_(A_σ)≤C(1+|n|)^C for ANY σ<s0. This also applies product H on fixed k tori and smooth physical operator-valued periodic f: its Fourier coefficients rapidly decaying in operator norm, so f∘H^k uniformly in A_σ. In particular compact Gevrey chart probabilities are exact A_σ in bare coordinates. This is stronger than unweighted A bound plus weighted exponential interpolation, which would not justify Gevrey composition; no fake fixed complex strip of structural H.

## Localized affine difference

Let χ real smooth cutoff in a fixed local lift of root variables z, equals1 on required smaller closure chart. If b(z) affine with constant/linear coefficients of size E≤Cδ, then shifted Schwartz Fourier transforms give

    ||χ(e(n·b(z))−1)||_(A_w) ≤ C min(1,|n| E)(1+|n|E)^w.   (2)

Indeed high |n|E: each modulated cutoff norm≤C(1+|n|E)^w by shifted frequency sum; small case use integral exp difference i(n·b)∫e(i t n·b)dt, compact cutoff polynomial factor scaled |n|E. No factor for real noninteger modulation other than this controlled shift. Multiplication by integer toral character e(n·L^t z) is isometric for ordinary A, and costs at most C (1+|n|)^w λ^(w|t|) in A_w. For f∈A_(q+2w), 0<w<q≤1 with q+2w within its available exponent, summing (2) gives localized shift difference at base L^t z

    ||χ[f(L^t z+b(z))−f(L^t z)]||_(A_w)
                       ≤ C ||f||_(A_(q+2w)) E^q λ^(w|t|).             (3)

For fixed reference base independent z the λ factor is absent. Ordinary A version with w=0 and any q>0 likewise. Larger local cutoff chosen once; on true root chart all identities exact, outside its support extension smooth. For real f, extension of local differences by real cutoff is real. These are finite scalar inequalities, no trace probability.

## Balanced time representatives on closed auxiliary roots

Actual application: old closed orbit split into retained reference arc R length b and removed reference A length l at same chart, close A alone to auxiliary bare period-l rooted point z, branch B=(I−L^l)z, retained fixed translation C. Old removed-start root x=(I−L^(b+l))^-1(L^b B+C), so

    x−z=(I−L^(b+l))^-1[(L^b−I)z+C].

Its variable stable coefficient O(1), unstable O(λ^-l). Constant local offsets controlled by full-crossing branch endpoint shadow; choose any eligible z baseline, affine coefficient estimates extend across fixed enlarged cutoff. At time t along removed arc, old bare point =L^t z+b_t(z) with affine size E_t≤Cδ(λ^-t+λ^-(l−t)). Retained old point similarly fixed retained reference + affine shift decay from both ends of b-long interval. On AUXILIARY true closed roots use exact L^l z=z on torus, so write L^t z as L^{t'} z, t'=t if t≤l/2, t'=t−l if t>l/2. Then |t'|=min(t,l−t) and E_t≤Cδ λ^(-|t'|). Applying (3) and summing t gives uniform weighted-A_w norm O(δ^q) for the full local real potential defect Σ_t[f(old removed position)−f(auxiliary closed position)], as q>w. Retained-leg analogous with fixed base. The balanced time representation is valid on EXACT auxiliary periodic root set; using L^t z unbalanced for weighted extension near late endpoint would be wrong. Uniform real local potential extension exponentiates at frequency N with POLYNOMIAL ordinary A norm by (1), even for FIXED macro δ. This avoids d2bd32f9's small mesoscopic δ condition for controlling finite-to-isolated exponential error; here keep exact FULL affine splice difference, not approximate it. For each of finitely many exact smooth physical path marks, use f∘H in A_σ and ordinary (2)-(3) to evaluate true old positions, not replacement by auxiliary root; their complete finite product A bounded. Matrix-valued chronological marks can instead expand exponentially localized ordinary A differences and use closed marked operator bound, as root proposed, but the finite-grid selector requires only finitely many scalar marks.

No claim for arbitrary discontinuous masks, nonclosed periodic-shift substitution, or complex phase exponents at t large; real phase and true auxiliary root lattice are essential. This supplies key polynomial norm step for exact literal signed removed branch grouping at fixed macro aperture, not a compensating target theorem or full BGS result.
