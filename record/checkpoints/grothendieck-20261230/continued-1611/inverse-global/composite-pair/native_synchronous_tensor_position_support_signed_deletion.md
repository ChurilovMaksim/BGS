# Actual linear-time synchronous tensor-position support deletion in the pair and higher moments

**Scope.** We retain precisely the actual physical U_N along all odd dimensions and the original **unmeasured** rooted cyclic trace expansions. The native all-unbarred plane Eulerian graph theorem (`native_uniform_plane_graph_stationary_signed_sum_and_pair_deletion.md`, source SHA `951ab86fc4e115888e415f26a1316e928842f77f8477e5379415b395ca54b10f`) gives, for every connected Eulerian directed multigraph M with m edges on k incident vertices, uniformly in those integers,

\[
 S_M(U_N)=\sum_{x_1,\ldots,x_k\in[N]}\prod_{(i,j)\in M}(U_N)_{x_i,x_j},
 \qquad |S_M(U_N)|\le D^m N^{-(m-k)/2},\quad D>1.\tag{P}
\]

This is the unrestricted signed physical sum (loops and multiplicity allowed), not an absolute path estimate. We transfer (P) to the **exact composite position alphabet of the two opposite shores**, where each date has ordered label (x_t,y_t) in [N]^2. The resulting signed cancellation applies to arbitrary linear clocks m~N, and removes all pairs with at most a sufficiently small fixed positive fraction of N distinct synchronous pair labels. In fact the estimate is uniform for any prescribed synchronizing date permutation in each shore, including a different permutation for each m,N, provided it is fixed before the labels are summed. There is also a fixed higher tensor-power form. This does not claim that common equality of two shores at the same pair of dates is equivalent to equality within either shore, nor to equality of their directed edge arrays, nor to an orbit encounter. No independent phases or Haar replacement are used. The remaining near-simple composite giant sector and full pair value are open.

## 1. Exact synchronized tensor equality patterns, with the original two shore signs

Fix a positive integer r independent of N, and a sign list epsilon_j in {+,-}, 1<=j<=r. Put U^(+)=U and U^(-)=entrywise conjugate U (not the adjoint). The actual tensor step Q= tensor_{j=1}^r U^(epsilon_j) on alphabet [N]^r has matrix entries equal to the product of those physical entries, and

\[
 \operatorname{Tr}Q^m=p_m^{r_+}\bar p_m^{r_-},\qquad p_m=\operatorname{Tr}U^m.
\]

In particular r=2 with opposite signs is exactly |p_m|², and even r with balanced signs is |p_m|^r. Expand this trace in rooted cyclic lists a_0,...,a_{m-1}, a_m=a_0 of composite positions. For a partition pi of the m chronological slots into k nonempty blocks, impose equality of the composite labels within each block, with no restriction on coincidences between blocks. Its quotient cycle is a connected Eulerian M_pi on k vertices with m edges. In the unrestricted graph sum of Q on this quotient, the r component labels of each vertex are independently summed over their full physical [N] ranges, simply by the definition of the product alphabet. Hence the exact identity and bound are

\[
 S_{M_\pi}(Q)=S_{M_\pi}(U)^{r_+}\overline{S_{M_\pi}(U)}^{r_-},\qquad
 |S_{M_\pi}(Q)|\le D^{rm}N^{-r(m-k)/2}.\tag{1}
\]

For the pair this unrestricted sum is nonnegative |S_M(U)|². This does **not** make exact-pattern contributions nonnegative: distinctness of the composite labels must still be imposed jointly. In particular we do not apply the all-unbarred phase Hessian estimate to a single mixed graph on shared one-shore coordinates. Factorization in (1) is exact before imposing distinctness, using independent summation variables within each tensor coordinate, not an independence hypothesis on the physical eigenphases.

Let E_pi(Q) denote the exact cyclic contribution whose composite equality partition is precisely pi. Partition Möbius inversion on the k quotient vertices imposes distinctness of their full r-tuples (not distinctness of each physical coordinate separately):

\[
 E_\pi(Q)=\sum_{\sigma\succeq\pi}\mu(\pi,\sigma)S_{M_\sigma}(Q),\qquad
 \mu(\pi,\sigma)=\prod_{B}(-1)^{|B|-1}(|B|-1)! ,\tag{2}
\]

where B ranges over sets of pi-blocks merged in one sigma-block. Each M_sigma retains m edges and has k_sigma<=k vertices, so (1) supplies an extra factor N^{-r(k-k_sigma)/2}. The exact weighted Möbius mass is

\[
 \sum_{\sigma\succeq\pi}|\mu(\pi,\sigma)|t^{k-k_\sigma}=\prod_{j=0}^{k-1}(1+jt).
\]

Indeed its coefficients count permutations by cycle support, and on inserting a successive element either add a singleton cycle (weight one) or insert into one of j existing cyclic positions (weight t). Equivalently this is the finite weighted partition identity in the plane source. Thus

