# Stationary mixed domains at large order, all generators

Registered scope: **BGS-TRACE-863**.

Consider the literal uncut return and macroscopic port length \(k=qh\). Let \(h\ge4\), compare a baseline and its shift by \(ah\), \(\gcd(a,q)=1\), and write the upper words in \(q\) physical blocks of \(h\) consecutive port dates. Restrict only this claim to a static binary comparison rule \(\omega_j\in\{0,1\}\): the lower block at \(j\) copies the upper block at \(j+a\omega_j\), and the other tested equality is required to fail at each of its \(h\) positions. At exact half both counts force \(q\) even and exactly \(q/2\) blocks of each color. Changes of \(\omega\) along the generator cycle can occur arbitrarily often; the rule is static within each block, not pure along its grouped rows. This addresses a mixed subclass, not dynamic domains.

## Coherent skipped intervals

Along the \(a\)-cycle let \(r\) be the number of 01 changes, equal to the number of 10 changes. \(f(j)=j+a\omega_j\) has exactly \(r\) skipped and \(r\) repeated upper blocks. A skipped block \(j\) requires \(\omega_j=1,\ \omega_{j-a}=0\); thus neither \(j-a\) nor \(j+a\) is skipped. Hence the tested upper inequalities never join two skipped labels. The \(r\) skipped blocks may form contiguous physical intervals; let their number be \(b\). In the sum over their labels, the upper transfer across an interval of \(m\) skipped dates is exactly \(A D_1 A\cdots D_m A\), where \(D_i\) forbids up to two fixed kept labels. Its entry bound is \(C^{m+1}/\sqrt d\). Indeed the maintained uncut contour bound with \(j-1\) forced physical port dates is \(C^j\rho^\ell/\sqrt d\) for each composition of a total physical length \(\ell\) into \(j\) returns. Summing the compositions yields \(\|\Phi^j\|_{\max}\le C_1^j/\sqrt d\). This estimate extends to interior complex mark discs by the \(O(L_N^2/N)\) operator perturbation telescoped for \(j\le c\log N\), with larger \(j\) covered by contractivity after increasing \(C_1\). Expand every \(D_i\) as identity minus at most two rank-one coordinate projections. Each term with \(s\) such projections consists of \(s+1\) positive-length powers and is at most \(C_1^{m+1}d^{-(s+1)/2}\). Summing costs at most \((1+2/\sqrt d)^m\), absorbed into \(C\).

Before using this cap in any coherent surgery, **protect** all physical predecessors/successors of skipped intervals and all generator neighbors \(j\pm a\) of skipped blocks. This involves at most \(4r\) kept blocks. These are precisely the locations on which the capped interval transfer can depend. All pivot-summed variables below lie outside these protected blocks. No variable-dependent cap is pulled through a coherent sum.

## Physical seams, pivots, and normalization

Let \(c\) be the number of changes of \(\omega\) between adjacent physical blocks. The repeated seam excess \(R_s\) is at most \(r\). The number \(P_s\) of distinct paired seams is \(q-c-R_s\): a lower seam follows a physical upper seam iff its two colors are equal, and a seam can be used twice by the lower word only if both its endpoints are repeated. The top has \(q-r-b\) ordinary raw seams after collapsing skips; the bottom has \(q\); subtracting two factors for each paired seam leaves
\[
Q_s=2q-r-b-2P_s
\]
raw unpaired seam factors. The paired internal transfers \(|A|\circ |B|\) are substochastic by row or column Cauchy. The repeated block internal edges have \(|A|\circ |B|^{\circ2}\), whose row/column sum costs \(C/\sqrt d\) per edge by flatness. After pulling out that cost, all internal kept links and paired seams form paths with substochastic kernels. There are \(q-r-P_s\) path components, since any skipped block breaks the physical cycle. Unpaired seams cost \(C/\sqrt d\) each; the \(b\) coherent skip caps cost \(C^{hr+O(b)}d^{-b/2}\).

At each physical switch the last upper label \(z\) in the corresponding lower source block has different top and bottom targets. All but \(O(r)\) such switches have ordinary (once-used), unprotected source and both ordinary, unprotected target blocks. The discarded incidences have bounded multiplicity because \(f\) has fan-in at most two. Choose a fixed fraction of these active events with disjoint summed labels and bounded neighboring footprints (including tested \(j\pm a\) inequalities), by the bounded-degree greedy selection.

