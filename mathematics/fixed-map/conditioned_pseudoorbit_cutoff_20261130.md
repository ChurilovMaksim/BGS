# Short-orbit conditioned determinant cancellation

This maintained proof independently reconstructs the short-orbit conditioning argument in the supplied Pell handoff, §31, and gives a narrower-cutoff extension to the near-threshold band. The existing unconditioned determinant estimate is credited below.

At the literal fixed coupling, the quantum dynamical determinant coefficients are bounded by exp(−cN/log N) beyond the dimension threshold even after resolving the complete configuration of primitive orbits up to logarithmic length. When every short orbit is excluded, the signed different-pseudo-orbit term has scale `e^{-γ_E}/L`. These are pseudo-orbits of total length comparable to N, not single-orbit trace correlations.

## Inputs

Use the [literal odd-dimensional map](fixed_map_path_model.md) at τ=10⁻⁸⁰, with inverse physical map Ψ, unstable potential φ=log Jᵘ_Ψ and P_*=P_Ψ(−φ/2)>0. A primitive orbit p has length d_p, multiplier Λ_p, and full principal complex amplitude u_{p,N} including the odd lattice character. Set h_p=Λ_p⁻¹. The exact inputs are:

1. The [Gaussian cocycle and modulus, §§6, 8–9](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md) give a uniform scalar remainder `|E_{m,N}|≤2(0.421)^m` and `|u_{p,N}|²=h_p exp(O(d_p/N²))` at one large-odd-N threshold. The unstable expansion yields Λ_p≥5^{d_p}.
2. The [repetition check, §1](../spectral_research/proofs/research_round2_2026_10_20/fermionic_pseudoorbit_cutoff.md) includes cancellation of the winding character on repeats. With the all-time scalar remainder, the [determinant identity](../spectral_research/proofs/research_continuation_2026_10_20/exact_dynamical_determinant.md) gives `Z_N(z)=∏_p(1−u_{p,N} z^{d_p})=D_N(z)exp(G_N(z))`, where D_N(z)=det(I−zU_N) and `|exp(G_N(z))|≤(1−0.421|z|)⁻²` for |z|<0.421⁻¹. The Euler product initially means a power series near zero. This input is stronger than the short trace upper bound alone.
3. The [classical weighted trace](../spectral_research/proofs/research_continuation_2026_10_20/classical_trace_and_pair_diagonal.md) gives `Σ_{Fix Ψ^m} Λ_m⁻¹=1+O(θ^m)` for some θ<1. In its determinant-weighted form, the difference is O(5⁻ᵐ) in total, by `Λ⁻¹/(1−Λ⁻¹)²=Λ⁻¹(1+O(5⁻ᵐ))` and bounded weighted mass.
4. The [separated-set pressure bound and TRACE-113](fixed_kick_uniform_trace_bound.md) give `Σ_{Fix Ψ^d} Λ_d⁻¹ᐟ²≤C exp(P_*d)` and `|Tr U_N^k|≤C a^k` with a>1. The pressure sum with no exponent slack follows from the Gibbs lower bound on disjoint Bowen balls around the separated fixed points. Strictness of a<√λ is not needed below.

For a finite set S of distinct primitive orbits let d(S)=Σ_{p∈S}d_p and A(S)=(−1)^{|S|}∏_{p∈S}u_{p,N}. Let C_L={p:d_p≤L}. For J⊂C_L define `b_J(n)=Σ_{d(S)=n,S∩C_L=J} A(S)`.

## Uniform suppression after exact short-orbit conditioning

Fix ε>0, T<∞ and (1+ε)N≤n≤TN. There are constants K,c>0 for which, at `L=floor((log N)/P_*−K)`,

$$
\sum_{J\subset C_L}|b_J(n)|\le \exp(-cN/\log N).\tag{1}
$$

At L=floor(α log N) with 0<α<1/P_*, the bound improves to exp(−c_α N). Decreasing L merges classes and preserves the estimate. A complex factor of modulus at most one can be assigned independently to each configuration before summation.

**Determining the unit-circle size.** For even k use the Hermite interpolant p of f(x)=½log(2−2x), matching values and first derivatives at the k/2 distinct nodes cos((2j+1)π/k). Its degree is below k. The Hermite remainder is f^{(k)} times a nonnegative square, so p≥f on [−1,1). The mean of p(cos(2πt)) is (log 2)/k by exact quadrature at the k roots of z^k+1 and ∏|1−z|=2 over those roots. Its L¹ norm is bounded independently of k, as its difference from the integrable function log|1−exp(2πit)| is nonnegative with mean (log 2)/k. Thus all Fourier coefficients are bounded. Applying the majorant to the shifted spectral angles gives
$$
\log\max_{|z|=1}|D_N(z)|\le N\frac{\log 2}{k}+C\sum_{1\le j<k}|\operatorname{Tr}U_N^j|.
$$
Choose the largest even k≤(log N−3 log log N)/log a. The right side is (log 2·log a+o(1))N/log N. The maximum modulus principle and unitarity then give `max_{|z|=R}|D_N(z)|≤R^N exp(C₁N/log N)` for R≥1.

