# Isolated transverse shared edges at Heisenberg time

## Statement and scope

Let \(U=U_N\) be the physical fixed-τ unitary, \(P_{ij}=|U_{ij}|^2\), \(J_{ij}=1/N\), \(E=P-J\), \(L=1+\lceil\log N/8\rceil\), and \(\beta=N/L\). Use the [canonical ψ subdivision](canonical_low_rank_word_cancellation.md) at equal times \(1\le m\le 2N\). A *transverse pair* consists of two proper used strips, of lengths \(\ell_A,\ell_B\), whose terminal and initial segments coincide for exactly \(a\) successive clocks on one history, with \(1\le a<\min(\ell_A,\ell_B)\). They are disjoint on the opposite history. No other strip intersects either member, and their intersection has no second circular component. Other strips are disjoint on both histories. Both orientations are included. The condition defines a subtotal by the geometry of the **used strips**, not by whether a partition admits such a drawing.

Write \(K_m\) for the true signed subtotal, including all ordinary \(J\) and centered wings. If every transverse contact has \(a\ge2\), then
\[
 \limsup_{N\to\infty,\ N\ {\rm odd}}\ \sup_{1\le m\le2N}
 \frac1\beta\log\!\left(1+\frac{|K_m|}{m}\right)\le 1.15.
\]
There is **no restriction on the number of pairs of width two**, the case of exactly one shared directed edge. The same bound holds if the number of width-one pairs is \(o(\beta)\). If at most \(\alpha\beta\) width-one pairs occur, for some sufficiently small fixed \(\alpha>0\) the upper remains strictly below the indexed-neutral endpoint pressure \(1.172873\ldots\). These statements survive the original bounded time smoothing. They do not determine an \(O(m)\) asymptotic, a general intersecting-cluster bound, or the physical pair law.

The proof uses \(\max P_{ij}\le C/N\), \(\|E\|\le\rho<10^{-63}\), the [charged determinant contour](pure_j_charged_neutral_cancellation.md), and the [signed spectral-cycle estimate](isolated_signed_spectral_cycles.md). For the last input we use its actual finite Laguerre nodes, simple-pole bounds and polynomial numerator regularization, not a Haar model for \(U\).

## 1. Contract the reused directed edge before estimating its contribution

Suppose the overlap lies on the \(x\) history. Write \(b,e\) for the outside ends and \(c_0,\ldots,c_{a-1}\) for the overlap. On each middle edge there is **one** factor \(U_{ij}\) and **two** factors \(\overline U_{ij}\). After the interior labels have been summed the local weight is exactly
\[
 (P^{\ell_A-a})_{b,c_0}\,
 (T_x^{a-1})_{c_0,c_{a-1}}\,
 (P^{\ell_B-a})_{c_{a-1},e},
 \qquad T_x=P\odot\overline U .
\]
For a \(y\) overlap use \(T_y=P\odot U\). Here \(\odot\) is entrywise multiplication; powers of \(T\) are ordinary matrix powers. When \(a=1\), \(T^0=I\) recovers a single shared label. Double stochasticity and the entry bound give
\[
 \|T\|_{\rm op}\le C/\sqrt N,
 \qquad \|T\|_1\le\sqrt N\,\|T\|_{\rm HS}
       =\sqrt{N\sum_{ij}P_{ij}^3}\le C .
\]
The operator estimate follows from both absolute row and column sums.

For \(a\le L/10\), fixing the width of the overlap leaves both outside arms free to take the canonical two signed lengths at every multiple of \(L\). If \(z=xy\) denotes the common clock, one arm's exact width sum is
\[
 -z^L\left[\frac{1-z}{1-z^L}J+
    E^{L-a}(I-zE)(I-z^LE^L)^{-1}\right].
\]
The common duration is \(x^{\ell_A+\ell_B-a}y^{\ell_A+\ell_B}\) for an \(x\)-overlap. Its extra \(x^{-a}\) (or \(y^{-a}\)) costs a bounded factor on these short-overlap contours; it is not a negative physical flight. For two flat arms the weight is at most \((C\Delta/N)^2\), \(\Delta=|1-z|\).

The chronological connectors are one \(x\) link \((b,e)\) and two \(y\) links \((b,c_{a-1})\), \((c_0,e)\). Their transposed relative orientation means that \(b\) and \(e\) each occur once as input and once as output; \(e\) has the good crossed role of the signed cycle estimate. For \(a\ge2\), summing the middle endpoints gives **one operator** on the other block, unitarily equivalent up to transpose and an endpoint unitary to \(T^{a-1}\). In the actual eigenbasis it need not be diagonal. Write this middle operator as \(W\).

## 2. Noncommuting insertions inside an actual spectral cycle

First assume two flat arms in every short pair. Let \(n\) count width-one pairs, \(F\) the remaining short pairs. There are \(H_0=3n+2F\) free physical coordinates and \(F\) middle operator positions. Hold the near-mode numerator regularization fixed and expand the squarefree determinant/permanent coefficient into its entry permutations. Free coordinate sums identify the two roles of a symbol in the actual eigenbasis. At a middle position the same operation inserts \(W\) instead of an independent color sum.

