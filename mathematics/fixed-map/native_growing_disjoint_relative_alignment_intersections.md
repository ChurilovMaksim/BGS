# Actual all-order disjoint relative-alignment intersections by growing-star lifted Choi frames

Use the original actual fixed native map, zero characteristic, explicit simplified TRACE-765 rooted weights $\beta_{m,x}(N)$, exact graded trace, fixed small-box Gevrey square partition $\sum_a\chi_a^2=1$, and the actual lifted Kraus Choi frame theorem for the ordinary and nontrivial graded sectors. Put $p(x,y)=\sum_a\chi_a(x)\chi_a(y)\in[0,1]$. At proportional integer clocks $5N/4\le m,n\le7N/4$, let $J\subset\mathbb Z/n\mathbb Z$ be a set of distinct relative shifts whose cyclic length-$r$ windows on the second orbit are pairwise disjoint; put $k=|J|$. Consider the original simplified signed pair polynomial
$$
 I_{N,m,n,r}(J)=
    \sum_{F^m x=x,F^n y=y}\beta_{m,x}(N)\overline{\beta_{n,y}(N)}
           \prod_{d\in J}\prod_{j=0}^{r-1}p(F^j x,F^{j+d}y).
$$
All shifts match the same anchored first-orbit block. No replacement by independent second orbits is made.

**Theorem.** For every fixed $A>0$ there is a fixed logarithmic window constant so that, uniformly for $r\ge C_A\log N$, $r\le\min(m,n)$, and all such pairwise disjoint collections $J$ with $k\ge2$,
$$
                \sum_{\substack{J\subset\mathbb Z/n\mathbb Z\\
                         |J|\ge2,\ \text{pairwise disjoint windows}}}
                             |I_{N,m,n,r}(J)|=O(N^{-A}).       \tag{1}
$$
In particular this controls arbitrarily many disjoint relative-shift intersections at once, not only each fixed order. The proof uses the actual full lifted Choi frame on the second side and a same-space norm bound for **products of arbitrarily many original base multipliers at one date** on the first side. No high-order expansion of a growing product or growing-dimensional bare tensor perturbation is used.

For the exact soft Bernoulli union over relative shifts, (1) controls the entire portion of its inclusion-exclusion expansion coming from disjoint-window subsets of cardinality at least two. The linear part is the previously evaluated $n p_{m-n}^{\rm q}/N+O(\log N)$ at the selected logarithmic length. The expansion still contains overlapping-window subsets, which are **not** covered by (1); there is no signed Bonferroni inference or claim of the full relative-alignment union.

## 1. Collective same-space weighted norm of the actual base multiplier family

We first prove a norm estimate that does not require the spare radius used in a fixed-order expansion. Use the original unadapted packet space $H_0$ (the argument works for each fixed $H_\delta$). It is the closed weighted packet-transform range in the ambient space of guiding coordinates, phase-space packet center and vertical Hardy coefficients. Tensor with the fixed finite exterior space for any graded sector. The actual scalar truncated multiplier has the exact split
$$
                  \mathcal M_a=\sum_{|d|_\infty\le N^2}
                           \widehat\chi_a(d)W_d\otimes e^{\epsilon S_d},
                    \qquad \epsilon=N^{-1/2},
$$
identity on vertical and additional exterior coordinates, as in the actual multiplicative mark proof.

The real transverse displacement has exact coherent covariance on the packet transform: it is translation of the packet center by a fixed linear vector of size at most $C\epsilon |d|$ and multiplication by a unit-modulus phase whose real exponent is affine-linear in the center. This operation extends to the whole **unweighted ambient packet $L^2$ space** as a unitary translation-modulation, not merely to the closed packet range. Their multiplication law on the whole ambient space has the usual displacement scalar cocycle: this follows by multiplying the affine phases (the linear part depends linearly on $d$ and the shifts add, leaving a constant scalar). That scalar is the same one as on the nonzero invariant packet range. The combined guiding Weyl factor has the inverse cocycle, since the actual original split represents multiplication by the ordinary base character. Therefore the combined unweighted ambient unitaries $V_d$ satisfy exactly $V_dV_{d'}=V_{d+d'}$, $V_d^*=V_{-d}$ at the actual physical $\epsilon$, including all integer labels. This argument uses the real displacement representation at physical $\epsilon$, not a formal coefficient-zero multiplication group.

