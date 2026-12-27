# Actual static signed pair deletion under microscopically energy-tight label permutations

**Registry:** BGS-TRACE-1924. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective companion to the actual static exterior uniform same-label pair gap.** The same gap extends to label permutations whose generator-energy displacements are tight on the microscopic scale. In particular any fixed cyclic shift of increasingly ordered generator eigenlabels, or uniformly bounded family of such shifts, is allowed. These are genuine nonidentity matches of the full signed static label records. The proof uses the actual Hamiltonian regular singleton and a quantitative small-time contradiction without requiring exact same-energy invariance. No assertion is made for arbitrary orientation-reversing label swaps or the complete unmarked static trace.

## 1. Uniform microscopic displacement condition and pair norm gap

Use the literal native odd-dimensional map, exact generator eigenbasis \(e_i\) with real energies \(E_i\) (multiplicities allowed), actual U, generator transition \(P_{ij}=|U_{ij}|^2\), and maintained actual inputs TRACE1363/1366/1452: P doubly stochastic, singular norm ≤ρ<1 on its constant complement, max entry p_N→0 by an inverse power. Let \(\mathscr S_N\) be any nonempty family of deterministic permutations of the N generator labels with the following **uniform empirical tightness**:
\[
 \lim_{R\to\infty}\limsup_{N\to\infty}\sup_{\sigma\in\mathscr S_N}
          \frac1N\#\{i:N|E_{\sigma(i)}-E_i|>R\}=0.             \tag{1}
\]
All dimensions here are the actual large odd dimensions. Then the graph-match operator
\[
               (T_\sigma)_{ij}=U_{ij}U_{\sigma(i),\sigma(j)}
\]
satisfies, uniformly over this family for all sufficiently large N,
\[
                   \boxed{\quad\|T_\sigma^2\|\le\rho_*<1.\quad}       \tag{2}
\]
The constant depends on the literal map and tightness profile in (1), not on N or on individual permutations. In particular same-label σ=id recovers the prior uniform pair gap. Increasingly order the energies (deterministic ties), and take σ_h cyclic index shift by any bounded integer h. Then \(\sum_i|E_{\sigma_h(i)}-E_i|\le 2|h|(\max E-\min E)\) by telescoping the adjacent sorted gaps and the wrap costs, so \(\frac1N\sum_i N|\Delta E_i|=O(1)\). Uniform bounded range of A_N gives (1) by Markov. More generally (1) is stable under uniformly tight finite products, inverses, and relative permutations: for example \(E_{\sigma'\sigma^{-1}(i)}-E_i\) at i=σ(j) is the difference of the two displacement terms \(E_{\sigma'(j)}-E_j\) and \(E_{\sigma(j)}-E_j\); empirical reindexing does not change the tail bound.

**Near norm preservation still forces uniform energy marginals.** Let \(\Pi_\sigma\) project onto the graph span of \(e_i\otimes e_{\sigma(i)}\). Then Tσ is the compression of \(W=U\otimes U\) to that graph under its natural orthonormal basis. Entrywise
\[
     |T_{\sigma,ij}|\le \tfrac12(P_{ij}+P_{\sigma(i),\sigma(j)})
                         =:\widetilde P_{\sigma,ij}.
\]
The averaging matrix is doubly stochastic, has the same constant vector and centered singular norm at most ρ (permute P then take the average). In particular Tσ is a contraction. Suppose on a contrary sequence σ in the family, unit x gives ||Tσ²x||→1. Put x_j=Tσ^j x for j=0,1,2. Their norms tend to one. For each of j=0,1, near norm preservation and the absolute-vector domination force the centered part of |x_j| to tend to zero by the same strict positive singular gap argument as the same-label theorem. Their nonnegative mean component tends to one, so |x_j|→e=N^-1/2 1 in ℓ². This also holds for j=2: 0≤|x_2|≤\(\widetilde P_\sigma\)|x_1|→e, and both norms tend to one, whence their difference tends to zero by \(\|b-a\|_2^2\le\|b\|_2^2-\|a\|_2^2\) for 0≤a≤b coordinatewise. Therefore
\[
                 \sum_i\big||x_{j,i}|^2-1/N\big|\to0
                          \qquad(j=0,1,2).                   \tag{3}
\]
For v=Σ_i x_i e_i⊗e_{σ(i)}, both one-copy densities tend in trace norm to I/N by (3), independently of σ (second merely permutes the entries). Exact two projection losses also give W^j v within o(1) of its compressed graph state x_j for j=0,1,2.

