# Genuine complete unitary heat at the critical pressure, including escaping source modes: a Bernstein-column estimate and determinant-exact Gaussian coupling

**Theorem.** Fix a>1 and 0<C<∞. Write p_j(x)=Tr x^j for a deterministic U(N) spectrum, d_x=det x, t₀=2log a, and assume |p_j(x)|≤C a^j for all j≥1. For all sufficiently large odd N there is a source-independent, time-independent reference coupling (Y;d,w) where Y has class Haar law Q_N, d=det Y is uniform, and the w_j are iid standard proper complex Gaussians independent of d. For the genuine class likelihood f^x_{N,t}(Y) of the physical matrix heat B_t x and the product likelihood g^x_t(d,w) of the determinant circle heat from d_x and independent proper complex normals of means e^{−jt/2}p_j(x)/√j and variances 1−e^{−jt}, one has

    sup_{all admissible x, t≥2log a} || f^x_{N,t}(Y)−g^x_t(d,w) ||₂ → 0.             (1)

The independent common-output-rotation (barred) version has the determinant factor deleted and the same one-phase projection on the Gaussian trace coordinates. The two conditional kernels of this one reference coupling give both directions of comparison of the entire experiments in TV. In particular (1) holds **at equality**, with no restriction that a weighted energy tail vanish, no source-limit assumption, and no independence of actual matrix traces. The norm is an absolute error even when the L² norms of the individual likelihoods diverge like powers of log N. The claim is a statistical coupling, not an algorithm for recovering spectral trace features. It does not assert that fixed limiting source traces suffice at equality: the prefactor-one counterexample `critical_pressure_clock_exact_envelope_hidden_phase_obstruction.md` has the opposite conclusion even in the barred case. This distinction between the whole moving predictor and pointwise limiting data is necessary. For the native kick use its independently checked TRACE-113 only where its stated envelope applies; nothing here reconstructs the unheated one-step law.

The prior strict-time result `actual_one_step_full_circular_heat_is_trace_ou_at_sharp_exponential_pressure_clock.md` supplies the exact rational-character diagonal and the original source-uniform theorem for t>2log a. We review its needed finite formulas; the new macroscopic-height estimate below is what permits equality and a growing rather than fixed block.

## 1. Grand norm and degree regions

Take the middle entry m of a highest weight and write its two edges α,β, D=|α|+|β|, charge b=(|α|−|β|)/N, and max height l=max(length α,length β). Its character is det^m R_{αβ}(p,bar p). Its normalized positive Casimir c(λ) has Fourier weight exp(−tc(λ)/2), with
```
   c(λ) ≥ (m+b)² + (D/N)² + max(D/2, D−D²/N, (1−l/N)D).
```
Indeed the cross term in the linear Casimir equals Σ_i j_i(1−j_i/N)k_i for Dynkin gaps k_i and distances j_i=min(i,N−i), with Σ j_i k_i=D and all active j_i≤l. For the squared part, subtract m then its mean b. Zero is a median of this centered-at-the-middle list, so its absolute sum about b is at least its absolute sum about 0, namely D; hence its variance is ≥(D/N)². The m-Gaussian sum is bounded uniformly in b at t≥t₀.

For any specialization of the two alphabets at actual p,bar p,
```
 M_r = Σ_{α,β} r^D |R_{αβ}|²
     = Π_{j≥1}(1−r^{2j})⁻¹ exp Σ_{j≥1} 2r^j |p_j|²/[j(1+r^j)].                     (2)
```
This is the positive Wick/Mehler diagonal of the strict-time source, summing all abstract partitions, not just admissible finite weights. Let q=a⁻². With J=floor(log N/log a), the elementary caps min(N,Ca^j) show, uniformly,
```
 log M_{q exp(2/log N)} = O(log log N),  log M_{a⁻¹}=O(N/log N),
 log M_{q exp(2δt₀)} = O(1+N^{4δ})               (fixed 0<δ<1/10).                (3)
```
In the first and third inequalities split at J, use a geometric sum above J and the weighted harmonic sum below; in the second use Σ_{j≤J}a^j/j=O(a^J/J). In addition, for each fixed η>0 and every h≥0,
```
 |e_h(p)| ≤ exp(ηh+o(N)).                                                           (4)
```
Indeed the generating determinant E_p(z)=det(I+z x) on |z|=e^{−η} has log modulus at most Σ_j min(N,Ca^j)e^{−η j}/j=o(N), by dominated convergence of the series after dividing by N; Cauchy's bound is uniform also in h.

