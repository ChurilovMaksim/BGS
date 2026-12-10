# A fixed physical kicked cat: typical Breit–Wigner eigenstate profiles and a spectral-projector transition kernel

**BGS-TRACE-425 (scoped).**

**10 December 2026.** This is a result on the actual *Floquet eigenangles and eigenvector overlaps* of the pinned operator U=U_N(10⁻⁸⁰) and its true nearby kick V=U_N(10⁻⁸⁰+δ_N). It is not a Brownian law for U's own eigenangles or a microscopic pair theorem. All angle variables in this note are **radians**, and tr=Tr/N. Let U u_j=e^(iθ_j) u_j, V v_k=e^(iφ_k) v_k, with arbitrary orthonormal choices in degenerate eigenspaces. Set s=Nδ_N and
```
p_{jk}=|⟨u_j,v_k⟩|²,       Δ_{jk}=Arg exp(i(φ_k−θ_j)) ∈ (−π,π] .
```
Double stochasticity is exact. The base is the same nonlinear hyperbolic map throughout. Let v be its generator's calibrated Green–Kubo variance from [the physical echo proof](physical_parametric_echo_brownian.md); |v−0.41269925|<1.3×10⁻⁴⁰. Write a=v/2 and C_a(dy)=a dy/[π(y²+a²)].

## Conclusions

Assume s→0 with s² log N→∞ and N odd. The actual row (local density of states of u_j in the V basis) and column laws are
```
μ_j=Σ_k p_{jk} δ_{Δ_{jk}/s²},          ν_k=Σ_j p_{jk} δ_{Δ_{jk}/s²}.
```
For arc widths bounded below by w_N with w_N log N→∞, uniformly in arc position and width,
```
(1/#A_U) Σ_{j:θ_j∈A} d_BL(μ_j,C_a) → 0,
(1/#B_V) Σ_{k:φ_k∈B} d_BL(ν_k,C_a) → 0.                          (1)
```
Here d_BL is the bounded-Lipschitz distance, and # denotes dimension of the spectral subspace. Thus **local density-one individual eigenstates** in either direction exhibit the Cauchy/Breit–Wigner profile, not only the joint probability (1/N)p_{jk} on all pairs. There is no assertion about every individual eigenstate or convergence of unbounded linewidth moments. In particular the limiting Cauchy law does not have a second moment. The scaled widths s² here are much larger than 1/log N, themselves far larger than the mean angular spacing 2π/N.

For fixed bounded real intervals I,J, |I|>0, take arcs A=α_N+s²I, B=α_N+s²J modulo 2π. Uniformly in α_N,
```
 tr(P_A(U) P_B(V))/tr P_A(U)
   → (1/|I|) ∫_I ∫_{J−x}  a/[π(y²+a²)] dy dx.                     (2)
```
No commuting of the two sharp projections is claimed; the numerator equals the trace of the positive P_A P_B P_A. When I=J has length ℓ, the limiting fraction retained is
```
 (2/π) arctan(ℓ/a) − [a/(πℓ)] log(1+(ℓ/a)²).
```
For ℓ=a this is 1/2−log(2)/π≈0.27936, not one. The normalized squared chord distance of the two corresponding subspaces divided by tr P_A tends to twice one minus twice this fraction, since their normalized ranks are asymptotic. The initial window may wrap around any choice of origin.

A quantitative delocalization bound holds for every |s|≤B₀ fixed (not just s→0). Put T=⌊c log N⌋, with c sufficiently small, and q=min(s²,1). Uniformly over the same arcs,
```
(1/#A_U) Σ_{j:θ_j∈A} Σ_{λ∈spec V} ⟨u_j,P_λ(V)u_j⟩²
                 ≤ C_{B₀,τ}/(1+qT),                                (3)
```
and likewise with U,V interchanged. The sum groups equal eigenvalues before squaring and hence bounds the ordinary inverse participation ratio Σ_k p_{jk}² in any eigenbasis. The bound is an upper rate, not an asymptotic or a sharp exponent. It proves that typical rows spread over more and more other eigenstates whenever q log N→∞, without claiming their individual coordinates are Haar random.

## 1. Physical semiclassical calculus and both endpoint phase filters