On \(\Delta\ge C_0/L\), a diagonal segment of \(\ell\) propagators with \(g\) good internal symbols has norm at most \(C_\eta^\ell L^\ell(L\Delta)^{-g}\): at each mode use the upper columns or lower rows from the signed cycle bound. All good symbols are the free \(e\)'s, not the noncommuting middle positions. A purely free closed cycle has the sharper signed trace bound \(C_\eta^\ell N L^{\ell-1}(L\Delta)^{-g}\), including the signed single-pole cases. For a closed cycle containing \(r\ge1\) operators \(W_j\), multiply the segment norms and use **one** trace dimension. After division by \(N^{\ell-r}\) for its free labels this gives
\[
 C_\eta^\ell\Big(\prod_j N\|W_j\|\Big)
 (L/N)^{\ell-1} L (L\Delta)^{-g}.
\]
An open chain between two frozen vectors obeys the same estimate after division by \(N^{\ell-1-r}\): it is one matrix element, not a trace. There is one extra \(L\) for each operator-containing closed cycle or open chain, not for every segment separately.

Let \(f_0\) count genuinely frozen symbol pairs and \(h'=H_0+F\). Only the \(f_0\) frozen positions are removed in counting cycles. With \(p_0=L/N\), insertion of each nonfrozen symbol as a new cycle or into an existing slot gives
\[
 \sum_\pi p_0^{h'-\#\{\text{closed cycles}\}}
 = f_0!\prod_{j=0}^{h'-1}(1+(f_0+j)p_0)\le f_0! C^{h'} .
\]
The equality is for all permutations; applying it as an upper bound to the restricted permutations costs at most a constant per slot for the choice of numerator subset. Physical time support gives \(h'+f_0=O(\beta)\). There are at most \(F\) closed cycles with a middle operator and \(f_0\) open chains. After multiplying the flat arms, their entire \(n,F\) cost before the true placement factorials is at most
\[
 (C_\eta\beta)^n \prod_{j=1}^F C_\eta N\|T_j^{a_j-1}\|_{\rm op}.
\]
In particular there is **no \(F!\) from fixed endpoints**. The finite legal overlap length sum satisfies \(N\sum_{a=2}^{\lfloor L/10\rfloor}\|T^{a-1}\|_{\rm op}=O(\sqrt N)\).

On \(\Delta\le C_0/L\) a simpler argument suffices. Resolve each middle \(W\) into its singular vectors for one frozen pair; the sum of singular values is at most \(C(C/\sqrt N)^{a-2}\). Use the compact-angle trace-norm estimate on the free symbols: its charge-normalized bound is \((C_\eta\log L)^{H_0}(C_\eta L)^f f!\) with \(f=F+f_0\). To see the factorial in the version with frozen directions, project first onto the symmetric or alternating tensors of the free slots only. The ratio per tensor block satisfies \(t!/(t-j)!\le2^t j!\) for \(j\) frozen slots; combining blocks and the two role sides costs at most \(C^h f!\). The two flat arm widths each supply \(O(1/(LN))\). The resulting per-\(F\) factor after its label factorial is \(C_\eta\log^2 L/L=o(1)\). Here \(f!\le F!(C\beta)^{f_0}\) is sufficient. The corresponding width-one factor is bounded by \((C_\eta\beta)^n/n!\).

## 3. Exceptions, naming, and conclusion

A short pair with a centered arm has at most four fixed coordinate values and three fixed auxiliary pairs. Each centered entry is \(O(\rho^{0.9L-2}/N)\), from the two outer \(E\) row/column \(\ell^2\) bounds and the spectral gap; the other arm is \(O(1/N)\). Its \(N^4\) coordinate choices, \((CLN)^3\) frozen cost and \(O(L)\) overlap lengths are absorbed by this decay. Each ordinary centered strip has two fixed positions, \(N^2\) labels and body \(O(\rho^{L-3}/N)\); those counts are geometrically summable by the same bounds. If \(a>L/10\), impose \(\ell_A,\ell_B>a\) and bound both arm entries by one. Freeze its four labels and retain \(\|T^{a-1}\|\le(C/\sqrt N)^{a-1}\). The sums of the two legal arm-width series are geometric, and even after all polynomial per-pair frozen costs the estimate \(\sum_{a>L/10}e^{Ca/L}(C/\sqrt N)^{a-1}=N^{-\omega(1)}\) is sufficient. This avoids using a long-wing gap on an arm that may be short.

For fixed names and orientations the prescribed pair has one compound interval on the shared history and two group intervals on the other. Independent ordered placement with positive external jumps reconstructs exactly this transverse geometry; a genuine same-shift overlap would force a second shared timeline. A full translation cannot coexist with a positive isolated transverse pair. Root at an ordinary \(J\) strip when present. If none is present, anchor a prescribed named group on each timeline and apply the two chronological single-cycle identities at their direct positive-gap circles; the same segment and operator bounds apply, with the smaller scalar pressure \(.09\). Labeling the pair tokens gives exactly one placement factorial, not one on each timeline. After choosing their types one obtains \(1/(n!F!)\), with at most \(2^{n+F}\) orientations already absorbed into constants. Thus unrestricted \(F\) costs at most \(\exp(C_\eta\sqrt N)=\exp(o(\beta))\). For \(n\le\alpha\beta\) the remaining series costs at most \(\exp[(\alpha\log(C_\eta e/\alpha)+o(1))\beta]\). Add these estimates to the charged scalar pressure \(1.15+\eta\); when \(n=o(\beta)\) take \(\eta\downarrow0\) after the dimension limit.

[Exact finite replay](../../computations/verification/isolated_transverse_shared_edges_replay.py): 28 direct two-strip fixtures in dimensions 2 and 3 over \(\mathbb F_{1009}\) compare 9,646 raw path assignments against the transfer kernel for both orientations and widths 1 through 4. A separate 72 permutation fixtures check the actual non-diagonal spectral incidence of one or two shared-edge pairs, including the transpose. Finite replay verifies algebraic identities, not the pressure bound or the pair law.
