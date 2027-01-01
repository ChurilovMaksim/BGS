# A tilted Fock estimate controls the true unitary heat multiplier in absolute L¹ at polynomially small times

This is the low-mode estimate and verified high-mode parameter choice for the joint every-source comparison with the mesoscopic proof `../root/mesoscopic_every_source_projective_heat_comparison.md`, SHA a6c7157c (previously t log N→∞). It is one mechanism with the combined comparison, not a second registry claim for the same conclusion. Physical time is normalized by E B_t=e^{−t/2}I. The mechanism replaces the failed first-order L² estimate when the reference norm grows at least polynomially. All hypotheses are checked for a fixed arbitrary source sequence; no Haar distribution is assigned to any initial trace.

**Proposition.** Fix T,M<∞, and 0<ε<1/16. Uniformly for N odd, N^{−ε}≤t≤T and
```
 v_j=1−e^{−jt},       μ_j=e^{−jt/2}Tr(x^j)/sqrt j,       Σ |μ_j/√v_j|⁴≤M,
```
the true full class heat likelihood at x and the product likelihood of the circle heat from det x times independent trace Gaussians CN(μ_j,v_j) differ by o(1) in **absolute L¹** on the determinant-exact joint reference coupling of 4d0df0e9. The analogous projected likelihoods agree in L¹ using **one** uniform rotation. Thus two source-independent kernels compare the entire families in TV in both directions. No absolute L² improvement or relative pointwise error is claimed. For completely arbitrary inputs, combining this result with the invariant radial/first-crossing tests below extends the true projective TV comparison against Haar and the equally heated clock to the stated polynomial window. The particular exponent 1/16 is a sufficient open endpoint for this proof, not proposed as optimal.

## 1. Exact local differential operator, with its elementary derivation

Use z_j=p_j/√j, and independent formal variables p_j,q_j before setting q=conj(p). Set A_i=z_i−∂_{bar z_i}, a_i=∂_{z_i} and use their conjugate counterparts. For K positive define
```
 B_K^+ = Σ_{i,j≥1 : i+j≤K} sqrt[ij(i+j)] ( A_i A_j a_{i+j} + A_{i+j} a_i a_j ),
 B_K^− = conjugate(B_K^+),       Q_K=Σ_{j≤K}j(A_j a_j−bar A_j bar a_j),
 B_K=B_K^++B_K^−+2(−i∂θ) Q_K.                                                   (1)
```
Here θ is the target determinant angle. On D=|α|+|β|≤K the basis vector e^{imθ}R_{αβ} has (1) eigenvalue κ_α+κ_β+2m h, h=|α|−|β|, κ_α=Σ α_l(α_l+1−2l). Thus the true row multiplier on this block is the ideal one times exp[−t B_K/(2N)]. To see the cut-and-join formula directly, the true unitary heat Itô trace identities on the holomorphic power sums give 2L=−Σ j p_j∂_{p_j}−C/n in dimension n, where
```
 C=Σ_{i,j≥1} [(i+j)p_i p_j∂_{p_{i+j}}+ij p_{i+j}∂_{p_i}∂_{p_j}].
```
The first term in C is the drift of one trace and the second uses [p_i,p_j]'=−ij p_{i+j}/n. At n≥D the Schur character has exact Casimir |α|+κ_α/n, so C s_α=κ_α s_α as a power-sum polynomial (no specialization relations at weighted degree ≤n, by symmetric-polynomial triangularity). Conjugate the two holomorphic operators by the finite-on-polynomials Wick map W=exp(−Σ j∂_{p_j}∂_{q_j}), under which s_αs_β maps to R_{αβ} and multiplying by p_j becomes p_j−j∂_{q_j}. Normalizing by √j gives (1). Also Q_K=Σj j(z_j ∂_{z_j}−bar z_j ∂_{bar z_j}), since mixed derivative terms cancel. Each truncated operator preserves weighted Wick bidegree and middle charge m on arbitrary degrees, because each action annihilates and creates the same total weight on its own alphabet. It need not be diagonal after cutting when D>K. That distinction matters for tails.

## 2. Absolute norm using the planted Gaussian, not the exploding stationary L² norm