Let \(\tilde\mu\) be a subsequential positive semiclassical measure of these unit vectors v. As in the same-label theorem, ordinary smooth Weyl testing and fixed-symbol square-root positivity produce a probability, both marginals normalized area. Let \(B=A_N\otimes I-I\otimes A_N\), whose eigenvalue on the graph label i is Δ_i=E_i−E_{σ(i)}. Its norm is uniformly bounded because g is fixed. Assumption (1) implies \(N^{-1}\sum_i |\Delta_i|^2\to0\): first restrict to N|Δ_i|≤R, where square≤R²/N², and bound the complement with the fixed energy range, then R→∞. Using (3) and graph closeness gives \(\|B W^jv\|\to0\) for j=0,1,2. Fixed-time native Egorov thus forces, just as previously,
\[
 \operatorname{supp}\tilde\mu\subset
       \{(z,z'):\ g(F^jz)=g(F^jz')\ (j=0,1,2)\}.              \tag{4}
\]
Use the actual TRACE1095 orientation, or replace U by U* and Tσ by Tσ* (identical norm powers) for the consistently reversed Egorov signs. No exact equality of individual permuted energies is assumed.

**Tiny fixed opposite-time flow displacement is incompatible with the local diagonal mass.** Let z* be the exact unique global maximum of g with regular two-delay Jacobian for dates1,2 (TRACE1095). Choose V as in the same-label proof: over first-leg V the support of (4) is the diagonal, by uniqueness of the maximum and local injectivity of the delay map. Choose a compact positive-area small rectangle W0 in V where the Hamiltonian vector field is nonzero and bounded away from zero. For every sufficiently small fixed s≠0, the opposite kick flow \(\Psi_s=(\Phi_g^s,\Phi_g^{-s})\) maps the diagonal over W0 to a compact set lying over V and off the diagonal (uniform local expansion 2sX_g+O(s²)). It is disjoint from the closed set (4). Thus there is a smooth bump \(0\le a_s\le1\) equal to one on this compact image and zero on (4). It follows that
\[
         \int a_s\,d\tilde\mu=0,\qquad
         \int a_s\circ\Psi_s\,d\tilde\mu\ge \operatorname{area}(W_0)>0.
                                                                    \tag{5}
\]
This positive lower bound is independent of the chosen sufficiently small nonzero s; the test itself may depend on s but is fixed before the semiclassical limit.

In the original same-label proof the state v was exactly invariant under exp(iNsB). Here its displacement is still uniformly small at sufficiently small fixed s. Since B diagonal on its initial graph,
\[
 \|(e^{iNsB}-I)v\|^2
  =\sum_i|x_i|^2|e^{iNs\Delta_i}-1|^2
  \le s^2R^2+4\sum_{N|\Delta_i|>R}|x_i|^2.
\]
By (3), take limsup_N, then choose R large by (1) and s small nonzero so this limsup norm is less than area(W0)/4. Fixed-time Egorov for this opposite Hamiltonian kick gives
\[
 \left|\int a_s\circ\Psi_s\,d\tilde\mu-\int a_s\,d\tilde\mu\right|
           \le 2\limsup_N\|(e^{iNsB}-I)v\| <\operatorname{area}(W_0)/2.
\]
A harmless time/sign convention multiplier in Ψ_s is absorbed by the same small-time choice. In the estimate the quantization of each fixed smooth a_s has operator norm ≤1+o(1) by the ordinary fixed-symbol product estimate and positive square-root approximation (or the maintained torus Calderón–Vaillancourt plus sharpened fixed-symbol norm). Indeed apply the square-root argument to (1+ε)^2−|a_s|² and let ε↓0. Thus the bound does not require derivatives uniform as s→0; choose a single small s first, then take N→∞. This contradicts (5), proving (2) by compactness, uniformly in the family. We have not asserted exact opposite-flow invariance under approximate energy matching; the uniform microscopic tightness and the positive-area separation are precisely the replacement.

