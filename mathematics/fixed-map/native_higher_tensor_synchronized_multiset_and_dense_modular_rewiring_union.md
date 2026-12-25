# Complete growing-order synchronized multiset coherent transfer and dense modular single-cycle cancellation

**Registry:** BGS-TRACE-1371.

## Synchronized multiset transfer and dense modular rearrangements {#sec:synchronized-multiset-dense-rewiring}

The uniform singular gap and the polynomial entry bound of the kick-basis transition together control a complete coherent multiset-matched tensor sector. There is no assumption of a fixed pairing permutation across clocks. We first prove the relevant dimension-free tensor estimate and then return to pairs of original single cyclic words through their modular clock partitions.

::: lemma
[]{#lem:tensor-cycle-mismatch label="lem:tensor-cycle-mismatch"} Let $M$ be unitary, $P_{ij}=|M_{ij}|^2$, and $p=\max_{ij}P_{ij}$. For $\theta\in S_k$, define on ordinary Euclidean tuple space $$K_\theta(t,s)=\prod_{a=1}^k M_{t_a,s_a}
                         \overline{M_{t_a,s_{\theta(a)}}}.$$ If $c_\ell$ are the lengths of the nontrivial cycles of $\theta$, then $$\|K_\theta\|\le \prod_\ell p^{(c_\ell-1)/2}
                    \le p^{r(\theta)/4},\qquad
 r(\theta)=\#\{a:\theta(a)\ne a\}.$$ A fixed point is the ordinary stochastic factor $P$.
:::

::: proof
*Proof.* The kernel is a tensor product over cycles, up to simultaneous coordinate reorderings. For a cycle of length $d\ge2$, reindex the conjugate factors and reverse the cycle orientation to the cyclic kernel $$B_d(k,i)=\prod_{j=1}^d M_{k_j,i_j}\overline{M_{k_{j+1},i_j}},
 \qquad k_{d+1}=k_1.$$ Transposition and reindexing preserve the singular norm. Compare the open chain $$L_n(k_0,\ldots,k_n;i_1,\ldots,i_n)
     =\prod_{j=1}^n M_{k_{j-1},i_j}\overline{M_{k_j,i_j}} .$$ It satisfies $\|L_1f\|^2=\|M\operatorname{diag}(f)M^*\|_{\rm HS}^2=\|f\|^2$. For $n\ge2$, summing the squared output first over $k_0$ uses exact column unitarity and leaves $$\sum_{k_1,\ldots,k_n}\sum_{i_1}
       P_{k_1,i_1}|(L_{n-1}f_{i_1})(k_1,\ldots,k_n)|^2
   \le p\sum_{i_1}\|L_{n-1}f_{i_1}\|^2 ,$$ where $f_{i_1}$ denotes the corresponding slice of the input. Hence inductively $\|L_n\|^2\le p^{n-1}$. In the cyclic kernel, Cauchy--Schwarz over $i_1$ costs at most $\sum_{i_1}P_{k_1,i_1}P_{k_2,i_1}\le p$. The remaining squared sum over outputs is bounded by $\sum_{i_1}\|L_{d-1}f_{i_1}\|^2$, with the open chain ordered $k_2,\ldots,k_d,k_1$. Thus $\|B_d\|^2\le p^{d-1}$. Multiplication over cycles proves the result, using $d-1\ge d/2$ for $d\ge2$. ◻
:::

## The complete synchronized multiset sector

::: theorem
[]{#thm:synchronized-growing-degree label="thm:synchronized-growing-degree"} Let $M=M_N'$ be the actual bare cat in the generator eigenbasis, $U=Z_tM$ for arbitrary real common coupling $t$, and put $Q_k=\operatorname{Ad}(U^{\otimes k})$. On ordinary Hilbert--Schmidt space on $\mathcal H_N^{\otimes k}$, let $D$ be the orthogonal coordinate projection retaining the matrix unit $E_{i,j}$, $i,j\in[N]^k$, exactly when $i,j$ have identical multisets.

There are fixed $\epsilon_0>0,\rho_1<1$ such that for $1\le k\le N^{\epsilon_0}$ and all sufficiently large $N$, the compression $T_k=DQ_kD$ on $\operatorname{ran}D$ fixes the $k!$-dimensional space $\mathcal W_k$ of permutation operators, and $$\|T_k|_{\operatorname{ran}D\cap\mathcal W_k^\perp}\|\le\rho_1 .$$ Writing $m\in[aN,bN]$ on any fixed positive Heisenberg band, this gives $$\operatorname{Tr}(DQ_k)^m
        =k!+O(k!N^k\rho_1^m)=k!+O(e^{-cN}).$$ Moreover there is a fixed $\alpha>0$ such that the complete signed subtotal of the $2k$-word expansion with mismatching source-target multisets at at most $\lfloor\alpha m\rfloor$ synchronized clocks is also $k!+O(e^{-c'N})$. All these estimates are uniform in the indicated degrees and real common couplings.
:::

::: proof
*Proof.* Write $p_N=\max P_{ij}\le CN^{-c_0}$ for the established uniform entry bound, and $\|P|_{\mathbf1^\perp}\|\le\rho<1$ for the established singular gap. The permutation action is $(\pi i)_a=i_{\pi^{-1}(a)}$. For each $\pi\in S_k$, let $J_\pi e_i=E_{i,\pi i}$ be the tuple-space isometry. Its ranges may overlap when some labels are repeated. Fix a total ordering of $S_k$ and assign each multiset-matched coordinate pair to the first admissible permutation. Let $D'_\pi$ be the resulting disjoint coordinate projections, and $R_\pi=J_\pi^*D'_\pi J_\pi$ their tuple-space masks. They partition $D$ exactly, and each contains all coordinates of distinct-label tuples for its permutation.

In this orthogonal direct-sum decomposition, before the ownership masks, the block is $$\langle J_\pi e_t,Q_kJ_\sigma e_s\rangle
  =\prod_a U_{t_a,s_a}
       \overline{U_{t_{\pi^{-1}(a)},s_{\sigma^{-1}(a)}}}
  =\prod_a M_{t_a,s_a}
       \overline{M_{t_a,s_{\sigma^{-1}\pi(a)}}}.$$ The kick phases cancel because the output multisets are equal. Thus the diagonal owned block is $R_\pi P^{\otimes k}R_\pi$, and the off-diagonal block is $R_\pi K_{\sigma^{-1}\pi}R_\sigma$. By Lemma [\[lem:tensor-cycle-mismatch\]](#lem:tensor-cycle-mismatch){reference-type="ref" reference="lem:tensor-cycle-mismatch"}, both row and column sums of the off-diagonal block norms are bounded by $$B_k=\sum_{r=2}^k k^r p_N^{r/4}
      \le \frac{(kp_N^{1/4})^2}{1-kp_N^{1/4}}$$ when $kp_N^{1/4}<1$, since at most $k^r$ permutations move exactly $r$ positions. The scalar Schur estimate on the vector of block norms thus bounds the complete off-diagonal operator norm by $B_k$.

Put $e=N^{-1/2}\mathbf1,\ v=e^{\otimes k}$, and normalized permutation vectors $$W_\pi=J_\pi v=N^{-k/2}\sum_i E_{i,\pi i},\qquad
 v'_\pi=J_\pi R_\pi v,\qquad d_\pi=W_\pi-v'_\pi.$$ Each $W_\pi$ is a normalized permutation operator, so $Q_kW_\pi=Q_k^*W_\pi=DW_\pi=W_\pi$. Thus $\mathcal W_k=\operatorname{span}\{W_\pi\}$ reduces the compression. Its dimension is $k!$ for $N\ge k$, as the supports on distinct-label tuples are disjoint for different permutations.

The $d_\pi$'s have nonnegative coordinates and are supported only on repeated-label tuples. Consequently $$\|d_\pi\|^2\le k(k-1)/(2N),\qquad
 0\le\langle d_\pi,d_\sigma\rangle
 \le\langle W_\pi,W_\sigma\rangle
 =N^{\#\operatorname{cycles}(\pi^{-1}\sigma)-k}.$$ For $\pi\ne\sigma$ the last expression is at most $N^{-r(\pi^{-1}\sigma)/2}$. The Gram row sums of the $d_\pi$'s are therefore at most $$\frac{k^2}{2N}+\sum_{r\ge2}(k/\sqrt N)^r=O(k^2/N)
 \qquad (k/\sqrt N\le1/2).$$ In particular their synthesis operator has squared norm $O(k^2/N)$ by Schur's estimate. This uniform Gram bound avoids summing separate repeated-tuple errors over $k!$ vectors.

For any unit $x\in\operatorname{ran}D\cap\mathcal W_k^\perp$, write $x_\pi=J_\pi^*D'_\pi x$. Its scalar coefficients are $\alpha_\pi=\langle v,x_\pi\rangle
 =\langle v'_\pi,x\rangle=-\langle d_\pi,x\rangle$, so $\sum_\pi|\alpha_\pi|^2=O(k^2/N)$. The tensor product $P^{\otimes k}$ has norm at most $\rho$ on $v^\perp$, by the orthogonal tensor decomposition into scalar and centered factors. Hence the block-diagonal compression $A$ has $$\|Ax\|^2
 \le\sum_\pi\big(\rho^2\|x_\pi\|^2+
                   (1-\rho^2)|\alpha_\pi|^2\big)
 \le\rho^2+Ck^2/N .$$ Combining the off-diagonal bound yields $\|T_kx\|\le\sqrt{\rho^2+Ck^2/N}+B_k$. For any fixed $\epsilon_0<\min(c_0/8,1/4)$, both errors vanish uniformly throughout $k\le N^{\epsilon_0}$. This proves the uniform gap on the reducing complement.

In $\operatorname{ran}D\oplus\ker D$, the operator $DQ_k$ is block upper triangular with diagonal blocks $T_k,0$. Hence its $m$-th trace is that of $T_k^m$. Its invariant part contributes $k!$; the remaining rank is at most $k!N^k$, and its norm is at most $\rho_1^m$. Since $\log(k!N^k)=o(N)$ in the stated range, the trace estimate follows. The matrix-unit expansion enforces equality of the two multisets at each clock, as a true coordinate projection without any pairing multiplicity.

For the missed-clock extension put $F(z)=(D+z(I-D))Q_k$, contractive for $|z|\le1$. The trace coefficient of $z^j$ in $F(z)^m$ is exactly the selected signed subtotal with $j$ mismatching clocks. The polynomial restriction to $\mathcal W_k$ is identically the identity. On its complement $\|F(0)^2\|\le\rho_1$: the first factor projects to the gapped range and the second applies its compression. For the fixed radius $r_0=(1-\rho_1)/4$, a two-factor telescope gives $\|F(z)^2|_{\mathcal W_k^\perp}\|\le q=(1+\rho_1)/2<1$ on $|z|\le r_0$. The centered sum of coefficients through $j\le\lfloor\alpha m\rfloor$ is at most $$\frac{N^{2k}}{1-r_0}r_0^{-\lfloor\alpha m\rfloor}
          q^{\lfloor m/2\rfloor}$$ by Cauchy's estimate on that circle. For sufficiently small fixed $\alpha>0$ this is exponentially small on the band since $k\log N=o(m)$. ◻
:::

## A two-single-cycle consequence with arbitrary dense column permutations

The synchronized compression can be applied with a nontrivial boundary permutation so that the source and target each remain a single original cyclic word, rather than $k$ independent closed words. Suppose $m=kH$, and write the positions of a rooted word as $aH+t$, $0\le a<k,\ 0\le t<H$. Its modular column at $t$ is the multiset of the $k$ labels at these positions. Thus independent permutations of the labels within columns may produce a dense rearrangement, including changes at every successive column and no long contiguous matching substrings.

::: theorem
[]{#thm:native-dense-modular-column-union label="thm:native-dense-modular-column-union"} There exist fixed $\alpha,\epsilon>0$ such that on $m\in[aN,bN]$, $m=kH$ with $1\le k\le N^\epsilon$, the complete signed once-counted subtotal of pairs of rooted length-$m$ words admitting some cyclic relative offset with at most $\lfloor\alpha H\rfloor$ unequal modular columns equals $$m+O_D(N^{-D})$$ for every fixed $D>0$, uniformly in the stated clocks, degrees and all real common couplings. In particular the entire distinct nonrotation part of this union has signed subtotal $O_D(N^{-D})$. The same statement holds when no unequal columns are allowed.
:::

::: proof
*Proof.* First fix one offset, taken to be zero by re-rooting the target word. View the two original single cyclic words as two $k$-row arrays of $H$ columns. Each consecutive-column edge has exactly a matrix element of $Q_k$ from Theorem [\[thm:synchronized-growing-degree\]](#thm:synchronized-growing-degree){reference-type="ref" reference="thm:synchronized-growing-degree"}. At the final column there is an edge from the end of each row to the beginning of the next row of the original cyclic word. Let $\mathcal R_{\sigma,\pi}E_{i,j}=E_{\sigma i,\pi j}$, with $\sigma,\pi$ the two $k$-cycles on row indices, orienting their inverses as the row successors in the convention $U_{i,j}$ for an edge. This boundary operation is unitary, commutes with $Q_k$ by separate copy permutation covariance, and commutes with $D$ because independent permutations of two tuples preserve equality of their multisets. It preserves $\mathcal W_k$ and its orthogonal complement.

The exact matrix-unit trace for this one-offset selection is $$\operatorname{Tr}\big((DQ_k)^H\mathcal R_{\sigma,\pi}\big).$$ Indeed at each internal column use $Q_k$, and at the cyclic seam use $Q_k\mathcal R_{\sigma,\pi}$; this closes precisely the original two single $m$-cycles. On $\mathcal W_k$, the boundary operator maps $W_\gamma$ to $W_{\pi\gamma\sigma^{-1}}$. In the permutation basis its trace is the number of fixed $\gamma$, or equivalently the number of conjugators of the $k$-cycle $\sigma$ to the $k$-cycle $\pi$. This is $k$, the order of the centralizer of a $k$-cycle, including $k=1$. The centered trace costs at most $N^{2k}\rho_1^{H-1}$; this is negligible because $k\log N=o(H)$ for $k^2\log N=o(m)$, as holds for $\epsilon<1/4$.

For permitted unequal columns take the same trace polynomial with $F(z)=(D+z(I-D))Q_k$ in place of $DQ_k$. Each coefficient selects exactly the corresponding number of unequal columns, with the true boundary wiring. The invariant term is the constant $k$, and Cauchy's estimate on the fixed disk of the preceding theorem bounds the other coefficients up to $J=\lfloor\alpha H\rfloor$ by $$\frac{N^{2k}}{1-r_0}r_0^{-J}q^{\lfloor H/2\rfloor}=O(e^{-cH})$$ for sufficiently small fixed $\alpha$. Thus each prescribed relative offset has complete signed subtotal $k+O(e^{-cH})$.

It remains to count the union once. Shifting the target offset by a multiple of $H$ permutes labels within its columns, leaving the condition unchanged; hence there are $H$ offset residues to consider. A source admitting a target at two distinct residues must agree with a nontrivial cyclic shift of its own column-multiset word on all but at most $2J$ column positions. Indeed if $S_t=T_{t+d_1}$ and $S_u=T_{u+d_2}$, except respectively in sets of cardinality at most $J$, take $u=t+d_1-d_2\bmod H$ and combine the two equalities.

The column equality graph has at most $H/2+2J$ components: the full translation graph has at most $H/2$ cycles and each omitted constraint increases the component count by at most one. Each imposed multiset equality can be witnessed by a permutation of its $k$ labels. Taking a spanning forest in each column equality component transports the $k$ formal root labels to all its columns. Thus for each set of permutation witnesses the induced graph on the original $m$ time positions has at most $k(H/2+2J)$ components, and at least $m/2-2kJ$ distinct slots are forced to equal earlier slots after choosing the earliest representative. Repeated label values cause no increase of the component count. There are at most $(k!)^H$ choices of the permutation witnesses. Under the actual squared source weight $|W_{\mathbf i}|^2=\prod P_{i_t i_{t+1}}$, a forced-slot condition costs at most $Np_N^{m/2-2kJ}$: drop the closing factor, sum free slots by the row-stochastic identity, and bound each forced step by $p_N$. Summing offsets, omitted constraints and witnesses gives $$S_{\rm amb}\le HN\,2^H(k!)^H p_N^{m/2-2kJ}.$$

For each offset the relation has both row and column degree at most $$D_J=\sum_{h\le J}\binom Hh(k!)^{H-h}N^{kh}\le2^H(k!)^H N^{kJ}.$$ A matched column can have at most $k!$ orderings of its prescribed labels, and an unmatched column at most $N^k$. By applying Cauchy--Schwarz to the ambiguous source and target squared weights separately, the absolute contribution from those source ambiguities in each offset is at most $D_J(S_{\rm amb}\operatorname{Tr}P^m)^{1/2}$. Every overcounted pair has an ambiguous source. The total absolute correction for changing to once-counting is at most $H$ times this bound. Since $\operatorname{Tr}P^m\le N$, its logarithm is at most $$O(\log N)+\tfrac32H\log2+\tfrac32H\log(k!)
            +kJ\log N-(m/4-kJ)\log(1/p_N).$$ By $H\log(k!)\le m\log k,\ kJ\le\alpha m,\ p_N\le CN^{-c_0}$, the coefficient of $m\log N$ is at most $\tfrac32\epsilon+\alpha-c_0(1/4-\alpha)$, up to $O(1/\log N)$. Choose $\epsilon<\min(\epsilon_0,1/4,c_0/100)$ and $\alpha$ sufficiently small also for the fixed-radius Cauchy estimate; this coefficient is strictly negative. The ambiguity correction is therefore superpolynomially small. Summing the $H$ prescribed-offset subtotals gives $Hk=m$ with negligible error, and exact once-counting gives the stated conclusion.

Every ordinary cyclic partner is contained in this union, because aligning it exactly gives column equality. Its true once-counted subtotal is $m+O_D(N^{-D})$ by the established repetition estimate and uniform $P$ mixing. Subtracting it proves the distinct-sector assertion. ◻
:::

For $k=2$, this theorem already permits independent swaps of the labels at opposite time positions in every column of two half-length blocks, together with a positive allowed fraction of entirely changed columns. For growing $k$ it includes arbitrary independently changing column permutations and all repeated labels. The argument does not assume long contiguous matching blocks. It does require the exact modular factorization $m=kH$ and corresponding column-wise multiset agreement. An arbitrary globally equal-occupation pair need not satisfy that condition for any of these factorizations; the theorem does not identify its signed contribution or the unrestricted unmarked form factor.

## Staggered two-block multiset alignment at odd clocks {#sec:native-staggered-odd-block-alignment}

The exact divisible-clock construction also has a staggered two-block counterpart at odd clocks. It requires a different boundary and ambiguity calculation, since the unequal row lengths destroy the modular group of offsets.

Let $m=2L+1\in[aN,bN]$ and form source column multisets $S_t=\{i_t,i_{t+L+1}\}$, $0\le t<L$, with singleton $i_L$. At relative offset $d\bmod m$, the target columns are $\{j_{t+d},j_{t+L+1+d}\}$, with singleton $j_{L+d}$; all labels are cyclic. Require the corresponding multisets to agree except at $J=\lfloor\alpha L\rfloor$ columns, with the singleton labels unrestricted.

::: theorem
[]{#thm:native-staggered-odd-block-alignment label="thm:native-staggered-odd-block-alignment"} For a sufficiently small fixed $\alpha>0$, the complete once-counted signed subtotal of all rooted pairs admissible at some offset is $m+O(N^{-1})$ uniformly at odd Heisenberg clocks for the literal coupling $\tau$. Uniformly in any real common $t$, it is $m+O(mN^{-c_0})+O(N^{-1})$, where $c_0>0$ is the uniform entry-bound exponent. The pure cyclic relation is contained in this union and has subtotal $m+o(1)$. Thus the distinct-nonrotation part is $o(1)$ per odd clock at the literal coupling, and its normalized canonical weighted sum is $o(1)$ uniformly for real $t$.

Together with the two equal blocks at even clocks, this gives a complete dense block-rearrangement deletion at every Heisenberg clock. It does not cover arbitrary globally equal occupations or the unrestricted canonical statistic.
:::

::: proof
*Proof.* Use the exact two-copy multiset projection $D$ and $Q_2=\operatorname{Ad}(U^{\otimes2})$. Its reducing fixed sector is $\mathcal W=\operatorname{span}\{W_0,W_1\}$, where $W_0=I/N,W_1=S/N$ in ordinary Hilbert--Schmidt norm and $S$ is the swap. Their Gram off-diagonal is $1/N$; the synchronized theorem gives a uniform singular gap on the reducing complement inside $D$.

For a prescribed offset, re-root the target to zero. The consecutive two-column transitions are $U^{\otimes2}$. At the boundary, the first row passes from $i_{L-1}$ through the free singleton $i_L$ to $i_{L+1}$, and the second from $i_{2L}$ to $i_0$. Summing the free singleton in each word is exactly the product $U^2$. Thus the boundary matrix in the row-to-next convention is $$(U^2\otimes U)S=U^{\otimes2}(U\otimes I)S .$$ With $B=\operatorname{Ad}((U\otimes I)S)$, the exact paired generating trace is $$\operatorname{Tr}_{\mathrm{HS}}(F(z)^L B),\qquad
 F(z)=(D+z(I-D))Q_2 .$$ Its coefficient of $z^j$ is the complete same-offset subtotal with $j$ mismatched pair columns. The singletons have been summed independently at their actual amplitudes. The multiset projection is a union of matrix-unit coordinates, so there is no pairing multiplicity.

The operator $B$ need not preserve $\mathcal W$, but $F(z)$ reduces it and is identity there. The boundary trace thus splits into the compression of $B$ to $\mathcal W$ and a complementary trace. In particular $B W_0=W_0$, so $$\langle W_1,B W_1\rangle_{\mathrm{HS}}
  =N^{-2}\operatorname{Tr}(S^*(U\otimes U^*)S)=|\operatorname{tr}_N U|^2,
 \quad \langle W_0,B W_1\rangle=1/N.$$ Using the orthonormal basis $W_0,(W_1-N^{-1}W_0)/\sqrt{1-N^{-2}}$, the invariant trace is exactly $$\beta_N(t)=1+\frac{|\operatorname{tr}_N U_N(t)|^2-N^{-2}}{1-N^{-2}}.
 \label{eq:native-staggered-boundary-trace}$$ At literal $\tau$, the established original-family short-time trace bound at clock one gives $\beta_N(\tau)=1+O(N^{-2})$. At arbitrary real $t$, $|\operatorname{tr}_N U_N(t)|\le N^{-1}\sum_i|M'_{ii}|\le\sqrt{p_N}$, with $p_N=\max P_{ij}\le CN^{-c_0}$, giving the asserted weaker uniform guard.

On the complement of $\mathcal W$, the synchronized gap and two-factor telescope give $\|F(z)^2\|\le q<1$ on a fixed small disk $|z|\le r_0$. Although $B$ may mix the two spaces, the off-block entries do not affect the trace of the block-diagonal powers of $F$, and the boundary norm is one. Hence Cauchy's coefficient bound through $J$ is $$N^4(1-r_0)^{-1}r_0^{-J}q^{\lfloor L/2\rfloor}=O(e^{-cL})$$ for a sufficiently small fixed $\alpha$. A prescribed offset subtotal is therefore $\beta_N(t)+O(e^{-cL})$. Every offset gives the same subtotal by cyclic root invariance.

#### Ambiguous offsets.

There are $m$ offset candidates in the staggered partition. Put $a_*=L+1\bmod m$, so $2a_*=1\bmod m$; each non-singleton source position $s$ has a paired position $s'$ at displacement $a_*$ or $-a_*$. For an admissible offset $d$, choose its bad-column set and one of the two bijections in each good column to the corresponding target pair, matching equal labels. This defines a partial bijection $\phi_d$ excluding the singleton and at most $2J$ other positions; on each paired source column, $\phi_d(s)$ is simultaneously either $s+d$ or $s'+d$ according to its chosen swap status. Repeated labels cause no difficulty: any valid bijection is enough.

If two distinct offsets $d_1,d_2$ are admissible for a target, their image intersection has at least $m-2-4J$ positions. Each common target position $u$ induces a directed equality edge from $\phi_{d_1}^{-1}(u)$ to $\phi_{d_2}^{-1}(u)$ among source positions. The graph has indegree/outdegree at most one. A self-loop can occur only when the two witnesses have opposite swap statuses and $d_2-d_1=\pm a_*$; in that case at most one self-loop occurs per column, since both paired positions could be loops only if $a_*=-a_*\bmod m$, impossible. Thus at least $L-1-4J$ edges are nontrivial. After removing loops, the graph consists of directed paths and cycles, including two-opposite-edge cycles. Its undirected equality rank is at least half its nontrivial edge number: each path has rank its edge number and a cycle of length $\ell\ge2$ has rank $\ell-1\ge\ell/2$. Consequently at least $(L-1-4J)/2$ source positions are forced to equal an earlier chronological representative in their equality component.

For any fixed witness, drop the closing stochastic transition in the source-square path weight and sum chronologically, using the entry bound at forced positions and row sum one at free positions. This costs at most $N p_N^{(L-1-4J)/2}$. There are at most $m^2$ offset pairs and $2^L$ bad sets and $2^L$ swap choices per offset. Hence the ambiguous-source weight is at most $$S_{\rm amb}\le m^2\,2^{4L} N p_N^{(L-1-4J)/2}.$$ At each fixed offset the relation has both row and column degree at most $$D_J\le N\sum_{j\le J}\binom Lj2^{L-j}N^{2j}
       \le N4^L N^{2J},$$ counting the unrestricted singleton, arbitrary labels at missing pairs, and two reorderings at good pairs. As before, Cauchy--Schwarz bounds the absolute subtotal from ambiguous sources at that offset by $D_J(S_{\rm amb}\operatorname{Tr}P^m)^{1/2}$. Sum over the $m$ offsets. With $p_N\le CN^{-c_0}$, its logarithm is bounded above by $$m\log N\,[\alpha(1+c_0/2)-c_0/8]+O(m+\log N).$$ Choose $\alpha<c_0/[16(1+c_0)]$ in the Cauchy corridor. This overcount correction is $O(e^{-c m\log N})$, because every multiply-counted pair has an ambiguous source.

The offset sum is $m\beta_N(t)+O(me^{-cL})$, so the once-counted union satisfies the claimed bounds by [\[eq:native-staggered-boundary-trace\]](#eq:native-staggered-boundary-trace){reference-type="eqref" reference="eq:native-staggered-boundary-trace"}. Every pure cyclic rotation belongs to the union at its matching physical offset; its already proved once-counted subtotal is $m+O_D(N^{-D})$ for every fixed $D>0$. Subtract to obtain the distinct remainder. At arbitrary real $t$, summing over $O(N)$ Heisenberg clocks with bounded weights and dividing by $N^2$ sends $O(mN^{-c_0})$ to $o(1)$. The even-clock two-block theorem supplies the complementary parity. ◻
:::

In this sector the target can swap the members of each staggered pair independently, at an unrestricted density of such swaps, and additionally change all labels in a fixed positive fraction of columns. Thus it need not be close to any single rotation in ordinary Hamming distance. The cancellation is nevertheless restricted to pairs admitting this alignment; the remaining unmarked coherent sum is not evaluated.
