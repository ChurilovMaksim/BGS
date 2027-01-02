# Exact one-height Sine pair saturation AND Sine Poisson entropy do not force the mixed cubic loop
**General no-go theorem, not native BGS counterexample.** There exists a sufficiently large fixed microscopic height s>0 (indeed every sufficiently large s works) and deterministic simple unitary spectra along N=41^n, with uniformly bounded local counts, uniformly bounded cot Herglotz fields on each fixed positive-height compact, and every weak ergodic component of intensity one, such that at this height
    L_N(s) → (1−e^-2s)/(4s²),
    E[Y_N log Y_N] → E_sine[Y log Y],
yet the imaginary first mixed β=2, p=2 loop residual converges to a strictly positive constant. Its limiting value can be made arbitrarily large across these examples. In particular **any** sequence of common-origin events of probability 1−o(1) leaves the same nonzero loop residual (and bounded moment denominator); the Bourgade–Huang truncated criterion cannot be deduced from these two exact scalar pins. The universal entropy-dissipation bound and all finite unitary split-join/secular identities of course still hold. This gives a precise information obstruction even with no density loss, no rare large-count escapes, and no exact spectral degeneracies.

Use the maintained intensity-1/π cot convention at w=is/2: Z_N=X_N+iY_N. Positive field Y_N is the mean circle Poisson sum. Its exact full-origin pair identity is E Y_N²=1+2L_N(s). Same-half-plane analyticity gives E Z_N³=−i, and the imaginary mixed residual of 71870cbd after full angular averaging is therefore
    Im E F₂=(4/3) E Y_N³−4/3−2/s².                        (1)
We will match the exact Sine value of E Y² and its entropy but arrange a huge E Y³. All comparisons use the same fixed height s, no varying-height substitute.

## 1. Sine entropy lies strictly in the required intermediate range
For intensity-1/π Sine₂, let Y=Σ_x f_s(x), f_s(x)=(s/2)/(x²+(s/2)²). Then E Y=1. The sine projection kernel K(x,y)=sin(x−y)/(π(x−y)) has Fourier multiplier 1_[-1,1]. Its determinantal variance formula and ordinary Fourier transform fhat_s(ξ)=π exp(−s|ξ|/2) give
    v=Var_sine Y=(1/2)∫_0^∞ min(ξ,2)e^-sξ dξ=(1−e^-2s)/(2s²).
Here the Fourier structure factor is min(|ξ|,2)/(2π), so all factors of the intensity convention are included.

We need the rigorous entropy approximation
    H_*:=E_sine[Y log Y] = v/2+O(s^-3).                      (2)
A short projection-DPP moment argument supplies it. With P the sine projection on L²(R), f=f_s a bounded nonnegative multiplier, write A=P f P, B=P f(I−P), C=(I−P)f(I−P). The determinantal Laplace functional is det_{ran P}(I+P(e^{tf}−1)P), by its absolutely convergent Fredholm correlation expansion for bounded integrable f. Expand its trace logarithm around t=0. Its second cumulant is Tr(BB*)=v, and the fourth cumulant is
    κ₄=Tr(P f⁴ P)−4Tr(P f³ P f P)−3Tr(P f² P f² P)
                         +12Tr(P f² P f P f P)−6Tr(A⁴).
The terms consisting solely of A cancel (1−4−3+12−6=0). Every other term in the block-matrix expansion is a trace of a length-four cycle starting/ending in P which visits the complementary block; it has at least two B/B* factors. By two Hilbert-Schmidt factors and bounded remaining operator factors, its absolute trace is bounded by v ||f||∞². All identities are justified by P f^j P trace class and B Hilbert–Schmidt from the variance formula; the finite block expansion contains only finitely many terms. Thus |κ₄|≤C v/s², because ||f||∞=2/s. The centered fourth moment is κ₄+3v²=O(s^-4), and Cauchy gives E|Y−1|³=O(s^-3). Finally for y≥0 the function h(y)=y log y−y+1 (with 0 log0=0) satisfies
    |h(y)−(y−1)²/2|≤C|y−1|³
by Taylor near1 and its elementary global growth elsewhere. Taking expectation proves (2).
Choose s sufficiently large that .4v≤H_*≤.6v, v small, and clock entropy −log(1−e^-2s)≤.02v, clock second-moment excess coth(s)−1≤.02v. We fix this s throughout.