Let γ be product standard proper complex Gaussian. In the first K coordinates the product density versus γ is g=Π v_j⁻¹ exp(−|z_j−μ_j|²/v_j+|z_j|²). Under gγ write z_j=μ_j+√v_j u_j with u standard. On polynomials F in u one has the exact conjugations
```
 g⁻¹ A_j (gF)=v_j⁻¹/² (u_j−∂_{bar u_j})F,
 g⁻¹ a_j (gF)= [bar μ_j + v_j⁻¹/²(∂_{u_j}−(1−v_j)bar u_j)]F.                    (2)
```
Let σ=min(1,t). Uniformly |μ_j|≤M^{1/4}, v_j≥c σ. In Gaussian L² on ordinary chaos degree ≤n, either first derivative and its creation adjoint have norm ≤√(n+1), by the normalized one-coordinate complex Hermite ladder and tensor products; multiplication by a coordinate is the sum of the corresponding creation and annihilation, hence has norm ≤2√(n+1). Every elementary factor in (2) or its conjugate has norm ≤C_M σ^{−1/2}√(n+1) and raises ordinary degree by at most one. For the circle heat first work on its real-line Gaussian lift, s=(θ−arg det x)/√t; conjugating −i∂θ against that Lebesgue density gives −i t^{−1/2}(∂_s−s), with the same bound on real Hermite chaos. The periodic sum commutes with the derivative and contracts the L¹ norms of signed densities on wrapping. It is not necessary to bound derivatives of the logarithm of the circle heat near a cut.

Write F^{[K]} for the model likelihood in these K coordinates times the circle density (remaining coordinates at the reference). Applying (1) r times from 1 under this tilted probability, ≤C K² terms per application of up to three elementary factors, with coefficient ≤C K^{3/2}, each step raises ordinary chaos by at most three. Cauchy–Schwarz in the tilted probability gives
```
 ||B_K^r F^{[K]}||₁ ≤ [ C_M K^{7/2} σ^{−3/2}(3r+3)^{3/2} ]^r.                    (3)
```
An additional Q_K costs a multiplicative factor ≤C_M K² σ^{−1}(3r+3). r=0 is interpreted separately with norm one. These finite products are smooth; their rapidly convergent Hermite series and all derivatives at this fixed t>0 may also be justified by the exponential degree tilt in §3. Estimate (3), not a sum of the absolute Schur coefficients, is the cancellation used below.

## 3. Simultaneous high-degree and high-charge controls down to N^{−ε}

Put L=log N, J=ceil(4L/t), K=floor(L⁴/σ²), H=ceil(L²/σ), R=ceil(L/σ); constants may depend on M,T,ε. Under the displayed displacement cap |p_j|≤min(N,M^{1/4}√j e^{jt/2}). The exact positive grand diagonal M_r=Σ r^D |R_{αβ}(x)|² of 90863f9a gives, by the two geometric splits j=2L/t and 4L/t exactly as in a6c7157c equations (2)–(3),
```
 log M_{exp(−t+2t/L)} ≤ C(σ^{-1}+√(L/σ)),
 log M_{exp(−t/2+t/L)} ≤ C N/σ,
 log M_{exp(−t+2δt)} ≤ C_δ(1+N^{4δ})/σ   (fixed δ=1/32),
 |e_h(p)|≤exp(th/8+C N^{3/4}/σ).
```
The first uses Σ_{j≤J}|μ_j|²≤√(JM), not the crude individual cap. In the last estimate the elementary generating radius e^{−t/8} gives geometric sums below/above 2L/t. In all bounds rounding changes constants only. All signed Casimir degree tails of the genuine row outside D≤K, |m|≤H tend to zero in absolute L². Here are the details that change with t. For K<D≤N/L² use c≥(m+h/N)²+D−D²/N and the first tilt to get exp(−cL³/σ) in the squared coefficient sum. For D>N/L² with max column <δN, the residual suppression c δtN/L² dominates C N^{4δ}/σ because 4δ+2ε<1. For D>Dmax=N L⁵/σ² use c≥(m+h/N)²+D/2 and the second tilt to gain tDmax/L≥cNL⁴/σ, dwarfing CN/σ. In the remaining tall region apply exactly the repeated mixed first-column surgery of a6c7157c §2. There are at most C L⁵/σ² surgeries; total log of the elementary-factor errors ≤C N^{3/4} L⁵/σ³=o(Nt) by 4ε<1/4. The log of count of all branches and initial partitions is ≤C(1+L⁵/σ²)√(1+Dmax)=O(√N L⁸/σ³)=o(Nt); total exceptional horizontal deletions ≤C L¹⁰/σ⁴=o(N). The removed first-column mass ≥δN therefore still pays exp(−cNt) after all errors. The middle Gaussian sum contributes only O(1+σ^{−1/2}). At D≤K<N and |m|>H its exp(−ctH²) decay absorbs the degree norm (the finite κ term tK²/N=o(1)). The model tail costs exp(−cL³/σ) or exp(−ctH²) directly at the first tilt. These are squared norm bounds throughout; halving an exponent still supplies the needed margin.