As in the [chronological echo proof](physical_parametric_echo_brownian.md), W_r=V^rU^(-r) and b_r=Σ_{j<r}g∘F^(-j). For |s|≤B₀ and 1≤r≤T, after reducing c, one has in **operator norm**
```
 W_r=Op_N(a_r)+O(N^(-η)),  a_r=exp(is b_r),  ‖a_r‖_{C^k}≤C_k exp(C_k r).    (4)
```
All errors in this note have constants depending on the fixed base and tilt band, not on the shrinking phase arcs. The commutator estimate there first replaces W_r by exp(is S_r), with O(s²r²N^(-η)) error. For (4), S_r differs in norm from Op(b_r) by a negative power. Differentiate Op(exp(i t s b_r)) for t∈[0,1] and compare to i s Op(b_r)Op(exp(i t s b_r)) using the fixed-derivative Weyl product estimate. The bounded real-time unitary propagator in Duhamel multiplies no exponentially large norm; the symbol derivative cost is at most O_{B₀}(exp(Cr)). This proves (4). It also covers products and adjoints of a fixed number of such factors.

For either H=U or H=V and |d|≤T, all the following short inserted estimates hold after choosing c small enough. If c_N is any of the smooth symbols used below with controlled fixed seminorm ≤C exp(C' T),
```
 |tr(H^d Op(c_N))| ≤ C N^(-η)   (1≤|d|≤T),       tr Op(c_N)=∫c_N+O(N^(-η)).   (5)
```
For U use the actual [inserted FM-007 estimate](marked_long_window_plateau.md) with its explicit finite derivative cost. For positive d, V^d=W_d U^d, so cyclically move Op(c_N)W_d next to U^d and use (4) and the smooth product rule. For negative d, V^(-d)=U^(-d)W_d* for d>0. This needs no unproved uniform long-time theorem for a variable map. The same argument with c_N=1 gives both scalar phase count estimates. All finite seminorms, including those after up to T further conjugations in §2, are bounded by C exp(C' T); the choice of c pays them simultaneously. Decrease η to absorb all powers of log N.

Here are precise local trace bounds used below. On the 2π circle use upper/lower Selberg trigonometric polynomials p⁺≥1_A≥p⁻ of degree T with mean equal to |A|/(2π)+O(1/T), mean(p⁺−p⁻)=O(1/T), p⁺≥0. One can use the standard [Vaaler extremal-polynomial construction](https://doi.org/10.1090/S0273-0979-1985-15349-2), or the corresponding construction in [the physical phase-arc note](physical_edge_phase_localization.md). An endpoint value convention affects neither sandwich. Positive polynomials have every coefficient bounded by their mean, also for p⁺−p⁻. By (5)
```
 tr P_A(H)=|A|/(2π)+O(1/T+(|A|+1/T)T N^(-η)).
```
In particular its denominator is ≳|A| whenever |A|T→∞. For a positive operator C approximated in norm up to O(N^(-η)) by Op(c_N) as in (5),
```
 tr(P_A(H)C)/tr P_A(H) ≤ C₀ [∫c_N+O(TN^(-η))],                  (6)
```
uniformly in those arcs: use tr(P_A C)≤tr(p⁺(H) C), the nonnegative operator inequality under trace, then (5) with the coefficient bound and divide by the rank. Here C₀ is uniformly bounded (indeed 1+O(1/(|A|T))+o(1)); positivity prevents an additive 1/(|A|T) error even when the symbol mean is tiny. No sharp-projection density lower bound at an arbitrary critical width of order 1/log N is being assumed.

## 2. A moving observable and local density-one diagonal concentration

Set ℓ_r=∫a_r dx, r≤T. For H=U or V form
```
 D=T⁻¹ Σ_{h<T}H^(-h)(W_r−ℓ_r I)H^h,       d(x)=T⁻¹Σ_{h<T}(a_r∘F^h−ℓ_r).
```
Exactly ⟨ψ,Dψ⟩=⟨ψ,(W_r−ℓ_r)ψ⟩ for every eigenvector ψ of H. The actual logarithmic Egorov/product estimates and (4) give D=Op(d)+O(N^(-η)), hence D*D=Op(|d|²)+O(N^(-η)). For V insert V^h=W_h U^h. Inside the U conjugation the pair W_h*,W_h has the smooth mutually inverse unit-modulus principal symbols conjugating a_r−ℓ_r; the product reduces to a_r−ℓ_r before ordinary U-Egorov. This proves the identical d for both H. It is not an assertion that the matrices commute.

The Hölder norm of a_r is at most C exp(Cr) by (4), and |a_r|≤1. Exponential mixing of the fixed Gibbs area therefore bounds the absolute lag-k covariance by C min(1,exp(Cr−c'|k|)); the sum in k is O(r+1), uniformly over |s|≤B₀. Thus ∫|d|²≤C(r+1)/T. For any phase arc as in (1), Cauchy at each ψ and (6) give the genuinely local diagonal variance
```
 (#A_H)⁻¹ Σ_{ψ:phase∈A} |⟨ψ,W_r ψ⟩−ℓ_r|²
      ≤ tr(P_A D*D)/tr P_A ≤ C[(r+1)/T+N^(-η')].                 (7)
```
This is useful for r=o(T); no approximation to an individual long evolved eigenvector is invoked.

In the U basis, ⟨u_j,W_r u_j⟩=Σ_k p_{jk}exp(ir Δ_{jk}); in the V basis the counterpart is Σ_j p_{jk}exp(ir Δ_{jk}). For real t≥0 fixed put r=⌊t/s²⌋. Then r=o(T) and the physical CLT gives ℓ_r→exp(−v t/2) for t>0, since s√r→±√t; t=0 is exact, negative t follows by conjugation. Replacing integer r by t/s² costs O(|s|) for **each** row, with no division by the arc width: for every j,
```
 Σ_k p_{jk}|exp(iΔ_{jk})−1|²=‖(V−U)u_j‖²≤s²‖A_N‖².
```
The column version follows identically on v_k using U−V. On the principal angular branch |Δ|≤(π/2)|exp(iΔ)−1|; apply Cauchy. Thus (7) gives concentration in probability of each individual state's characteristic function at each fixed t over uniform labels in any permitted arc. Its limit exp(−a|t|) is the characteristic function of C_a.

For clarity this implies the full assertion (1), not just convergence of averages. First the arc mixture is tight and weakly converges to C_a by Lévy's theorem. The laws of the individual random probability measures (label sampled uniformly within the arc) are tight in the space of probability measures: choose increasing compact sets with arbitrarily small mixture tails and use Markov on the random masses of their complements. For any subsequential random weak limit, continuity of each bounded characteristic test and (7) show almost surely that its characteristic functions at all rational t agree with those of C_a. Continuity and uniqueness identify the random law as the deterministic C_a. Boundedness of d_BL then gives convergence of its averaged distance. The argument applies to every sequence of arc choices, proving the stated uniformity.

## 3. From marked eigenstates to two sharp spectral subspaces

Condition on θ_j∈α_N+s² I. The normalized initial coordinate x=(θ_j−α_N)/s² is asymptotically uniform on I by the rank estimate; every fixed nonempty subinterval has width ≫1/log N. On each such subinterval (1) gives the same limiting displacement law C_a. Partition I into finitely many short intervals, then refine, to obtain the joint conditional weak convergence (x,Δ/s²)⇒Unif(I)⊗C_a. Tightness permits ignoring full turns in the final window, and the strip {x+y∈J} has null boundary for this product law. Its probability is exactly the normalized positive overlap in (2), up to those vanishing full-turn tails. The diagonal retention formula is the integral of (1−|y|/ℓ)_+ against C_a. Nothing is evaluated at the microscopic mean-level scale or for the product of two independently randomized subspaces.

## 4. A quantitative inverse-participation bound

One needs an estimate stronger than fixed-frequency CLT convergence to sum clocks. For the actual nonlattice g on every compact |s|≤B₀,
```
 |ℓ_r| ≤ C exp(−c min(s²,1)r).                                      (8)
```
Here are details for the true two-sided observable, for which a fixed boundary bound O(|s|) would not suffice. The future-cohomologous source f has twisted Gibbs transfer with power norm ≤C exp(−c q r), q=min(s²,1): this follows from the real positive variance and the simple analytic eigenvalue near zero, and uniform quasicompactness on each compact nonzero frequency annulus by [the coded Livšic nonlattice argument](physical_parametric_echo_brownian.md#3-uniform-bounded-frequency-dephasing-and-full-signed-words). Write g=f+u−u∘σ with Hölder two-sided bounded u. Approximate exp(±is u) by cylinders on coordinates [−m,m] with a uniform sup error O(exp(−c₁m)); this costs the same in the physical characteristic because every factor has modulus at most one. After a shift of m symbols both truncated endpoints are future functions. The resulting S_r f∘σ^m equals S_r f+S_m f∘σ^r−S_m f; the extra short phases are absorbed in the two endpoints. Their sup and Hölder norms are at most C exp(C₁m) (a finite cylinder and S_m of a future Hölder source), uniformly on the fixed tilt band. The one-sided transfer then bounds the characteristic by C[exp(−c₁m)+exp(C₂m−c q r)]. Choose m=⌊ε q r⌋ for sufficiently small ε>0; when qr is bounded enlarge the constant. This proves (8), using no high-frequency spectral gap outside the fixed band.

The sliding phase has more structure than its raw Hölder norm. With k≥1 and the direction of F chosen for the sum, cancellation of the overlapping times is **exact**:
```
|∫ a_r conjugate(a_r∘F^k)| =
 |∫ exp(is S_b g) exp(−is S_b g∘F^h)|,   b=min(r,k), h=max(r,k).        (9)
```
The sign or a common time translation can change with the time convention, not the magnitude. The two arms have length b separated by gap h−b≥0. The same proof as for (8) gives the upper bound C exp(−c q b) on (9), *uniformly in the gap*: replace four bounded true two-sided endpoint factors by radius-m cylinders (coincident endpoints are harmless), shift m positions to make them future functions, and absorb the four displaced S_m f factors at the respective block ends. The product of finite endpoint Hölder norms is ≤C exp(Cm). The two twisted transfer blocks of opposite signs have norm ≤C exp(−c q b), and the intervening untwisted normalized transfer has **uniformly bounded** powers independently of h−b. Use m=⌊ε q b⌋ as above. The squared mean |ℓ_r|² is at most C exp(−c q r). For k≤r this proves a summed centered covariance bound O(1/q); for r<k≤C₁(r+1) it costs O((r+1) exp(−c q r))=O(1/q). For all larger k apply the ordinary mixing bound C exp(Cr−c' k) from §2, choosing C₁ to make its remaining sum bounded. Thus
```
Σ_{k∈ℤ}|Cov(a_r,a_r∘F^k)| ≤ C min(r+1, 1/q),       0<q≤1.                (10)
```
For complex a_r the covariance uses conjugation as in (9). In particular (7) gains the **uniform-in-r** bound C[min(r+1,1/q)/T+N^(-η')]. This is essential for the stronger participation ceiling.

For the conditional average in either endpoint arc the mean squared characteristic at r≤T is now bounded by C[exp(−cq r)+1/(qT)+N^(-η')]. Use the nonnegative kernel F_T(x)=T⁻²|Σ_{m=0}^{T−1}e^(imx)|², F_T(0)=1. For a single row of weights the sum of squares **after grouping equal phases** is bounded by the double sum of the kernel on all pairs (the remaining distinct-phase terms are nonnegative). This equals T⁻¹Σ_{|r|<T}(1−|r|/T)|Σ_k p_{jk}exp(ir Δ_{jk})|². Average the positive inequality; when qT≥1 the exponentially damped and covariance contributions each cost O(1/(qT)). Otherwise use the elementary bound one. This proves (3), including all degeneracies. In particular typical physical overlap rows cannot stay supported on finitely many comparison eigenphases at this detuning. The stronger [shrinking-bin version](physical_parametric_local_density.md) gives spatial density information rather than only integral tests.

**Precedents.** A Breit–Wigner response in chaotic quantum systems and perturbed cat maps was explicitly advanced semiclassically and investigated numerically by [Wisniacki, Ares and Vergini (2010)](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.104.254101) and in [*Perturbations and chaos in quantum maps* (2012)](https://journals.aps.org/pre/abstract/10.1103/PhysRevE.86.026206). The Cauchy profile itself is not a new physics prediction. This result gives a deterministic asymptotic regime for the actual nonlinear fixed base, its physical Green–Kubo half-width, typical-state convergence in either direction uniformly in mesoscopic phase arcs, sharp-subspace transitions and a quantitative participation ceiling. It does not claim arbitrary perturbation strength, high-frequency localization at the spacing scale, Haar-distributed eigenvectors, or a proof of BGS.
