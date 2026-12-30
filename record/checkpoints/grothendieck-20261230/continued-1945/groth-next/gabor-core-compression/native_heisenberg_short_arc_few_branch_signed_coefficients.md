# Actual Heisenberg short-arc cores with sublinear branch count: signed coefficient deletion

Use the exact original odd-dimensional Gabor transfer, complete graph determinant weight and signed Euler memory bounds of `native_euler_core_memory_and_injective_chain_compression.md` §§1–4. Fix a positive compact Heisenberg band $a_0N\le m\le B N$, any fixed $0<\delta<1$, and $L_N=\lfloor c\log N\rfloor$ with sufficiently small $c>0$ depending on $B,\delta$. Consider connected Eulerian complete graph components having $b\le N^\delta$ branch vertices (outdegree at least two), at least one branch, and **every maximal branch-to-branch core arc of length at most $L_N$**. No constraint is imposed on their Gabor label support, geometry or weighted local occupation. This is a true linear-clock class; in particular the count of branch vertices need not be fixed. The following deletes their all-label signed connected coefficients, not the supportwise absolute activity or the full physical polymer-completed ratio. The genuine independent weighted Gabor spread-deletion theorem supplies a different full-ratio statement for its own geometric classes.

For fixed m, excess h=m-k, and b, denote the signed sum of the above actual components by $B^{\rm sh}_{m,h,b}$. By the exact core compression (companion equation (5)), the number of oriented core arcs, with multiplicity, is b+h, and their lengths sum to m. Thus
\[
                    h+b\ge m/L_N.                               \tag{1}
\]
All graph weights used in the companion rooted-cycle sum are invariant under label bijections, and so is the short-arc class. The same proof as companion equation (8), keeping the number of nonsingleton blocks instead of forgetting it, gives
\[
 |B^{\rm sh}_{m,h,b}|\le C_0(2C_0)^h N^{-h} e^{m(m-1)/(2N)}
               \binom{m}{h+b}\frac{b^{h+b}}{b!}.                 \tag{2}
\]
Indeed a partition of the m rooted chronological positions has b nonsingleton blocks of total size h+b and m−h−b singletons. Choose the h+b positions, then assign b ordered block names to them with every name used at least twice, which has at most $b^{h+b}$ possibilities; divide by $b!$ because each such unordered partition has exactly that many name orderings. This count can overcount the length condition (1), which is harmless. The actual signed injective label sum for each partition is bounded by the memory estimate, not the sum of absolute individual labels. The c(M)/rooted-sequence count and source determinant factors are unchanged, since they depend only on the abstract Eulerian graph. Pure cycles have b=0 and are explicitly excluded.

From (1), uniformly over this class, $h\ge m/L_N-N^\delta\ge (1-o(1))m/(c\log N)$ and $b/h=o(1)$ as $N\to\infty$. Write $r=h+b$. Then $m/r\le L_N$, $\log \binom mr\le r\log(em/r)\le r\log(eL_N)=o(h\log N)$, and $r\log b\le \delta h\log N+o(h\log N)$. Discard the factorial denominator in (2) to upper bound its logarithm by
\[
 -(1-\delta-o(1))h\log N+O(h)+\tfrac12 Bm
 \le -[(1-\delta-o(1))/c-B/2]m.                                 \tag{3}
\]
For example choose $c<(1-\delta)/(2(B+1))$, decreasing further if one wants the strict coherent short-return estimate of the other companion on all these arcs. Then (3) is at most $-c' m$ for some fixed $c'>0$ eventually. Summing over the $O(N^3)$ possible integer triples proves
\[
       \sum_{a_0 N\le m\le BN}\sum_{h,b}|B^{\rm sh}_{m,h,b}|
                    \le O(N^3 e^{-c'a_0N})=o(1).                \tag{4}
\]
This deletion is genuinely at Heisenberg total clocks and arbitrarily spatially overloaded support, for the explicit short-arc/few-branch sector. It uses no assumption of independence or an estimate of actual individual long-clock matrix elements. It does NOT control cores with long arcs, those with extensive branch count, or completion by arbitrary other graph components. In particular a support-dependent completion ratio cannot be factored out of (2). The native strict coherent short leaf-loop contraction can supplement (4) for marked leaf subsets, but is not assumed to survive every global injectivity merger and is not needed for this estimate. No relation of the surviving graph class to the true primitive W6 unmatched residual, no fixed spectral density, and no local Sine conclusion follows without further geometric/signed analysis.
