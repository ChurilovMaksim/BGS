# Static Gaussian kick trace chaos budget at every linear clock

**Scope.** General deterministic unitary U, including the native source. Plain Gaussian exponential H=√t G_N, V=e^{iH}U at t=O(N^-1). This gives an exact first-chaos-degree budget and second-degree upper bound in terms of actual expected lower-clock trace energy; it does not evaluate native traces or show Sine₂. The first Gaussian Poincaré upper bound has familiar heat carré-du-champ analogues; the full static Hessian cross-trace expression and its chaos implication are recorded here as a companion.

Use real orthonormal basis E_a of N×N Hermitian Hilbert–Schmidt space. H coordinates are independent real Gaussians of variance σ²=t/N. Let p_m(H)=Tr V^m, m≥1, and a_q=||projection onto total Hermite chaos degree q of p_m||²_{L²(G)} (complex values allowed). Standard Gaussian orthogonality and derivative lowering yield exactly Σ_{q≥1}q a_q=σ² E||Dp_m||² and Σ_{q≥2}q(q−1)a_q=σ⁴ E||D²p_m||², derivative norms summing absolute squared components over all real basis directions. These identities can be checked termwise on finite Hermite polynomial expansions; the bounded smooth trace function has all first/second derivatives bounded at fixed N,m by Duhamel and dimensional constants, so Gaussian Sobolev approximation/closure yields the identities. Variance equals Σ_{q≥1}a_q.

Define L_H(E)=∫_0^1 e^{iuH} E e^{-iuH} du, a Hilbert–Schmidt contraction and preserving Hermitian space. Duhamel gives dV[E]=i L_H(E)V, hence

 dp_m[E]=im Tr(L_H(E)V^m),
 ||Dp_m||²=m²||L_H^*(V^m)||HS².

The second equality uses the complete real Hermitian basis also as complex-orthonormal basis of all complex matrices; the trace pairing with non-Hermitian V^m is interpreted via standard Hilbert–Schmidt completeness and absolute squares. Every matrix e^{-iuH} V^m e^{iuH} has HS norm √N. The squared norm of its average equals N minus half the mean pairwise squared HS distance. Each distance ≤2√N |u-v| ||H|| by differentiating conjugation. Thus

 m²N(1−C||H||²)≤||Dp_m||²≤m²N.

Gaussian net/reflection at a single time gives E||H||²≤Ct uniformly N. Consequently for t→0,

 tm²(1−Ct)≤Σ q a_q≤ tm²,
 Var_G p_m≤tm².

At m≤BN and t=4π²s/N this implies the uniform pair-energy contribution of Gaussian fluctuations is at most

 (4π²s/N³)Σ_{m≤BN} w(m/N) m² → 4π²s∫_0^B w(u)u²du

for fixed continuous nonnegative compact w. The identity E|p_m|²=|Ep_m|²+Var p_m and this bound apply also after bounded independent time mixtures. Therefore all possible divergence of canonical Gaussian energy resides in its mean-trace energy; stochastic perturbation creates at most an O(s) bounded contribution at fixed s. The earlier variance-corrected Gaussian transfer relates this exact static decomposition to circular heat up to o(1) canonical error; for plain Gaussian bounded smooth/uniform time mixtures use the established native or universal positive-band comparison.

For the Hessian, differentiating dp in another direction F gives

 D²p_m[E,F]= i m Tr((dL_H[F])(E)V^m) − m Σ_{j=0}^{m−1}Tr(L_H(E)V^j L_H(F)V^{m−j}).

The first term's bilinear tensor HS norm is ≤C mN. Indeed differentiating e^{iuH}E e^{-iuH} gives i[∫_0^u e^{ivH}Fe^{-ivH}dv, e^{iuH}Ee^{-iuH}]; each trace of product of two independently conjugated basis directions and the unitary V^m has tensor squared HS norm N² by completeness. Conjugations are orthogonal transformations on the real basis and preserve this tensor norm. Integrating the triangular domain and taking both commutator terms gives the bound.

For the second term define unrotated complex bilinear tensors K_j(E,F)=Tr(E V^j F V^{m−j}). Exact two-basis completeness gives

 ⟨K_j,K_k⟩HS=|Tr V^{j−k}|².

For clarity, sum over E first to get Tr(V^j F V^{m−j} V^{−(m−k)} F V^{−k}); cyclically move V^{-k}, then sum over F using Σ_a E_a X E_a=Tr(X)I. This gives Tr V^{j−k} Tr V^{k−j}. Since L_H⊗L_H is a contraction on bilinear-tensor HS space, the second Hessian term has squared norm at most

 m² Σ_{j,k=0}^{m−1}|Tr V^{j−k}|²
 =m²[mN²+2Σ_{d=1}^{m−1}(m−d)|Tr V^d|²].

Combining the two terms by (a+b)^2≤2a²+2b² yields

 Σ q(q−1)a_q ≤ C(t/N)^2 m² [mN²+2Σ_{d=1}^{m−1}(m−d) E|p_d|²+N²]
 ≤ C t² m³(1+E V_{≤m}),

 V_{≤m}=N^-2 Σ_{1≤d≤m}|p_d|² (unweighted, nonnegative). Use Cauchy–Schwarz on the nonnegative chaos masses: (Σ q a_q)^2≤(Σ a_q)(Σ q² a_q). With the previous bounds, for t sufficiently small,

 tm² (1−Ct)^2/[1+Ctm(1+E V_{≤m})] ≤ Var_G p_m ≤ tm².

This makes precise the lower-frequency obstruction in trying to turn the first chaos-degree budget into a universal noise-created ramp: the second chaos-degree moment involves the entire unweighted prefix up to m, including d/N→0. The separately established positive-band mixed-time energy bound does not bound that prefix, even with native short log-clock envelope; macroscopic discrepancy alone gives only O(N/log N). No stronger native prefix estimate or any dominant mean-trace cancellation is inferred.
