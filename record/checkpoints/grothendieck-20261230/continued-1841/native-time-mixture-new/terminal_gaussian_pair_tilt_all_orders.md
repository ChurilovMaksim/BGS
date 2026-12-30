# Fixed-microscopic circular Dyson heat as a terminal Gaussian with explicit positive multitrace tilt, all fixed orders

**Scope.** Exact-scale terminal law comparison for arbitrary deterministic U_N, including the physically unchanged native odd-dimensional matrices. At all fixed bounded positive microscopic times, or arbitrary independent mixtures on a bounded time interval, one may replace the whole Brownian increment by a single invariant Hermitian Gaussian with an explicit positive polynomial multitrace tilt, then exponentiate. With degree growing logarithmically, errors vanish faster than every power at every fixed factorial trace hierarchy. This is not a native weak Sine₂ or J₂ evaluation. It does not assert that the tilted Gaussian can be made independent of the actual source eigenangles in the product spectrum. The earlier quadratic curvature bridge provides a particularly simple single ordinary GUE comparison for pairs.

## 1. Exact killed-chamber Doob transform, no winding expansion

Use normalized matrix Brownian variance 1/N (thus normalized group time t and microscopic s related by t=4π²s/N). In the real ordered chamber C={x_1<...<x_N}, let h_r(x)=∏_{i<j}(x_j−x_i). It is harmonic: Δh_r is alternating (as Δ commutes with coordinate permutations), of degree less than the degree N(N−1)/2 of every nonzero alternating polynomial (divisibility by each x_j−x_i). Thus Δh_r=0. Define the affine ordered chamber C_c={x∈C:x_N−x_1<2π} and

 h_c(x)=∏_{i<j} 2 sin((x_j−x_i)/2),
 g(x)=h_c(x)/h_r(x)=∏_{i<j} sinc((x_j−x_i)/2),
 sinc(u)=sin(u)/u with sinc(0)=1.

The Weyl determinant identity expresses h_c, up to a nonzero constant scalar, as det[e^{i (j−(N+1)/2) x_i}]_{1≤i,j≤N}. Indeed factor e^{-i(N−1)x_i/2} from each row of the alternant with frequencies 0,...,N−1 and expand each difference e^{ix_j}−e^{ix_i}=2i e^{i(x_i+x_j)/2} sin((x_j−x_i)/2); the row factors cancel the phase. Therefore Δh_c=−N(N²−1)h_c/12 by summing the squares of the frequencies. Let λ_N=(N²−1)/24.

Hermitian Dyson eigenvalues Y(t) from a distinct starting x∈C have generator L_r=(1/(2N))Δ+(1/N)∇log h_r·∇, as follows also by ordinary Hermitian matrix Brownian radial Ito. Product differentiation and Δh_r=0 give L_r g=−λ_N g on C_c. Kill at τ=inf{u:Y_N(u)−Y_1(u)≥2π}. Before τ the function g is positive and ≤1; at τ it is zero, including any coincidence-free affine boundary. The process

 M_u=e^{λ_N(u∧τ)} g(Y(u∧τ))/g(x)

is a bounded local martingale on bounded time intervals when localized away from collisions and chamber boundary. It is a true martingale: distinct Hermitian Dyson starts do not collide, and on [0,T] the displayed random variable is bounded by e^{λ_N T}/g(x), so dominated convergence of the localizations applies; the boundary factor is continuous and zero. The statement includes equality of expectations at T. The Doob change of path measure by M_T on [0,T] gives a diffusion with generator L_r+(1/N)∇log g·∇=(1/(2N))Δ+(1/N)∇log h_c·∇, i.e. the circular ordered Dyson radial generator with cotangent drift. This follows by the product Ito rule (or standard Doob transform); inside the chamber all coefficients are smooth. The transformed path cannot reach τ≤T since its density there is zero. On every compact interior chart, local SDE uniqueness gives the same law as the ordered lifts of unitary Brownian eigenangles; patch charts by localization and noncollision. Continuous lifts keep the span <2π, and no global restriction on their arithmetic center is required. Thus exponentiating the transformed endpoint gives exactly the spectrum of unitary Brownian started at the diagonal exp(ix).