At an active source \(z\), the two incoming internal factors form a paired edge, and its two outgoing seam labels are distinct variables. Sum \(z\) coherently with these four factors, keeping each of its at most two exact forbidden values by inclusion--exclusion. The unique-target fiber bound of [TRACE-861](physical_native_pure_rows_large_order_overlap.md) gives an arbitrarily small \(\epsilon>0\) in the \(\ell^1\) sum over one target variable \(v\), uniformly in held labels and angles. The pinned forbidden \(z\) terms cost \(O(1/d)\) in that fiber by four flat factors, so are included in the same bound. The other incoming seam at the chosen ordinary \(v\) is unpaired: a paired incoming seam would require the same upper predecessor for both and contradict the distinct sources at this switch. That one seam and the outgoing paired internal edge at \(v\) cost \(C d^{-3/2}\) in max norm. After the coherent \(z\)-sum all further inequalities involving \(v\) can be dropped on the absolute-bound side.

The operation removes precisely two kept vertices, two paired internal edges, and three raw unpaired seam factors. Hence the path-component count stays unchanged while the removed seam powers \(d^{-3/2}\) are replaced exactly by the local weighted cap \(C\epsilon d^{-3/2}\). The removed edges do not touch any skip cap or repeated internal edge. For all remaining labels combine the path root factor, unpaired seams, repeated edges and skip caps. The exponent is
\[
q-r-P_s-\frac{Q_s}{2}-\frac{(h-1)r}{2}-\frac b2=-\frac{hr}{2}.
\]
Initially the prefactor is at most \(C^{hr+C'c}\). There are at least \(c'(c-C_0r)\) independent active events if the right-hand side is positive. Taking \(\epsilon\) small and fixed in the native fiber estimate absorbs the \(c\)-dependent constant while **retaining** a factor \(e^{-c}\). When \(c\le C_0r\), retain the same factor by enlarging the \(C^{hr}\) constant. Thus a chart is bounded by
\[
             C_A^{hr}d^{-hr/2}e^{-c}.
\]
This is uniform in the physical angle pair, all return lengths and the maintained interior complex mark discs.

## All generators without a factor \(q\)

Encode a fixed balanced mask \(w\) in generator order; the physical step becomes \(u=a^{-1}\pmod q\). Then \(c=c(u)\) is the cyclic Hamming distance between \(w\) and its shift by \(u\). For any integer \(1\le t\le q/(2r)\), the word has a zero run and a one run each of length at least \(t\). Cut the cyclic word without splitting those runs. Each residue class of indices modulo \(t\) meets both runs, hence contains at least one unequal stride-\(t\) edge. Thus \(c(t)\ge t\). Also \(c(u-v)\le c(u)+c(v)\) by the triangle inequality.

For \(L<q/(4r)\), two shifts with \(c(u),c(v)\le L\) cannot have circular distance in \((2L,q/(2r)]\). A maximal \(>2L\)-separated set of those shifts has \(O(r)\) elements by circle packing, and its radius-\(2L\) neighborhoods cover all good shifts. This bounds their count by \(Cr(L+1)\); for \(L\ge q/(4r)\) the same is trivial. Summing level sets gives \(\sum_{u\bmod q}e^{-c(u)}\le Cr\), in particular for the unit shifts. This removes the potential Euler-totient multiplicity even at \(h=4\).

The number of rooted binary words with \(r\) runs of each color and exactly \(q/2\) blocks of each is
\[
 \frac qr {q/2-1\choose r-1}^2\le
 \frac{q^{2r-1}}{r!(r-1)!}.
\]
Thus summing all charts and all generators at fixed \(k,h\) yields
\[
O\!\left(q C_A^h d^{-h/2}\right)
\]
uniformly for \(h\ge4\), because \(q^2 C_A^h d^{-h/2}\) is uniformly bounded and the factorial series with the extra \(Cr\) converges. This is \(O(1/q)\) also for \(h=4\); summing all \(h\ge4\) for a fixed macroscopic \(k\) costs \(O(d^{-1})\) by the sharper displayed bound and \(q\le C d\). At most \(k\) translated baseline witnesses occur, with true rooted factor \(k^{-2}\). The clock kernels and marked Cauchy convention are the same as the prior actual pair controls. Hence the total signed stationary mixed binary subclass tends to zero after all physical clocks and all generators in this range. No conclusion for \(h=3\) all domains, nonstatic masks, or the real full Boolean union.