## 2. Transfer to actual static exterior nonidentity matches

Use the actual static exterior S0 of TRACE1450 in the generator ordered-pair labels p=(i,j), i≠j, and the same-label predecessor proof. A generator permutation σ gives a bijection Π(p)=(σ(i),σ(j)) of exterior labels. Define the complex matched product matrix
\[
           H_{\sigma,pq}=S_{0,pq}S_{0,\Pi(p)\Pi(q)}.
\]
This is the graph compression of S0⊗S0 on span\(e_p\otimes e_{\Pi(p)}\). Its entry absolute values are bounded by the average of the two permuted doubly stochastic |S0|² matrices, so it is a contraction. The exterior adjoint bare block D has entries \(U_{ik}\overline{U_{jl}}\). Its corresponding matched product is exactly the offdiagonal ordered-pair compression of \(T_\sigma\otimes\overline{T_\sigma}\). From (2) uniform two-step contraction transfers to this offdiagonal compression as in the previous same-label proof. The actual row/column ℓ² correction of TRACE1452, uniform even for arbitrary fixed label permutations, gives
\[
 \begin{aligned}\sum_q&|S_{0,pq}S_{0,\Pi(p)\Pi(q)}-D_{pq}D_{\Pi(p)\Pi(q)}|\\
 &\le\|(S_0-D)_{p,\cdot}\|_2\|S_{0,\Pi(p),\cdot}\|_2\\
 &\quad+\|D_{p,\cdot}\|_2\|(S_0-D)_{\Pi(p),\cdot}\|_2\\
 &\le C\sqrt{p_N},\end{aligned}
\]
with the analogous column bound. Thus operator error O(√p_N)=o(1), so \(||H_\sigma^2||\le\rho_{**}<1\) uniformly. This is actual native same-orientation generator-permuted full-label **complex product** contraction, not a correlation of independent probabilities. The opposite orientation swap (i,j)→(j,i) is not part of this proposition; that conjugating case can have positive incoherent repeated-path mass and is a genuine obstruction to an unqualified permutation claim.

For literal static raw history labels p, denote \(A_w=P_{p_{d-1}}S_0\cdots P_{p_0}S_0\) for a length-d complete record in the static exterior. If two prescribed disjoint blocks are related by componentwise Π, the folded expansion is
\[
         \sum_w A_w\otimes A_{\Pi(w)}
                      =(\Pi_{\rm graph}(S_0\otimes S_0))^d,
        \qquad\Pi_{\rm graph}=\sum_p P_p\otimes P_{\Pi(p)}.
\]
The norm is bounded by the (d−1)-th power of Hσ, and its rank by D_R. The exact cyclic swap trace, including fixed unitary free seams on either tape, gives exponential signed deletion for d~N; the swap need not preserve this graph. No absolute bound on individual matched words is inferred.

More generally prescribe k disjoint equal-length static records with arbitrary free gaps, and deterministic generator permutations σ_j at their marked positions; compare records only after undoing their componentwise same-orientation Π_j relabeling. Suppose the σ_j lie in a family with uniform tightness (1), hence every relative permutation σ_bσ_a^-1 is in a uniformly tight family. For an imposed equality class of size two of the relabeled records, its exact tensor group sum has the uniform graph-fold bound just proved, after reparameterizing by one record. For any class of size s, the exact tensor group sum equals \((\Pi_C S_0^{\otimes s})^d\) after reindexing, with \(\Pi_C=\sum_p\bigotimes_{j\in C}P_{\Pi_j(p)}\) orthogonal; norm≤1. The strict-middle ordered wire bound is unaffected by record relabelings and has uniform κ<1 from max entry of S0 tending to zero. Thus precisely the same tensor grouping, pair versus strict-middle coarsening and partition-Möbius argument as TRACE1911 and the preceding static same-label theorem gives an exponential bound for every non-all-distinct fixed exact equality pattern on these relabeled records at marked kd~N, and the same p=0 growing-k regimes with at most D_R^{2k} tensor prefactor. No scalar restoration is needed because these are literal static exterior histories. Arbitrary unrelated label permutations without (1), unknown-root-dependent relabelings, opposite-orientation pairings, and the full unmarked static trace remain outside this theorem.
