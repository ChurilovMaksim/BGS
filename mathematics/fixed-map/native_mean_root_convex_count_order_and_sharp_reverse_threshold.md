# All-window convex count order and the sharp deterministic reverse threshold for the genuine mean-secular flow

Let \(n\ge1\) labels on a circle of length \(n\) (multiplicities allowed) be evolved by the real-rooted repulsive conditional-readout trajectory
\[
 y_i'(s)=b_i(y(s))=\sum_{j\ne i} k_n(y_i-y_j),
 \qquad k_n(t)=\frac{\pi}{n}\cot(\pi t/n),\qquad y_{i+n}=y_i+n.
\]
Use continuous ordered lifts and the contractive repeated-start extension of the earlier exact conditional mean-polynomial theorem. Thus for the actual unheated unitary, these are **all** radially centered conditional mean-polynomial roots of genuine unitary matrix heat at raw time \(4\pi^2s/n\); they are not the random Dyson sample. Every expectation below about these finite deterministic configurations is just the uniform common origin (or an outer mixture of starts, if stated).

**Theorem A (exact all-window convex order).** For every \(0<L<n\), write \(C_s(L)\) for the count in an angular interval of unfolded length \(L\) at uniform origin. At any \(s_2\ge s_1\ge0\),
\[
 C_{s_2}(L)\preceq_{\rm cx} C_{s_1}(L) .                            \tag{1}
\]
Here convex order means that every real convex test on the nonnegative integer count has nonincreasing expectation; the mean remains exactly \(L\). This holds for every finite dimension, arbitrary starting spectrum, at arbitrarily large or small age. In particular every convex factorial count moment of order at least two, the count variance, and all convex tail-loss readouts decrease. For \(p\ge1\),
\[
 E[C_{s_2}(L)^p1_{\{C_{s_2}(L)\ge R\}}]\le
 2^p E[C_{s_1}(L)^p1_{\{C_{s_1}(L)\ge R/2\}}],
 \qquad R\ge0.                                                      \tag{2}
\]
Thus boundedness and UI of each initial count power transfer without loss to any later deterministic mean-polynomial root spectrum, even at diverging ages. This is not a stochastic Dyson convex-order claim and does not compare the mean roots to Sine.

**Theorem B (exact sharp inverse count scale).** At unit window length (for \(n=1\) with the full circle by continuity), every nonnegative nondecreasing function \(F\) and every \(s\ge0\) satisfy
\[
 E[C_0(1) F(c C_0(1)/\sqrt{1+s C_0(1)})]
 \ \le\ 4 E[C_s(1) F(C_s(1))],\qquad c=1/20.                         \tag{3}
\]
At a bounded microscopic age \(s\le H\), UI of mean-root count powers of order \(2p-1\) transfers backwards to initial count powers \(p>1\), including arbitrary deterministic starts or mixtures. At any fixed \(s>0\) this exponent is sharp: the deterministic comparators in TRACE2495 have original weak Sine₂ and every deterministic mean-root count power \(q<2p-1\) uniformly integrable while original \(p\)-th moments diverge. They can simultaneously match the literal short native traces, determinant and eigenbasis, but are not the native quantization.

**All-deterministic canonical consequence.** At any one fixed \(s>0\), the actual native weak Sine₂ law is equivalent to convergence of its exact mean-root point process to \(\Phi_s(\mathrm{Sine}_2)\), by the reversible stationary secular flow theorem. Together with mean-root **third** count UI, (3) and the existing weak-law pair bridge yield the canonical \(V_N\to8/3\), hence \(J_2\to-4/3\) along the original fixed tower, with no premise on the statistics of any stochastic heated sample. In this implication the two deterministic mean-root hypotheses remain unproved natively. The reference \(\Phi_s(\mathrm{Sine}_2)\) itself has all finite unit count moments, and every fixed-order count moment converges along the finite CUE mean-root reference sequence: CUE counts have uniformly bounded higher moments by Gram--Hadamard, (1)--(2) transfer them, and the reversible weak theorem gives its limiting counts, with uniform-origin endpoints null. Thus the deterministic criterion is genuinely testable using bounded mean-polynomial root weak observables and one extra deterministic third-order UI condition. It cannot be reduced to the weak law plus all strict subthird moment bounds in the class of arbitrary deterministic spectra with the prescribed native logarithmic trace prefix, by the sharp comparator.