A useful derivative variant: let Π restrict to D≤K, |m|≤H in model Fock space. For all r≤R and e=0 or 1,
```
 || (I−Π) Q_K^e B_K^r F^{[K]} ||₂ = o(N^{−A}) for every fixed A, uniformly.        (4)
```
Indeed the ideal row on each (D,m) block has the known coefficient mass; conditioning the full model on the first K coordinates projects the higher coordinate chaoses to vacuum, commuting with D and m. For the operator unrestricted (1), on that block in the **unshifted** Gaussian L² the creation/annihilation ladder gives norm ≤C K^{7/2}(1+D+|m|)^3. Repeated applications stay in that same block; Q_K restricted there has norm ≤D. In the positive squared coefficient sum, pay the polynomial multiplier [C K^{7/2}(1+D+|m|)^3]^{2r}(1+D)² out of at most half the slack of e^{−tD/L}e^{−tm²/2}. More explicitly the log cost of the maximum after absorbing those half-tilts is O((R+1)log(2+K+R+L/σ))=O(L²/σ): use sup_x(1+x)^s e^{−ux}≤(1+s/u)^s for x≥0 and its Gaussian counterpart. Leave the other half degree slack for D>K or circle slack for |m|>H. The log grand norm O(1/σ+√(L/σ)) and these polynomial losses are negligible against min(cL³/σ,c tH²). Thus (4) follows even after summing O(R) terms or absolute Taylor coefficients bounded by e^T.

## 4. Taylor replacement and a dependent tiny-angle shift

On the retained block |κ_α+κ_β+2mh|≤K²+2HK. Replace exp[−t B_K/(2N)] by T_R=Σ_{r=0}^{R−1} (−t B_K/(2N))^r/r!. The absolute true L² error of this replacement is o(1): each relative multiplier error ≤exp(b)b^R/R!, b=C_T(K+H)²/N≤N^{−1+4ε+o(1)}, while the retained uncorrected row norm is at most exp[C(σ^{-1}+√(L/σ))] times a constant power of 1/σ. R≥L/σ absorbs it. Orthogonality in the true and reference character blocks is exact. In Gaussian coordinates (3) yields ||T_R F^{[K]}−F^{[K]}||₁=o(1), since every term r≥1 is bounded by the r-th power of N^{−1+10ε+o(1)} (we can drop both t≤T and r!); the sum tends to zero. Equation (4) permits inserting Π in the corrected model polynomial, without using boundedness of Π on L¹. The full model's remaining coordinates have negligible squared tail at weighted degree >K.

For specificity take the deterministic-source-independent Haar Y₀ and Gaussian joint trace coupling through K coordinates, with failure probability ≤e^{−√N} (Johansson–Lambert Prop. 1.2 as quantified in 4d0df0e9; here K≤N^{1/4} eventually). Take independent uniform determinant d and Y=e^{iω}Y₀, ω=(Arg d−Arg det Y₀)/N. The trace polynomials of Y₀ and z agree on success. Write A=Π T_R F^{[K]}. Its stationary L² norm is ≤e^b times the retained model norm; at fixed d and unsummed physical/output charges the Gaussian hypercontractive L⁴ bound costs 3^{K/2} times that norm and at most sqrt((2H+1)(2K+1)) for the two finite index sums. Stable Haar fourth moments (4K<N) give the same bound for Y₀. Even though ω is random, summing over determinant and angular charges outside the expectation costs only the preceding polynomial index count. Hölder against the exceptional event thus yields o(1), since K=O(N^{2ε}L⁴) and 2ε<1/2.

