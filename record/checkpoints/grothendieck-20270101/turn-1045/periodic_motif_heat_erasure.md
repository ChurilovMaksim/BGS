# Determinant-exact periodic-motif erasure under true circular heat

**Status.** New independently derived general bound using the recovered exact rational-character diagonal and Casimir estimate (TRACE-2658 candidate). This describes a worst-case information-theoretic boundary, not the native fixed-map weak Sine2 theorem. It does not weaken the established fixed-positive microscopic-time retrospective result; the clock here diverges microscopically.

## Theorem

Let N=qk be odd, q,k positive integers. A motif is any q-point multiset of offsets a_1,...,a_q in [0,q), repeated at each position qℓ, ℓ=0,...,k−1, in the length-N spacing-one circle. Form unitary spectra x and y from two such motifs. A common rotation in spacing-one coordinates by a number δ in [0,1) can and will be used to arrange det x = det y: rotation multiplies the determinant by exp(2πiδ), and neither the rooted local law nor periodicity changes.

Let L_t^x and L_t^y denote the genuine U(N) class-heat likelihoods relative to CUE, at physical matrix Brownian time t with E B_t=e^(−t/2)I. Then for 0<t≤1,

    ||L_t^x−L_t^y||_2² ≤ 4(1+sqrt(π/t)) exp{−tk/4 + π²/(3t)
                                + (2N²/k)[−log(1−e^(−tk/4))]} .                 (1)

In particular, for fixed odd q, k→∞ odd, if t=t_N satisfies t_N² k→∞ then the full true heated spectra become indistinguishable in total variation, with bound exp[−(1+o(1))t_N k/8]. This remains true under common output rotation or any further Markov observation. A fixed sufficiently large constant t_N=C/sqrt(k) (C>2π/sqrt3) suffices for stretched exponential erasure.

Their original uniform-root microscopic weak limits may remain different, even when both sets are simple, uniformly separated and locally bounded, and both satisfy any prescribed uniform exponential trace envelope |p_j|≤C_a a^j, a>1.

## Proof

For the eigenphases exp(2πi(qℓ+a_r)/N), the geometric sum in ℓ gives p_j=0 for positive j not divisible by k. In particular every p_j for j<k vanishes and |p_{hk}|≤N. The same holds for y and common rotations. For each fixed a>1, N=qk≤a^k for all sufficiently large k; choose C_a to cover the finite initial exceptions.

Anchor the middle entry of any highest weight λ at m, and write λ=m+(α,0,−β_rev), with D=|α|+|β|, b=(|α|−|β|)/N. The rational character formula gives χ_λ(x)=det(x)^m R_{αβ}(p(x),conj p(x)), with R depending on power sums of indices at most D. Therefore χ_λ(x)=χ_λ(y) whenever D<k, using exact determinant matching and vanishing low powers. The normalized Casimir satisfies c(λ)≥(m+b)^2+D/2, by the two-region Casimir lemma in TRACE-2658. The class heat expansion and Haar character orthonormality give

    ||L_t^x−L_t^y||² = Σ_λ e^(−tc(λ)) |χ_λ(x)−χ_λ(y)|².

Bound squared differences by 2 times the sum of squared values, and extend the finite actual highest-weight partition family to the positive universal rational-character family, only for this upper bound. Uniformly b∈R,
Σ_{m∈Z} exp(−t(m+b)^2)≤1+sqrt(π/t). Indeed the theta sum is maximized at b integer by Poisson summation with nonnegative Fourier coefficients, then sum the symmetric decreasing Gaussian by the integral comparison. For D≥k, e^(−tD/2)≤e^(−tk/4)r^D at r=e^(−t/4). It remains to estimate M_r(p)=Σ r^D|R_{αβ}(p,bar p)|². The exact universal Wick/Mehler diagonal of TRACE-2658 says

    log M_r(p) = Σ_{j≥1}[−log(1−r^(2j))] + Σ_{j≥1}2 r^j |p_j|²/[j(1+r^j)].

The first sum is ≤∫_0^∞−log(1−exp(−tx/2))dx=π²/(3t), since its summand is decreasing and integrable (expand positive logarithm power series and integrate). The second sum is ≤(2N²/k)Σ_{h≥1} e^(−thk/4)/h=(2N²/k)[−log(1−e^(−tk/4))]. Apply the same bound to x and y; the two terms and factor 2 give (1). TV≤half the L2 norm over the Haar probability reference.

For fixed q and t²k→∞, the leading term −tk/4 dominates π²/(3t); the trace correction is O(qN e^(−tk/4))=o(1), since tk≫sqrt(k)≫log N. The theta prefactor has logarithm O(log k). For t=C/sqrt k, the exponent divided by sqrt k becomes −C/4 + π²/(3C), strictly negative if C>2π/sqrt3. No sharp lower threshold is claimed.

## Explicit different microscopic laws with no collisions

Take q=3. Motif A has offsets (0,1,2), motif B has (0,3/4,9/4). Both sum to 3, so their determinants are already equal. In the N=3k circles the first is exactly the spacing-one clock. The second has a 3-periodic gap pattern (3/4,3/2,3/4) and minimum separation 3/4. The common-root local law in either case converges to the corresponding periodic point process with random shift uniformly over one period (indeed all finite windows agree exactly once N exceeds the window diameter). They differ, for example use the probability of at least two points in an open interval of length 0.9: A gives zero; B gives a strictly positive probability from the two 3/4 gaps. Nevertheless (1) makes their full heated spectra indistinguishable at any t_N≫N^-1/2, including t_N→0, or at fixed physical t>0. The associated spacing-one heat age s=Nt/(4π²) diverges at least on the sqrt N scale, in contrast to the fixed-positive-s retrospective theorem's hypothesis.

More generally the same quantitative bound holds unchanged even when q=q_N and both motifs vary, provided the displayed exponent tends to minus infinity; thus information erasure applies to very large classes of periodic-approximation models, without claiming their exact relation to the literal BGS operator. The assumption of identical determinant is essential at vanishing physical times, and is verified rather than averaged away here.

## Scope and next criterion

Uniform exponential trace growth plus strong full heated law at physical t≫N^-1/2 cannot itself carry enough information to identify the original microscopic rooted law. For BGS one needs actual microscopic-time stationarity, tightness of a deheating inverse, or a mechanism ruling out such invisible high-character differences at native fixed micro age. This proof isolates the exact signed high-character scale: only D≥k distinguishes the two sources; Casimir attenuation defeats it at a diverging micro clock. It does not prove a threshold within the range t≪N^-1/2 or any impossibility for a fixed microscopic time.
