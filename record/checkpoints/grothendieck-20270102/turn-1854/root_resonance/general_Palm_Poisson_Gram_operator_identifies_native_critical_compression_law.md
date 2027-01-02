# Palm Poisson Gram operator for the conditional critical spectral compression law

**Identification companion to the actual native graph-moment theorem 44c46057.** It identifies the entire limiting probability law there with the expected rooted spectral measure of a positive Poisson Gram operator. This is a random *operator representation of a limit already derived from the fixed deterministic map and one origin*, not a random replacement of that map. Closely related unmarked Euclidean random matrix graph moments are classical (Charles Bordenave, *Eigenvalues of Euclidean Random Matrices*, arXiv:math/0606624v2, Theorem 2 and printed Eq. (22), https://arxiv.org/pdf/math/0606624). The mathematical point here is the precise native resonance correspondence, infinite positive operator with a canonical rooted construction, and its marked size-biased soft-aperture extension. No priority claim about random Euclidean matrix moments or Poisson processes is made.

Use g≥0 smooth compactly supported, nonzero, and λ∈(0,∞) as in 44c46057. For hard aperture take μ=δ_1. More generally let μ be a probability on (0,1] with moments ∫t^{ell−1} μ(dt)=τ_ell (ell≥1). Set the possibly infinite intensity mark measure ν(dt)=t^-1 μ(dt); ∫t ν=1, ∫t^ell ν=τ_ell. For the actual soft profile the size-biased law is the pushforward of a^-1 g_N(x) dx under g_N(x), up to a vanishing mean-normalization correction. Its supported main radial core has area O(a) with negligible normalized mass outside the core by the same thin-margin profile inputs of 44c46057. Consequently any subsequential size-biased weak limit has μ([0,ε])≤C ε and no atom at zero by the compact-core bound. Its moments τ_ell determine μ uniquely on [0,1]. This justifies the marked construction for that profile whenever the stated core/tail profile condition is retained; the hard case needs none of these additional observations. No representation is asserted here for an arbitrary profile sequence with a nonzero mass of size-biased weights escaping to zero.

Take a Poisson random measure Π on R×(0,1] of intensity dx ν(dt) and add a distinguished independent point (0,T_0), T_0 of law μ. Points are labeled distinctly, including the root, and spatial coincidences have probability zero. The intensity can be infinite near zero marks, but the weighted count Σ_{x∈I} t_x is finite a.s. on every bounded interval I. Define
```
 W_λ(u)=λ(2π)^−1 ghat(λu),        ghat(v)=∫g(y)e^(−ivy)dy,
 K_{xy}=√(t_x t_y) W_λ(x−y),      x,y∈Π∪{0}.
```
Then there is a canonical positive self-adjoint operator K from the closed Gram form below, δ_0 has all finite power moments, and its mean rooted spectral measure
```
 μ_{λ,g,τ}(B)=E <δ_0,1_B(K)δ_0>
```
has precisely the moments of (2) in 44c46057. It is determinate; indeed it has an exponential moment in a neighborhood of the origin on the positive half-line. Thus the actual native conditional spectral probability measure of 44c46057 converges to μ_{λ,g,τ}, under the analytic hypotheses checked there. This is the weighted local spectrum of the *opposite mesoscopic physical compression* at s/a→λ, not the microscopic eigenphase process of U_N, and gives no conclusion of Sine₂, J₂ or majority-reflection stationarity.

## 1. Canonical positive operator on the marked Palm process

The positive kernel is a Gram kernel:
```
 W_λ(x−y)=(2π)^−1∫ g(ξ/λ) e^{−i(x−y)ξ}dξ.
```
On the dense finitely supported sequences in ℓ²(Π∪{0}) set
```
 A f(ξ)= (2π)^−1/2 √{g(ξ/λ)} Σ_x √t_x f_x e^{i x ξ}.
```
Then matrix elements of A* A are K_xy in the stated sign convention. A is closable. Indeed if h(ξ)=√{g(ξ/λ)} ψ(ξ) for smooth compactly supported ψ, the adjoint's formal coordinates are √t_x times the Fourier transform of the smooth compactly supported product g(ξ/λ)ψ(ξ), hence absolutely rapidly decaying in |x| up to the factor √t_x. Such sequences are square summable almost surely. To justify this even for infinite ν, write W_j=Σ_{x∈[j,j+1)} t_x. By Campbell integration E W_j=1, and Markov plus Borel--Cantelli gives W_j≤C_Π(1+|j|)^2 a.s. (include the one extra root). The displayed h belong to Dom A*, and they are dense in L² on {g(ξ/λ)>0}: approximate first where g≥ε and then smoothly approximate the divided functions. On the complement of that set the adjoint is identically zero. This proves dense adjoint domain and closability. Take K=bar A* bar A, the self-adjoint positive operator of the closed Gram form.

To check all rooted powers without assuming a bounded row-sum supremum, use sequences f_x=√t_x u_x where u_x is rapidly decreasing in |x|. Finite truncations converge both in ℓ² and under A, by the polynomial local weighted count and the rapid bound. Formal Kf has coordinates
```
 √t_x Σ_y t_y W_λ(x−y)u_y .
```
The sum is absolutely convergent and the coefficient after √t_x is again rapidly decreasing: split region |y|≥|x|/2, using rapid u with the polynomial count, and complement, using Schwartz W with |x−y|≥|x|/2; bound any desired power by picking larger exponents. This sequence is square summable by the same polynomial count. Pairing against finitely supported test f in the definition of A* now proves A f∈Dom bar A*, so K acts exactly as this kernel on the rapidly decreasing weighted sequences and preserves them. δ_0 has this form (T_0>0 almost surely). Thus δ_0∈Dom K^p for all fixed p and its matrix-element moments are the absolutely convergent sums over paths. This argument also fixes the operator domain: no unique extension claim about an unrelated symmetric infinite matrix is needed.

## 2. Exact equality-partition moment expansion with size-biased root

For k≥1 and x_0=x_k=0, expand
```
 <δ_0,K^k δ_0>= Σ_{x_1,...,x_{k−1}}
                    ∏_{j=1}^k [√(t_{x_{j−1}}t_{x_j}) W_λ(x_j−x_{j−1})].
```
The sign of all differences may be inverted consistently; since W_λ(−u)=conj W_λ(u), the diagonal moment is real. Group the k+1 labeled occurrences into equality partitions π with endpoints identified. If r is the number of blocks, there are r−1 distinct nonroot Poisson atoms. For a nonroot block v, each internal occurrence contributes its t once, yielding ∫ t^{|v|} ν(dt)=τ_|v| under the factorial moment measure. For the root block the two endpoints count as one cyclic occurrence, so its t power is |v_0|−1; under the root law μ the expectation is also τ_|v_0|. This is the reason for **size biasing the distinguished soft mark**; using the unweighted mark intensity at the root would be incorrect.

The factorial moment formula for the Poisson random measure (Campbell--Mecke for distinct atoms, including the sigma-finite case by positive monotone exhaustion) integrates the r−1 nonroot coordinates against dx and the marks as above. The absolute integrals are finite: choose a spanning tree of the connected path-quotient graph, integrate its r−1 edge factors by ||W_λ||_1 and bound the other k−r+1 factors by ||W_λ||∞. Mark powers are at most one after integration; the finite sum over equality partitions is therefore absolutely integrable. This also justifies taking expectation of the infinite path sum, by applying the same estimate to absolute values. Finally rescale each nonroot coordinate y=λx. The k kernel prefactors produce λ^k and the r−1 integrations λ^{−r+1}. We obtain
```
 E<δ_0,K^k δ_0>
  = Σ_{π: v_0=v_k} λ^{k−r+1}(∏_v τ_|v|) (2π)^−k
       ∫ ∏_{j=1}^k ghat(y_{v_j}−y_{v_{j−1}}) ∏_{v≠v0}dy_v,
```
which is exactly 44c46057's native limiting moment. For the hard case the root mark and all other marks are identically one. This is the explicit Poisson Palm realization, not a hypothesis that actual quantum states themselves are Poisson.

## 3. Determinacy, positive extra crossing and exact uniqueness

Each absolute graph contribution is bounded by C^k with C depending only on λ and g (tree L¹ and remaining sup factors), including marks. After endpoints are identified, the number of possible equality partitions is the Bell number B_k≤k^k≤e^k k! (k≥1). Thus the nonnegative moments obey m_k≤(e C)^k k!, and by monotone series summation the mean rooted spectral law has ∫e^{t y}dμ_{λ,g,τ}(y)<∞ for sufficiently small t>0. In particular it satisfies Carleman, so the positive limiting native law with these moments is precisely this probability measure.

For hard aperture write κ_j=λ/(2π)∫g^j. The same partition expansion gives m1=κ1, m2=κ1²+κ2, m3=κ1³+3κ1κ2+κ3. At k=4 the only alternating two-block crossing has path kernel product |W_λ(x)|^4, so
```
 m4=κ1⁴+6κ1²κ2+2κ2²+4κ1κ3+κ4
          +∫|W_λ(x)|⁴ dx.
```
The last term equals λ³(2π)^−4∫|ghat(y)|⁴dy>0. Thus the compound free Poisson law with cumulants κ_j misses an exact term; the correct law is a positive Euclidean Poisson kernel operator. This is not a statement that all possible free distributions are forbidden by these moments, but it excludes the proposed independent-free-subspace law with these cumulants.

The native theorem 44c46057 is the input that identifies its deterministic origin-averaged microscopic weighted spectral measures with the above graph moments. This companion supplies an explicit random spectral measure and normalization, and gives it a domain/moment construction with no random perturbation of U. In particular it has no information about the nonlinear Herglotz functional of the original microscopic eigenphases needed to kill the actual opposite-strip majority-reflection generator. The latter is the separate central open problem.