## 1. Convex dissipation on cyclic chords

For any \(j=0,\ldots,n-1\), take the two trajectories \(x_i=y_{i+j}\) (periodic lifts) and \(y_i\). The translated/cyclically permuted trajectory \(x\) satisfies the identical ODE because the kernel is periodic of period \(n\). Both ordered lifts belong to the same chamber \(y_1<\cdots<y_n<y_1+n\), and similarly for \(x\). Put \(d_i=x_i-y_i\), the positive cyclic \(j\)-chord. For a smooth convex scalar \(f\), direct symmetrization gives
\[
 {d\over ds}\sum_i f(d_i)=
 \sum_{i<\ell}(f'(d_i)-f'(d_\ell))
        [k_n(x_i-x_\ell)-k_n(y_i-y_\ell)]\le0.                       \tag{4}
\]
Indeed both ordered pair differences are in \((-n,0)\), \(k_n\) is strictly decreasing there, and the difference of those two arguments is \(d_i-d_\ell\). Convexity gives the opposite sign. For any strictly convex smooth test with strictly increasing derivative, at simple configurations the inequality is strict unless all the \(j\)-chords are equal. For \(j=1\) equality of chords is exactly the regular clock; no claim of strict loss of every stop-loss count test is implied. Approximate a general continuous convex test on \([0,n]\) by smooth convex functions on a slightly larger interval (or monotone supporting-line approximation). The continuous contraction approximation from repeated starts gives (4) integrated over any two times, including time zero. All lifts remain ordered; no division by a gap at time zero is made.

For any \(j\ge0\) with \(j<n\), the exact finite identity is
\[
 E (C_s(L)-j)_+=\frac1n\sum_i (L-d_i^{(j)}(s))_+ .                  \tag{5}
\]
At a regular origin, a window of length \(L<n\) contains a consecutive block of \(m\le n\) labels when lifted to a single arc. Exactly \((m-j)_+\) starting labels in this block have their \(j\)-th successor in the same lifted arc. For each initial label and its fixed cyclic \(j\)-th successor, the set of uniform origins for which both are in that arc has length \((L-d_i^{(j)})_+\). This proof remains true with multiplicities, since all labels are counted and almost every origin avoids the two boundaries. For \(j=0\) the identity gives the mean \(L\); for \(j\ge n\) the left is zero. Apply (4) with the convex function \(d\mapsto(L-d)_+\), so all stop-loss expectations decrease. Every convex test \(\psi\) on the integer set \(\{0,\ldots,n\}\) has the representation
\[
 \psi(m)=\psi(0)+(\psi(1)-\psi(0))m+
 \sum_{j=1}^{n-1}[\psi(j+1)-2\psi(j)+\psi(j-1)](m-j)_+.
\]
The coefficients in the sum are nonnegative by convexity. This proves (1); factorial convexity follows from the second finite difference of \(\binom mr\), and (2) follows by testing \((m-R/2)_+^p\). No factorial joint-window comparison is asserted.

## 2. Deterministic backward Palm transfer

