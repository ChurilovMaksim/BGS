# The equal-level Bell exception is the only persistent coherent Gaussian spectral return at arbitrary positive aperture

Use the original zero-characteristic fixed-strength physical unitaries at every odd positive level, ordinary geometric Weyls as in TRACE2476. Take N≥M, D=NM and K=N−M. For d in Z² put T_d=W_N(d) tensor conjugate W_M(d), Q=U_N tensor conjugate U_M and, for γ>0,

Cγ = (Σ_{j∈ℤ} exp(−γj²))²,
E = Cγ⁻¹ Σ_{d∈ℤ²} exp(−γ|d|²) T_d,   R = Tr E,   ρ = E/R.

This notation uses the ordinary exponential in Gaussian weights; e(x)=exp(2πix) below. Include also the conjugation average of ρ by T_w, w=a−a'+b−b', where a,a' range independently over the full N×N label square [0,N−1]² and b,b' over the M square. The same Q is used without changing its phase. Write ρ' for either state, μ for its Q-spectral probability, and c(m)=Tr(ρ'Q^m). All positive results use γ≥γ_*:=πK/(2D), with every γ>0 permitted at equal levels.

**Uniform all-parameter theorem.** As min(N,M,T)→∞, with arbitrary positive integer T, arbitrary admissible γ, and absolutely no relative-growth, fixed-gap, coprimality or congruence restrictions, put b=1_{N=M}/R. The point mass bδ₀ is a submeasure of μ (angle in turns), and

sup_{A∈ℤ} (1/T) Σ_{m=A+1}^{A+T} |c(m)−b|² → 0.                    (1)

Uniformly along all the same sequences and δ→0, every moving arc of length δ has (μ−bδ₀)-mass o(1). In particular the *entire* fixed-aperture Heisenberg-band mean-square plateau at equal levels with γN²→t<∞ is [sum_v exp(−π²|v|²/t)]^{−2} (sum on Z², value 1 for t=0); even an adjacent unequal pair loses this plateau. It is not a pointwise long-time estimate. For R→∞, the uncentered difference-angle probability converges to uniform circle measure and (1) without centering is bounded by O(1/min(T,log(2+R),log(2+M))). The untwirled and the marginal-uniformized conclusions agree; uniformization has exactly uniform quantum marginals for all odd N,M. Neither angular independence on microscopic scales nor the unweighted native canonical J₂ or weak Sine₂ is claimed. In particular R can grow with the dimension and one may not remove the trace normalization from (1) in that regime.

**Exact ladder and sharp signed threshold.** For N>M let h=gcd(N,M), N=hb,M=ha, κ=b−a, L=hab=lcm(N,M), η=(κ/L)^{1/2}; thus K=hκ, D=hL, γ_*=πη²/2. If γ=θγ_* for ANY fixed θ>0 and M→∞, then for every real Lipschitz f on [−1,1] with f(0)=0,

(1/K) Σ_{λ∈spec E} f(λ) → Σ_{j≥0} f( [θ/(1+θ)] [(θ−1)/(θ+1)]^j ).    (2)

The case θ=1 has r^0=1 even when r=0. No condition on h or growth of K is hidden. At θ=1 the exact rank is K for all sufficiently large M, all nonzero eigenvalues are 1/2+O(exp(−cD/K)), uniformly even for unbounded K. For 0<θ<1 the negative trace divided by K tends to (1−θ)/4, not merely a negative eigenvalue witness. This signed extension concerns the spectrum of the unaveraged E, not a probability assertion about a nonpositive state. Ordinary Poisson summation, Hermite oscillators and classical Mehler kernels are standard; the native statements concern the degeneracy, exact finite coordinate couplings and the all-clock experiment.

## 1. Simultaneous shift orbits and exact thermal periodization

At unequal levels split the position grid into h orbits (j_N,j_M)=(s+t mod N,t mod M), 0≤s<h, t mod L. The indices differ by s mod h, the shift has exact period L, and hL=D. Along each orbit

(T_{k,l} v)(s,t) = e(k(as−κt−κl/2)/L) v(s,t+l).                     (3)

Indeed the phase is k[(s+t)/N−t/M+l(1/N−1/M)/2]. Formula (3), unlike a CRT to a single irreducible pair, remains exact if gcd(h,κ)>1. On the full space the trace of T_d vanishes unless d∈LZ² by taking the individual Weyl traces. For d=L(u,v) the two half phases combine to exp(−πiκLuv)=1 because κ is even. Hence, also when N=M with L=N by the same direct calculation,