The zero start at the degenerate identity is handled without assuming a distinct entrance SDE. Take distinct x→0 in C_c at fixed N,t. Both matrix Brownian marginals are Feller in initial matrices, and the same GUE matrices can be used to couple all Hermitian starts as X+Hermitian Brownian. In all bounds below the exceptional probability is uniform in ||X|| small and g(x)→1. For the unconditioned terminal weighting, g times span<2π extends continuously by zero across the affine boundary as a symmetric bounded function of ordered eigenvalues (collision factors sinc(0)=1). Therefore terminal weighted expectations of bounded continuous matrix-class functions converge by dominated convergence. The resulting comparison bound passes to the limit for all bounded continuous functions and hence TV on the compact exponentiated spectrum space by regularity (or use the standard variational characterization by continuous functions on Polish spaces). This proves the claimed degenerate-start comparison below even without asserting any continuity of the killed-path indicator. At t=0 both models equal the identity/zero exactly.

## 2. Exponentially accurate terminal tilt of GUE at bounded microscopic times

Let H=√t G_N, where G_N is invariant Hermitian GUE, each normalized covariance direction has variance 1/N. The exact stopped transform from §1, from distinct small x, differs from unconditioned Hermitian terminal weighting by

 |E_c F(exp(iX_t)) − e^{λ_N t} E_r[g(Y_t) 1_{span(Y_t)<2π} F(exp(iY_t))]/g(x)|
 ≤ ||F||∞ e^{λ_N t} P_r(τ≤t)/g(x)

for bounded class functions F. Indeed on τ>t these formulas agree, and any path having exited but ending back inside has weight ≤1. Hermitian Brownian path reaches affine span 2π only if operator norm reaches π. From zero, on any fixed unit vector v, v*H(u)v is scalar Brownian variance u/N. An ε-net radius 1/4 of the complex sphere has at most 9^{2N} points, and the operator norm of a Hermitian matrix is at most twice the maximum absolute quadratic form on this net. Reflection and union bound consequently give

 P_r(sup_{u≤T}||H(u)||≥π/2) ≤ 4·9^{2N} exp[−cN/T] ≤ e^{-c_S N²}

for T=4π²S/N with fixed S>0 and large N; small initial ||X||≤π/2 merely adjusts the absolute threshold (use strict <π/2 start). The normalization prefactor e^{λ_N t} is at most e^{C_S N}. After passing x→0 as in §1, define g_*(H)=g(spec H)1_{span(H)<2π}. Then uniformly 0≤s≤S,

 e^{λ_N t} Z_g = 1+O(e^{-c_S N²}),  Z_g=E_G g_*(H).

This follows also by F=1; Z_g>0. The law of exp(iH) with tilted terminal probability density g_*(H)/Z_g relative to H's ordinary GUE law is within TV O(e^{-c_S N²}) of B_t, after applying a common independent Haar eigenbasis. Both matrix laws are conjugation invariant; conditional on eigenvalues the distribution on the unitary orbit is unique Haar, also with repeated eigenvalues. The map exponentiation may identify eigenangles modulo 2π but TV cannot increase under a measurable map or the common orbit kernel, so no principal angle choice is needed. Therefore for any deterministic U_N, the law of the product exp(iH) U_N under this positive terminal tilt is exponentially-close TV to B_t U_N. All constants are uniform 0≤s≤S and apply after arbitrary independent mixing of s.

## 3. Explicit positive polynomial multitrace tilts with superpolynomial accuracy

For |r|<2π, logarithmic derivative of sinc(r/2) is (1/2)cot(r/2)−1/r. The ordinary partial-fraction expansion of cot (or the differentiated Euler sine product) gives

 (1/2)cot(r/2)−1/r =−Σ_{n≥1} c_n r^{2n−1},   c_n=2ζ(2n)/(2π)^{2n}>0.

Integrating from zero gives −log sinc(r/2)=Σ_{n≥1} a_n r^{2n}, a_n=c_n/(2n)=ζ(2n)/[n (2π)^{2n}]>0. In particular a_1=1/24, a_2=1/2880. This can equally be proved from the elementary convergent Euler sine product, no heat kernel winding formula. For degree J≥1 define

 T_J(H)=Σ_{n=1}^J a_n Σ_{i<j}(x_i−x_j)^{2n},  x_i=eigenvalues(H),
 w_J(H)=exp(−T_J(H)),  Z_J=E_G w_J(H).

