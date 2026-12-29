# A single extremal Heisenberg band forces the full unmarked microscopic crystal

Take any N-point circular spectrum, with multiplicities allowed, normalized angles θ₁,…,θ_N modulo one, no randomization of the matrix, g_m=N⁻¹∑_a exp(2πimθ_a), and D_N=∑_{0<|m|<N}(1−|m|/N)|g_m|². The unfolded point process has the single uniform common origin used by the BGS question. Write V_N^(k) for the actual sampled band with weight 16(1−4|x−k−1/2|)_+², and d_k for the positive end of the sharp branch in the nonlinear frontier companion (proof SHA256 7cd4841d1a716d7ceb4b04f60ca061aac64eb8c4b7fd419a89fbff48e1c0977c).

**Single-band inverse theorem.** Fix k≥1. Suppose that D_N→d with 0<d≤d_k and that the *single* measured band attains the nonlinear upper bound:
$$
 V_N^{(k)}\longrightarrow 16\sin^2((2k+1)\arcsin\sqrt d).
$$
Set φ=arccos(2d−1), a=φ/π. Then the entire unmarked common-origin eigenphase process converges in law in the vague topology to a uniform translate of
$$
                       2\mathbb Z\ \cup\ (a+2\mathbb Z).                    \tag{1}
$$
In particular this is not Sine₂. The complete Fourier form factor and the complete unmarked pair measures, including their diagonals, converge vaguely:
$$
 \nu_N=\sum_{m\in\mathbb Z}|g_m|^2\delta_{m/N}
 \ \longrightarrow\ \sum_{j\in\mathbb Z}\tfrac{1+\cos(j\phi)}2\delta_{j/2},
 \quad
 \sigma_N=N^{-1}\sum_{b,c}\sum_{v\in\mathbb Z}\delta_{N(\theta_b-\theta_c+v)}
 \ \longrightarrow\ \sum_{v\in\mathbb Z}
 [\delta_{2v}+\tfrac12\delta_{2v+a}+\tfrac12\delta_{2v-a}].             \tag{2}
$$
All fixed Heisenberg band energies are thereby identified on the same sequence, including all integer-clock and half-clock limiting *frequency cells*. The formulas do not identify a single exact Fourier lattice sample inside a limiting atom. For k=1 at the minimal d=sin²(arcsin(1/√6)/3) compatible with V_N→8/3, the weak microscopic law is (1), not just an example with that scalar. The result is nonvacuously attained on 41-power dimensions with every exact native protected logarithmic trace and determinant by the preceding sharpness construction. The inference applies to the actual fixed map if the stated measurements hold there; no such saturation or actual spectral limit is asserted.

**More general diagnostic, independent of the tent.** Let l=floor(N/2); use chronological unit vectors v_s=(exp(2πisθ_b))_b/√N, F(J)=∑_{s∈J}v_sv_s*, J=[0,l) in integer dates, B=F(J)−(l/N)Id, and U conjugation by the diagonal unitary diag(exp(2πiθ_b)). Define S=U^l, and require
$$
 N^{-1}\!\sum_{s\ne t\in J}|g_{s-t}|^2\to0,\qquad
 N^{-1}\|(S+S^{-1}-(4d-2)\operatorname{Id})B\|_{\rm HS}^2\to0 .      \tag{3}
$$
For D_N→d, (3) alone gives (1)–(2) for *every* 0<d<1 except possibly the discrete resonances d=cos²(π/q), integers q≥3. No failure at a resonance is claimed. In the single-band theorem all d_k<1/4, so none of these exclusions applies. The two conditions use physical frames and can be evaluated without choosing any half-angle for odd N.

