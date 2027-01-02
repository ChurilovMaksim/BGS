# Actual fresh broad/Haar local rank-one output comparison by two-height spectral-shift unsmoothing

Companion to1254bc83/d01c8e and5247ddc6/84def7de. It compares a single actual physical vs Haar fresh rank-one pulse at the SAME evolved state, in local point counts and bounded local tests, for finite phase cutoffs. The key is an explicit positive two-height Poisson combination with bounded first moment at microscopic scale. No global port coupling independent of origin, same-used-port inverse law, or full initial stationarity is asserted.

## 1. Exact spectral shift indicator and Poisson readout

For the rank-one unitary pulse V_φ=(I+(e^{iφ}−1)vv*)U, choose φ∈(0,2π). Standard finite rank-one cyclic interlacing supplies compatible old/new ordered lifts α_i,β_i with α_i≤β_i≤α_(i+1), Σ(β_i−α_i)=φ (zero-length intervals allowed under exact degeneracies). Let σ_v^φ(θ)=Σ_i 1_[α_i,β_i)(θ) on the circle. Intervals are disjoint up to endpoints, hence σ∈{0,1} a.e., total variation ≤2N, mean φ/(2π). Its distributional derivative is old counting measure minus new counting measure. These facts can also be obtained from the exact rank-one determinant ratio and its boundary spectral shift; no simple-spectrum premise is needed by continuous limits.

Let L(z)=log det(I−z V_φ)−log det(I−z U), branch analytic on disk and zero at0. Exact determinant lemma gives exp L(z)=1+(1−e^{iφ})(H_v(z)−1)/2. Fourier coefficients of σ from its derivative yield exactly for z=r e^(−iΘ):

    (P_r * σ)(Θ) = φ/(2π) − Im L(z)/π,

where P_r is normalized circular Poisson kernel. Sign follows directly from L(z)=−Σ_{n≥1}z^n[p_n(V)−p_n(U)]/n and σ_hat_(-n)=[p_n(V)−p_n(U)]/(2π i n). Since 0≤P_r*σ≤1, Im L lies between φ/2−π and φ/2. For phases bounded away from 0,2π this is a fixed interval strictly inside (−π,π), so L's imaginary part is the compatible principal logarithm argument, with no hidden branch at a negative-real axis crossing. The mark field compared is ABSOLUTE H_v, not just gauge-free differences.

## 2. Positive two-height kernel with microscopic first moment

Write P_τ(x)=sinhτ/(coshτ−cos x), with τ>0, normalized by d x/(2π), so P_τ=P_(e^-τ). Set K_τ=2P_τ−P_(2τ). An exact calculation gives

    K_τ(x)= 2 sinhτ(coshτ−1)(coshτ+1+cos x)
                /[(coshτ−cos x)(cosh2τ−cos x)] ≥0.

Its total integral is one by the known Poisson means. For small τ, on principal distances |x|≤π,

    K_τ(x)≤ C τ³/(τ²+x²)²,   ∫ D(x,0) K_τ(x) dx/(2π) ≤ C τ.

The bound follows from sinhτ≈τ, coshτ−1≈τ² and usual quadratic denominator estimates. Therefore for any circle BV function f,

    ||f−K_τ*f||_L1(normalized circle) ≤ C τ TV(f),

by translation variation inequality and positivity. For σ_v^φ, TV≤2N and τ=s/N, this costs O(s) uniformly over all spectra, ports, phases. Unlike single Poisson kernel, no logN loss occurs, because its leading far tail cancels in the positive kernel combination. K_τ*σ is explicitly a linear combination of the two rank-one log determinant phase readouts at microscopic heights s and2s, with exact total mean unchanged.

## 3. Fresh physical vs Haar local output at fixed finite phase cutoff

At an actual evolved state U with common uniform independent origin, assume the fresh physical broad Gaussian vs Haar coupling of absolute Herglotz coordinates at fixed finite heights and microscopic offsets (1254bc83 along Haar law, extended along physical law by d01c8e). In a single coupled preparation conditional on (U,Θ), match physical and Haar marked fields jointly at heights s,2s and the finitely many offsets y needed. Each marginal vector law is the proper fixed fresh physical or Haar law independent of Θ conditionally on U; the JOINT coupling is allowed to depend on Θ. Sample the SAME independent phase from any bounded-density distribution supported away from 0,2π (e.g. cot measure normalized at a fixed finite cutoff). At each offset, the two Poisson-smoothed σ readouts at s/N and2s/N agree in probability as N→∞, bounded by 1. The determinant phase readout is continuous in H at finite r, and in limiting closed right half-plane except where the ratio vanishes. For any limiting H the zero-denominator condition singles out at most one phase, so the common absolutely continuous independent phase makes this exceptional set measure zero. Branch continuity as above is uniform away endpoint phases. Boundedness gives averaged L1 agreement of the two-height kernel smoothed σ for each offset; tightness of H fields suffices to pass via subsequence, no absolute-moment assumption.

The unsmoothing error O(s) in mean applies to EACH coupled marginal, because its vector/phase laws conditional on U are independent of uniform origin; coupling dependence on Θ does not change those marginals. Thus for each fixed y,

    limsup_N E |σ_phys(Θ+y/N)−σ_Haar(Θ+y/N)| ≤ C s,

then s↓0 gives zero. The same joint coupling applies to every fixed finite list of offsets. Local interval count change from old to new spectrum is the corresponding difference of σ at its two endpoints (by distributional derivative), so the coupled physical and Haar updated local count vectors agree in probability. Any bounded continuous local point-measure test on a fixed compact can be approximated in expectation by a finite grid of counts: uniform-origin intensity exactly N on circle gives uniform tight local count and expected boundary-neighborhood count proportional to width for both marginals. On bounded counts use uniform continuity in the finite configuration topology; truncate count only for bounded tests. Hence one obtains actual fresh physical vs Haar rank-one updated local test comparison at SAME old state (averaged over actual evolved state law as appropriate), for phase distributions at fixed finite cutoff. Bounded original state/origin multipliers can accompany the coupling.

This is NOT a global coupling claiming sum of matched eigenangle differences small: the coupling of physical/Haar vectors may depend on the sampled origin, so the result controls local count differences and their bounded tests only. It also excludes arbitrary fixed-phase boundary degeneracy without separate treatment, and infinite cot phase measure near zero (use separate generator tail estimates). It does not by itself establish multi-step semigroup equality or uniqueness of limiting cot dynamics, nor that either updated spectrum has the same local law as the initial literal native spectrum. No canonical J2 or BGS universality follows.
