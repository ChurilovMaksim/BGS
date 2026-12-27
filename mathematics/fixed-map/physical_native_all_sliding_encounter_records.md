# All sliding windows at polynomial length: exponentially small variation of the entire high-contact record

**BGS-TRACE-445 (scoped).**

**Original family.** Let \(U=U_N=\exp(iN10^{-80}A_N)M_N\) be the actual Floquet matrix, \(N\) odd. For each path \(x=(x_0,\ldots,x_m)\) keep its actual amplitude \(\prod_{i=1}^{m}U_{x_i,x_{i-1}}\); the end coordinates are the external row and column of every kernel below. There are no independent phases or assumptions on long-time Egorov. We show that recent high-contact episodes can be removed from **every** sliding position window at once, not just from disjoint blocks. The estimate survives arbitrary global reweightings of the exceptional record.

## 1. Statement

Fix \(0<\gamma<1/2,\ \delta\ge0,\ \epsilon=1/2-\gamma-\delta>0,\ C_0<\infty\), and set \(r=\lfloor N^\gamma\rfloor\). For each pair \(0\le i<l\le m\) with \(l-i\le r\) prescribe a common set of allowed displacements \(S_{il}\subset\mathbb Z/N\), \(|S_{il}|\le C_0N^\delta\). A record uses all labelled starts \(s=0,\ldots,m-r\), each with interval \(I_s=[s,s+r]\) of \(r+1\) time vertices. A window may discard any prespecified subset of these tests (in particular, different windows need not use the same pairs), or even report any prescribed function of its realized affine encounter pattern.

An active test is \(x_l-x_i=b,\ b\in S_{il}\), in that window's selected test list. Its encounter graph is on all its time vertices; isolated vertices count. Its rank is the number of vertices minus the number of connected components; the associated affine flat records the consistent offsets up to translation in each component. For a threshold \(J=\lceil k r/\log N\rceil\), a good window (rank \(\le J\)) reports a single mark \(\star\); a bad one may report its complete exact affine flat. Denote the entire time-labelled record by \(\mathbf y\), the all-good record by \(\varnothing\), and by \(W_\mathbf y\) the matrix of true path amplitudes with exactly this record. The \(\|\cdot\|_F\) norm is **unnormalized**, \(\|B\|_F^2=\mathrm{Tr}(B^*B)\).

For every fixed horizon constant \(a\ge0\) and decay constant \(d>0\), there is a fixed finite \(k\) such that, for all sufficiently large odd \(N\),
\[
 \sup_{0\le m\le \exp(a r)}
 \ \sum_{\mathbf y\ne\varnothing}\|W_{\mathbf y}\|_F
 \ \le\ e^{-d r}.                                                    \tag{1}
\]
The bound and onset are uniform over all the allowable tests and across \(m\). The rank cutoff remains \(O(r/\log N)\) even at the stretched-exponential horizon (the constant depends on \(a,d\)). Empty families of windows cause no error. In particular this covers every fixed polynomial horizon, including the actual Heisenberg band. All affine high records may be merged into arbitrary coarser labels, or some exceptional symbols hidden, without worsening (1).

In particular \(\|U^m-W_\varnothing\|_F\le e^{-dr}\); if \(|v(\mathbf y)|\le D\) on the nonempty records and \(v(\varnothing)=1\), the global reweighted kernel differs from \(U^m\) by at most \((D+1)e^{-dr}\), regardless of coupling between different marks in \(v\). The corresponding unnormalized complex traces differ by at most \(\sqrt N(D+1)e^{-dr}\); squared traces also by a polynomial multiple, since \(|\mathrm{Tr}(U^m)|\le N\). In the unweighted all-good path sum at most \(2J\) positions in each length-\(r\) window have *any* encounter partner inside that same window. Thus the representation controls windows straddling any fixed block boundary. This does not exclude contacts at lag \(>r\) or bound an arbitrary reweighting depending on fine data of good windows or individual coordinates. It does not evaluate the trace, spectral form factor, or the BGS law.

## 2. A clump estimate uniform in its length

The input is the actual [identified path kernel](physical_native_identified_path_kernel.md) and its [affine flat inversion](physical_native_polynomial_contact_suppression.md), (1): for **any** interval of \(L\) steps and \(E\) distinct displacement tests in that interval, the sum of Frobenius norms over all exact affine flat kernels of rank at least \(s\ge1\) is at most
\[
 C^L\sqrt N\, e^\beta\,\frac{\beta^s}{s!},\qquad \beta=2E/\sqrt N.  \tag{2}
\]
The single-step map constant and dimension threshold do not depend on \(L\); multiple tests at one pair are labelled by their displacements, also for composite \(N\). The analytic input uses the exact corrected native kick ([odd comb descent, (5.2),(5.5)](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md)). This uniform-in-\(L\) input, not a correlation assumption between nearby bad windows, is essential.

