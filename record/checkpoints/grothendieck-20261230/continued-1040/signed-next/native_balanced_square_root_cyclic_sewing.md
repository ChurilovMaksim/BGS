# Physical balanced cyclic sewings: relative loop domination and the square-root transition

The bare combinatorial enumeration for products of two long cycles is classical (Zagier, Application 3; Stanley, *Two enumerative results on cycles of permutations*, §3, Corollary 3.4, [author's paper](https://math.mit.edu/~rstan/papers/cycles.pdf)). We do **not** claim it as a new enumeration. Its transfer, with a uniform *relative* error, to an unnormalized sum of physical disjoint monitored words with arbitrary common gap lengths is the point here.

Use C, C⁰, H, Π, σ, τ, k, p and r from the companion all-order grand-canonical sewing proof, with e=||H−Π||op. Put c=c(σ⁻¹τ), the number of cycles on block labels. For each k≥1, all gap lengths and all two cyclic successors there is a stronger uniform estimate
$$
 |C-C^0|\le N^{c-k}[(1+N^3e)^k-1].                         \tag{1}
$$
This compares to a universal nonnegative loop envelope, not to |C⁰| at arbitrary gaps. In the eigenbasis of U write b_i,d_i for the two output labels at block i. The adjacent gaps are diagonal with modulus-one factors; gluing eliminates the two input labels at i as b_{σ⁻¹(i)},d_{τ⁻¹(i)}. Expand H=Π+E. A nondefective Bell block imposes two equalities b_i=d_i and b_{σ⁻¹(i)}=d_{τ⁻¹(i)}, with factor 1/N. The resulting undirected multigraph on the 2k output indices has c connected components before any edge is removed: from b_j the alternating two-step walk gives b_{τ⁻¹σ(j)}, whose cycle count equals that of its inverse σ⁻¹τ. Parallel edges cause no problem. Each E block deletes two equalities and contributes one unconstrained matrix entry of modulus ≤e. Deleting any edge increases the number of components by at most one. For a specified q-subset, we have at most N^{c+2q} compatible labelings, loss of q factors 1/N, and the bound N^{c-k}(N³e)^q. Sum the nonempty subsets. This also handles nonnormal H and phases without positivity. There is no growing tensor-dimensional error or per-calendar factorial loss.

Suppose **each labeled gap** is balanced: g_i=h_i for all i. A weaker assumption for a single τ is exact balance on each of its cycles, but in the following all τ are summed and the coordinatewise condition suffices. Then C⁰=N^{c-k} identically. For any common gap vector of nonnegative integers (it may even vary with τ subject to balance), with fixed first-shore successor σ, define the *unnormalized* sum over all (k−1)! second cyclic successors
$$
 T_{k,N}=\sum_{\tau\text{ a }k\text{-cycle}} C_{\sigma,\tau}.
$$
Every target is positive real; the observable itself need not be real. Thus the triangle inequality in (1), with no division by the number of orderings, gives
$$
 |T_{k,N}-A_{k,N}|\le A_{k,N}[(1+N³e)^k-1],\qquad
 A_{k,N}={(k-1)!\over N^k}\left[{N+k\choose k+1}-{N\choose k+1}\right].                  \tag{2}
$$
Take binom(N,k+1)=0 for k≥N. To derive the exact expression, evaluate the preceding normalized hook determinant at v_j=1 (or simply average the scalar loop weights). The full scalar coefficient at any v equals
$$
 {k\over N^k}\sum_{|\gamma|=k}
        {v^\gamma\over k-|\operatorname{supp}\gamma|+1}.
$$
Indeed, the d>0 coefficient in (1+t u v/N)/(1−t(1−u)v/N) is (v/N)^d(1−u)^{d−1}; multiply, integrate, differentiate. For v_j=1 and ℓ≥1 occupied indices, the number of weak compositions is binom(N,ℓ)binom(k−1,ℓ−1). Multiply by k/(k−ℓ+1), obtaining binom(k,ℓ−1). Vandermonde's identity now gives binom(N+k,k+1) minus the *excluded* ℓ=k+1 term binom(N,k+1). The coefficient was the cyclic-order average, so restore (k−1)!.

In particular for 1≤k≤N^A one r=ceil(C_{A,D}(log N)^5) gives relative O(N^−D) in (2). For k/√N→s>0,
$$
 T_{k,N}\longrightarrow {\sinh(s²/2)\over s²/2}.            \tag{3}
$$
In this regime k<N eventually. Rewrite the scalar in (2) as N/[k(k+1)] times
$$
 \prod_{j=1}^k(1+j/N)-\prod_{j=1}^k(1-j/N).
$$
The two logarithms are ±k(k+1)/(2N)+O(k³/N²), uniformly for bounded k/√N, so for s>0 (3) follows. If k/√N→0, the scalar tends to 1: writing S=Σj/N, the product difference is 2S plus positive terms of odd degree ≥3 bounded by 2Σ_{d≥3}S^d/d!=O(S³), and the outside prefactor equals 1/(2S). For k≫√N, (2) remains a relative evaluation on polynomial ranges; no universal additive error is inferred when A_{k,N} diverges.

Consequently any prescribed comparable Heisenberg clock m admits the nontrivial transition by taking k∼s√N and any common gap lengths with Σg_i=m−kr, which is nonnegative eventually. Reordering the blocks on the second shore changes its dates but not that total duration. We count labeled cyclic sewings with the chosen anchor and may count the same underlying label realization more than once. We do not claim a union law, an arbitrary smooth graph signed statistic, or the missing unmeasured BGS contribution. Indeed (2) applies with the same limiting function to any physical unitary with the same scalar-monitor estimate; the balanced product in every component has already lost its eigenangle dependence.