\[
 |E_\pi(Q)|\le D^{rm}N^{-r(m-k)/2}\prod_{j=0}^{k-1}(1+jN^{-r/2})
 \le D^{rm}N^{-r(m-k)/2}e^{k^2/(2N^{r/2})}.\tag{3}
\]

In particular the same physical pair signs do not cause any difficulty in a *synchronous composite* graph. The opposite-shore no-gain example with shared single-shore labels in the plane source is not contradicted: it identifies labels across tensor coordinates, outside (1).

Define P_{m,k}^{(r,epsilon)} as the exact sum over rooted Q cycles with precisely k **distinct composite positions**. It is the sum of E_pi(Q) over all set partitions of the m rooted dates into k blocks; no cyclic rotation quotient, no extra factor m, and no quotient by repeated periods occur. Therefore

\[
 \boxed{|P_{m,k}^{(r,\epsilon)}|\le {m\brace k}D^{rm}N^{-r(m-k)/2}\exp(k^2/(2N^{r/2})).}\tag{4}
\]

We use this bound after summing each full signed equality pattern, not a phase-free path probability. For balanced signs in the natural common alignment the support subtotal is real by the interchange of plus and minus tensor coordinates, but it need not be positive.

### Uniform extension to prescribed date permutations on every shore

Choose arbitrary fixed permutations pi_j of the m rooted dates, one for each tensor coordinate (they may depend on m,N but not on the summed trajectories). In the original product of the r rooted physical traces, align the composite position at index t as a_t=(x^{(1)}_{pi_1(t)},...,x^{(r)}_{pi_r(t)}). The unrestricted sum over the original trajectories is unchanged; only the composite support selector has changed. For a prescribed composite equality partition rho, the jth physical cyclic edge from date u to date u+1 now joins the rho-blocks of pi_j^{-1}(u) and pi_j^{-1}(u+1). These edges form a connected Eulerian quotient cycle M_{j,rho} with the same m edges and k incident blocks, even when the different shores' quotient graphs are not equal. The corresponding unrestricted tensor graph sum is exactly product_j S_{M_{j,rho}}(U) for plus signs and their complex conjugates for minus signs. Applying (P) in each separate factor proves the same bound as (1); every coarsening has the same k_sigma across all shores, so (2)–(4) transfer verbatim. The count {m brace k} is unchanged.

All ensuing estimates are therefore uniform over any such prescribed alignment permutations, for each clock and dimension independently. The ordinary tensor trace description itself uses the natural common alignment; the permuted selectors are instead defined directly on its original rooted trajectory expansion. For different alignments a balanced-sign selector subtotal may be complex, but the stated absolute bound remains valid. No adaptively trajectory-chosen alignment or union over all permutations is claimed without paying its multiplicity.

## 2. Uniform all-length deletion: small support with any multiplicity, and square-root composite support at repeated-visit fraction

The estimates are stated for arbitrary deterministic subsets of the (m,k) ranges below, since they use the sum of the absolute **full support-subtotals** in (4). They are not estimates for arbitrary individual masked paths inside a given exact support count.

**All small supports.** Fix 0<c<1/log D and K=floor(c log N). Write m=k+e, e>=0. A partition into k classes is encoded injectively by its k minimal representatives and the k-valued class assignments for the other e slots, hence {k+e brace k}<=binom(k+e,k) k^e. Therefore (4) and the binomial series yield

\[
 \sum_{m\ge k}|P_{m,k}^{(r,\epsilon)}|\le e^{k^2/(2N^{r/2})}D^{rk}(1-D^r k/N^{r/2})^{-(k+1)}.
\]

For k<=K the latter two factors aside from D^{rk} are 1+o(1) uniformly. Summing and taking the physical normalized moment scale N^{-r},

\[
 N^{-r}\sum_{m\ge1}\sum_{1\le k\le\min(m,K)} |P_{m,k}^{(r,\epsilon)}|
 \le N^{-r+rc\log D+o(1)}=o(1).\tag{5}
\]

No damping by a clock weight is needed here; in particular this remains valid with any uniformly bounded temporal weight.

**Fixed repeated-visit fraction.** Fix 0<delta<1. Use {m brace k}<=k^m/k!<=e^k k^{m-k} (count surjections and use the elementary factorial lower bound). Choose a fixed 0<eta<1 sufficiently small that

\[
 \alpha:=D^r e^{1+\eta/2}\eta^\delta<1.
\]

For all m>=k>=1 satisfying k<=eta N^{r/2} and k<=(1−delta)m, (4) implies

\[
 |P_{m,k}^{(r,\epsilon)}|\le D^{rm}e^{(1+\eta/2)k}(k/N^{r/2})^{m-k}\le\alpha^m.\tag{6}
\]

