# Exact scope of the common-diagonal free-duration compensation: noncentral relative weights and an obstruction beyond relative kernels

This algebraic note extends signed_cycle `native_all_free_duration_exact_fermionic_matched_diagonal_rectangle_identity.md` (80131a81), independently audited sections 2–3. It does not assert a new estimate on unrepresented native geometries.

Let $d_i\ge d\ge1$, $p=\sum d_i$, $D_T=\operatorname{diag}(T^{d_i})$. For an arbitrary real or complex weight $W(\sigma,\tau)$ on $S_k^2$ independent of durations, consider
$$F_W(x,T,T')=\frac1{k!}\sum_{\sigma,\tau}\sum_{d_i\ge d}x^pW(\sigma,\tau)\det(I-D_TP_\sigma)\det(I-D_{T'}P_\tau).$$

## 1. Relative weights need not be central or product-cycle

If $W(\sigma,\tau)=f(\sigma^{-1}\tau)$ for *arbitrary* $f:S_k\to\mathbb C$, set $f^{\rm cent}(\pi)=k!^{-1}\sum_\eta f(\eta^{-1}\pi\eta)$. The complete identical duration sums are invariant under label permutation. Conjugating both permutations by $\eta$ and simultaneously permuting the duration labels preserves both determinants and all duration domains, whence
$$F_f=F_{f^{\rm cent}}$$
exactly as formal power series. A total clock upper cutoff does not change this argument. Therefore the exact free-duration rectangle formula (80131a81 Eq.7), including every sign and $d,d-1$ term, holds for arbitrary relative $f$ with the hook scalar
$$s_r(f)=\frac1{k!}\sum_{\pi\in S_k}f(\pi)\chi_{(k-r,1^r)}(\pi)$$
instead of the loop-product Schur specialization. This uses the same exterior character decomposition and orthogonality; no cycle factorization required. In particular any subsequent row response applies to this generalized scalar. No small-disk Schur growth or signed resummation estimate follows for an arbitrary $f$.

Even without the independent duration sum, the noncentral relative convolution only pairs identical irreducible hooks. In the exact matrix expression it inserts $\widehat f_r=\sum f(\pi)\rho_r(\pi)$ on one side of the two hook matrices. For each rank-one mask pair, the trace has one ordinary inner product of projected exterior vectors as a factor, and therefore vanishes whenever that ordinary inner product vanishes. The adjacency and one-swap support of 4c38a132 §5 thus survives, although the scalar mask coefficient need not be uniform. Free label symmetry then gives the preceding scalar result.

## 2. Relative dependence, not merely simultaneous conjugation invariance, is essential

For general $W$, simultaneous conjugation symmetrization is still available, but not the same relative centralization. Consider $k\ge2$: take $W$ supported on $\sigma=e$ and all $k$-cycles $\tau$, with constant nonzero weight. This is invariant under simultaneous conjugation and every admitted pair has **no common successor**, since $\tau$ has no fixed points. Both target collections are valid disconnected/single-cycle permutation types in the determinant convention. Up to the irrelevant constant, the duration sum is exactly
$$F_W=(A-C)^k-(D-B)^k,$$
where $A=x^d/(1-x)$, $B=(xTT')^d/(1-xTT')$, $C=(xT)^d/(1-xT)$, $D=(xT')^d/(1-xT')$. Indeed the first shore determinant is $\prod_i(1-T^{d_i})$, the second is $1-T'^{\sum_i d_i}$. Free duration factorization gives the displayed difference.

Completing by the same matched kernel $R=AB/(CD)$ leaves a pole of *order $k-1$ along $1-xT=0$*, for generic $x,T'$. To see this with no formal branch ambiguity, view the sum as rational functions over $\mathbb C(x,T')$ near $T=1/x$. The functions $A,B,D$ are finite and nonzero there generically, whereas $C$ has a simple pole. The top-degree term $(-C)^k$ of the first power cannot cancel with the second power, which is finite. The factor $R$ removes exactly one pole. Thus no finite representation in rational functions with only common-diagonal denominators $1-x$ and $1-xTT'$ is possible. This is an exact algebraic counterexample even with conjugation-invariant weights, all independent durations, and strict no-common-successor condition. It is not a counterexample to the actual native rectangle theorem, whose stronger relative-kernel premise holds on its selected geometry.

## 3. Native interpretation

The actual 4c3a8f05 common-source geometry already includes every permutation type $\sigma,\tau$, including disconnected target primitive collections. The determinant expansion has hook support because the natural permutation exterior powers decompose into two adjacent hooks, not because permutations were restricted to a full cycle. Therefore simply adding disconnected cycles does not expand the selected complete library. The physical restriction is the uniquely recoverable return-free common source blocks and the product-coordinate integration allowing relabeling $u$ by $\sigma$, so that the integrated connector weight depends only on $\sigma^{-1}\tau$ and not on the durations. Section 1 shows that even noncentral residual relative weights could be handled formally. But in a general mixed-chart domain, source coordinate pairs $(u_i,s_i)$ have correlated admissibility; relabeling only $u$ by $\sigma$ may change the integration domain. For a general collection of source pairs with no common block bijection the determinant germ need not have this form at all. The obstruction in section 2 proves that one cannot expand the physical theorem by simply dropping its relative-kernel premise and retaining conjugation symmetry and no common successor. An independent native estimate or structural factorization for those additional geometries is necessary.