R = D (Σ_{q∈ℤ} exp(−γL²q²))² / Cγ > 0.                            (4)

All T_d are unitary and T_{−d}=T_d*, so E is a self-adjoint contraction in modulus.

The (t,t') kernel on orbit s is a sum on l≡t'−t mod L. Apply the one-dimensional Gaussian Poisson identity in k. The resulting terms have prefactor sqrt(π/γ)/C_γ and exponents

−γl² − π²(as−κ(t+l/2)−Lp)²/(γL²),   p∈ℤ.

Write −p=ρ+κz, 0≤ρ<κ. Put d_{sρ}=(as+ρL)/κ, x=t−d_{sρ}−Lz and y=x+l=t'−d_{sρ}−Lz' where z' is now independent. Thus the Gaussian exponent is −γ(x−y)²−π²κ²(x+y)²/(4γ L²); each pair of lifts occurs once. Let H_j be the real physicists' Hermite polynomials defined by exp(2xt−t²)=sum H_j(x)t^j/j!, and u_j(u)=2^{1/4}(2^j j!)^{−1/2} H_j(sqrt(2π)u)exp(−πu²), orthonormal on the real line. Set

w_{sρj}(s,t) = √η Σ_{z∈ℤ} u_j(η(t−d_{sρ}+Lz)),

and zero on other orbits. With r=(θ−1)/(θ+1), the **exact signed finite-space operator identity** is

E = d_{θ,N,M} Σ*_{s,ρ,j} r^j w_{sρj} w_{sρj}*,   d_{θ,N,M} = √(1−r²)/(√θ η² Cγ).     (5)

Here the starred sum means the finite s,ρ ranges above and nonnegative j. Indeed the Mehler kernel gives

Σ_{j≥0} r^j u_j(u)u_j(v) = √(2/(1−r²)) exp(−(π/2)[θ(u−v)² + θ⁻¹(u+v)²]).

For a self-contained verification, integrate the right side in v against exp(−πv²)exp(2sqrt(2π)v z−z²). Completing the real Gaussian square gives exp(−πu²)exp(2sqrt(2π)u r z−r²z²). Differentiating at zero and using orthogonality of Hermite polynomials proves the eigenfunctions and eigenvalues; completeness follows from density of polynomials times the Gaussian in L² (a vector orthogonal to all has entire Gaussian weighted Fourier transform with all Taylor coefficients zero). Hence the displayed spectral kernel holds in L²; the derivative/weight polynomial bounds below give absolute local convergence to the continuous kernel. This is the classical identity [NIST DLMF 18.18.28](https://dlmf.nist.gov/18.18.E28), not a new special-function result.

For fixed derivative order and polynomial weight, the Schwartz seminorm of u_j grows at most polynomially in 1+j. Indeed multiplication by u and differentiation send u_j to combinations of u_{j±1} with coefficients O(sqrt(1+j)), by differentiation of the generating function; fixed compositions are polynomially bounded in L² and the elementary 1D H¹ bound gives the corresponding sup estimates. For η≤1, Lη≥1 the norms of the sampled periodizations w_{sρj} are O((1+j)^A) uniformly in all levels, centers and h. To see it, on each sampled residue apply Cauchy–Schwarz in z with weight (1+|η(t-d_{sρ}+Lz)|)^{-2}, whose sum is uniformly bounded because period Lη≥1. Sum the remaining weighted Schwartz squares over all t,z, multiplied by η: the mesh-η integral bound for (1+|u|)^{-2} is uniform also in the shift. Thus the series (5) converges in trace norm and finite-position rearrangements are valid; θ fixed throughout (5) for its bound, not for its algebraic validity. Formula (5) proves exact positivity if θ≥1, including the critical rank bound K; no assumption on representations or on coprime levels is needed.

Uniformization is a convex positive average, multiplying each Weyl coefficient in (5)'s original Fourier series by the real multiplier χ(d)=|E_a e(Δω(a,d))|²|E_b e(Δω(b,d))|², Δ=−κ/L, where squared signs are unchanged by reversing the symplectic orientation. For the M-partial trace only d=Mq remain. The first square is zero unless each component of q is divisible by b, because ΔM=−κ/b, coprime numerator and denominator, and the average is over N=hb consecutive integers on each axis. Thus d∈LZ²; these T_d equal I, χ=1. The other marginal follows using a and M=ha. Therefore (4) makes the marginals exactly I_N/N and I_M/M. At equality Δ=0, E and its twirl coincide and directly have uniform marginals.

## 2. Uniform shell spectrum

As M→∞, η²=K/D≤1/M and L/κ=η^{−2}→∞. For every fixed shell cutoff J the column Gram of w_{sρj} for j≤J is I+O_J(exp(−c_J/η²)) in **operator norm independent of K**. Indeed its blocks in s are independent. Same-center, same-lift inner products equal the infinite mesh-η sums of u_j u_k; by Poisson summation their constant Fourier coefficient is δ_{jk}, and the other frequencies cost O_J(exp(−c_J/η²)) since each Fourier transform is a polynomial times a Gaussian. For the other lifted centers the dimensionless separation is |n|/η, where n=ρ−ρ'+κz≠0. Completing squares in a product of the two fixed polynomial Gaussians and summing the translated mesh gives O_J(exp(−c_J n²/η²)). In a whole row, (ρ',z) runs through each integer n once; summing the Gaussian tail costs O_J(exp(−c'_J/η²)), not κ times that estimate. These bounds also include same-center distinct lifts. The Hermitian Schur row bound now proves the claim uniformly. In particular at J=0 the K columns are independent as soon as M is large enough, even when K grows arbitrarily fast compared with M.

For fixed θ, Poisson summation gives C_γ=(π/γ)(1+O_θ(exp(−c_θ/η²))), whence d_{θ,N,M}→θ/(θ+1) with that accuracy. For the finite J truncation of (5), the nonzero spectrum incl possible zeros in its column span agrees with the spectrum of d times the diagonal r^j on the K(J+1) column indices, conjugated on both sides by the positive square root of the column Gram (polar factorization). For fixed J it differs from the K-fold scalar ladder in operator norm o(1). There is space for the columns because D/K=η^{−2}→∞. The remainder has trace norm at most C_θ K sum_{j>J}|r|^j(1+j)^{2A}. For Hermitian matrices the sum of absolute differences of ordered eigenvalues is at most the trace norm of their difference (min-max/majorization); alternatively the needed Lipschitz estimate follows by writing the perturbation as signed rank-one updates, for which ordered eigenvalues move in the same direction and telescope their total change by the trace. Consequently first passing the levels to infinity then J to infinity proves (2). The j=0 result also gives the uniform critical eigenvalue error and exact rank. Summing the negative geometric subseries for 0<θ<1 yields (1−θ)/4 as claimed.

## 3. Large-mass true physical spectrum and a positive Fourier lemma

If R→∞ then, for either normalized mark, absolute convergence and TRACE2218 (1) give

|c(m)| ≤ C exp(C|m|)/R,    0 < |m| ≤ c₀ log(2+M).                    (6)

Each Gaussian coefficient is nonnegative, the original coefficients sum to one before division by R, the twirl multiplies by |χ|≤1, and each summand is the product of two **unnormalized** genuine traces Tr(W_N(d)U_N^m) and the conjugate of its level M counterpart. Negative m uses positivity/reality of the spectral measure or adjoints. Hence every fixed nonzero Fourier coefficient vanishes, proving weak uniform circle measure. In fact for H=floor(c' min(log(2+R),log(2+M))), the sum of |c(k)| over |k|≤H is bounded by an absolute constant for c' small. This uses all short forward traces, not a linear-time trace approximation.

We use the following elementary fact for positive measures σ of bounded mass and their Fourier coefficients s_m. If sum_{|k|≤H}|s_k|≤C then every arc of length O(1/T) has σ-mass O(C/min(T,H)) for T,H≥1. The normalized Fejér kernel of order min(floor(T),H) is at least a constant times that order on its central arc and its integral against any translate of σ is bounded by C; fixed-size increases of the arc constant use a finite cover. Also

sup_A (1/T) Σ_{m=A+1}^{A+T} |s_m|² ≤ C′ C σ(𝕋)/min(T,H).            (7)

For completeness majorize the interval by twice the Fejér weights on A+[−2T,2T]. Fourier inversion with ν=σ*reflected σ bounds the resulting weighted sum by twice the integral of the nonnegative Fejér kernel of order 2T against ν, as removing the e(Ax) factor increases the modulus bound. Every arc of size 1/T has ν-mass at most σ(Torus) times the previous local bound. The Fejér upper bounds CT/(1+j²) on successive arcs prove (7). One may equivalently use the qualitative version: short Fourier coefficients converge to an atomless probability (up to rotations), hence the supremum of σ on every shrinking arc tends to zero by compactness, and the same Fejér argument gives o(1). These arguments concern arbitrary starting clocks and never assume independent samples. This proves the diffuse R→∞ case of (1). When N=M subtraction of b≤1/R changes this estimate by at most a harmless constant factor and O(R^{-2}).

## 4. Every bounded-trace unequal mark is a fixed prequantum degree, but not just the critical vector

Suppose R remains bounded while M→∞ and N>M. Since R≥D/C_γ, necessarily γ→0 and γD is bounded by (4) and Poisson summation. The positivity assumption forces K≤2Dγ/π to be bounded and θ=γ/γ_* belongs to [1,Θ] for a fixed Θ. It suffices to work on any subsequence with K fixed. There is no coprimality restriction in the following extension of the *smooth sampling* mechanism of TRACE2481. We check carefully where the older critical-state identification used gcd(N,M)=1.

Use its twisted section space f(q,d) with f(q+1,d+K)=f(q,d), rapid decay in integer d and all q-derivatives on the fundamental strip, and R_N f(j,k)=N^{-1/2}sum_{d≡j-k (M)} f(j/N,d). In §§1–3 of its exact source the scalar product calculation sums *all* j=0,...,N−1 and all k=0,...,M−1 and uses only equality of d mod M; differentiated finite kick identities use N−M=K and integral Weyl labels. The finite even chirp and paired discrete Fourier word act on these original arrays with the ordinary half phases, and the two Riemann sums and lift difference errors use only M=N−K, not inverses modulo either level. Thus precisely the same proven formulas (3)–(10) of that source apply here: for any such smooth fixed-degree section F and its sampled array, Q^mR_N F agrees up to the exact scalar χ_N^m with R_N P_K^m F to O_K(N^{-1/2} B_K^{|m|}||F||_{C^s}). The scalar product approximation (4) there holds uniformly on bounded smooth seminorms, also controlling the propagated factor by a fixed exponential in |m|. P_K is the fixed nonlinear prequantum unitary with atomless spectral measures; moreover its smooth matrix coefficients decay O_K(r_K^{|m|}||F||_{C^s}||G||_{C^s}) for some fixed s and 0<r_K<1 by the independently corrected quantitative companion of TRACE2481. No uniformity in K of this prequantum theorem is used. Even the qualitative (1) follows using just its absence of eigen-sections and truncating (5) at a finite J.

Here is the replaced identification of **every** oscillator column with original sections, without any modular inverse of N mod K. Set β=N/M, and

f_{r,β,j}(q,d) = 1_{d≡r mod K} u_j(√(β/K) (d−Kq)),   0 ≤ r < K.

Each is a smooth section after the Fourier transform in d of TRACE2481. On a given orbit with position lifts j_N=s+t, j_M=t, write d=s+M l. Its residue r has support precisely on s≡r mod h. There l≡a^{-1}(r−s)/h mod κ, a valid inverse because gcd(a,κ)=1. Call that residue ρ. Algebraically sqrt(β/K)(d−Kq)=(as−κt+L l)/sqrt(κ L) with q=(s+t)/N. The periodic extension in j_N is valid by the section twist. The sign of this Hermite argument is reversed relative to the column convention of §1, producing only (−1)^j. Thus the K vectors w_{sρj} agree, after a bijective column relabeling, with (−1)^j sqrt(Nη) R_N f_{r,β,j}. For clarity, R_N includes N^{-1/2}; the multiplying factor is sqrt(Nη), whose square Nη=sqrt(Kβ) is bounded at fixed K. This identification depends on no Riemann approximation. The continuum norms of f_{r,1,j} are independent of r,j, by partition into the intervals traced by d−Kq for d≡r mod K; they equal K^{-1/2} in squared norm. The resulting limiting w have unit norm. For β=1+O_K(1/N), the sampled error of replacing these sections by the β=1 limits is O_K((1+j)^C/N) via the derivative of the rescaling. Their fixed smooth seminorms are polynomial in 1+j by the oscillator estimates of §1 and rapid Fourier decay.

For the uniformized state, the sampled identity for T_w in TRACE2481 §4 uses only q=j/N, d≡j−k mod M and the exact shifts, not coprimality. Its reparameterization w/N ranges in a fixed compact set and gives the same O_K((1+j)^C/N) approximation by the corresponding translated smooth sections. All estimates are uniform on this compact family; phases on Q are left unchanged and cancel only in absolute values. For θ∈[1,Θ], the positive coefficients in (5) have geometrically summable polynomially weighted tail, since 0≤r≤(Θ−1)/(Θ+1)<1. The prefactor d is bounded and R is bounded below away from zero (by positivity and the zero-shell Gram from §2). Therefore summing the true short-clock estimates for these sections gives, including twirl,

|c(m)| ≤ C_{K,Θ}(r_K^|m| + N^(−1/2) B_K^|m|).                       (8)

One can apply the bound before the finite twirl average; no rate of convergence of its mixing weights is required. Taking H=floor(c_{K,Θ} log N) in (7) proves (1) with O_{K,Θ}(1/min(T,log N)) and the analogous arc bound, throughout each fixed bounded-mass subsequence. The fixed-K, θ=1, coprime subcase is TRACE2481, not a new result by itself.

## 5. The equal-level atom and the complete conclusion

At N=M identify the pair Hilbert space with HS operators, Q=Ad U_N. The normalized ordinary Weyls form an orthonormal basis v in (Z/N)². All T_d act diagonally on it, with character e(ω(d,v)/N) (sign/quarter-turn has no effect on the isotropic Gaussian). Exactly the eigenvalue at v=0 is 1, and the vector is invariant for Q. Thus μ−R^{-1}δ₀ is a **positive** measure; other accidental exact coincidences are not subtracted. By Poisson summation its other weights in the E eigenbasis are the periodizations

e_v = [Σ_{p∈ℤ²} exp(−π² |v+Np|²/(N² γ))] / [Σ_{p∈ℤ²} exp(−π² |p|²/γ)].             (9)

When R stays bounded, t_N=N²γ is bounded. Along a subsequence t_N→t≥0 the weights of centered v mod N converge in l¹ on Z² (extend by zero) to a_v=exp(−π²|v|²/t), interpreted as 1_{v=0} at t=0. This follows by the positive periodization and summable Gaussian tails for bounded t_N; the denominator tends to one. In particular R→sum a_v and b has the asserted limit.

For each fixed v≠0 and fixed m, the unit HS-vector W_v/sqrt(N) has Q-return coefficient tr_N(W_v^* U_N^m W_v U_N^{-m}). Its limit is the classical area autocorrelation of the ordinary character e_v with its m-step pullback for the literal fixed map (or inverse with the opposite Heisenberg convention). This uses the fixed-time ordinary Weyl Egorov estimate in TRACE2218 §2 (the sine commutator estimate there applies to any fixed smooth test; alternatively obtain each fixed Weyl as a finite product of the two primitive generators, with O_v(1/N) fixed-time product error). Normalized ordinary tracial products converge to area integrals by Fourier orthogonality and fixed smooth tails. Each nonconstant character is centered, and the actual area-preserving Anosov base is mixing for smooth tests, as in TRACE2334/2336. Hence that classical vector spectral measure is atomless: decay of its coefficients implies vanishing Cesàro means of their squared norms, while any atom gives a positive Fejér average lower bound via the difference-measure mass at zero. Alternatively mixing excludes any L² eigenfunctions on the centered space. The finite and then l¹-convergent countable positive mixture of those measures from (9), normalized by sum a_v, is atomless. For t=0 the residual measure even has vanishing mass. Weak convergence of (μ−bδ₀) along this subsequence and the qualitative form of (7) prove (1) and uniform shrinking-arc nonconcentration. This proof retains the invariant Bell vector **before** applying mixing; applying a gap to the full unmeasured adjoint would be false. It also shows precisely the continuum residual difference measure in the bounded equal-level regime, without asserting anything about each spectral gap.

Every possibly violating sequence has a subsequence of equal or unequal levels, and either R→∞ or R bounded; the preceding cases exhaust them. This proves the uniformity as stated. Neither the bare adjacent/same discontinuity nor division by R can be extrapolated to a deterministic unmarked J₂ cancellation. No assumption of the original BGS law, coprime toy model, physical phase resampling, or native pair uniform integrability entered.

**Direct sources.** TRACE2476 (physical ordinary signed algebra); TRACE2479 (coprime critical Gaussian construction and twirl); TRACE2481, exact prequantum proof fcd09f39ff2a940509e89522c44faee4212ac285e9f2ddf8e7cea599b7824644 and corrected quantitative source 9a71a313443248ba02a6cc7be83f4c3a9eb86251b02f94b713d3ffd56e57e2d5 (fixed-degree smooth sampling/anisotropic estimates, not a growing-mode result); TRACE2218 (uniform actual short forward-word Weyl trace and ordinary fixed-time Egorov); TRACE2334/2336 and the prior fixed-map mixing contract at their existing scope. The Gaussian and Hermite algebra is proved above. No new external scientific hypothesis is introduced.
