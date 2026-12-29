# Polynomial saving in actual internal cross-bin compensation for every fixed insertion order

Keep every object, aperture, actual source selection, period \(m=d+kr\), fixed \(k\), critical insertion length \(r=\lceil\log N/\log\lambda_p\rceil+b\), true W6 target and bin of the already audited fixed-order internal-compensation theorem `native_multiple_insertions_internal_cross_bin_compensation.md`. In particular \(\nu_d\) is the true positive stability-weighted rooted periodic law; \(g_N={\bf1}_B a_r e^{2\pi iN\Delta_r}\), \(E_{d,k}\) is its exact normalized unordered macroscopically separated-site sum, and \(\mathcal Q_{k,N},\mathcal S_{k,N}\) are respectively the complete same-source distinct-target signed subtotal and its positive same-bin selected part. Let \(\sigma>0\) be the fixed Hölder exponent for the nonstationary-phase estimate (7) of that theorem.

**Theorem.** For any fixed \(0<a<\min(\sigma,1/3)\), uniformly on the actual plateau clocks,
\[
 \|E_{d,k}\|_{L^2(\nu_d)}=O_{k,a}(N^{-a}),\qquad
           |\mathcal Q_{k,N}|\le C_{k,a}(1+N^{k-2a}).
 \tag{1}
\]
As each \(k\ge1\) and \(a<1/3\), the internal cross-bin remainder is therefore
\[
  \mathcal Q_{k,N}-\mathcal S_{k,N}
             =-\mathcal S_{k,N}+O_{k,a}(N^{k-2a}),
 \tag{2}
\]
a relative saving \(O_{k,a}(N^{-2a})\) in the compulsory polynomial-scale compensation. All original actual sources, fixed-point chart, macroscopic separation mask, local amplitudes and phase bins are unchanged. The proof uses no bound for the full unmarked form factor, no new count moment input, and no assertion for growing insertion order \(k\). The error bound is still far too large to evaluate the final order-one BGS limit.

## Proof

Use exactly the original relative target amplitude factorization and oscillatory aperture observable from equations (5)–(7) of the audited internal theorem. Those give \(\sup|g_N|\le C\) and
\[
                       |\mu g_N|\le C(1+r)N^{-\sigma}.
 \tag{3}
\]
The sharp-aperture cutoff \(\widetilde g_N\) there has uniformly bounded sup norm, a fixed Hölder norm polynomial in \(N\), and differs from \(g_N\) by \(O(N^{-5})+o(N^{-A})\) in both \(\nu_d\) and \(\mu\) \(L^2\) for any fixed \(A\) in the exponentially small periodic comparison error. More explicitly the squared cutoff error under either law is \(O(N^{-10})+\operatorname{poly}(N)e^{-cd}\), since the aperture boundary layer has width \(N^{-10}\) and is majorized by a cutoff of the same volume scale. The positive law and the Hölder mixing covariance bound used in the original theorem are unchanged:
\[
 |\operatorname{Cov}_\mu(\widetilde g_N,\widetilde g_N\circ F^j)|
       \le C\min(1,N^C e^{-cj}),
\]
with the conjugate understood for the complex covariance. Its lag sum is \(O(\log N)\).

The sharpening is to let the deterministic grid size grow, but to use each enlarged grid's own source-date interval as one periodic comparison block. Put \(Q=\lfloor N^{1/3}\rfloor\) and divide the normalized date circle into \(Q\) equal half-open intervals. Each corresponding block \(B_i\) of integer dates has size \(b_i=d/Q+O(1)\asymp N^{2/3}\), because \(d\asymp N\). For all blocks the centered mean-square under \(\mu\) of the block average of \(\widetilde g_N\) is \(O(\log N/b_i)\) by the covariance sum. Its nonnegative squared-modulus test is Hölder with norm at most \(\operatorname{poly}(N)e^{C b_i}\); this follows by bounding the finite iterates in the Hölder norm and the square of a uniformly bounded average. Since \(b_i=O(N^{2/3})=o(d)\), actual exponential stability-weighted periodic equidistribution transfers this estimate to \(\nu_d\) with exponentially small error, uniformly over the blocks by cyclic invariance. The use of a block of this sublinear length is important; no comparison for the whole period's Hölder norm is being assumed.

