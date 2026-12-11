# Unequal balanced trace clocks: exact one-sided seams and factorial force screening

**BGS-TRACE-490 (scoped).**

Let \(U=U_N\) be the actual literal odd-dimensional native map. For two
lists \(\lambda=(\lambda_1,\ldots,\lambda_p)\),
\(\mu=(\mu_1,\ldots,\mu_q)\) of positive clocks with equal total \(M\),
consider the unphased mixed product
\[
  \mathcal T(\lambda,\mu)=
            \prod_i\operatorname{Tr} U^{\lambda_i}
            \prod_j\overline{\operatorname{Tr} U^{\mu_j}} .
\]
Choose any two permutations \(\sigma_+,\sigma_-\) of a common \(M\)-slot
set with these cycle types. They give a genuine coordinate expansion:
the edge at \(i\) is \(U_{x_{\sigma_+(i)},x_i}\) or
\(\overline{U_{y_{\sigma_-(i)},y_i}}\). The plus and minus words are
independently labelled; this matching of their time slots introduces
no equation on their spatial coordinates. Put \(D_i=x_i-y_i\bmod N\) and
\[
 E=\{i:\sigma_+(i)\ne\sigma_-(i)\},\qquad R=E^c.
\]
Only the **outgoing sources** \(E\) of mismatched edges are frozen from
the common-shift action. For \(i\in R\) write
\[
 \eta_i=-6D_i+D_{\sigma_+(i)}
                 +x_{\sigma_+^{-1}(i)}-y_{\sigma_-^{-1}(i)} .       \tag{1}
\]
This sign is the native \(+4u\) convention. Formula (1) is not in general
the ordinary chronological stencil at a seam predecessor; using the latter
can be false. Call a regular \(i\) bad if \(|\eta_i|_N\ge\delta N\),
\(\delta=10^{-75}\), and record the exact value there, or a single clean
symbol elsewhere in \(R\). Write \(Z(\gamma)\) for its genuine signed
mixed-trace subtotal. With \(a_N=e^{-\delta N/50}\),
\[
 \sum_{\gamma\ne *^{|R|}}|Z(\gamma)|
       \le N^{p+q}[(1+2a_N)^{|R|}-1].
                                                                    \tag{2}
\]
For \(|\mathcal T-Z(*^{|R|})|\) replace \(2a_N\) by \(a_N\).
There is no dimension factor per resolved force bin. This holds for
**arbitrary** pairs of covers, including repeated clocks, loops and
two-cycles, and uniformly up to and beyond any fixed Heisenberg
window at fixed \(p+q\). If the clock lists agree, align identical
cycles to obtain \(E=\varnothing\). Unequal lists need not share an
entire cycle.

## 1. Why predecessors can be different although all squares cancel

Let \(L_\sigma z=-6z+z_{\sigma(\cdot)}+z_{\sigma^{-1}(\cdot)}\),
counting each occurrence when neighbors coincide. The bare signed phase
is \(8^{-1}[x^T L_{\sigma_+}x-y^T L_{\sigma_-}y]\bmod N\).
For a common shift \(4u\) supported on any \(J\subset R\), its change is
\[
 u^T(L_{\sigma_+}x-L_{\sigma_-}y)
               +2u^T(L_{\sigma_+}-L_{\sigma_-})u.
\]
Every differing directed edge has its source in \(E\). Thus the two
restricted adjacency matrices on \(J\times J\) coincide, and the last
term is zero. The first is \(\sum_{i\in J}u_i\eta_i\). Also
\(\eta|_J\) itself is invariant under these shifts, by the same
restricted-matrix identity. If the two predecessors of \(i\in R\)
differ, **both** belong to \(E\): an incoming edge from a common
source would force the same predecessor in the other permutation.
The outgoing successor at \(i\) is identical in both colors by definition.
This gives (1) without imposing any relation among the seam positions.

Expand precisely those native kick exponentials on the colored edges
incident to \(J\), at most \(4|J|\) even with loops. For each fixed
ordered insertion history these shifts enforce the **one** predicted
tuple \(\eta_i=h_i^--h_i^+\bmod N,\ i\in J\); on each forward-in-time
edge a \((k,l)\) mode contributes \(4k-3l\) at its row and \(l\) at
its column. Since every other bin vanishes, its one permitted signed
subtotal is exactly the unrestricted product of unitary-word traces,
of modulus at most \(N^{p+q}\). Different bins receive disjoint histories.
The [exponential-weight proof](general_cat_exact_bin_ward_screening.md)
with \(s=1/36,\ H=|4k-3l|+|l|\le36,\ \sum|c_{kl}|\le52\) now bounds
the absolute history coefficient sum requiring all \(J\) to be bad by
\(a_N^{|J|}\). Invert the missing bad times and sum their exact values
as in that proof, giving (2). The removed contours and the unexpanded
unitaries belong to this **one original matrix**. No statistical
independence between different trace factors is assumed.

## 2. Interior bare arcs and the genuine seam boundary values