On the successful event replacing the corrected true polynomial by A(d,rot_ω z) is exact. No independence of ω from z is needed: the fundamental theorem of calculus and |ω|≤2π/N give
```
 E|A(d,rot_ω z)−A(d,z)| ≤ (4π/N) ||Q_K A||₁ .
```
At any fixed intermediate angle the joint reference is invariant, because d and z are independent. Bound Q_K A by (4) and the extra derivative version of (3). Its norm is O_M(K² σ^−1 (R+1)) times 1+o(1)=N^{6ε+o(1)}, so the shift costs o(1). For common rotations, both full likelihoods project on the retained block to m=h=0, because K<N. Projecting the corrected finite-coordinate derivative/tails is contractive, and the tiny-angle shift vanishes in this sector. The two conditional kernels of this same reference coupling give the asserted experiment comparison. This stage uses L¹ of the explicit true multiplier correction; a mere first-order L² perturbation of a large model norm would not suffice.

## 5. Arbitrary-start projective TV at polynomial times (closure of the fourth-energy dichotomy)

A diverging fourth energy F₄ requires no global density comparison. The previous all-source triangular process uses φ_j(u)=e^{−j(t−u)/2}Tr((B_u x)^j). Its drift is −jΣ_{a<j}φ_aφ_{j−a}/(2N) and conjugate self-bracket integrates to j v_j. Work at J=ceil(4L/t)≤N^{ε+o(1)}. For bounded max_j |μ_j/√v_j|≤A take B=C(A+L²)√J, not the fixed-time log² cutoff. Simultaneously through 2J all martingale suprema are ≤B/4 except with probability o(N^−A') for every A'. Initial |φ_j|≤A√(2J); integrated drift before first exit from 2B is ≤C tJ²B²/N=o(1). The stopped positive-square-root coupling from the fixed-time proof gives a Euclidean error in the first J **whitened** scores bounded in probability by
```
 C [ (t J³B/(Nσ))^{1/2} + t J^{5/2}B²/(N√σ) ].
```
After multiplication by √J (the typical whitened Gaussian norm), this is still o(1): use J≤N^{ε+o(1)}, B≤N^{ε/2+o(1)}, t/σ≤C_T and 9ε/4<1/2, 4ε<1. The invariant weighted quadratic statistic Σ|μ_j/√v_j|²(|w_j|²−1) therefore gives the identical true-vs-clock separation when F₄→∞. Under the planted Gaussian its mean is S=Σ_{j≤J}|μ_j/√v_j|⁴→∞ and variance ≤(1+2A²)S, against mean zero and variance S at the clock; the omitted tail is o(1) by the true trace cap. The clock itself is in the bounded branch since its only aliases are at multiples of N, and tN grows polynomially.

If the maximum whitened amplitude diverges use the first-crossing argument at N^{1/4}: the earlier modes before that first crossing (or all through J if none) have initial size at most N^{1/4}. Stop these smaller modes at 2(N^{1/4}+C√J L²); before a stop their drift, and the drift of the crossing index if present, is ≤Ct J²(N^{1/4}+C√J L²)²/N=o(√σ). Their martingales obey the same uniform sup cutoff C√J L², ensuring no stop with high probability. A crossing mode has drift negligible relative to N^{1/4} and noise O_P(√J). Without a crossing choose a maximizer through J: the input is √(k v_k)|μ_k/√v_k|, its drift is o(√σ) and noise O_P(√(kv_k)); the true whitened modulus thus diverges in probability, whereas the clock's is tight. For t→0 the first modulus of any genuine heated law is concentrated in an interval of length O(t^{1/4}) about its deterministic damped modulus, while Haar’s first modulus has asymptotically continuous CDF, so universal separation from Haar already holds; at t bounded below use the fixed-time uniformly bounded-below comparison as before. Subsequences cover all divergence and boundedness cases.

This global, one-common-origin result does not compare two arbitrary escaping sources with each other, recover the original unheated local BGS law, or prove that bare-matrix arithmetic can stand in for the literal kicked operator.
