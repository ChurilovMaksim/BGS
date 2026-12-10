# A uniform mesoscopic joint and individual local density law for the literal parametric spectrum

**BGS-TRACE-426 (scoped).**

Use the [physical Cauchy line shape and individual-state variance](physical_parametric_eigenstate_line_shape.md). This note sharpens weak convergence to local densities on *shrinking* angular bins. Put q=s²=(Nδ)²→0 and T=⌊c log N⌋ with qT→∞. All angles, center differences and bin lengths are in **radians**. Write a=v/2 for the actual Green–Kubo half-width, C_a(y)=a/[π(y²+a²)] and
```
 K_q(x)= (1/(2π)) sinh(aq)/(cosh(aq)−cos x),    ∫_(−π,π] K_q=1.
```
All differences of angles are taken modulo 2π. All absolute errors below are uniform including far into the tails; none is a relative tail estimate.

**A true sharp-projection density matrix element.** For any lower length b_N with b_N T→∞,
```
 sup_{arcs A,B: |A|,|B|≥b_N}  [q/(|A||B|)]
 |tr(P_A(U)P_B(V)) − (1/(2π))∫_A ∫_B K_q(φ−θ) dφ dθ| → 0.          (1)
```
In particular if widths w_N,l_N=o(q), w_N T,l_N T→∞, their physical center locations α,β may be arbitrary and
```
 sup_{α,β}| [2π q/(w_N l_N)] tr(P_{A_α}(U)P_{B_β}(V))
                   − C_a(Arg exp(i(β−α))/q)| → 0.                   (2)
```
The scale here can approach the logarithmic resolution from above, still mesoscopic; the natural linewidth q is larger.

**Individual local densities.** Let l=l_N satisfy √(q/T)≪l≪q. For each row j define its *angular*, not previously rescaled, mass in a translated bin
```
 m_j(x,l)=Σ_k p_{jk} 1_{[x−l/2,x+l/2]}(Δ_{jk} mod 2π).
```
For each phase arc A about an arbitrary location with |A|≥b_N,
```
 sup_A [1/#A_U] Σ_{j:θ_j∈A} sup_{−π≤x≤π}
        | (q/l) m_j(x,l) − C_a(x/q)| → 0.                          (3)
```
The same holds for columns conditioned on a V arc, using the same signed shift φ_k−θ_j. The supremum over *all displacement centers is inside the individual-state average*. Thus for a relative density-one collection of physical states their whole binned line shape follows the calibrated kernel at the stated shrinking resolution. This does not resolve any chosen eigenvector, arbitrarily narrow bins, or original spacing-scale universality. Endpoints of the bins can be assigned either way by the same sandwiches.

## Fourier comparison on the physical diagonal

The positive joint probability π_N=(1/N)Σ p_{jk} δ_{(θ_j,φ_k)} has integral Fourier moments tr(U^n V^m)=tr(U^(n+m) W_m) for arbitrary integers n,m. For |n|,|m|≤T and n+m≠0, the moment is O(N^(-η)) by the inserted logarithmic estimate and the smooth relative echo, with c reduced to allow drift up to 2T. For m<0, cyclicity and conjugation reduce the bound to the opposite signed frequencies; no large time Egorov is used. On n=−m the exact coefficient is ρ_m. Let ℓ_m=∫exp(is b_m) for m≥1 and set ℓ_{−m}=conjugate ℓ_m, ℓ₀=1. The physical commutator/coupling and the signed two-sided transfer give
```
 sup_{|m|≤T}|ρ_m−ℓ_m|=O(N^(-η)),   |ℓ_m|≤C exp(−cq|m|),
 q Σ_{|m|≤T} |ℓ_m−exp(−a q |m|)| → 0.                            (4)
```
For the last statement, for every fixed u≠0 take m=⌊|u|/q⌋. Then the actual scalar CLT implies ℓ_m→exp(−a|u|); the sign of s is harmless for a centered Gaussian. View the q-weighted sum as an integral of step functions on this mesh and use the exponential domination, qT→∞, and dominated convergence. This gives summable control over the entire resolved frequency band, not just pointwise characteristic convergence.

The comparison probability π_q has joint density (2π)⁻¹ K_q(φ−θ); its only nonzero Fourier moments occur on n=−m, where they equal exp(−a q |m|). For any pair of nonnegative trigonometric polynomials f,g of degree at most T, let f₀,g₀ be their circular means. Each Fourier coefficient is bounded by the respective mean. Counting at most (2T+1)² off-diagonal terms and using (4) on the diagonal yields
```
 |π_N(f⊗g)−π_q(f⊗g)| ≤ (o(1)/q) f₀ g₀ ,
```
uniformly in the two polynomials. To treat sharp arcs use Selberg p_A⁺≥1_A≥p_A⁻ as in the main line-shape proof, means |A|/(2π)+O(1/T), with p_A⁺ and e_A=p_A⁺−p_A⁻ nonnegative, mean e_A=O(1/T). The product excess p_A⁺p_B⁺−1_A1_B lies between zero and e_A p_B⁺+p_A⁺ e_B. Its comparison integral is at most C q⁻¹[(|B|+1/T)/T+(|A|+1/T)/T], since K_q≤C/q; the same bound, up to o(1) constants, applies to the positive polynomial error envelope under π_N. Divide by |A||B|/q to obtain (1). The periodized Cauchy identity
```
 q K_q(x)=Σ_{k∈ℤ} C_a((x+2πk)/q)=C_a(x/q)+O(q²)                  (|x|≤π)
```
follows by matching Fourier coefficients (the nonzero-period tail converges absolutely and uniformly). Its periodic rescaling has bounded derivative in x/q, using the similarly summable derivative tails. Averaging over w,l=o(q) in (1) gives (2), even at a circular seam.

## A uniform individual-state shrinking-bin sandwich

Choose an integer frequency cutoff D with 1/l≪D≪√(T/q); then D≤T, Dq→∞ and such a choice exists precisely under the stated sufficient strict separations. For fixed l let h_x⁺,h_x⁻ be degree-D Selberg upper/lower polynomials obtained by translating the same centered bin. Their coefficient magnitudes do not depend on x and are ≤C(l+1/D)=O(l): for the minorant use h⁻=h⁺−(h⁺−h⁻), the difference being nonnegative of mean O(1/D).

For either family's eigenstates uniformly restricted to the permitted phase arc, (7),(10) of the physical line-shape proof give average absolute error C[(qT)^(-1/2)+N^(-η)] between the individual dth Fourier coefficient and ℓ_d, 0<|d|≤D. For the zero coefficient there is no error. Consequently the average over the arc of the **supremum in x** of the discrepancy in the translated h_x^± expectations costs at most C l D[(qT)^(-1/2)+N^(-η)], by summing absolute coefficient errors before taking translations. Replacing ℓ_d by exp(−aq|d|) in these same polynomials costs o(l/q) by (4). Against K_q the error of either Selberg polynomial for the desired interval is ≤C/(qD), since its positive envelope has ordinary mean O(1/D) and K_q≤C/q. These upper and lower bounds apply simultaneously to each row and all translations. After multiplication by q/l the respective errors are O(qD/√(qT)), o(1), and O(1/(Dl)), all vanishing. Finally the average of q K_q over a bin of width l=o(q) is uniformly C_a(x/q)+o(1). This proves (3) and its reverse-column counterpart, without assuming independent eigenstates or simultaneously diagonalizing U,V.
