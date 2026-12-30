# Native common-row mixed-sign contraction away from coincident endpoints (working companion)

**Scope.** The actual U_N, literal tau, and phase inputs are those of `native_uniform_two_edge_permuted_endpoint_stationary_contraction_working.md` (SHA256 eddd46e508d2b16036aa8d7d5f53e952c7a1a3c5ca0cbd5e25f3bf3fd9d222a5), and the elementary-symmetric method of `native_uniform_two_edge_common_row_same_sign_stationary_contraction_working.md` (SHA256 90ebc9fa8cea594896b17060d7466c459dfd1147f985fde646e25964c604d248). Fix any alpha with 0<alpha<1. For arbitrary endpoint map pi, retain only the row set I={i: dist_T(i/N,pi(i)/N)≥N^-alpha}, where dist_T is the physical circle distance of length1. For any row-dependent mixed sign choices define the rectangular B by

\[
 B_{iv}=U_{v,i}\overline{U_{v,\pi(i)}}\quad\text{or its conjugate},\qquad i\in I.
\]

Then sup ||B||_(2→2)≤C_alpha N^-c_alpha for fixed c_alpha>0, uniformly all sufficiently large odd N. The mixed sign common-row theorem cannot hold on arbitrary rows without separation: pi=id gives the bistochastic transpose |U|² exactly, with norm one. The estimate here is for the original coherent matrix and retains all branch/alias terms.

## Proof

Split rows by sign and conjugate one group; suffice positive first factor. Use the same variable z=v/N and branch endpoints Y=i/N+r, Z=pi(i)/N+s modulo4 as in the same-sign common-row companion §1. The z-quadratic term now cancels even within each row, and its signed phase modulo constants is (Y−Z)z/4+G_2(Y,z)−G_2(Z,z). The derivative 35/4 anchor for the perturbation remains tau h_0 [e(-Y/4)−e(-Z/4)]+E(Y)−E(Z), with ||E||_{C²}≤10^53 tau² by that companion.

For two ordered pairs let C=Y−Z, C'=Y'−Z' modulo4, d=dist_4(C,C'), Q=e(-C/4), Q'=e(-C'/4), D=e(-Y/4)−e(-Z/4), D'=e(-Y'/4)−e(-Z'/4), and Δ=d+|D−D'|. The signed analog of the symmetric Lipschitz bound is

\[
 |F(Y)-F(Z)-F(Y')+F(Z')|\le10\|F\|_{C²}\Delta
\]

for every C², 4-periodic complex F. Translate only Y' along the shortest difference to make C'=C, cost ≤d||F'|| and a change of D' of size ≤(π/2)d. At fixed C, F(Z+C)−F(Z) as a function of Z has derivative bounded by ||F''|| dist_4(C,0), by the shorter circle integral. Its difference between Z,Z' is bounded by that derivative bound times dist_4(Z,Z'). Since D=(Q−1)e(-Z/4), the chord-distance bounds on the length4 circle imply dist_4(C,0) dist_4(Z,Z')≤C_0 |D−D'| (and if C=0 both F differences vanish). The absolute constant 10 is more than sufficient after the translation. This proves the claimed Lipschitz bound, including the coincident pair stratum.

As before remove integer-linear lattice alias by using the shortest difference lift in the z-slope. If d≥Δ/4 the derivative mean separation from every integer alias is at least Δ/16. Otherwise the high anchor gives ≥3tau|h_0|Δ/4−10^54tau²Δ. Hence the derivative supremum is ≥c_tau Δ for each integer alias. The C² signed Lipschitz bound for every fixed z derivative on a common holomorphic strip yields the exact same normalized compact analytic family and finite-type lattice Poisson estimate as in the same-sign common-row companion §2, now using this Δ. Thus only the row-nearness count must be checked.

Write A=e(-Y/4), B_0=e(-Z/4), and A',B'_0 analogously, so D=(Q−1)B_0, D'=(Q'−1)B'_0. By the defining retained row condition and the chord bound, |Q−1|≥c N^-alpha for any branch pair of a retained row. The elementary identity

\[
 D-D'=(Q-1)(B_0-B'_0)+(Q-Q')B'_0
\]

gives |B_0−B'_0|≤CΔ/|Q−1| and |A−A'|≤CΔ/|Q−1|, since A=QB_0 and |Q−Q'|≤C d. If physical row labels i,i' differ by circle distance at least N^-epsilon, the latter chord is at least c N^-epsilon, so Δ≥c N^-(alpha+epsilon), uniformly all branch combinations. Choose 0<epsilon<min(1/4,(1−alpha)/2). Near rows number O(N^(1−epsilon)) independent of pi, and each Gram entry costs C/N by flatness. Far row-Gram entries cost C N^-1[(NΔ)^-1/K+N^-epsilon+N^-2+2epsilon]≤C N^-1-eta with eta=min(epsilon,(1−alpha−epsilon)/K)>0. Apply Hermitian Schur, add the O(N^-1) approximation operator error and split the two mixed signs. This proves the asserted uniform polynomial decay.

The exact injective permanent-subset sum bound C^L N^-c_alpha L sqrt(binom(|J|,L)) follows for retained endpoint assignments with distinct first endpoints as in the previous companion. No bound is claimed for sums where many such endpoint pairs are closer than N^-alpha; their counting and the residual densely occupied graph sector remain separate obstacles. Neither the full positive ratio nor J2 is established.
