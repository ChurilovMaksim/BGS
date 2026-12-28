# General two-basis additive networks: unconditional raw deletion across different native Heisenberg clocks

**Companion to the fourth-wave actual equal-sum theorem and the general paired finite-abelian network phase theorem.** This is an actual marked signed W6 estimate. It extends the equal-sum stars to a class of connected additive networks, using exact matrix composition and period locking, without extra classical/quantum statistical hypotheses. It is not a classification of all diagrams of a factorial trace sum.

Let \(C\) be a fixed integer matrix of size \(r\times s\), with no zero column and with two disjoint sets \(B_1,B_2\) of r columns each whose \(r\times r\) minors have determinant \(+1\) or \(-1\). Thus \(s\ge2r\). Fix the literal odd \(N=41^n\) map and a compact native clock band \(a_0N\le m\le b_0N\), \(b_0\le5\). For each slot \(v=1,\ldots,s\), let \(m_v\) independently range over this band and let \(f_v\) be the actual W6 rooted amplitude \(b_{m_v}\) or its complex conjugate (negative signed clock), full or genuine primitive-only restriction separately on each slot. Set \(G=G_M\) for \(M=\operatorname{lcm}_v m_v\), and extend each \(f_v\) by zero from \(G_{m_v}\) to G. Let \(\eta=\eta(N,\mathbf m)\in G^r\) be any offset vector:
\[
 A_{C,\eta}(\mathbf m)=\sum_{\substack{x_v\in G_{m_v}\\ Cx=\eta}}
                              \prod_{v=1}^s f_v(x_v).
\]
Root coincidences are included in this specified raw sector. The actual inputs are exactly (I) and (III) of the equal-sum theorem: full-character cap N (or N+C for primitive restriction), bounded root energy L², and pointwise true rooted pressure modulus upper bound with \(\kappa=3\cdot10^{10}\tau\).

**Theorem.** Uniformly for every choice of offsets and signs,
\[
 N^{-s}\sum_{\mathbf m\in[a_0N,b_0N]^s\cap\mathbb Z^s}
             |A_{C,\eta(N,\mathbf m)}(\mathbf m)|
 \le O(N^{\lfloor s/2\rfloor-2r})+O(N^{s-2r}e^{-cN}).          \tag{1}
\]
In particular this marked block has vanishing raw normalized contribution whenever \(\lfloor s/2\rfloor<2r\). In the \(s\)-point factorial trace bridge, bounded Fourier weights, a restriction to zero-sum signed times and the common unit trace scalars preserve this bound, for the singleton partition with every clock in the indicated band. As before no assertion automatically replaces the unselected full product by this subset. A disjoint union of \(K_N\) prescribed offset vectors per tuple has at most \(K_N\) times the right side; e.g. if \(K_N=o(N^{2r-\lfloor s/2\rfloor})\), the same vanishing conclusion holds.

### Proof

Fourier inversion of \(Cx=\eta\) uses normalized uniform \(\gamma\in\widehat G^r\) and a single unimodular offset character. Its product integrand is \(\prod_v\widehat f_v((C^T\gamma)_v|_{G_{m_v}})\). Each basis map \(\gamma\mapsto((C^T\gamma)_v)_{v\in B_\nu}\) is an automorphism of \(\widehat G^r\) by its unimodular integer inverse. Hence the squared normalized L² norm of the product on that basis is exactly the product of \(\|f_v\|_2^2\): the basis coordinates are independent uniform characters before their subgroup restrictions, which themselves remain uniform. Apply Cauchy–Schwarz once to the two disjoint basis products and the supremum bound to the remaining slots. This is the same exact finite two-basis identity as the companion general network phase theorem, now simultaneously for heterogeneous actual subgroup amplitudes and arbitrary affine offsets. It gives the raw cap
\[
 |A_{C,\eta}(\mathbf m)|\le C_{C}(N+C)^{s-2r}.                 \tag{2}
\]
It also shows that if *any one* slot's f has both absolute transform sup and root L² norm at most \(\epsilon_*\), the bound improves to \(C_C(N+C)^{s-2r}\epsilon_*\). This remains true if that slot lies in either basis (use its L² bound) and does not require the two bases to avoid it. This last distinction matters for graphs with bridges and for small-degree networks.