There are at most m such k, regardless of N. Thus their contribution at the physical N^{-r} moment normalization summed over all m is at most N^{-r} sum_{m>=1}m alpha^m=O(N^{-r}), uniformly with any bounded temporal weights. Restricted to any fixed Heisenberg band aN<=m<=bN, 0<a<b<infinity, the contribution is O(exp(−c_a N)), including the polynomial factors from summation. The cutoff eta N^{r/2} is the square-root of the *composite* alphabet size N^r, rather than of N. For r=2 it is genuinely a linear physical support.

## 3. Actual canonical pair and Abel energy at linear clocks

For r=2 take signs (+,-), P_{m,k}=P_{m,k}^{(2,+,-)}, so sum_k P_{m,k}=|p_m|² exactly, and

\[
 V_N=N^{-2}\sum_{m\in I_N} w_m\sum_kP_{m,k},\qquad
 L_N(s)=N^{-2}\sum_{m\ge1}e^{-2sm/N}\sum_kP_{m,k}.
\]

Here I_N=[5N/4,7N/4]∩Z and w_m is the actual canonical nonnegative bounded tent-squared weight; the proof in fact works for any fixed positive Heisenberg band with bounded weights. Given such a band [aN,bN], choose delta=1/2 and eta as in (6). Take a fixed lambda>0 with lambda<=min(eta,a/2). Then every k<=lambda N automatically satisfies (6) on that band, so

\[
 \left|N^{-2}\sum_{m\in I_N}w_m\sum_{k\le\lambda N} P_{m,k}\right|\le e^{-cN}.\tag{7}
\]

After shrinking c if necessary this holds for all large odd N. Thus the literal canonical V_N can discard **every pair of synchronous physical position trajectories using at most lambda N distinct ordered pair positions**, even for any prescribed relative date permutation per clock. This is a linear support restriction on the exact signed unmeasured pair, not a restriction to a short-total-clock surrogate. For the Abel statistic one may delete simultaneously the all-small-support selector (5) and the repeated-fraction selector (6), by taking their union (each support-clock pair counted once). Its absolute error is at most N^{-2+2c log D+o(1)}+O(N^-2)=o(1). No pair-energy bound or uniform integrability is used.

## 4. Higher common-clock moments: only O(m/log N) repeated composite dates survive at linear clock

Fix r>2 and a band aN<=m<=bN (r even with balanced signs gives the actual positive |p_m|^r moment). Let beta=r/2−1>0 and fix gamma>(r log D+1)/beta. Write e=m−k. For every k<=m<=bN, (4) gives

log |P_{m,k}^{(r,epsilon)}| <= r m log D + k + e log(k/N^{r/2}) + k²/(2N^{r/2})
<= m(r log D+1+o(1)) − (beta log N−log b)e.

If the subtotal is zero the bound is immediate without logarithms. Uniformly on the band k²/N^{r/2}=o(m) because r>2. Hence for e>=gamma m/log N the last exponent is <=−c m for some fixed c>0 and all sufficiently large N. Summing at most m support classes and the O(N) clocks, with the natural normalized moment weight N^-r, again costs only a polynomial times an exponential. In particular the entire true normalized |p_m|^{2q} common-clock higher-moment contribution on a fixed Heisenberg band is unchanged up to exponentially small additive error by retaining only cycles on the composite N^{2q} alphabet with fewer than gamma m/log N repeated dates, for every fixed q>=2. This only addresses repetitions simultaneous in **all** r tensor coordinates; it neither makes each one-shore path simple nor computes the surviving almost-simple tensor support total. It is not a bound for unbalanced mixed graph coordinates shared across different shores.

## 5. Relation to earlier position and orbit decompositions; actual remaining obstacle

The established physical cyclic return/short-window removal (`physical_native_cyclic_short_return_removal.md`, TRACE732/733) uses one-shore prescribed returns and fixed insertion sampling, with short kept segments. TRACE1391 `native_eulerian_equal_edge_exponential_forced_coherent_compensation.md` concerns pairs with equal directed edge multisets, with large internal coherent compensation. Neither restriction is the ordered-pair equality pattern here: here two aligned dates t,t' coincide precisely if **all** their corresponding physical tensor coordinates agree, and we use simultaneous full-span rooted graph sums followed by exact Möbius inversion on the joint alphabet. We use the new all-unbarred plane bound (P) in each separate factor; no old one-shore return estimate is promoted to an independent-shore random law. The composite support is also not a condition on an orbit force radical, phase-space proximity, or a decomposition by matching primitive periods.

At m of order N, the very large support k close to m remains in (4) without sufficient suppression; D^{rm} need not be small. Even for a fixed exact composite partition, its signed subtotal need not be nonnegative after Möbius inversion. The factorization before imposing distinctness cannot be used to replace the sum over retained near-simple support patterns by a positive independent-label ensemble result. In particular (7) is a genuine strict subfamily signed cancellation on the full original pair formula, but it does not prove V_N=8/3, J2=−4/3, or weak Sine₂. The surviving large nearly distinct synchronous composite cycles still require an actual phase-cancellation mechanism.