On the unweighted ambient space the absolutely convergent full Fourier series $M_a^u=\sum_d\widehat\chi_a(d)V_d$ is selfadjoint for real $\chi_a$, and by exact convolution and the square partition
$$
                    \sum_a (M_a^u)^*M_a^u=I
                         =\sum_a M_a^u(M_a^u)^* .
$$
The truncated unweighted family thus has row and column norms at most $1+O(e^{-cN^{9/5}})$ by the fixed Gevrey tail. This use of the full Fourier series is **only on the unweighted ambient space**.

Conjugate the desired weighted ambient displacement by the square root of the positive packet weight (or its corresponding isometry to ordinary $L^2$). The ratio multiplying a translated vector is the weight ratio at centers a distance $O(\epsilon |d|)$ apart. The logarithm of the weight is uniformly Lipschitz in the two center coordinates because it is a fixed linear combination of $\langle q\rangle,\langle p\rangle$; vertical index is unchanged. Hence the conjugated weighted character differs from its unweighted unitary by at most
$$
                       C\epsilon |d|e^{C\epsilon |d|}
$$
in ordinary ambient operator norm. For the finite cutoff the original Gevrey estimate $|\widehat\chi_a(d)|\le Ce^{-c|d|^{9/10}}$ absorbs the extra exponential uniformly: $\epsilon |d|^{1/10}\le C N^{-3/10}$ for $|d|_\infty\le N^2$. Thus the sum of these differences is $O(\epsilon)$ per aperture, including all aliased guiding labels, by the weighted absolute Fourier first moment. No full nontruncated multiplier on the exponential packet weights is required.

The alphabet is fixed. Triangle for the finite row and column families gives weighted **ambient** row and column norm bounds $1+C\epsilon$. Restricting to the closed weighted packet-transform subspace, which the actual multiplier preserves, can only decrease the row and column operator norms (use the corresponding subspace direct sum for row, and subspace domain for column). Hence for the actual same-space multipliers on $H_0$ in every fixed graded sector,
$$
            \left\|(\mathcal M_a)_a\right\|_{\rm col},
            \left\|(\mathcal M_a)_a\right\|_{\rm row}
                                      \le1+C N^{-1/2}.          \tag{2}
$$
This is distinct from a Taylor estimate of a single displacement in operator norm across no radius gap, which is not generally small. The comparison here is to its **unweighted unitary translation-modulation**, not to identity. The finite exterior factor is unchanged and adds no cost.

For any family of compositions of $k$ such multipliers at the same date, indexed by all ordered label tuples, the row and column norm is at most $(1+C\epsilon)^k$ by the exact operator family product inequality. For example, column norms satisfy
$\sum_{i,j}(A_iB_j)^*(A_iB_j)\le\|{\rm col}(A)\|^2\sum_j B_j^*B_j$; the row version follows by adjoint. This holds for arbitrary $k$ and requires neither a high-order coefficient expansion nor a growing product-symbol Fourier estimate.

## 2. A growing-star actual mixed word bound directly on the full lifts

Fix graded sectors $e$ for the original first orbit and $f$ for the second; all $k$ secondary copies will share the **same** sector $f$. Define the one-date growing-star operator on the tensor product of the adapted spaces by
$$
 C_{k;e,f}=
    \sum_{a_1,\ldots,a_k}
      (\mathcal M_{a_k}\cdots\mathcal M_{a_1}E_e)
                       \otimes
              \bigotimes_{i=1}^k\overline{T_{a_i,f}}.           \tag{3}
$$
The first factor has the scalar product of the individually truncated physical marks at one date, since the actual base multipliers commute. The displayed ordering is chosen only to define its operator expression. The later exact graph trace will retain precisely that pointwise product, rather than a separate high-degree Fourier truncation of the product. Each secondary copy has its own marked step $T_{a_i,f}=\mathcal M_{a_i}E_f$. All factors are actual unchanged transfers or the exact graded ones. Sector constants can be chosen uniformly since their number is fixed.

