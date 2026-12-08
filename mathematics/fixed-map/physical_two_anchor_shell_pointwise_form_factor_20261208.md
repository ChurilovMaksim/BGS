# A single shell of two anchored matches measures the unmarked form factor

**Scope.** The original, deterministic kicked cat at fixed \(\tau=10^{-80}\), odd \(N\), and integer \(N<m<2N\). We do not change the kick, average over translations, assume Sine₂, or discard intersecting target placements. The estimate below holds at individual time powers. It identifies exactly where a form factor can be measured; it does not yet predict its value.

## Definitions and result

Write \(B_w=W_wM_N\), \(U=U_N=\sum_w\alpha_w B_w\), \(p_w=|\alpha_w|^2\), and \(t_j=N^{-1}\operatorname{Tr}(U^j)\) for \(j\in\mathbb Z\). The coefficients satisfy \(\sum_w p_w=1\). The finite complex set function \(\nu\) sums the original Weyl-word-pair terms in \(|\operatorname{Tr}U^m|^2\) over ordered pairs of cyclically indexed words, with the clocks retained. For an event not invariant under exchanging the words, its signed real contribution is \(\operatorname{Re}\nu\).

Use the [ordinary near-match sector](physical_weyl_dihedral_ramp_20261208.md) \(F=\bigcup_j F_j\): \(F_j\) allows at most \(\delta m\) mismatches at relative cyclic shift \(j\), with the original fixed \(\delta\). Fix \(\epsilon>0\). Prescribe two adjacent intervals of source clocks \(A=[0,a)\) and \(B_T=[a,m-T)\), with \(T\ge0\), \(b=m-a-T\) and \(\min(a,b)\ge(\delta+\epsilon)m\). For any source interval \(I\) write \(G_I\) for the event that the ordered labels on \(I\) agree exactly with a consecutive target interval at **some** of its \(m\) starts. Define
\[
  H_T=(G_A\cup G_{B_T})\setminus F.
\]
At fixed \(a\) these sets increase with \(T\). For adjacent admissible \(T-1,T\), define the shell \(D_T=H_T\setminus H_{T-1}\). Thus neither an ordinary near-match nor an \(A\)-match occurs, and the longest matching prefix of the source starting at \(a\), over all target starts, has exactly \(b\) letters. Every pair in this definition is counted once.

**Theorem.** For some \(\eta>0\) supplied by the fixed-kick collision estimate below,
\[
  \nu(H_T)=-m\sum_{d=1}^T|t_d|^2+O_{\tau,\epsilon}(N^{-\eta/2}),
  \qquad
  \nu(D_T)=-m|t_T|^2+O_{\tau,\epsilon}(N^{-\eta/2}).
\]
The bounds are uniform over all stated lengths; \(T=0\) is allowed in the cumulative formula. In particular
\[
  \frac{|\operatorname{Tr}U^T|^2}{N}
     =-\frac{N}{m}\operatorname{Re}\nu(D_T)+O_{\tau,\epsilon}(N^{-\eta/2}).
\]
The admissible \(T\)'s include \(T>N\) when the remaining two anchors can both meet their length lower bound. No claim is made for all \(T\) at a single fixed \(a,m\).

## 1. Count all placements before separating their geometries

The [switched-sector proof, §§1–4](physical_modular_switched_exterior_one_cycle_20261208.md) supplies the following inputs: \(p_{\max}\le C_\tau N^{-c_0}\); the matched channel \(D(X)=\sum_w p_w B_wXB_w^*\) obeys \(\|D^h-J\|_{\mathrm{HS}\to\mathrm{HS}}\le q_\tau^h\), with \(J(X)=N^{-1}\operatorname{Tr}(X)I\) and \(q_\tau<1\); the signed all-target single-anchor union outside \(F\) is exponentially small for each admissible anchor. The current [physical one-mark estimate, appendix (c)](physical_one_mark_ridge_collective_20261208.md) also gives
\[
 p_{\max}\le C_\tau/N,\qquad \sum_w p_w^2\le C_\tau N^{-1-\eta}.
\]
The latter two inequalities are used to obtain absolute \(o(1)\), not to evaluate any gap trace.

For \(G_A\cap G_{B_T}\) choose each anchor's first successful target start in the order \(0,\ldots,m-1\). All \(m^2\) tuples are allowed, including overlaps. A first-success cell is its two equalities times the exclusions of its earlier starts. Expand the exclusions by inclusion–exclusion. Each nonconstant term duplicates one anchor at distinct target starts. In a pure equality graph the coefficient bound is \(N^2 p_{\max}^{\sum_C(|C|-2)_+/2}\): sum isolated letters coherently first to \(U\), then sum each other component absolutely. On the two competing placements the simple bipartite graph consists of paths and even cycles; the exponent is at least one quarter of the number of degree-two vertices. Adding equality edges cannot lower it. Thus the loss is at least \(p_{\max}^{\min(a,b)/4}\), which absorbs \(m^2 2^{2m}N^2\).