Set K=floor((log N)^3). The true squared coefficient sum on K<D≤N/log²N is ≤exp(−c log²N) by (2),(3), c(λ)≥(m+b)²+D(1−1/log²N), tilting to r=q exp(2/log N); and the entire model tail D>K is bounded the same way directly at q. For D>N/log²N and height l<δN, use c−(m+b)²≥(1−δ)D and tilt to q exp(2δt₀). This gives ≤exp(−cN/log²N), or ≤exp(−cN) when D≥δN. The observations hold uniformly for all t≥t₀. It remains to control height at least δN, where c/D can genuinely approach 1/2.

## 2. First-column surgery on the actual mixed coefficients

We prove the estimate for l=length α≥δN, and interchange the two sides otherwise. Set α⁻ to α with its entire first column removed. If W=exp(−Σ_j j ∂_{p_j}∂_{v_j}) on independent holomorphic alphabets p,v, then R_{αβ}=W(s_α(p)s_β(v)). Introduce the ordinary transposed Bernstein (Schur creation) series
```
 C(z)= E_p(z) exp[−Σ_{j≥1}(−1)^{j−1} z^{−j} ∂_{p_j}].
```
Its z^l coefficient applied to s_{α⁻} is s_α. One elementary verification: transpose all Schurs by the standard involution, expand Jacobi–Trudi for a first row of length l, giving Σ_j(−1)^j h_{l+j}e_j^⊥ applied to the remainder; transposition interchanges h and e. Equivalently this is the usual Bernstein creation formula. Under W conjugation, each p_j in E is replaced by p_j−j∂_{v_j}. Consequently the extra commuting annihilation factor is exp[−Σ_j(−1)^{j−1}z^j∂_{v_j}]. Both resulting annihilation series are Σ_k (−1)^k z^{±k}h_k^⊥ on their respective alphabets. The adjoint Pieri identity gives the **finite exact expansion**
```
 R_{αβ} = Σ_{ν,µ} (−1)^{u+v} e_{l+u−v}(p) R_{νµ},
  α⁻/ν horizontal strip of size u,  β/µ horizontal strip of size v,                 (5)
```
where e_h=0 for h<0; R on the right is evaluated at the same actual alphabets. This is a use of the classical creation and skew-Pieri identities, not a new identity for Schurs themselves. Replacing R here by an unconjugated product would miss the v contraction.

By positivity in (2) at r=a⁻¹ and (3), each residual is ≤a^{(D−l−u−v)/2}exp(O(N/log N)). The number of pairs ν,µ of sizes at most D is exp(O(√(D+1))); this bound follows directly from the partition product at radius exp(−1/√D), with an inconsequential polynomial factor. Choose 0<η<(log a)/4 in (4). The factors containing u,v only help. Uniformly for this entire height sector,
```
 |R_{αβ}|² ≤ a^D exp[−(log a−2η)l + o(N)+O(√(D+1))].                              (6)
```
The Casimir multiplier exp(−t₀ D/2) exactly cancels a^D. The number of possible α,β at degree D is again exp(O(√(D+1))). For D≤N^{3/2}, this and the number of such D cost exp(o(N)). For D>N^{3/2}, use the residual exp[−t₀(D/N)²]: at the first such D its exponent is at least t₀N and its ratio to √D grows uniformly; comparison with a Gaussian tail controls the infinite sum. The m-sum is harmless. Hence the **true summed squared mass of every macroscopic-height sector is O(exp(−cN))**. There is no assumption of generic determinants, distinct eigenvalues, or an eigenvalue spacing bound. This is the piece that the cruder degree-only double cap at equality fails to give.

## 3. Growing reference coupling and all moving sources