Partition the circle of length \(n\) into \(n\) unit bins with a uniform offset. The initial occupied bins partition labels into contiguous cyclic blocks. For each block of \(r\) labels choose its continuous ordered lifts in the original cyclic order; if it crosses the seam, add the circumference to the required terminal labels. Their current mean is \(\bar y\) and squared spread \(S=\sum_{\rm block}(y_i-\bar y)^2\). Initially \(S(0)\le r\). Internal pair terms in \(S'=2\sum_{\rm block}(y_i-\bar y)b_i(y)\) contribute
\[
 2\sum_{i<\ell,\ {\rm block}}(y_i-y_\ell) k_n(y_i-y_\ell)
 \le r(r-1)
\]
since \(u(\pi/n)\cot(\pi u/n)\le1\) for \(0<|u|<n\), by the elementary circular cotangent inequality, and the negative region also satisfies the upper bound. An exterior label has a lift \(z\) in the complementary arc after the block and before its start plus \(n\), since the cyclic order is preserved. Its contribution is nonpositive by the identity
\[
 \sum_i (y_i-\bar y) k_n(y_i-z)
 =r^{-1}\sum_{i<\ell}(y_i-y_\ell)
                     [k_n(y_i-z)-k_n(y_\ell-z)]\le0.
\]
All arguments lie in \((-n,0)\). For the whole-circle block there is no exterior term. Consequently \(S(s)\le r(1+sr)\). Repeated-start configurations follow by approximation, with blocks fixed by a regular initial offset.

At least \(r/2\) of the terminal labels of this block lie in a real interval of length at most \(2\sqrt{2(1+sr)}\) about their mean, by the squared-spread bound. Its projection into the terminal circle intersects at most \(J\le5\sqrt{1+sr}\) unit bins for every terminal grid offset (when it wraps, at most all \(n\)). Among these labels, bins of total terminal occupancy strictly less than \(r/(4J)\) can hold fewer than \(r/4\). Thus at least \(r/4\) terminal labels of this block lie in bins whose total count is \(\ge r/(20\sqrt{1+sr})\). The inequality holds simultaneously for all blocks; every selected initial label is counted at most once. Summing \(F\) of the qualifying terminal total counts over labels and dividing by \(n\) proves (3), after averaging both offsets independently. In contrast to the stochastic TRACE2495 proof, no Markov-probability success factor is needed.

For \(p>1\), the inverse of \(g_s(r)=cr/\sqrt{1+sr}\) satisfies \(g_s^{-1}(z)\le C(z+sz^2)\) by the quadratic formula. Choose the nondecreasing \(F(z)=g_s^{-1}(z)^{p-1}1_{\{z\ge g_s(R)\}}\). Equation (3) yields the full moment-tail comparison with \(4C^{p-1} E[C_s(C_s+s C_s^2)^{p-1}1_{\{C_s\ge g_s(R)\}}]\). At bounded time this is controlled by a constant times the tail of \(C_s^{2p-1}\), since nonzero counts are integers. The threshold tends to infinity uniformly for bounded times, proving UI backward transfer. Combining the deterministic weak reversibility and the existing pair-moment bridge yields the stated fully deterministic sufficient criterion.

## 3. Sharpness without confusing mean roots and sample roots

Use the proved deterministic comparator in TRACE2495, whose two source files are palm_sharp_backward_heat.md and deterministic_sharp_dyson_threshold.md. At the one fixed age \(s>0\) its actual sample Dyson count moments of every order \(u<2p-1\) are UI, initial \(p\)-th moments diverge, and original weak limit is Sine₂. The earlier conditional mean-root vs Dyson convex transport has a two-sided high-count tail transfer: \(q+\epsilon\) bounded moments on one side imply UI of \(q>1\) on the other at this bounded time. For each fixed \(1<q<2p-1\), take \(\epsilon>0\) such that \(q+\epsilon<2p-1\) and apply it to the sample and deterministic mean readout of the identical comparator. For \(q=1\), any slightly higher bounded moment gives UI. Thus **every** subthreshold mean-root moment is UI, whereas original \(p\)-th moments diverge. The weak mean-root limit itself is \(\Phi_s(\mathrm{Sine}_2)\) by deterministic continuity. In particular when \(p=2\) its original \(V_N\sim(8/3)(\log N)^2\) by that comparator source. This transfers the genuinely sharp exponent to the deterministic criterion, not to the native map. The construction still matches exactly the stated genuine native low complex traces, determinant and eigenbasis, not the native one-body matrix or its fixed-strength long-clock dynamics.

The new statements are the simultaneous all-window convex order of the finite mean-polynomial flow, and the wholly deterministic sharp reverse moment and weak-law criterion. Prior circular gradient flow, stochastic backward Palm transfer and its sharp comparator are credited, not re-claimed. The proofs use the actual heat-coefficient transform as an observable on unchanged spectral data. No native mean-root weak limit, third count UI, canonical signed deficit or BGS universality is supplied merely by these inequalities. Finite tests and Lean certify finite combinatorial constituents only.