For any nonempty set \(C\) of selected window starts, a **clump** is a maximal group in which consecutive selected starts differ by at most \(r\); the windows in it form a connected real interval of time. First consider just one clump with span of length \(L\) edges, \(L\ge r\). Require every selected window in the clump to be bad, optionally recording the precise local flat on only a subset \(A\subseteq C\). Denote its restricted clump kernels by \(H_{C,A,\mathbf z}\), with \(\mathbf z\) ranging over the local affine flat labels on \(A\). There is no restriction whatsoever on the windows not selected.

Take the leftmost remaining window \([u,u+r]\), delete all remaining starts at most \(u+r\), and repeat. The chosen family of \(p\) intervals is vertex-disjoint. Every window deleted at a chosen start \(u\) is contained in \([u,u+2r]\), including windows meeting the chosen one only at its last time vertex. The connected union is the full span, so \(L\le2rp\) by length. Within each family member the realized local rank is \(>J\); the union of these vertex-disjoint encounter graphs has rank at least \(p(J+1)\). Edges between components, identifications across windows, and previously untested pairs cannot **decrease** graphic rank. In the exact affine encounter flat for the union of all tests in the span, every contributing path therefore has rank at least
\[
 s_L=\left\lceil kL/(2\log N)\right\rceil.                            \tag{3}
\]
The factor \(1/2\) cannot be increased uniformly from only interval and rank data when \(J/r\to0\): take selected windows starting at \(0\) and \(r-J-1\), put one repeated label on their \(J+2\) common vertices and pairwise distinct other labels outside. Both windows have rank \(J+1\), but so does the full span of length \(2r-J-1\). This only tests the combinatorial inference, not sharpness of the operator estimate.

A global exact flat specifies all active tests of every selected window, since these are among the union tests. Therefore summing the norms of the clump kernels over all recorded patterns costs no factor for the number of admissible labels: the contributing global flats for different records are disjoint, and the triangle inequality followed by (2) bounds their total. Unrealized strata and incompatible affine cycles contribute zero.

There are at most \(C_0 LrN^\delta\) different tests in the span: each of the \(L\) possible left endpoints has at most \(r\) tested later times (no sum over covering windows here). Thus \(\beta\le2C_0 L N^{-\epsilon}\). If \(\beta=0\) or \(s_L>L\) the high-rank sum is zero. Otherwise \(s!\ge(s/e)^s\), and
\[
 \log(e\beta/s_L)\le-\epsilon\log N+\log\log N+\log(4eC_0/k).
\]
The right hand side is negative for all sufficiently large \(N\). Dividing the logarithm in (2) by \(L\), the prefactor costs at most \(\log C+(\log N)/(2r)+2C_0N^{-\epsilon}\). By (3), the last factor gains \(-k\epsilon/2+o(1)\), uniformly even for \(L\gg N\). Choosing \(k\) large gives any prescribed \(q>0\):
\[
 \sum_{\mathbf z}\|H_{C,A,\mathbf z}\|_F\le e^{-qL}.                 \tag{4}
\]
In particular the bound is independent of which subset \(A\) is recorded, or how the rests of these exact records will be grouped at other times.

## 3. Exact inclusion–exclusion; no independence or positivity of paths

For each set of reported bad starts \(A\ne\varnothing\) and prescribed exact flats \(\mathbf y_A\), enforce the absence of all other bad starts by finite inclusion–exclusion:
\[
 W_{A,\mathbf y_A}=\sum_{C\supseteq A}(-1)^{|C|-|A|}
              K_{C,A,\mathbf y_A}.                                   \tag{5}
\]
Here \(K\) imposes just the listed patterns on \(A\) and mere badness on \(C\setminus A\); every other window is unrestricted. A start cannot take two different labels, so (5) holds path by path before any complex amplitudes are inserted.

For fixed \(C\), split it into its separated clumps \(C_1,\dots,C_t\). The global \(K\) is their time-ordered matrix product with *unrestricted* powers of \(U\) in the gaps and at the ends. This is exact summation over boundary coordinates, not approximate factorization. The time separating different clumps contains at least one free edge, and coincidences across them are not tested by the selected restrictions. With one factor in Frobenius norm and the rest in operator norm bounded by Frobenius, unitarity in the gaps gives
\[
 \sum_{\mathbf y_A}\|K_{C,A,\mathbf y_A}\|_F
 \le\prod_{i=1}^t\sum_{\mathbf z_i}
             \|H_{C_i,A\cap C_i,\mathbf z_i}\|_F
 \le\prod_{i=1}^t e^{-qL_i}.                                        \tag{6}
\]
Inconsistent tuples need not be realized; summing all tuples on the right only enlarges the bound. There are at most \(2^{|C|}=\prod_i2^{|C_i|}\) choices of \(A\subseteq C\), with \(|C_i|\le L_i\) since \(r\ge1\).

