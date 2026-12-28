# A growing logarithmic force floor for the unmodified trace

**BGS-TRACE-495 (scoped).**

For the unmodified native fixed \(\tau=10^{-80}\), write \(Z(d)\) for the coherent subtotal of one coordinate difference word and \(r_i=d_{i-1}-6d_i+d_{i+1}\bmod N\), with centered absolute magnitude as in [the fixed-threshold proof](physical_native_bounded_integer_force_escape.md). Let \(H_N=\lfloor (\log N)/100\rfloor\), \(B_N=2H_N\), with natural logarithms. For each fixed band \(0<a\le m/N\le b<\infty\), absolute constants \(\eta,c>0\) and all sufficiently large odd \(N\), one has
\[
  \sum_{\#\{i: |r_i|_N>B_N\}\le\eta m/\log N}
           |Z(d)-\mathbf1_{d\equiv0}|\le C_{a,b} e^{-c m}.                         \tag{1}
\]
Thus any nonidentity remainder in the physically unmodified Heisenberg return can be confined to a genuinely growing force range: besides the [macroscopic all-site Ward cap](physical_native_uniform_force_shadowing.md), more than \(\eta m/\log N\) integer forces must exceed \(2\lfloor(\log N)/100\rfloor\). The onset is not evaluated and the residual signed sum is not estimated. The bound is absolute over full difference words, not the individual position paths inside one word.

A second consequence is that **every fixed force threshold**, however large, can replace 20,000 in the [all-growing-clock logarithmic defect budget](physical_native_force_information_budget.md), with constants depending on that fixed threshold. In particular \(B=2\cdot10^{76}\) is allowed at literal coupling; this example is just a fixed integer, not a simultaneous limiting statement. The two consequences need not be compared at a practically meaningful value of \(N\).

## A weighted absolute Fourier transfer, before summing the alphabet

Use \(\alpha=(k,c)\in\mathbb Z^2\) for an ordinary torus Fourier character \(e_\alpha\), and \(T=S^T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\). For any \(v=(k,c)\), set
\[
  u=k+c/\sqrt2,\quad s=k-c/\sqrt2,\quad w(v)=\exp((|s|-|u|)/16).
\]
Under \(T\), these coordinates transform to \((\lambda u,\lambda^{-1}s)\) with \(\lambda=3+2\sqrt2\). Since \(1-\lambda^{-1}>4/5\) and \(|s|+|u|\ge\|v\|_\infty\),
\[
             w(Tv)/w(v)\le\exp(-\|v\|_\infty/20).                             \tag{2}
\]
A native generator mode \(n=(a,l)\) has \(|a|\le9, |l|\le1\). Its single shift changes \(\log w\) by at most \((|a+l/\sqrt2|+|a-l/\sqrt2|)/16\le18/16\).

The physical transfer on classical functions is \(C_{G_t}=C_{\Phi_g^{t/(2\pi)}} C_S\). One Lie insertion of the time-\(t\) generator on \(e_v\) has absolute Fourier coefficients \(2\pi|\widehat g_n|\,|a v_2-l v_1|\) at \(v+n\). The total is at most \(W\|v\|_\infty\) with \(W=2\pi\sum |\widehat g_{a,l}|(|a|+|l|)<50\) from the literal finite [Fourier table](../../computations/verification/replay_native_anisotropic_force.py). For initial \(v\) the total weighted relative cost of all order-\(j\) histories is therefore bounded by
\[
    \frac{(|t|W e^{18/16})^j}{j!}\prod_{i=0}^{j-1}(\|v\|_\infty+9i).
\]
First without weights, the convergent Taylor series gives the exact physical transport: each fixed number of spatial derivatives adds only a polynomial in \(j\) for fixed starting frequency, so the series defines a classical solution of the transport equation in a neighborhood of the time interval under consideration. Uniqueness by the smooth flow identifies it. The weighted estimate then follows also for absolute individual insertion histories. Zero cannot be reached from a nonzero frequency by a nonzero final Lie insertion because \(n=-v\) gives symplectic determinant zero.

Summing the binomial rising-factor series gives \((1-9|t|W e^{18/16})^{-\|v\|_\infty/9}\). For \(|t|\le10^{-6}\), \(e^{18/16}<4\), and \(\|T\alpha\|_\infty\le7\|\alpha\|_\infty\), this positive exponent is at most \(0.003\|\alpha\|_\infty\) by \(-\log(1-x)\le2x\) for \(x<1/2\). Combining with (2) yields, for \(L_{\beta\alpha}=|\langle e_\beta,C_{G_t}e_\alpha\rangle|\) on nonzero Fourier indices,
\[
  \sum_{\beta\ne0}\frac{w(\beta)}{w(\alpha)}L_{\beta\alpha}
                      \le e^{-\|\alpha\|_\infty/25}.                                \tag{3}
\]
This is an elementary anisotropic Fourier-norm estimate, not the assertion that the area-preserving map contracts ordinary \(L^2\).

For \(|c|\le H\), \(|\log w(k,c)|\le\sqrt2 H/16\) independently of \(k\); this balancing on the unrestricted horizontal axis is important. Let \(\rho_0=e^{-1/25}\). First summing at a fixed initial Fourier index in (3), then summing that index using the summable \(e^{-\|\alpha\|_\infty/25}\), gives
\[
 \sum_{|c_0|,\ldots,|c_l|\le H}
       \|\widetilde K^t_{c_l c_{l-1}}\cdots\widetilde K^t_{c_1 c_0}\|
                \le A_H\rho_0^l,qquad A_H=C(1+H)e^{\sqrt2 H/8}.                    \tag{4}
\]
Indeed each product norm is bounded by the sum of magnitudes of its Fourier matrix entries, then by the sum over its compatible intermediate Fourier paths. Sum over the prescribed offset words only after assigning the endpoints and intermediates to these paths. The ratio \(w(\alpha_0)/w(\alpha_l)\) is at most \(e^{\sqrt2 H/8}\). Nonnegative concatenation and (3) bound the sum with the ratio inserted by \(\rho_0^{l-1}\sum_{\alpha\ne0}e^{-\|\alpha\|_\infty/25}\) for \(l\ge1\); enlarge \(A_H\) for zero-length runs. This proves a sum of word *norms*, not merely the norm of their sum.

## Lifting the low-cylinder bound to the physical quantum map

At literal fixed \(t=\tau\), use the [four-branch expansion](four_branch_parametrix.md) with the actual uniform [shifted finite-type estimates](physical_sparse_displacement_clock_words.md). In the common step-function isometries \(J_N\) of the native fibers, for \(|a|,|b|\le H\le N/4\) the operator-norm error is
\[
 \|J_N\widetilde B_N(b,a)J_N^*-\widetilde K^\tau_{ba}\|
           \le \varepsilon_N(H)=C_\tau\{N^{-1/100}+(1+H)^2/N\}.                    \tag{5}
\]
For distinct branch indices the oscillation scale is **\(N\)**, not the offset size: the two shifted Fourier witnesses in the cited proof give its uniform finite type on the full translated chart parameter range, and the final good/bad-square TT* estimate there bounds each such term by \(C_\tau N^{-1/100}\). For an equal branch, Taylor expand its phase \(N[S_j(x,y)-S_j(x+b/N,y+a/N)]\) at the sampled output/input pair, obtaining the phase in (2) of [the one-step proof](physical_native_single_step_offset_entropy.md) with uniform additive error \(O_\tau(H^2/N)\) from the bounded Hessian. The product amplitudes differ from their coincident leading values by \(O_\tau((1+H)/N)\). The resulting kernel, extended as cellwise constant values by \(J_N\), differs from its fixed classical kernel by the same \(O_\tau((1+H)/N)\) in Hilbert–Schmidt norm because its first derivatives cost \(O_\tau(1+H)\) on the lifted fundamental square. The exact branch gluing handles wraps; no based-point representative is switched at a seam. The WKB remainder is \(O_\tau(N^{-1})\) in operator norm. The limiting equal-branch kernel was identified with \(K^\tau_{ba}\) for *each* integer pair by the fixed-pair one-step Egorov pairing; (5) uses the uniform direct kernel estimates, not an Egorov bound at growing Fourier frequency. Removal of the constant in its unique zero fiber commutes exactly with the step embedding.

Expand the product of \(l\) embedded quantum blocks into classical runs and \(q\) error insertions. For each prescribed set of error edges there are at most \((2H+1)^2\) independent endpoint choices per such edge even if all join constraints are dropped. The \(q+1\) remaining runs satisfy (4), including empty runs. Submultiplicativity and summing placements yield
\[
 \sum_{|c_0|,\ldots,|c_l|\le H}
       \|\widetilde B_N(c_l,c_{l-1})\cdots\widetilde B_N(c_1,c_0)\|
       \le A_H[\rho_0 + A_H(2H+1)^2\varepsilon_N(H)]^l.                           \tag{6}
\]
This also proves the bounded-cell input needed for every fixed \(H\), and the all-growing-clock fixed-threshold assertion follows by using the existing [prefix and cyclic rooting proof](physical_native_force_information_budget.md) at the new fixed radius. For variable \(H=H_N\), \(A_H=N^{\sqrt2/800+o(1)}\le N^{0.002}\) eventually, so the bracket in (6) is at most \(\rho_1=e^{-1/26}<1\) for all sufficiently large odd \(N\).

## Excursions at the growing threshold, with correct endpoint counting

Condition on **both** initial offsets \(c_{-1},c_0\) and extend one edge per constrained force. There are exactly \(D=2B_N+1=O(\log N)\) possible successors at a good site. Set \(R=(1+\log N)^{1000}\), and classify pair heights \(h_j=\max(|c_j|_N,|c_{j+1}|_N)\) as base \(h_j\le H_N\), intermediate \(H_N<h_j\le R\), or high. By the same [integer excursion proof](physical_native_bounded_integer_force_escape.md), intermediate stretches have length \(\le J=\lceil2\log_3 R\rceil+5=O(\log\log N)\). It uses \(8R+B_N<N\) eventually and outward growth \(5h-B_N\ge3h\) above \(H_N\). A high stretch bracketed by nonhigh edges must attain a site maximum \(\ge(N-B_N)/8\). From \(h_{j+1}\le7h_j+B_N\) and \(R=N^{o(1)}\), its length is at least \((\log N)/4\) for all sufficiently large \(N\). Therefore in a complete nonbase excursion at least half the edges are high. On either open-end incomplete excursion, the number of high edges is at least \(v/2-3J\) for total length \(v\). These statements also cover the single unanchored excursion of an interval with no base edge: its *initial pair has already been fixed*.

The source large-offset one-block bound gives \(\theta=C_\tau(1+R)^{-1/100}=(\log N)^{-10+o(1)}\) per high edge. After reserving \(\rho_1^v\), a complete excursion has integrated conditional row bound
\(w_N\le\sum_{v\ge (\log N)/4}(D\sqrt\theta/\rho_1)^v \le N^{-c_1\log\log N}\).
An incomplete end, summed over all lengths, costs at most \(\theta^{-3J}/(1-D\sqrt\theta/\rho_1)=N^{o(1)}\). Base stretches cost \(A_H\rho_1^v\) by (6). Again sum segment choices **backwards** from each fixed preceding adjacent pair; entire complete start sets overcount by an arbitrary subset of edges. The full row envelope for \(l\) constrained successors is at most
\[
 N^{o(1)} A_H^3 [\rho_1(1+A_H w_N)]^l
                    \le N^{0.01} e^{-l/27}.                                            \tag{7}
\]
This is not a bound after summing arbitrary initial pairs for free; such a sum costs up to \(N^2\), already at short clocks.

For the cyclic trace, take an initial pair in at most \(N^2\) ways and bound the trace by \(N\) times its norm. One can instead start with two prescribed adjacent labels \(c_{-1},c_0\), and generate precisely the \(m\) edges from vertices \(0,\ldots,m-1\), retaining the two final equality constraints for the actual cyclic word and dropping them only for the nonnegative majorant. At any unconstrained force site there are at most \(N\) successors of norm at most one. For a prescribed set of \(q\) exceptions use (7) on the \(q+1\) good runs: the total is at most \(N^{3+0.01(q+1)}N^q e^{-(m-q)/27}\). Multiply by \(\binom mq\le m^q\) and sum at most \(m+1\) choices of \(q\). On \(aN\le m\le bN\), any sufficiently small fixed \(\eta\), for instance \(1/500\), absorbs these factors exponentially whenever \(q\le\eta m/\log N\). This proves (1).

[Finite replay](../../computations/verification/replay_native_anisotropic_force.py): native generator weights, balanced-coordinate algebra and a finite positive Fourier-path majorant. The sampled branch finite-type bound, weighted infinite transfer and growing-clock conclusion are analytic rather than consequences of a finite scan.