These weights are positive on all Hermitian matrices and ≤1. There is an explicit multitrace polynomial expression

 Σ_{i<j}(x_i−x_j)^{2n}=(1/2)Σ_{q=0}^{2n} (−1)^q binom(2n,q) Tr H^{2n−q} Tr H^q,

with Tr H^0=N; positivity is of the complete pair-power sum, not individual multitrace terms. Also w_J≥g_* (including outside the affine span where g_*=0), hence Z_J≥Z_g≥c e^{−C_S N}. Using the same Gaussian net/reflection estimate at threshold K_S/√N (constant K_S chosen sufficiently large relative to S and λ_N t/N) gives both normalized tilted distributions

 P_g(||H||>K_S/√N)+P_J(||H||>K_S/√N)≤Ce^{-c_S N},

uniformly in all J, because their raw weights are at most one. On the good event, each |r|≤2K_S/√N, so for large N span<2π and

 0≤−log g_*(H)−T_J(H)
 ≤ C N² Σ_{n>J}(K_S²/(π² N))^n/n
 ≤ C_S N² (C_S/N)^{J+1}.

The constants can be held fixed in J≥1 by the geometric remainder for N≥2C_S. Therefore on the good event g_*/w_J lies between exp(−ε_{N,J}) and 1, ε_{N,J}=C_S N²(C_S/N)^{J+1}. For J≥2, ε→0. Integrating gives |Z_g/Z_J−1|≤ε_{N,J}+C e^{-cN}; comparing the normalized densities gives TV ≤C_S ε_{N,J}+Ce^{-cN}. After relation §2, the single polynomial-tilted Gaussian exponential product approximates the full circular heat law in TV by

 O_S(N²(C_S/N)^{J+1}+e^{-c_SN}) = O_{S,J}(N^{1-J})

for fixed J≥2. With J_N=ceil(log N), the error is exp[−(log N)^2+O_S(log N)] plus exp-small. Both estimates hold for arbitrary U_N and fixed bounded time mixture. No smoothness assumption on the observable is required. In particular an observable F_{k,N} of the full spectrum with uniform deterministic bound C_k N^{k−1} can be transferred with additive error O_{S,k}(N^-1) by J≥k+1, or to every fixed degree simultaneously with J_N. The full fixed-k balanced Fourier trace hierarchy has precisely this trivial bound: each D_U(m)≤N^k, there are O(N^{k−1}) charge tuples in fixed compact bands under sum zero, and normalization N^-k. Rooted fixed compact factorial count expectations similarly have deterministic bound O(N^{k−1}) since root averaging of one factor integrates O(1/N) and all remaining labels are bounded by N. Thus this static terminal model reproduces all fixed orders on linear clocks with no count UI condition, even at deterministic degenerate starts. It yields only a transfer theorem; actual native limits of these observables have not been evaluated.

## 4. Leading quadratic tilt and relation to OU comparison

The n=1 pair power is N Tr H²−(Tr H)²=N Tr(H−(Tr H/N)I)². Hence the degree-two tilt w_1 is an exact Gaussian with same independent scalar component and traceless variance coefficient

 v_q(t)=t/(1+t/12) = t−t²/12+t³/144+O(t⁴).

Here the original matrix GUE density is proportional to exp(−N Tr H²/(2t)), and the factor exp(−N Tr H_0²/24) gives the displayed precision. Compare to the OU coefficient from the separate pathwise source v(t)=6(1−e^{-t/6})=t−t²/12+t³/216+O(t⁴); their difference is O(t³). Coupling the traceless GUE by the same matrix, square-root variance difference O(t^{5/2}) gives operator-norm O_S(N^{-5/2}) outside exp-small event, so the OU strong canonical linear-clock transfer also applies to the exact quadratic-tilt Gaussian v_q(t) without invoking a TV argument. The scalar mode remains independent and irrelevant for common-origin observables and modulus-squared traces. For higher orders one may either use the exact finite polynomial tilt above or derive refined approximations; the raw degree-two truncation alone has only O(1) uniform logarithmic remainder, so does not by trivial TV prove high-order canonical transfer.