## 2. Two types of auxiliary density-region laws, spanning pair and entropy values
For a local clock lattice of density λ in the **unfolded intensity-one coordinate**, the positive field under uniform local origin has distribution Y_λ=λ P_{e^-sλ}(x) with x uniform turn angle. At λ=0 take Y_0=0. This follows by the exact periodic cot/Poisson formula (the spacing in intensity-1/π coordinates is π/λ). Its moments are
    E Y_λ=λ,
    E Y_λ²=λ² coth(sλ),
    E Y_λ logY_λ=λ[logλ−log(1−e^-2sλ)].
The last identity is the single-kernel entropy of 71870cbd, and the second is Poisson Fourier Parseval. The formulas extend continuously at λ=0. Also E Y_λ³≥λ³ by Jensen.

Put target second moments V_±=1+(1±.1)v, bracketing V_*=1+v. We construct auxiliary mean-density-one **region mixtures** at each V_±. These are only intermediate laws used to approximate periodic patterns with actual density one, not the final ergodic components.

**High entropy region mixtures.** Mix an empty region of proportion 1−1/λ with a λ-density clock region of proportion 1/λ, λ>1. Mean field is one and second moment λ coth(sλ). The function λ coth(sλ) is strictly increasing on λ>0 (derivative [cosh x sinh x−x]/sinh²x>0 for x=sλ>0), so there is a unique λ>1 with λ coth(sλ)=V_± for our large s. Its entropy is logλ−log(1−e^-2sλ). Since V_±/coth(s)≤λ≤V_±, the choice of sufficiently large s ensures this entropy lies between .8v and 1.2v, uniformly for the two targets.

**Low entropy, high third-moment region mixtures.** Choose K≫1 fixed (later as large as needed). Mix a λ-density clock with λ∈[0,1] and a K-density clock of proportion p=(1−λ)/(K−λ), so mean is one. The second moment
    p K² coth(sK)+(1−p)λ² coth(sλ)
is continuous in λ; at λ=1 it is coth(s)<V_−, at λ=0 it is K coth(sK)>V_+. Hence for either V_± choose λ=λ(K) giving that exact target. Since p K² coth(sK) is bounded by V_±, p=O(K^-2), so λ→1 as K→∞. Then
    p K² coth(sK) → V_±−coth(s) ≥ .8v,
    H_low=pK[logK−log(1−e^-2sK)]
           +(1−p)λ[logλ−log(1−e^-2sλ)]
          → −log(1−e^-2s)<.02v .
At the same time E Y³≥pK³≥c v K for all sufficiently large K. Thus both low-entropy target laws have arbitrarily large positive third moment while their second moment remains V_±.

## 3. Replace each auxiliary region mixture by a fixed density-one periodic pattern
For either two-region law of §2, take a large integer period P, divide its unfolded circle into two blocks of lengths proportional to the desired region fractions, and place the number of labels in each block nearest the density times its length, adjusting one positive-density block by at most two labels to make the total EXACTLY P. Within each nonempty block place uniformly spaced labels at half-gap-centered positions, with that actual length and label count; an empty-density block is empty. Repeat the resulting pattern periodically. Thus this *single* periodic process has intensity precisely one, with bounded local counts (depending on the fixed maximum density K and the fixed block construction).

As P→∞ with the two densities fixed, a uniform local center lies arbitrarily far from the two boundaries with probability tending to one. In either region the local pattern then converges to its own clock lattice under its uniform local phase (or empty pattern), since the spacing converges to the desired reciprocal density. The positive Poisson field kernel has uniformly integrable spatial tails for these uniformly locally count-bounded patterns: outside a distance R the sum of f_s is O_{s,K}(1/R), uniformly in center and P, by summing unit intervals. Thus the positive field converges in law to the chosen region mixture. It is uniformly bounded in this P-family by the same count cap and positive kernel; hence its second, entropy and third moments all converge. No claim is made about the limiting real-part gauge for this auxiliary density construction, which is not needed for those three positive moments.

Choose one sufficiently large FIXED P for each of the four auxiliary laws, obtaining four actual periodic density-one patterns L^−, L^+, H^−, H^+. Choose their approximations sufficiently close that, for each entropy type, its minus second moment is below V_* and its plus above V_*. Both low entropies are ≤.1v, both high entropies ≥.8v and ≤1.3v, and both low third moments ≥c v K. The four periods are fixed once s,K and the error margins are chosen.

First interpolate between L^− and L^+ by a fixed probability weight to obtain a mixture with exact second moment V_*; its entropy remains ≤.1v and third moment ≥c v K. Independently interpolate H^− and H^+ to exact second moment V_*; entropy remains in [.8v,1.3v]. Both mixed stationary processes have ergodic components the original periodic density-one patterns. Now mix these two mixtures with a final fixed weight α of the low-entropy type to achieve exact entropy H_* (possible by (2)). Since H_*≤.6v and the high entropy is ≥.8v, while all entropies are nonnegative by mean-one Jensen, this final weight obeys α≥.2/1.3. We have constructed a stationary mixture of four fixed periodic density-one components with
    E Y²=1+v,   E Y logY=H_*,   E Y³≥c' v K.
