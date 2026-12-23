# Signed color-collision diagrams and completely positive monitored form factors

**Claim:** `BGS-TRACE-1122`.

Use the actual fixed map and maximal isotropic depth as in [TRACE-1121](native_log_clock_maximal_comb_flatness.md), whose logarithmic block estimate is the input. All normalized traces and the canonical weight are the same as in the original model.

## 4. Native two-copy collision diagrams

On the replica Hilbert space put \(Q=U\otimes\bar U\), \(C=\sum_\chi P_\chi\otimes\bar P_\chi\), \(r_C=NP\), and
\[
             F(d)=r_C^{-1/2}\|C Q^d C\|_{\rm F}
\]
with ordinary Frobenius norm. This is the exact coincidence-of-maximal-colors projection, basis-independent within each rank-P fiber. The identity
\[
 \|C Q^d C\|_{\rm F}^2
    =\sum_{\chi,\psi}\|P_\chi U^dP_\psi\|_{\rm F}^4
\]
is an elementary tensor factorization with orthogonal blocks. For each of the P unit inputs in a source cell let \(p_\chi=\|P_\chi U^d v\|^2\). Cauchy over those inputs bounds the source's row sum of fourth powers by \(P\sum_{v,\chi}p_\chi^2\le P\sum_v\max_\chi p_\chi\). By (4), for every contiguous integer window \(\mathcal I\),
\[
                        \operatorname{Avg}_{d\in\mathcal I}F(d)^2
                  \le C/\min(|\mathcal I|,H) .                       \tag{5}
\]
For a single insertion, \(\mathrm{tr}_{N^2}(C Q^m)=N^{-2}\sum_\chi|\mathrm{Tr}(P_\chi U^m)|^2\) is positive. Its average on \(\mathcal I\) is at most \((P/N) C/\min(|\mathcal I|,H)\), by Cauchy in the P diagonal entries and (4). A k-fold cyclic signed insertion with positive consecutive gaps \(d_1,\ldots,d_k\) has, for \(k\ge2\),
\[
 |\mathrm{tr}_{N^2}(C Q^{d_1}C Q^{d_2}\cdots C Q^{d_k})|
                       \le (P/N) F(d_1)F(d_2),                       \tag{6}
\]
by normalized trace Cauchy with two Frobenius factors and the remaining unit op-norm factors on the collision subspace. This retains the real quantum phases of the signed trace; only its proof uses positive energy. For a uniform ordered positive composition of \(m\asymp N\) into k gaps, (5) gives \(\mathbb E F(d_1)F(d_2)\le C k^2/H\): for k=2, \(d_2=m-d_1\) and use Cauchy over d; for k≥3 their joint atom probability is \(\le (k-1)(k-2)/((m-1)(m-2))\) by the exact stars-and-bars count. The two free sums each satisfy \(\sum_{1\le d\le m}F(d)\le C m/\sqrt H\) by (5). No assumption is made of independent quantum trajectories or phases.

A concise signed consequence uses a weak same-color absorber \(Q_s=e^{-s C/N}Q\) with real \(s\ge0\). For the actual canonical weight w (or any uniformly bounded weight supported in a fixed \(0<a\le m/N\le b\)),
\[
 \left|\sum_m w(m/N)\big[\mathrm{tr}_{N^2}(Q_s^m)-|q_m|^2\big]\right|
       \le \frac{C_w\,s(1+s)e^{b s}}{H}.                             \tag{7}
\]
Indeed \(e^{-sC/N}=I-(1-e^{-s/N})C\) exactly. Expand every cyclic signed insertion from a k-subset of the m sites, with coefficient \((-(1-e^{-s/N}))^k\). Rooting each subset at one of its k chosen sites shows its cyclic trace average is exactly the ordered-positive-composition average, since each rooted ordered composition has m possible starting positions and \(k\binom m k=m\binom{m-1}{k-1}\). The k=1 term summed against w is \(\le C s/H\) by its positive average and \(m(1-e^{-s/N})\le b s\). For k≥2, (6) and its composition bound suppress the entire order by \((P/N)\binom m k(s/N)^k C k^2/H\) for each m. There are \(O(N)\) clocks, \(P\le41\), and \(\sum_{k\ge1} k^2 (bs)^k/k!=(bs+(bs)^2)e^{bs}\). At s=0 the trace is exactly \(\mathrm{tr}_{N^2}(Q^m)=|q_m|^2\); no unweighted term has been relabeled. In particular (7) is \(o(1)\) even for \(s=c_1\log\log N\) with fixed \(c_1<1/b\). At the literal scaling this is a suppression of normalized finite-color contact diagrams and does not show decay of the collision-free or weakly absorbed canonical sum. The exact invariant maximally entangled vector belongs to C, so op-norm leakage of C was not used.