Construct the clock graph with edge \(u,v\) if \(\gcd(m_u,m_v)\ge\delta N\), for \(\delta=a_0(H-\kappa)/(4H(s-1))\), when \(s\ge2\). Suppose slot v is isolated. Since column v is nonzero, some row of C has coefficient \(c_v\ne0\) on x_v. Multiply that exact row equality by the integer toral endomorphism \(B_v=\prod_{u\ne v}(L^{m_u}-I)\); every other variable is annihilated, so \(c_v B_v x_v=B_v\eta_{\rm row}\). The monic integer Bezout polynomial identity used in the equal-sum proof, on \(G_{m_v}\), gives
\[
 c_v B'_v x_v=\left(\prod_{u\ne v}Q_{vu}(L)\right)B_v\eta_{\rm row},
 \qquad B'_v=\prod_{u\ne v}(L^{\gcd(m_u,m_v)}-I).
\]
Both sides are toral classes and all endomorphisms are integer matrices. The right side is fixed. Any nonempty fibre of \(c_v B'_v\) has at most
\[
 |\det(c_v B'_v)|=|c_v|^2\prod_{u\ne v}D_{\gcd(m_u,m_v)}
       \le C_C e^{H(s-1)\delta N}
\]
points (ambient torus is two-dimensional). No assumption that the coefficient \(c_v\) is invertible modulo \(G\) is needed; its integer absolute square is the explicit finite factor here. Intersect with the actual slot's root group/primitive support. Restrict its amplitude to the resulting fibre, which leaves the score unchanged. Exact root pressure modulus now bounds its L¹, and hence both its root L² and absolute transform sup, by \(C_C e^{-a_0(H-\kappa)N/4}\). Substitute in the two-basis bound, whether or not that slot belongs to a basis. All \(O(N^s)\) isolated-period tuples give the stated exponential error after normalization.

Otherwise every connected component of the clock graph contains at least two slots. Each large-gcd edge constrains its two clock periods to a ratio of positive integers at most \(b_0/\delta\), a fixed finite set. For fixed spanning trees and edge ratios, one free clock per component determines every period; there are at most \(\lfloor s/2\rfloor\) components. Hence there are \(O_C(N^{\lfloor s/2\rfloor})\) locked tuples, allowing repetitions. Insert (2) and normalize by \(N^s\), proving (1).

### A concrete large class of higher-order additive diagrams

Take any connected loopless undirected multigraph with v vertices and e edges. Orient the edges arbitrarily and delete one redundant row from its signed incidence matrix. Give each edge **two** root slots, with opposite copies of its column. There are \(r=v-1\) constraints and \(s=2e\) slots. Any spanning tree yields two disjoint unimodular bases (take the positive and negative copies of each tree edge, successively remove leaves to see determinant \(\pm1\)). Every column is nonzero because no edge is a self-loop. The constraints are exact conservation of the additive toral root label at each vertex; offsets may be admitted in the retained rows. Different edges or copies may have completely unrelated macroscopic periods and either sign of W6 amplitude.

Thus the normalized raw marked block, after actual signed root summation at each clock tuple, has order
\[
                 O(N^{\,e-2(v-1)})+O(N^{2e-2(v-1)}e^{-cN}).     \tag{3}
\]
For every fixed tree this is \(O(N^{-(v-1)})\), for every fixed cycle of length \(v\ge3\) it is \(O(N^{2-v})\), and for every paired connected sparse multigraph with \(e<2(v-1)\) it vanishes. Graphs with bridges are allowed in this raw result; they are not automatically allowed in the distinct normalized phase theorem, which for nonzero charge detection requires the suitable deleted-column bases. If a graph has self-loops, a loop slot has no constraint in C, so arithmetic isolation offers no improvement on that slot and (1) is not claimed there. At the threshold \(e=2(v-1)\) or denser networks this argument does not give vanishing. No geometric approximation turns an arbitrary semiclassical encounter diagram into one of these exact additive constraints; that classification and treatment of the rest of the full signed sums remain open.

All inputs beyond elementary algebra are already-invoked literal root bounds and fixed-set counts, and the finite-group Fourier measure normalizations explicitly stated in the equal-sum and paired network notes. No rephasing, phase stochastic independence, growing-degree uniformity, nor full BGS result is being asserted.