Choose fixed K large enough that the last quantity is much larger than 1+3/(2s²). All component local count bounds are finite (may depend on K,s,patterns, not on N).

## 4. Deterministic odd-dimensional spectra with all truncations harmless
Realize the preceding stationary mixture by deterministic circles of unfolded length N=41^n. For each of its fixed patterns with integer period P_i and selected mixture probability θ_i, concatenate floor(θ_i N/P_i) whole periods in a consecutive block; the leftover integer length r<Σ_i P_i is filled with r ordinary unit-spaced labels. Thus the total number of labels is EXACTLY N. For distinct spectra choose half-spacing positions in the periodic pattern blocks; if necessary perturb individual unfolded labels by o(1) to keep them distinct, or to avoid all nonzero balanced integer angle relations modulo 2π (choose a point off the countably many hyperplanes inside arbitrarily small independent open perturbation intervals). This can preserve exact simplicity and the qualitative absence of projective relations, without any assumed quantitative gaps. These spectra are not the literal native map.

Each pattern region is built from complete balanced periods, and there are only finitely many regions. Consequently their cumulative count discrepancy from length is bounded by a fixed constant D uniformly in N on every circular interval: complete periods cancel, and only finitely many incomplete endpoint pieces or the fixed leftover arise. The small label perturbations preserve a uniform discrepancy bound because the baseline local counts are uniformly bounded. This gives both local count UI of every fixed order and macroscopic uniformity.

It also ensures a crucial stronger property: the complete finite cot Herglotz field is uniformly bounded for every fixed positive-height compact, not just its positive part. Indeed with unfolded origin t=Nα/(2π), the kernel
    K_N(u)=N^-1 cot(πu/N−w/N)
has derivative in u of absolute integral bounded by C_K around the length-N circle at any compact off-real w: |K_N'(u)|≤C_K/(dist(u,u_0+N Z)²+c_K²) by the elementary circular sine bound, with u_0=Re(w)/π and c_K>0. Subtract the uniform-density integral (equal to i for w upper, −i for lower). The signed discrepancies have a periodic antiderivative uniformly bounded by D, since total mass equals N. Ordinary Stieltjes integration by parts on the circle yields |Z_N(w)−i|≤C_K D in upper half-plane, similarly below. The same holds for derivatives on smaller compacts by analyticity. Thus rare-origin removal cannot hide a nonzero bounded loop residual.

Under one common uniform origin, the local law of these concatenated spectra converges to the above four-pattern mixture. Boundaries have negligible fraction, and inside a block the origin has asymptotically uniform phase modulo its fixed period. Positive-kernel tails are uniformly O(1/R) by the local count cap. It follows that Y_N's second, entropy and third moments converge to the three matched/selected values in §3. Hence the exact pair identity gives L_N→v/2=L_CUE(s), and the entropy converges to the EXACT Sine entropy H_* at this height, not merely an upper bound or arbitrary reference value. Formula (1) gives a strictly positive limiting imaginary mixed residual, of magnitude arbitrarily large by the fixed K design. Because the fields and derivatives on this compact are uniformly bounded, replacing expectations by 1_(Ω_N) for **any** Pr Ω_N→1 changes each p=2 term by o(1). The retained denominator 1+E[1_(Ω_N)max|Z_N|³] is bounded, so the normalized mixed criterion cannot hold.

## 5. Scope and implications
This no-go satisfies the ordinary finite determinant, split–join contour and angular Fourier identities valid for every unitary. If desired take any scalar soft C_N=a_N I with relative QE defect exactly zero, no dark state, and the same scalar soft-outer positivity/readout assumptions; these depend only on unitary algebra and the scalar aperture, so do not exclude the example. All ergodic components here have density one: the unequal-density region laws were only auxiliary approximants, and every final periodic component has exact intensity one.

Thus even **exact pair saturation and exact Sine positive-Poisson entropy at a fixed microscopic height, together with good count moments, bounded Hilbert gauge, simplicity/projective independence if desired, and all general scalar identities**, do not imply the first mixed loop relation. The missing cubic value is genuine signed higher information. This does not exclude a theorem using additional actual dynamical input, nor claim the same pins at all heights or a specific derivative of Sine entropy; it addresses the proposed one-height principle.