**Removing the specified factors.** Divide Z_N by the product of factors at d_p≤L. For R>1 in a fixed small right neighborhood of 1 the short factors have no zero in |z|≤R, and their moduli on the circle are bounded below uniformly. Extract the coefficient at n−d(J), multiply by the prescribed orbit product, then sum the Cauchy bounds over J. Exactly,
$$
\sum_J|b_J(n)|\le R^{-n}\max_{|z|=R}|Z_N(z)|\prod_{p\in C_L}\frac{1+|u_{p,N}|R^{d_p}}{1-|u_{p,N}|R^{d_p}}.
$$
For d=O(log N), `Σ_{d_p=d}|u_{p,N}|≤C exp(P_*d)/d` by pressure and the d marked starting points per primitive orbit. Taking logs gives
$$
\log\sum_J|b_J(n)|\le -(n-N)\log R+C_1N/\log N+C_2 e^{(P_*+\log R)L}/L+O(1).\tag{2}
$$
For L=floor(α log N), choose a fixed R>1 with α(P_*+log R)<1. For the near-critical L of (1) choose R=exp(v/L). First choose v with εvP_*>3C₁; then choose K with C₂ exp(v−P_*K)<εv/3. Substitution in (2) proves (1).

**Closer to the dimension threshold.** With the fixed choice L=floor((log N)/2), (1) also holds for
N+N/log N≤n≤TN. In (2), use R=exp(0.7). This radius is smaller than both sqrt(5) and 1/0.421, so the same product and error bounds apply. The literal trace bound has a<sqrt(λ), whence log 2·log a<0.62. In this case the middle term in (2) can be retained as (log 2·log a+o(1))N/log N from the preceding Hermite estimate. Also P_*<log(λ)/2<0.882, so the short-factor cost has exponent (P_*+0.7)/2<0.791 in N and is o(N/log N). The leading negative term is at most −0.7N/log N, leaving a strict margin. The long-only asymptotic below holds on this closer band too.

If D_{n,N}=Σ_{d(S)=n}|A(S)|², the signed contribution of different pseudo-orbits sharing every short orbit equals `Σ_J|b_J(n)|²−D_{n,N}=−D_{n,N}+O(exp(−2cN/log N))`. Across two distinct configurations the sum of |b_J(n) overline(b_{J'}(n))| is O(exp(−2cN/log N)); the modulus is taken after each configuration has been summed.

## Long-only Euler constant

Let L→∞ at or below any cutoff for which (1) was proved, including the closer band just above. Put s_d=Σ_{d_p=d}h_p. The periodic weighted trace gives s_d=1/d+O(θ₁^d), θ₁<1. Indeed every proper divisor k|d contributes at most `k Σ_{d_p=k}h_p^{d/k}≤C5^{-(d-k)}≤C5^{-d/2}`; the number of divisors is at most d. Hence
$$
\prod_{d_p>L}(1+h_p z^{d_p})=\frac{1}{1-z}\exp\left(-\sum_{d\le L}\frac{z^d}{d}+V_L(z)\right).\tag{3}
$$
where sup_{|z|≤R₀}|V_L(z)|≤C θ₂^L for fixed R₀>1 and θ₂<1. The linear error is Σ_{d>L}(s_d−1/d)z^d; higher logarithmic powers are bounded by CΣ_{d>L}s_d 5^{-d}R₀^{2d}, with R₀ close to one. Let M_L be the numerator of (3). On exp(1/L) its supremum is O(L), since Σ_{d≤L} exp(d/L)/d≤Σ_{d≤L}1/d+C. Thus the degree-n coefficient differs from M_L(1) by O(L² exp(−n/L)). Also
$$
M_L(1)=\frac{e^{-\gamma_{\rm E}}}{L}\bigl(1+O(L^{-1}+\theta_2^L)\bigr).
$$
Replacing the h_p by |u_{p,N}|² changes each degree-n monomial by a factor exp(O(n/N²))=1+o(1), uniformly. The actual long-only positive diagonal is therefore (e^{−γ_E}+o(1))/L. Subtracting it from |b_emptyset(n)|² proves
$$
L \sum_{\substack{d(S)=d(S')=n,\ S\ne S'\\ S\cap C_L=S'\cap C_L=\varnothing}}A(S)\overline{A(S')}\longrightarrow -e^{-\gamma_{\rm E}}.
$$

The long-only diagonal from sets with exactly one orbit is (1+o(1))/n; its fraction of the complete long-only diagonal is (e^{γ_E}+o(1))L/n→0. This proof does not estimate the interference restricted to those single-component sets. BGS-TRACE-005 and BGS-BGS-001 remain open. No uniform interval of kick values or Lean certificate is claimed.