Subtract \(F\) at this stage. At different anchor lags, for each fixed \(j\) at least one of the two anchor lags disagrees with \(j\). In the expansion of \(F_j\), at most \(\delta m\) constraints at that lag can be absent, leaving at least \(\min(a,b)-\delta m\) conflicting clocks. The same graph bound absorbs the additional \(3^m\) terms. The absolute bound on pairwise \(F_i\cap F_j\) in the ordinary near-match proof permits passing from single \(F_j\)'s to their actual union, with its bounded Boolean first-success indicator. At identical anchor lags the two adjacent anchors form a single interval of length \(a+b\). Its pure contribution and its intersection with the matching \(F_j\) are both \(1+O(e^{-c m})\) by the same-lag matched-channel estimate (for the intersection the allowed mismatches must avoid that interval). Its other \(F_i\) overlaps are negligible. Thus the \(m\) identical-lag placements leave only an exponentially small exterior term. Since each of \(\nu(G_A\setminus F)\), \(\nu(G_{B_T}\setminus F)\) is exponentially small, inclusion–exclusion for the exterior **union** changes the sign of the exterior conjunction.

## 2. Disjoint and overlapping target arcs

Fix the target \(A\)-start as clock zero; it has \(m\) possible rotations. Let \(u\) be the target \(B_T\)-start relative to that clock. The intervals are disjoint precisely when \(u=a+d,\ 0\le d\le T\). The case \(d=0\) is the removed identical lag. Replace the two matched cores by \(J\). Their normalized wire traces, in common cyclic order, are \(t_{-d}\) and \(t_d\): the source gaps have lengths \(0,T\), and target gaps \(d,T-d\). Therefore the remaining disjoint placements give \(m\sum_{d=1}^T|t_d|^2\) in the conjunction, up to \(O(m^2N^4q_\tau^{\min(a,b)})\).

Let \(r\) be the size of the target overlap. Each doubly covered target clock joins two different source clocks, hence contributes an independent three-vertex component. The component bound is \(N^2p_{\max}^{r/2}\). All \(r>r_0=\lfloor\min(a,b)/2\rfloor\), including containment, therefore cost \(O(m^2N^2 p_{\max}^{r_0/2})\) in total. For \(1\le r\le r_0\) the only starts are \(u=a-r\) and \(u=m-b+r\). Indeed \(a+b\le m\), so a partial overlap cannot occur at both boundaries. This argument includes \(a+b=m\). The exclusive \(A,B_T\) cores both have length at least \(\min(a,b)/2\); their two \(J\) replacements cost \(O(m^2N^4 q_\tau^{\min(a,b)/2})\) after summation. The overlapped letters have coefficient \(p_w\alpha_w\) each and total absolute coefficient at most one.

Put \(V=\sum_w p_w\alpha_w B_w\). For a specified \(r\)-letter product \(L\) in the common time order, the two exclusive-core contractions leave the following **ordered** gaps, with the gap pairs separated by semicolons:

* At \(u=a-r\), source \(L^2;\,U^T\), target \(L;\,U^{T+r}\). The product of normalized gap traces is \(\operatorname{tr}_N(L)\overline{t_r}\).
* At \(u=m-b+r\), source \(I;\,L U^T L\), target \(U^{T+r};\,L\). The gap traces multiply to \(\overline{t_{T+r}}\operatorname{tr}_N(U^T L)\).

These follow by tracing each source gap times the adjoint of its corresponding target gap. They do not commute \(U\) through \(L\). Sum the overlapped word with its physical coefficients; \(L\) becomes \(V^r\) in each final expression. In particular the two ends of the overlap range generally do not have the same residual.

## 3. Exact correction to exponential accuracy and the shell

Let \(C=\overline U\otimes V\), \(Q_T=\overline U^{\,T}\otimes U^T\); the bar means entrywise conjugation, and \(T\) in the exponents is an integer power, not transpose. Cauchy–Schwarz gives \(\|V\|\le\sum_w p_w^{3/2}\le(\sum_w p_w^2)^{1/2}<1\) for large \(N\). Extending the two finite overlap sums to \(r=\infty\) costs at most \(2m\|V\|^{r_0+1}/(1-\|V\|)\). With \(\operatorname{tr}_{N^2}=\operatorname{Tr}/N^2\), inclusion–exclusion gives
\[
 \nu(H_T)=-m\sum_{d=1}^T|t_d|^2
  -m\operatorname{tr}_{N^2}\!\left[(I+Q_T) C(I-C)^{-1}\right]
  +O_{\tau,\epsilon}(e^{-c_{\tau,\epsilon}m}).
\]
The \(r\)-th term of the correction, before the minus sign, is exactly \(m[\overline{t_r}\operatorname{tr}_N(V^r)+\overline{t_{T+r}}\operatorname{tr}_N(U^T V^r)]\).

The \(B_w\) are orthonormal in normalized Hilbert–Schmidt norm. Hence \(\|V\|_{\mathrm{HS},N}^2=\sum_w p_w^3\le p_{\max}\sum_w p_w^2=O_\tau(N^{-2-\eta})\). For every \(j\), \(|\operatorname{tr}_N(U^j V^r)|\le \|V\|_{\mathrm{HS},N}\|V\|^{r-1}\). The correction times \(m\) has modulus at most \(2m\|V\|_{\mathrm{HS},N}/(1-\|V\|)=O_\tau(N^{-\eta/2})\). Finally \(B_{T-1}\) extends \(B_T\) by one letter, so \(H_{T-1}\subset H_T\). Subtracting the two cumulative identities proves the shell formula. This uses complex finite additivity and does not assume positivity of \(\nu\).

The [exact replay](../../computations/verification/physical_two_anchor_shell_replay.py) checks cyclic placements, the nested difference on binary words, and both ordered wire residuals in three finite Gaussian fields. It is not a test of the analytic mixing or the limiting law. The magnitude of this original, unmarked shell at Heisenberg times remains open.