## 5. Stronger uniform completely positive color-readout theorem

Let \(\alpha\in[0,1]\) be any dimension-dependent probability, and use the exact replica channel
\[
           Q_\alpha=[(1-\alpha)I+\alpha C]Q .
\]
This is unitary evolution followed, with probability \(\alpha\), by the nonselective maximal-comb measurement, since vectorization identifies \(C\) with the completely positive trace-preserving map \(X\mapsto \sum_\chi P_\chi X P_\chi\). In contrast to the same-color absorber of §4, all expansion words here have nonnegative replica trace: for any circled \(C\) and \(Q^d\) composition, the superoperator trace is \(\sum_\nu|\operatorname{Tr} K_\nu|^2\) for its exact Kraus operators \(K_\nu\), with normalization \(N^{-2}\). The phases inside each physical Kraus trace are still the actual phases. This is not an independence or a squared-entry approximation.

An improvement of the gap-composition bound gives, uniformly in **all** \(\alpha\),
\[
 \boxed{
 \sum_m w(m/N)\operatorname{tr}_{N^2}(Q_\alpha^m)
    =\sum_m w(m/N)(1-\alpha)^m |q_m|^2 + O_w(H^{-1}) .
 }                                                                  \tag{8}
\]
Precisely, fix \(m\asymp N\) and \(2\le k\le m\). The uniform positive-composition marginal of \(d_1\) is
\[
 p_j=\frac{\binom{m-j-1}{k-2}}{\binom{m-1}{k-1}},\quad j\ge1 ,
\]
using zero binomial coefficient outside its support. It is decreasing and
\[
 p_{H+1}\le \frac{k-1}{m-1}\exp\left(-\frac{(k-2)H}{m-2}\right)
              \le C/H.
\]
For \(k=2\) the marginal is uniform and \(m\gg H\) suffices; otherwise the first inequality follows by taking \(k-2\) factors in the ratio of binomial coefficients and the maximum of \(x e^{-Hx}\) gives the second (the discrete \(+1/m\) term is harmless). On \(1\le d\le H\), (1) gives \(F(d)^2\le a_N^2\) directly by the Frobenius identity. On the tail, (5) gives \(\sum_{H<d\le H+u} F(d)^2\le C(u/H+1)\) for every prefix. Summation by parts against the decreasing marginal yields
\[
 \mathbb E F(d_1)^2\le a_N^2+C H^{-1}\sum_{d>H}p_d+C p_{H+1}
                   \le C/H.
\]
Thus Cauchy with the identical second marginal and (6) bounds the mean trace of **every** \(k\ge2\) insertion sector by \(C P/(NH)\). At fixed m, binomial random-measurement probabilities of all such sectors sum to at most 1, so their total is \(O(P/(NH))\). The one-insertion probability is \(m\alpha(1-\alpha)^{m-1}\le1\) (use the actual binomial probability), and its positive normalized trace over the canonical clock range sums to \(O(P/H)\) by the single-insertion Bessel bound of §4. The zero-insertion sector is exact, with probability \((1-\alpha)^m\). These facts prove (8) even with arbitrary bounded real canonical weight. All estimates are in the exact coherent operator before averaging over the independent classical measurement flags.