Let \(G_i=d^{-1}\sum_{j\in B_i}g_N(F^j x)\). The mean (3), cutoff estimate, triangle inequality, and \(b_i/d\asymp Q^{-1}\) give
\[
 \begin{split}
 \|G_i\|_{L^2(\nu_d)}
   &\le C Q^{-1}
       \big((1+r)N^{-\sigma}+\sqrt{\log N/b_i}+N^{-5}+e^{-c'd}\big),\\
 \|G_i\|_\infty&\le C Q^{-1}.
 \end{split}
 \tag{4}
\]
The exponential error can be enlarged by reducing \(c'\), uniformly because the sublinear exponent cost is \(o(d)\).

Now approximate the exact cyclic pairwise separation condition on the \(k\) normalized dates by the product grid of growing size \(Q\); use the exact finite threshold \(\ell/d\). Every ambiguous cell must meet a pair-distance boundary, or its \(O(1/Q)\) neighborhood. For each fixed pair of coordinates, fixing the \(k-1\) grid indices other than one member of the pair leaves at most a fixed number of possible indices for the other member; there are at most two cyclic boundary positions and at most a fixed number of grid cells meeting each expanded boundary. Thus the number of ambiguous cells is \(O_k(Q^{k-1})\) **uniformly as \(Q\to\infty\)**. Their total number of ordered date tuples is at most \(C_k Q^{k-1}(d/Q+1)^k\), yielding normalized contribution at most
\[
 C_k Q^{-1}(1+Q/d)^k=O_k(Q^{-1})
 \tag{5}
\]
in supremum norm. This does not claim uniformity in \(k\); the latter is fixed. For sufficiently large \(Q\), duplicate dates are excluded by the positive separation threshold in the mask.

For each fully allowed product grid cell the sum factors exactly into the product of the \(k\) normalized block sums \(G_i\). Hold one factor in \(L^2\) and the other \(k-1\) in supremum norm. By (4) the resulting bound is \(C_k Q^{-k}\) times the parenthesis in (4). There are at most \(Q^k\) fully allowed cells. Hence summing their \(L^2\) bounds and using (5), dividing by \(k!\) for unordered site sets, yields
\[
 \|E_{d,k}\|_2
   \le C_k\big((1+r)N^{-\sigma}
             +N^{-1/3}\sqrt{\log N}+N^{-5}+Q^{-1}\big).
\]
Since \(r=O(\log N)\) this is \(O_{k,a}(N^{-a})\) for every fixed \(a<\min(\sigma,1/3)\). This proves the first assertion of (1). The argument is uniform in the canonical band; all constants depend only on the fixed map, aperture, \(k,a\) and the original fixed-case parameters.

For clarity, the original exact physical amplitude comparison gives for each retained geometric source the all-bin target sum
\[
 T_\eta=\Omega_{\eta,N}\rho_\eta^{1/2}\lambda_p^{-kr/2}
            d^k(E_{d,k}(x)+O_k(N^{-1})).
\]
Cyclic invariance and nonnegativity give the bound \((C/d)\|E_{d,k}\|_2^2\) on the geometric-source weighted sum of its squared normalized factor, as in the original theorem. Thus the complete sum of \(|T_\eta|^2\) over sources is \(O_k(d^{2k-1}\lambda_p^{-kr}(N^{-2a}+N^{-2}))=O_{k,a}(N^{k-1-2a})\) per canonical clock. Its actual same-target diagonal is \(O_k(N^{-1})\) per clock; the ordered distinct-target same-source subtotal is exactly their difference. Multiplication by the tent and the genuine root weight \(m^2/N^2=O(1)\), then summation over \(O(N)\) clocks, gives the second assertion of (1). Subtracting the positive exact same-bin subtotal \(\mathcal S_{k,N}=\Theta(N^k)\) gives (2).

The proof strengthens the qualitative same-source mechanism by using a growing grid whose blockwise periodic comparison remains exponentially inexpensive relative to the actual period. It does not change the original source or target definitions, infer independence of source dates, or exchange a large-\(k\) limit with the dimension. The physical same-clock residual after all cancellations is still unresolved.