Let $b$ be a logarithmic block length. In the first-orbit space consider the frame matrix $V_X$ whose columns are the vectorizations of its $b$-date words with these same-date $k$ multiplier tuples. For the secondary side the frame matrix is exactly $V_{b,f}^{\otimes k}$ up to a fixed permutation of its word indices. By the actual full lifted Choi frame theorem, for every $b\ge\lceil B\log N\rceil$ with fixed sufficiently large $B$, and $b\le2N$,
$$
                        \|V_{b,f}\|\le C/\sqrt N.              \tag{4}
$$
For the first-side frame use (2) in the original unadapted $H_0$ norm. Uniformly over graded sectors, $\|E_e\|_{H_0\to H_0}\le C_0$ and $\|E_e\|_{\rm HS,H_0}\le C_0\sqrt N$, the latter by its one-step $CN$ nuclear norm and bounded operator norm. Starting from this HS factor at the first date, apply the collective column bound for the $k$ multipliers and then at every subsequent date for the common $E_e$ and the multiplier family. The inequality for HS input $Z$ is exactly $\sum_j\|A_j Z\|_{\rm HS}^2\le\|{\rm col}(A_j)\|^2\|Z\|_{\rm HS}^2$. Thus
$$
                  \|V_X\|_{\rm HS}
                      \le C C_0^b\sqrt N(1+C\epsilon)^{kb}.    \tag{5}
$$
Switching the whole first-side frames at the end from $H_0$ to its fixed adapted norm changes the HS estimate by only a single equivalence factor: the HS norm of any operator under the two equivalent Hilbert inner products differs by at most their fixed condition number, and the same applies to the sum of squares. There is no adapted-norm equivalence loss per multiplier. Secondary frames (4) are already in the adapted norm.

Reshuffle the finite word-sum tensor in (3) after $b$ actual dates:
$$
        \|C_{k;e,f}^{\,b}\|\le \|C_{k;e,f}^{\,b}\|_{\rm HS}
                   =\|V_X(V_{b,f}^{\otimes k})^*\|_{\rm HS}
                   \le \|V_X\|_{\rm HS}\|V_{b,f}\|^k .
$$
The reshuffling is the four-index Hilbert--Schmidt permutation on the first-side and combined secondary-side Hilbert spaces, valid also in infinite dimension by their finite-rank approximations; each word is nuclear. The frame matrices have the same columns indexed by all edge-date assignments, and reordering tensor label indices on the secondary side is unitary. If $b_0=\lceil B\log N\rceil$ and $b_0\le b\le2b_0$, the preceding estimates give some fixed $\kappa,C_1$ independent of **every** $k$,
$$
                 \|C_{k;e,f}^{\,b}\|
                       \le C N^{\kappa}(C_1/\sqrt N)^k .       \tag{6}
$$
Indeed $(1+C\epsilon)^b\le2$ eventually, and $C_0^b\sqrt N$ is a fixed power of $N$. This is an actual large-copy estimate, not the fixed-copy bare perturbation argument. The constant sectors can differ between the two original orbits, but the $k$ conjugate copies share their chosen graded $f$.

For fixed small $k\ge2$ the polynomial prefactor in (6) is unnecessary. The true product aperture family $\xi_{\mathbf a}=\prod_{j=1}^k\chi_{a_j}$ is a fixed Gevrey square partition. Apply the full actual lifted Choi theorem to it. Its HS frame norm on logarithmic blocks is at most $C_k\sqrt N$, as follows. In the ordinary sector let $\mathcal S_\xi(X)=\sum_b T_{b,\xi} X T_{b,\xi}^*$ and let $A_\xi=\sum_b T_{b,\xi}T_{b,\xi}^*$, $B_\xi=\sum_b T_{b,\xi}^*T_{b,\xi}$. Both are positive trace class, traces $O_k(N)$ and HS norms $O_k(\sqrt N)$ by the one-step nuclear and row/column bounds. For $b\ge2$,
$$
  \sum_w\|T_{w,\xi}\|_{\rm HS}^2
       =\operatorname{Tr}\big(B_\xi\,\mathcal S_\xi^{\,b-2}(A_\xi)\big).