For the attenuation \((I-\theta C)Q\) of §4 the absence of a binomial normalization prevents uniform \(\theta\) without a further coherent sign argument. A cleaner rate there still follows from the same decreasing marginal: without excluding \(d\le H\), the prefix estimate in (5) gives \(\mathbb E F(d_1)^2\le C(H^{-1}+p_1)\le C(H^{-1}+k/m)\). Hence (7)'s right side can also be taken \(C_w[(s+e^{bs}-1)/H+s e^{bs}/N]\); sum \(k\binom mk\theta^k/m\) by the binomial derivative and retain the separate one-insertion bound. If only audited fixed-r flatness is available, all these proofs work with **any fixed H** and \(a_N(H)\to0\): the final bounds are \(O(1/H)+o_N(1)\) for (8) and each fixed s in (7), then let H grow. This qualitative conclusion is independent of the logarithmic extension. The latter is what supplies the explicit inverse-log rate and uniform quantitative individual-clock consequence below.

In particular, at one physical clock \(m=T\) (or a fixed multiple in the canonical band), if \(\alpha m\ge (1+\varepsilon)\log N\), then the unnormalized zero-insertion probability is \(O(N^{-1-\varepsilon})\); the one-insertion probability is at most \(e \alpha m e^{-\alpha m}\), and its normalized trace factor is at most \(P/N\) by rank. With (6) for the other sectors this gives the actual monitored return estimate \(\operatorname{tr}_{N^2}(Q_\alpha^T)=O(1/(N\log N))\). One may choose the probability at the stated threshold, giving only logarithmically many color readouts in expectation at that physical rare clock. For the unmonitored operator the class of known estimates still leaves exactly the no-readout term, not a way to remove it. In particular (8) must not be used by dividing by a very small \((1-\alpha)^m\) to claim \(q_T\to0\).


## 6. Signed arbitrary color pairings (optional extension)

For each permutation \(\pi\) of the maximal colors, let \(C_\pi=\sum_\chi P_\chi\otimes\bar P_{\pi(\chi)}\), a rank-\(NP\) orthogonal projection. It is not in general a completely positive map under vectorization. For any two permutations \(\pi,\varsigma\), any d, and \(b_{\chi\psi}(d)=\|P_\chi U^dP_\psi\|_{\rm F}^2\), the exact cross-pair matrix norm is
\[
 \|C_\pi Q^d C_\varsigma\|_{\rm F}^2
       =\sum_{\chi,\psi} b_{\chi\psi}(d)b_{\pi(\chi),\varsigma(\psi)}(d)
       \le \sum_{\chi,\psi} b_{\chi\psi}(d)^2
       = NP\,F(d)^2 .
\]
This is Cauchy and a permutation of the exact matrix entries, with no phase approximation. Similarly \(|\mathrm{tr}_{N^2}(C_\pi Q^m)|\le\mathrm{tr}_{N^2}(C Q^m)\) by Cauchy on the color trace vector. Hence (6) and the canonical comparisons' **absolute error bounds** apply also if the projection is chosen as any \(C_{\pi_{m,j}}\) varying arbitrarily with physical window, date, and \(N\), using the same scalar coefficient at each insertion. In the analogue of (8) the mixed words can be genuinely complex, so discard claims of positivity for the insertion contribution; the total absolute bounds still hold. Rooting selected times now only counts the absolute majorant \(F(d_1)F(d_2)\), not a root-invariant projection order; cyclicity and the uniform cross-projection bound allow each rooted adjacent pair, and averaging over roots leaves the same stars-and-bars law. In particular every fixed or adaptive character offset \(\pi(\chi)=\chi+\delta\) is admissible. Summing **all** offsets would recover identity, hence also the unmarked trace, but pays roughly N such errors, and is not a valid rare-clock inference. The all-color zero Fourier mode has not been eliminated.