The common outgoing graph on \(R\) splits into intact directed cycles
and directed paths of free vertices \(i_1,\ldots,i_k\). An intact cycle
uses the ordinary periodic stencil (with its true cyclic order).
For a path the incoming boundary coordinate difference is the generally
*hybrid*
\[
    D_{\rm left}=
        x_{\sigma_+^{-1}(i_1)}-y_{\sigma_-^{-1}(i_1)},
\]
where both predecessor slots lie in \(E\). They may be the same.
The outgoing right boundary is
\(D_{\rm right}=D_{\sigma_+(i_k)}\) at the common seam successor.
Between these boundaries the regular forces are exactly
\(-6D_{i_j}+D_{i_{j-1}}+D_{i_{j+1}}\), interpreted with the two
stated endpoint values. This includes \(k=1\) and cyclic loop
multiplicities. At fixed numerical boundary labels every completely
clean path therefore has a unique bare difference segment with those
same endpoint differences, within \(\delta/4\): invert the real
Dirichlet tridiagonal matrix, whose sup inverse norm is at most \(1/4\)
by the Neumann series. Use the periodic inverse on each common cycle.
This is a piecewise description with real discontinuities at seam data,
not a globally periodic shadow across an unpaired cut. No bound on a
seam coordinate, or on mixing between seam endpoints, follows from (2).

## 3. Exact optimal number of differing outgoing sources

A **balanced block decomposition** matches a partition of the plus
cycle indices to a partition of the minus cycle indices, so the two
total lengths in each paired block agree. For a block with \(p_C,q_C\)
cycles define
\[
   c(C)=0\ \text{if }p_C=q_C=1,\qquad
   c(C)=p_C+q_C-1\ \text{otherwise}.
\]
Over all pairings/relabelings of time slots the exact optimum is
\[
       \min_{\sigma_\pm\ {\rm of\ types}\ \lambda,\mu}|E|
                    =\min_{\rm balanced\ blocks}\sum_C c(C).        \tag{3}
\]
In particular it is at most \(p+q-1\) for any nonempty lists, is zero
precisely for identical clock multisets, and can be much smaller than
the number of endpoints obtained by naively cutting both ends of all
nonstandard chronological links.

To see the upper bound, lay the slots of each balanced block in a
common circle, making the plus and minus cycles their respective
contiguous intervals. The two sets of interval ends share the final
slot. Only their union, at most \(p_C+q_C-1\) slots, can give unequal
outgoing edges. For a one-one block use identical cycles. For the
reverse inequality start with arbitrary covers, delete the outgoing
edges at every site in \(E\). The two remaining directed partial
graphs **are identical**: they have \(e=|E|\) path fragments, including
isolated vertices, and any number of intact shared cycles. This follows
by loss of one outgoing and one incoming edge for each \(E\)-source,
or by summing vertices minus edges on noncyclic components. Every
intact shared cycle gives its own one-one balanced block. On the other
vertices assign one bipartite edge per fragment, joining the original
plus and minus cycles containing it. In each resulting connected
component both total clock lengths equal the sum of its fragment
lengths. Such a component requires at least \(p_C+q_C-1\) fragment
edges; even in a one-one block this implies the weaker \(c(C)=0\).
Summing proves the other direction of (3). This is an optimal
**directed outgoing-disagreement count**, not a claim that no other
nonlocal group action or drawing of the graph could screen more data.

## 4. Direct finite-order factorial consequence without confusing two kinds of labels

For integer frequencies \(n_1,\ldots,n_k\) of sum zero, use the
[standard exact factorial trace bridge](../trace-bridge/trace_to_local_statistics_bridge.md)
\(D_N(\mathbf n)=\sum_{\pi}\mu(\widehat0,\pi)
\prod_{B\in\pi}T_{n_B}\), \(n_B=\sum_{i\in B}n_i\),
\(T_j=\operatorname{Tr}U^j,\ T_0=N\).
This Möbius inversion enforces distinct **eigenvalue labels**, not distinct
coordinate positions anywhere along a path. In each term keep the zero
blocks unchanged. The nonzero positive and negative block clocks have
equal total \(M_\pi\le M=\frac12\sum_i|n_i|\). Clean that term by
(1)-(2) with any chosen covers, optionally achieving (3). If \(M_\pi=0\),
do not modify the term. Denote the resulting finite signed sum by
\(D_N^{\rm clean}(\mathbf n)\); it can use different seam systems at
different partitions. As \(\sum_\pi|\mu(\widehat0,\pi)|=k!\) and
the dimension factors including zero blocks are \(N^{|\pi|}\le N^k\),
\[
 |D_N(\mathbf n)-D_N^{\rm clean}(\mathbf n)|
           \le k!N^k[(1+a_N)^M-1].                               \tag{4}
\]
This is exponentially small for all compact Heisenberg-frequency tests
at fixed order, before cancellations between different partitions.
In explicit terms, uniformly over \(|n_i|\le A N\), the absolute sum
of (4) over the zero-sum tuples, weighted by any coefficients of modulus
at most one and normalized by \(N^{-k}\), tends to zero: there are at
most \((2\lfloor AN\rfloor+1)^{k-1}\) tuples and \(M\le kAN/2\).
The same elementary error statement even holds for growing
\(k=o(N/\log N)\) at fixed \(A\): all factorial, dimension and tuple
factors together cost \(e^{o(N)}\), while \(M\) is polynomial and
\(a_N=e^{-cN}\) with a fixed positive literal constant.

In particular the raw trace factors in the [signed Heisenberg comparison](../trace-bridge/signed_heisenberg_comparison.md)
can be replaced termwise on this geometric restriction without altering
the limit of the original signed tests. This is **not** a computation
of the retained mixed trace products or their CUE comparison, and
does not assert a global vanishing of every off-diagonal topology.
The central [TRACE-005](../topics/trace-bridge/README.md) estimate
remains open.