$$
For its stationary rank-one part use the full lifted Choi theorem's positive eigenvector bounds $\|L_\xi\|\le C_k$, $\|R_\xi\|\le C_k/N$ (and normalized pairing one). Then the product of the two stationary pairings is at most $C_kN$ because $\operatorname{Tr}(L_\xi A_\xi)\le C_kN$, $\operatorname{Tr}(B_\xi R_\xi)\le C_k$, and the calibrated eigenvalue powers are bounded. The complementary part is negligible for a sufficiently large logarithmic block by the fixed-radius complementary power bound and the two HS norms. Nontrivial sectors have exponentially decaying stacks by their .25 collective column norm, so the same upper bound holds.

For this **fixed** $k$, the actual product $\mathcal M_{a_k}\cdots\mathcal M_{a_1}$ differs from the finite Fourier realization of $\xi_{\mathbf a}$ by a superexponentially small same-space operator norm in $H_0$: both are finite base-character polynomials with support in $|d|_\infty\le kN^2$ by the exact multiplication law, their unweighted coefficient $\ell^1$ difference is $O_k(e^{-c_kN^{9/5}})$ by the fixed product Gevrey tail and Fourier convolution, and the weighted displacement cost on that finite box is at most $e^{CkN^{3/2}}$. This proves the claimed difference without taking an infinite Gevrey multiplier on $H_0$. With fixed $k$ it remains superexponentially small after a logarithmic word and summing its polynomial number of label families. Thus the first-side frame in (3) has HS norm $\le C_k\sqrt N$ on a sufficiently large fixed logarithmic block. Combining with (4) yields
$$
                \|C_{k;e,f}^{\,b}\|\le C_k N^{-(k-1)/2}
                           \quad\text{for each fixed }k\ge2.   \tag{7}
$$
This fixed-$k$ argument uses actual full lifted frames, not a perturbation of a growing tensor product of bare projectors. Later we need it only for a finite set of small cardinalities, so one common sufficiently large logarithmic block constant suffices.

## 3. Exact same-orbit sewing and nuclear cost uniform in the number of copies

Fix a disjoint cyclic family of $k$ length-$r$ windows on the second orbit. Relabel its root cyclically so the first selected shift begins at date zero, and order the remaining shifts along the circle. Equivalence of the signed sum under this relabeling follows from exact cyclic invariance of the corrected rooted weights; the first orbit's anchor is unchanged. Let $g_1,\ldots,g_k\ge0$ be the unobserved lengths after each of these second-orbit windows, with $\sum_i(g_i+r)=n$. The first orbit has one marked block of length $r$ and unmarked return of length $m-r$; at each marked date it acquires all $k$ scalar multipliers.

Insert the tensor completion
$$
               E_e^{m-r}\otimes\bigotimes_{i=1}^k\bar E_f^{g_i}
$$
against $C_{k;e,f}^r$, together with the cyclic permutation of the $k$ conjugated secondary Hilbert factors which closes them in their original chronological order. This permutation is unitary in their identical adapted norm. Expanding the product in label words, the ordinary tensor trace identity for a cyclic permutation gives exactly the first sector's marked trace times the conjugate of the **one** second sector trace with the marked blocks and unmarked gaps in their actual order. This identity follows by summing a common orthonormal basis along the permutation, first for finite rank and then by trace ideal limits. All individual word steps are nuclear. Thus, by the exact graded trace on each original orbit, the signed sum of these sewn traces with coefficients $\epsilon_e\epsilon_f$ equals exactly $I_{N,m,n,r}(J)$ with all apertures replaced by their original Fourier truncations. The second sign occurs once, not $k$ times: the $k$ auxiliary copies were sewn into a single original orbit before applying the one-copy identity. There is no new orbit per strip. The number of graded choices is fixed.