**Prior art and scope.** The Vandermonde harmonicity, Weyl denominator, product formula for sine, Doob transforms of Hermitian/circular noncolliding Brownian motion, Gaussian net concentration, and polynomial trace identities are standard ingredients. No novelty is claimed for the exact finite killed-chamber transition kernel. The present synthesis gives explicit small-time terminal Gaussian multitrace tilt errors at microscopic t=O(N^{-1}) for arbitrary initial deterministic unitary *product* spectra and transfers all fixed linear-clock Fourier hierarchies. It supplies no analytic saddle or sign-cancellation estimate for the actual native source. No protected/native source is replaced by a newly chosen diagonal or by a generic universality assertion.

## 5. Exact signed Gaussian normalization and traceless-radius moment generating function

This companion provides an independent algebraic check of the normalization and an explicit static invariant integration identity. Extend g=∏sinc((x_j−x_i)/2) to all real spectra without clipping; it is bounded but may be negative outside the affine chamber. For all finite N and t>0 one has exactly

 E_G[g(H)]=e^{-λ_N t}.

To verify, let σ²=t/N and k_j=j−(N+1)/2. Weyl integration for Hermitian GUE gives unordered eigenvalue density proportional to h_r(x)^2∏_i dγ_σ(x_i), where γ_σ is the centered scalar Gaussian of variance σ². Multiplying by g replaces one h_r by h_c=i^{-N(N−1)/2} det[e^{ik_j x_i}]. Andréief's determinant integral follows immediately by expanding both determinants and integrating their independent rows. The numerator becomes N! i^{-N(N−1)/2} det[E X^{a−1}e^{ik_bX}]_{a,b=1}^N, X∼γ_σ. Each entry is e^{-σ²k_b²/2} times a polynomial of degree a−1 in k_b with leading coefficient (iσ²)^{a−1}: differentiate the scalar Gaussian Fourier transform a−1 times and divide by i^{a−1}. The determinant therefore equals e^{-σ²Σ k_b²/2} i^{N(N−1)/2}(σ²)^{N(N−1)/2}∏_{a<b}(k_b−k_a), by triangular change from powers of k. The last product is ∏_{j=1}^{N−1} j! since consecutive k's differ by integer steps. For the denominator Andréief gives the determinant of scalar Gaussian moment Gram matrix; triangularly substituting monic Hermite polynomials diagonalizes it with squared norms (σ²)^j j!, j=0,...,N−1 (the elementary Gaussian integration-by-parts Rodrigues proof). This exactly cancels the polynomial factors and the N!, leaving exp[−σ²Σ k_b²/2]=exp[−λ_N t]. No eigenangle chamber or asymptotic approximation was used in this signed expectation.

Since |g|≤1 on all real arrays, clipping to affine span<2π changes the raw expectation by at most e^{-c_S N²} at t≤4π²S/N via the same Gaussian tail estimate; normalized error remains of that order. This independently verifies the normalization of §2. Exact signed weight also gives an explicit radius transform. Put d=N²−1, H_0=H−(Tr H/N)I, r²=Tr H_0². The independent scalar mode is irrelevant to g because all pair differences are translation invariant. For every real u with 1+2ut/N>0, replace Gaussian precision on the d-dimensional traceless real Hilbert–Schmidt space; writing t'=t/(1+2ut/N),

 E_G[e^{-u r²} g(H)]/E_G[g(H)]
   =(1+2ut/N)^{-d/2} exp[−λ_N(t'−t)].

The formula is exact for the signed weight; for the positive clipped law at microscopic t, fixed derivatives/moments at u=0 differ only exponentially in N (polynomial Gaussian moments on the exp-small tail, weighted normalization costs at most e^{C_SN}). In particular its signed first two radius cumulants are

 E_g r² = d t/N −2λ_N t²/N = (d t/N)(1−t/12),
 Var_g(r²) = 2d t²/N²−8λ_N t³/N² = (2d t²/N²)(1−t/6).

These are static invariant Gaussian identities and do not give the covariance with trace products of exp(iH)U_N. They cannot alone establish any native local law.