Restrict to D≤K and |m|≤L=floor(log N). On either side discarded m have squared mass ≤exp(−cL²) times a polylogarithmic factor: low-D exact Casimir differs from m²+D by (κ_α+κ_β+2m(|α|−|β|))/N, |κ_α|+|κ_β|≤D², or directly use (m+b)² with |b|≤K/N. On the finite retained block all weights are genuine and the difference of the two heat multipliers is ≤O((K+L)²/N)exp[−t₀(m²+D)/2], uniformly in t≥t₀. For a nonconstant label this follows by the mean value theorem, maximizing t exp[−(t−t₀)(m²+D)/4] on the half line; the constant label agrees exactly. Squared endpoint coefficient norm of this block is at most O(M_q), a power of log N. Orthogonality thus permits replacing the true multipliers in the finite sum by the model ones at absolute o(1) L² cost.

Here is a source-independent reference comparison even for a moving block. For Haar Y₀ the first K complex variables p_j(Y₀)/√j admit a maximal coupling with Gaussian (w_j)_{j≤K} which is exact except with probability ≤exp(−N^{1/2}) for large N. This is an immediate, deliberately weaker application of [Johansson–Lambert, *Multivariate normal approximation for traces of random unitary matrices*, Proposition 1.2](https://arxiv.org/pdf/2002.01879): use their joint theorem with m=floor(N^{1/4}) and then project to K≤m. Their real-coordinate normalization √(2/j) gives our proper complex coordinates. Extend each marginal conditionally to Y₀ and all w_j. Take an independent uniform d and put Y=Y₀ exp[i(arg d−arg det Y₀)/N]. Then det Y=d, Y is class Haar, and d is independent of every w_j. Indeed the de-determinanted Y₀ has SU(N) class Haar law: conditional on its determinant the group coset law is Haar; the principal section simply moves that coset to SU(N). No exact independence of det Y₀ and its traces is needed.

Write the model-multiplier truncated sum at Y,d. Replacing its R_{αβ}(Y) by R_{αβ}(Y₀) costs o(1) in L²: for any output charge h=|α|−|β| this multiplies the whole (m,h) block by exp(ihθ), |θ|≤2π/N. Triangle over |h|≤K, |m|≤L and Cauchy over these **polynomially many charge blocks**, using orthogonality within each at Y₀, bounds the loss by (2πK/N) sqrt((2K+1)(2L+1)) times the ℓ² norm of the coefficients. Do not sum absolute values of individual high-degree characters here. After the replacement d is independent of Y₀, and on the successful maximal-coupling event the whole polynomial in (d,p(Y₀)) equals the model polynomial in (d,√j w_j) exactly.

For completeness the exceptional coupling event costs o(1) in L². At any fixed d the truncated trace polynomial is a sum of ordinary Gaussian chaoses of degree at most K (weighted trace degree D bounds the ordinary chaos degree). Its L⁴ norm is at most 3^{K/2} times its L² norm by Gaussian hypercontractivity; a factor sqrt(2L+1) suffices when summing over m fixed at d, by Cauchy. The same fourth moment holds with Haar Y₀ in place of Gaussians since in the fourth-power polynomial the holomorphic and antiholomorphic weighted degrees are ≤4K<N, precisely the stable trace moments ([Johansson–Lambert, Theorem 7.1, credit Diaconis–Shahshahani](https://arxiv.org/pdf/2002.01879)). Hölder with the exceptional probability to power 1/4 beats 3^{K/2} and all polylogarithmic factors. Uniformity includes sources or times varying arbitrarily with N under the fixed cap. This proves (1).

For the common-rotated version actual output projection keeps mN+h=0, whereas model projection keeps m=0 and h=0. On D≤K<N these conditions select exactly the same labels; deletion is contractive in the two spectral bases. The very same coupling therefore works (without relying on equivariance of any reference isomorphism). Disintegration of this coupling yields two parameter-independent kernels; for every x their TV errors are at most half the displayed L² error, by conditional expectation and Cauchy. This proves asymptotic equivalence of the genuine and moving experiments at and above the pressure boundary. Transfer of a putative fixed source limit still requires a genuine convergence theorem in the resulting Gaussian experiment; it does not follow from (1) alone.