For a uniform trace ideal bound choose one occurrence of $C_{k;e,f}$ in the product to be nuclear. Each summand of that step has first-factor trace norm at most $CN(1+C\epsilon)^k$ in $H_0$ by (2) and the original $E_e$ nuclear estimate, with the fixed equivalence to adapted norm paid once. Its $k$ secondary nuclear factors each cost at most $CN$. There are $|\mathcal A|^k$ summands. Thus
$$
                         \|C_{k;e,f}\|_1\le C N^{k+1} C_2^k.
$$
All unmarked powers at clocks up to $2N$ have norm bounded by a fixed constant in each sector; their tensor completion costs at most $C C_3^k$. This bound allows zero-length gaps without trying to take an infinite-dimensional identity in trace norm. The cyclic permutation has norm one. The sewn sector trace is therefore at most
$$
                    C N^{k+1} C_4^k
                            \|C_{k;e,f}^{\,r-1}\| .           \tag{8}
$$

There is no exploding Gevrey cutoff problem as $k$ grows: the product on the first orbit was made from the individually truncated original multipliers, whose exact multiplication equals the product of their physical scalar values, not the cutoff of a growing product symbol. After label summation the corresponding true pair factors each differ by $O(e^{-cN^{9/5}})$ from $p(F^j x,F^{j+d}y)\in[0,1]$. There are $kr\le n=O(N)$ such factors by disjointness. Telescoping costs at most $C n e^{-cN^{9/5}}(1+Ce^{-cN^{9/5}})^n$ uniformly in all subsets, which remains superexponentially small after the squared exponential root mass and even after summing over at most $2^n$ possible subsets. The simplified weight is obtained **exactly** via grading before this cutoff step, so no unsigned determinant error is multiplied by the number of shifts.

## 4. Sum every disjoint intersection order

Choose a fixed integer $t\ge10$. For $r-1\ge t b_0$ split its chronological power into complete $b_0$ blocks, merging its final residual into the last block so that every block length lies between $b_0$ and $2b_0$ (for sufficiently large $N$). For large enough $k$ (a fixed threshold chosen below), the right side of (6) is less than one for each such block. Therefore we may retain only the first $t$ factors when estimating this full product. Equations (6),(8) give
$$
 |I_{N,m,n,r}(J)|\le
 C N^{1+t\kappa+(1-t/2)k}(C_5)^k
       +\text{superexponential cutoff error}.
$$
With $t=10$, the exponent is $1+10\kappa-4k$. For all sufficiently large $N$, the constant $(C_5)^k$ costs at most $N^k$. Choose a fixed threshold $K_0$ so large (depending on $A,t,\kappa$) that the displayed bound is at most $C N^{-A-1-2k}$ for all $k\ge K_0$. Enlarging $K_0$ also ensures each block bound in (6) is less than one as required. There is no upper cap on this estimate before the geometric disjointness constraint $kr\le n$.

For the finitely many $2\le k<K_0$, use (7) on logarithmic blocks for the fixed composite partitions of those sizes; one common large logarithmic length suffices. Repeat a sufficiently large fixed number of those blocks to overcome the nuclear $N^{k+1}$ cost in (8) and the at most $n^k$ possible relative-start sets. Taking the maximum of the required fixed lower bounds on $r/\log N$ ensures all these estimates at once. Residual lengths are absorbed into the last logarithmic block as before, and the block bounds are uniform on the interval between a fixed logarithmic length and twice that length. This proves an arbitrarily small total for each finite small order. For the growing orders count at most $n^k\le(2N)^k$ possible subsets, ignoring disjointness; the preceding $N^{-A-1-2k}$ majorant is summable over $k\ge K_0$. The superexponential cutoff error has already been counted over all subsets. This proves (1).

The closing estimate uses a growing number of **auxiliary strips of the same original second orbit**, never independent sampling of its roots. The exact signed union over all relative shifts contains overlapping-window subsets and their intersections, not just the disjoint ones. In particular (1) cannot be used to replace that exact union by its linear term using positivity of the scalar affinity. A general overlapping-cluster estimate or another exact signed polynomial cancellation remains necessary. The original complete BGS scalar is not evaluated here.