Now sum (5) in absolute norm for *all* recorded nonempty \(A,\mathbf y_A\). A clump shape starting at a prescribed vertex with span \(L\) has at most \(2^{L-r+1}\le2^L\) choices for its selected starts. Dropping compatibility among different clumps gives an **upper bound** by the product of \(1+2^{|C'|}e^{-qL(C')}\) over all possible individual clumps \(C'\), minus one. For \(q>\log4\), (6) thus bounds the left side in (1) by
\[
 \exp\left((m+1)\sum_{L\ge r} e^{-(q-\log4)L}\right)-1.              \tag{7}
\]
Choose \(q>\log4+a+d+1\), then choose \(k\) for (4). Since \(r\to\infty\), (7) is at most \(e^{-dr}\) for the asserted horizons. All sums prior to (7) are finite. The same proof allows window-specific gain lists **only if their union at each pair has the stipulated size**; if each list is separately \(O(N^\delta)\) with no common envelope, the safe bound multiplies by at most \(r\), yielding the sufficient restricted range \(2\gamma+\delta<1/2\).

## 4. A whole-record density consequence and its sharp scope

In the density estimate (8), assume the horizon m is at least r. The general record-count bound (1) is unchanged.

For a path retained by the all-good restriction, take exact equality encounters, or the same full global sets in every window. Fix \(1\le h\le r\), and divide the possible left endpoints \(0,\ldots,m-1\) into batches of \(r-h+1\) consecutive integers (the last batch may be shorter). All contacts of lag at most \(h\) whose left endpoint lies in any one batch starting at \(u\) belong to \([u,\min(m,u+r)]\), which fits into a length-\(r\) window if \(m\ge r\). That window's encounter graph has at most \(2J\) nonisolated vertices. Hence the number of vertices in the *entire* record with a partner at lag at most \(h\) is at most
\[
 2J\left\lceil m/(r-h+1)\right\rceil.                                \tag{8}
\]
Uniformly for \(h\le (1-\eta)r\) with any fixed \(\eta>0\), this is \(O_\eta(km/\log N)\), not merely a bound on within-block repeats. The gap below \(r\) matters: if \(N>r\), the coordinate sequence \(x_i=i\bmod r\) visits every one of its positions again at lag \(r\) when \(m\ge2r-1\), yet has precisely one repeated pair in each length-\(r\) window. If a global density bound through lag \(r\) is desired, apply (1) with windows of length \(2r\) instead: a fixed factor in polynomial window length changes only the constants above.

This is not a no-recurrence statement for individual trajectories. For instance, for \(N>r\), the exact path \(x_i=i\bmod (r+1)\) has **no equal coordinates within any window** of length \(r\) edges but returns at every lag \(r+1\). The original signed path sum remains essential; (1) does not bound the sum of absolute amplitudes of prohibited individual paths, and permits arbitrary correlations at longer separations. Positive time and the coordinate basis are fixed; the adjoint gives the reversed minus-time statement.

## 5. Optional explicit horizon-versus-rank tradeoff

One need not fix the \(k r/\log N\) cutoff. For any integer \(J\ge0\), \(C_0>0\), write \(u=(J+1)/(2r)\). In the clump proof replace (3) by \(\lceil uL\rceil\). When \(uN^\epsilon/(2e C_0)>1\), the combination of (2) and the two independent \(2^L\) counting costs gives the per-length exponent
\[
 d_N=u\log\!\left(\frac{uN^\epsilon}{2e C_0}\right)
              -\log(4C)-2C_0N^{-\epsilon}-\frac{\log N}{2r}.
\]
For \(d_N>0\), the stated total exceptional variation is at most
\[
 \exp\!\left(\frac{(m+1)e^{-d_Nr}}{1-e^{-d_N}}\right)-1.             \tag{9}
\]
In particular, if \(J/r\to0\) but \((J/r)\log N\to\infty\), then
\(d_N r=(\epsilon/2+o(1))J\log N\). For any fixed \(0<\eta<\epsilon/2\), uniformly up to \(m\le\exp[(\epsilon/2-\eta)J\log N]\), (9) is at most \(\exp[-(\eta+o(1))J\log N]\). This tradeoff buys longer horizons by allowing more local contacts while still retaining a *vanishing* local rank fraction. It is not asserted optimal. The high threshold does not make the within-block phase of typical retained histories tractable.