**1. From one extremal scalar to (3).** In the nonlinear companion's notation t is the sum of the two within-half chronological energies divided by N, and Λ is the positive half-frame measure on h=|1+exp(2πil(θ_b−θ_c))|², with weights |B_bc|²/N off the diagonal. Its total weight W is between (l/N)(1−l/N) and 1/4+t/2. Its h moment equals D_N+o(1), with the published O(sqrt(D_N/N)+N⁻¹) odd correction. In that proof the chain of bounds for V_N^(k)/16 ends at the maximum over t' of
$$
 G_d(t')=(1/4+t'/2)\Phi_k(d/(1/4+t'/2))-t',
$$
where Φ_k is the first strictly concave increasing branch of 4sin²((2k+1)arcsin(√h/2)) continued by a constant at its first maximum. For 0<d≤d_k this continuous function has its *unique* maximum at zero: on t'>0 its derivative is strictly negative, since the argument is strictly smaller than 4d≤4d_k and Φ_k−hΦ'_k increases strictly to the value 2 there. This includes d=d_k. On any convergent subsequence of t,W,Λ the actual scalar equality therefore forces t→0, W→1/4. Jensen's inequality for Λ/W must also be an equality: the limiting mean is 4d strictly between zero and the first maximum abscissa. The supporting tangent to Φ_k there touches it only at 4d (its slope is positive and its initial branch strictly concave). Hence Λ converges to (1/4)δ_{4d}. This proves (3), because on an off-diagonal entry the operator S+S⁻¹ is multiplication by h−2. Strict concavity is used only at an interior argument, not at a flat part of the majorant. Finally d_k<sin²(π/(2(2k+1)))≤1/4.

**2. A forced translation recurrence for the full diffraction measure.** All intervals of fixed length have uniformly bounded ν_N-mass, uniformly also in their centers. Indeed
$$
 \sum_m (1-|m-z|/N)_+ |g_m|^2
  =N^{-1}\langle F([0,N)), U^z F([0,N))\rangle_{\rm HS}
  \le 1+D_N
$$
for every integer z by Cauchy–Schwarz. This one estimate is enough to pass all compact triangles and Schwartz Fourier tails to a vaguely convergent subsequence ν. With F=F(J), let C_N(z)=N⁻¹⟨F,U^z F⟩. Exactly,
$$
 C_N(z)=\sum_m (l/N-|m-z|/N)_+ |g_m|^2,
 \quad C_N(z)-(l/N)^2=N^{-1}\langle B,U^z B\rangle .
$$
Thus for integers z_N/N→x these numbers tend to C(x)=(T*ν)(x), T(x)=(1/2−|x|)_+. In particular C(0)=1/2 by the first condition of (3). As each ν_N has an atom of weight exactly 1 at zero, ν≥δ₀ and this last equality forces ν to have no other mass in (−1/2,1/2), including no extra limiting mass at zero.

Put c=4d−2. The second condition in (3) and bounded ||B||/√N give, uniformly in z, the recurrence C_N(z+l)+C_N(z−l)−cC_N(z)=(2−c)(l/N)²+o(1). For translation L by one half on the real line this says (L+L⁻¹−c)C is constant. Differentiate twice as distributions: T''=δ_{−1/2}−2δ₀+δ_{1/2}. Thus ω=(L+L⁻¹−c)ν satisfies (L+L⁻¹−2)ω=0. For every smooth compact test its integral against L^jω is affine in integer j and is bounded on all integers by translation boundedness of ν. It is constant; hence (L−1)ω=0. Equivalently
$$
 (L-1)(L^2-cL+1)\nu=0.                                             \tag{4}
$$
In particular the real numbers x_j obtained by integrating the translates by j/2 of any real compact smooth test against ν have the form A+B'cos(jφ)+C'sin(jφ) for every positive and negative integer j. The three roots are distinct since 0<d<1. The orientation of the translations is immaterial in this two-sided conclusion.

**3. Positivity clears all open half-cells, not just the first band.** For any nonnegative test supported in (0,1/2), take x_j for its translate into (j/2,(j+1)/2). Then x_{−1}=x₀=0 and all x_j≥0. In the entire single-band corridor there is a direct three-line argument: (4) gives x₂=(c+1)x₁; c+1=4d−1<0, so x₁=x₂=0. The recurrence now gives x_j=0 for all j. For the wider diagnostic, if φ/(2π) is irrational, the first-harmonic affine function A+B'cos t+C'sin t is nonnegative on the whole circle by density. Its distinct zeros at 0 and −φ force it to be identically zero. If φ/(2π)=p/q in lowest terms, 0<p<q/2, the same affine function on the real plane is nonnegative on the regular q-gon. A nonzero such affine function vanishing on two vertices must support one edge, hence the two vertices are neighbors. The vertices at 0 and −φ are not neighbors when p≥2. The only omitted possibility p=1 is exactly d=cos²(π/q). This proves the claimed support.

Write w_j=ν({j/2}). Evenness of ν and (4) give w_j=A+B'cos(jφ). This recurrence for the masses follows also by testing one bump supported within a quarter of the j-th half-site. One has w₀=1. Passing the full triangular D_N+1 to the limit gives 1+d=w₀+w₁, hence w₁=d. Since cosφ=2d−1 this forces A=B'=1/2. Every limiting subsequence is thus the same, proving the first limit in (2). Poisson summation on the actual finite N-periodic pair comb identifies σ_N as the Fourier transform of ν_N with the 2π convention. Uniform translation bounds above justify passage against Schwartz tests. The Fourier transform of the frequency half-comb is twice the physical period-two comb; expanding cos gives exactly the second formula in (2), and positivity gives ordinary vague convergence.

**4. From two-point support to the full weak process, without a higher-moment hypothesis.** The periodic infinite unfolded configurations translated by a uniform origin are stationary with unit intensity, and their pair measure per unit length is σ_N, including the diagonal. Concretely, the expectation of the sum of f(x)b(y−x) over ordered distinct labels (including their periodic translates) is (∫f)∫b d(σ_N−δ₀) for nonnegative compact tests. Uniform intensity gives tightness in the space of locally finite counting measures. Their counts on bounded windows have uniformly bounded second moments by (2), using a compact f,b majorant, so intensity one passes to every weak limit. No uniform high factorial moment is assumed. The continuous compact-test functional ∑_{x,y} f(x)b(y−x)−∑_x f(x)b(0) on counting measures is nonnegative for f,b≥0; truncation and the lower semicontinuity inequality show that each limit has no distinct-pair difference outside 2ℤ∪(±a+2ℤ), and no multiplicity at zero. For the latter use a nonnegative test strictly positive at zero supported strictly inside the open forbidden gap of the limiting factorial measure σ−δ₀. A countable cover in both location variables enforces these statements simultaneously throughout almost every configuration. There is no need to identify the second moment of a weak limit by uniform integrability at this step.

On each resulting configuration, use any one point as origin. All residues mod 2 are 0, +a, or −a. The latter two cannot both occur, as 2a mod 2 is not 0,+a,−a unless a=1 or 2/3 in the range 0<a<1. The case 2/3 is one excluded resonance and a=1 is not in the theorem. Thus every configuration is contained in at most two such cosets. Every cell [2j,2j+2) has at most two points; since intensity one gives mean exactly two, every one of these countably many cells contains both possible sites almost surely. Therefore the configuration is exactly (1) up to translation. The two choices of orientation give translates of the same pattern. The only stationary probability on this single circle orbit is uniform translation. Every subsequential weak limit is consequently identical.

Prior two-site periodic crystals in exact_trace_packet_cubic_phase_ambiguity.md and odd_unweighted_peak_inverse_and_two_crystal_instability.md are constructed comparison arrays, including nonconstant mixtures with identical selected packet data. The result here is the converse for *arbitrary* spectra solely at the sharp two-scalar boundary, or under (3). It neither proves native saturation nor identifies weak root laws in the interior of the allowed (D,V) region.
