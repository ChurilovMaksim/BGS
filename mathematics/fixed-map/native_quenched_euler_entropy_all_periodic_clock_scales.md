# Quenched entropy of actual rooted Euler classes at all divergent visitation scales

**Physical setup.** Let \(U=D_tM\) be the actual kick-eigenbasis unitary of TRACE1370–1371 on \(N=41^n\), including literal \(t=\tau=10^{-80}\). Write \(P_{uv}=|U_{uv}|^2\), \(p_*=\max P_{uv}\le CN^{-c_0}\), \(\|P-J_N\|\le\rho<1\). These established bounds are uniform in the common coupling. On any Heisenberg sequence \(m/N\to s\in(0,\infty)\), use the **true source law** on rooted words
\[
 \mu(x)=Z^{-1}|A(x)|^2,\quad A(x)=\prod_{t\bmod m}U_{x_{t+1},x_t},\quad Z=\mathrm{Tr}P^m=1+O(N\rho^m).
\]
Choose any divisor \(q\mid m\), write \(L=m/q\). The clock color is \(a=t\bmod q\); \(E_{auv}(x)\) counts edges \(v\to u\) at color \(a\), and \(d_{av}=\sum_u E_{auv}\). Write \(B_q(E)=\#\{y:E(y)=E\}\) for the number of **distinct rooted words**, prescribed relative offset zero, with the entire colored edge table. No division by a period or alternate Euler description.

**Theorem.** Under \(\mu\), with natural logarithms and convergence in \(L^1\),
\[
 \frac{\log B_q(E)}N\longrightarrow
      q\,\mathbb E\log(\mathrm{Pois}(s/q)!)\qquad(q\text{ fixed});
\quad
 \frac{\log B_q(E)}L\longrightarrow \tfrac{s}{2}\log2
          \qquad(q\to\infty,\ L\to\infty).
 \tag{1}
\]
The second statement has no power-law growth requirement on either parameter. In particular at \(q=1\) every physical clock is covered. This is a quenched law, **not** an equality for \(\log\mathbb E_\mu B_q\). TRACE1391 proved a strictly smaller positive lower bound using \((d-1)!\) for uncolored words. TRACE1393 is a distinct contiguous-block local bound, and TRACE1371 supplies the periodic occupation compression only in its stated range.

**Exact one-cycle entropy price.** Enlarge the labels to \((a,v)\) and lift \(P\) to \(T_{(a+1,u),(a,v)}=P_{uv}\), zero on other pairs. Give a permutation \(\pi\) of \(m\) distinguishable abstract dates and a label assignment \(\ell\) the weight \(\prod_i T_{\ell_{\pi(i)},\ell_i}\); normalize over all assignments and permutations. Summing over labels on the cycles gives partition function \(m!h_L(P^q)\), where
\[
 h_L(P^q)=[z^L]\exp\!\left(\sum_{j\ge1}{z^j\over j}\mathrm{Tr}P^{qj}\right).
\]
Indeed the ordinary cycle inventory is \([w^m]\exp\sum_h w^h\mathrm{Tr}(T^h)/h\); the latter trace vanishes off multiples of \(q\), and \(\mathrm{Tr}T^{qj}=q\mathrm{Tr}P^{qj}\). The event \(C\) that \(\pi\) is a single cycle therefore has probability \(p_0=Z/(L h_L(P^q))\). Conditional on \(C\), the edge table has **precisely its physical law \(\mu\)**: follow the cycle from a fixed abstract date, then rotate the word to put color zero first. For each fixed starting color the same cyclic rotation bijects the corresponding ordered paths with the physical color-zero paths, preserving both the tagged table and its weight.

Let \(\theta(E)=\mathbb P(C\mid E)\) in this ensemble. For every realizable table, including repeated words and parallel edges,
\[
 B_q(E)=L\,\theta(E)\,{\prod_{a,v}d_{av}!\over\prod_{a,u,v}E_{auv}!}.
 \tag{2}
\]
For the numerator count before conditioning, there are \(m!/\prod d!\) maps assigning the labels to dates. For each, split every outgoing label group into its prescribed destination groups, then biject the incoming dates into the correct target group; there are \((\prod d!)^2/\prod E!\) permutations. All resulting objects have the same weight. The single-cycle count is \((m-1)!\,qB_q(E)\) by the starting-color bijection. Taking the ratio proves (2). The absolute normalization matters: periodic colored edges yield \(L\), not \(m\), roots in this identity. As \(d\mathbb P(E\mid C)/d\mathbb P(E)=\theta(E)/p_0\), nonnegativity of relative entropy gives
\[
 0\le \mathbb E_\mu[-\log\theta(E)]\le-\log p_0 .
 \tag{3}
\]
Take \(H=\lceil C'\log N\rceil\) so \(|(P^\ell)_{uv}-1/N|\le N^{-7}\) for \(\ell\ge H\); all positive powers have entries at most \(p_*\). For \(q<H\), positivity of the trace coefficients bounds
\(\log h_L(P^q)\le \sum_{j\le L}\mathrm{Tr}P^{qj}/j
 =O(Np_*\log(2H)+\log(2L))\).
As \(L\asymp N/q\), this is \(o(L)\) uniformly. If \(q\ge H\), write the series as \((1-z)^{-1}\exp(\sum_j\epsilon_j z^j/j)\), with \(|\epsilon_j|\le N\rho^{qj}\). The coefficient is bounded above by \(\exp(\sum_j|\epsilon_j|/j)\le2\). Thus whenever \(L\to\infty\), (3) and \(\log L=o(L)\) eliminate the entropy price of connectivity in \(L^1\) at scale \(L\)—without assuming the empirical transition graph is an independent configuration model.

**Parallel edges.** By TRACE1391's two-edge closed-bridge calculation, at a lag with both inter-edge gaps \(\ge H\) a repeated exact directed edge has probability \(O(p_*/N)\); at a near lag it has probability \(O(p_*^2)\), including adjacent dates. Among same-color pairs there are \(O(mL)\) in total and \(O(mH/q)\) near (increase \(H\) by two; no near pairs if \(q>H+2\)). Thus
\[
 \mathbb E_\mu\sum\log(E_{auv}!)\le\mathbb E_\mu\sum \tbinom{E_{auv}}2
       =O(Lp_*+LH p_*^2)=o(L).
 \tag{4}
\]

**Vertex entropy.** For fixed \(q\), the marginal on the \(L\) visits at any one color is the exact closed \(P^q\)-word law; sum intermediate labels using matrix multiplication. Its one/two-coordinate Poisson occupation laws and bounded fixed factorial moments follow by the long/short-gap proof of TRACE1391 applied to \(P^q\), which has the same entry cap and at least the same gap. The empirical frequency for each fixed occupation therefore tends in \(L^1\) to its \(\mathrm{Pois}(s/q)\) frequency. Truncate \(\log(d!)\le d^2\), using the uniformly bounded third moment to bound the mean discarded tail by \(C/K\) after truncation at \(d=K\). Summing over finitely many colors proves the first assertion by (2)–(4).

Now let both \(q,L\to\infty\). Put \(Y=\sum_{av}\binom{d_{av}}2,\ V=\sum_{av}\binom{d_{av}}3\). A selected tuple of dates carrying the same label has probability \(Z^{-1}\sum_v\prod_{i}(P^{h_i})_{vv}\), where \(h_i\) are the cyclic gaps. For triples with zero, one, or two gaps \(<H\) this gives respectively \(O(N^{-2}),O(p_*/N),O(p_*^2)\); all three cannot be short. The respective numbers of eligible same-color triples are bounded by \(O(mL^2),O(mLH/q),O(m(H/q)^2)\) when near gaps exist. Hence
\[
 \mathbb E V=O(mL^2/N^2 +mLH p_*/(qN)+m(H/q)^2p_*^2)=o(L).
\]
Moreover the expected number of equal-label pairs with cyclic distance \(<4H\) is \(O((mH/q)p_*)=o(L)\). Discard these pairs and write \(Y'\) for the remainder. There are \(K=q\binom L2+O(mH/q)\) candidate pairs, each with probability \(N^{-1}(1+O(N^{-5}))\); thus \(\mathbb EY'/L\to s/2\).

For the second moment of \(Y'\), identical pairs cost \(O(L)\); distinct pairs sharing an endpoint cost \(O(\mathbb EV)\). For four distinct marked dates with all gaps \(\ge H\), the two pair constraints have probability \(N^{-2}(1+O(N^{-5}))\) by independent summation over the two free *labels* (they may coincide). The same relative estimate holds with exactly one short cyclic gap: it necessarily joins different pairs and the one unconstrained short kernel has sum of entries \(N\), multiplying the three long uniform entries. If two short gaps occur, the short edges must be disjoint and cross from one pair to the other, since any three connected near endpoints would contain both members of one selected pair at distance \(<2H\); there cannot be three short gaps. Summing the two resulting short kernels, in either common or reverse orientation, costs at most \(Np_*\) since both kernels are bistochastic and each entry is at most \(p_*\). Thus the probability is \(O(p_*/N)\). At most \(O(mL H(1+H/q))\) such ordered pair-pairs exist: fix the first pair, then choose a point within \(H\) of one endpoint and a point of the same color within \(H\) of the other endpoint. This contribution is \(O(LH(1+H/q)p_*)=o(L)\). Consequently
\(\mathrm{Var}(Y')=o(L^2)\) after subtracting \((\mathbb E Y')^2\).
It follows that \(Y/L\to s/2\) in \(L^1\). For all integers \(d\ge0\), \(|\log(d!)-(\log2)\binom d2|\le C\binom d3\), since it vanishes for \(d\le2\). Equations (2)–(4) now yield the second law (1). The coefficient \(s/2\), rather than \(s\) or \(s^2/2\), uses \(L=m/q\) as speed.

**Actual forced compensation at typical physical occupations.** At fixed offset, write \(W_d=\sum_{x:d(x)=d}|A(x)|^2\), \(D_d=\sum_{x:d(x)=d}|A(x)|^2B_q(E(x))\), \(F_d=|\sum_{x:d(x)=d}A(x)|^2\). The equal-edge and the full occupation subtotals are respectively \(\sum D_d\), \(\sum F_d\); the true signed occupation-minus-edge subtotal in a fiber is exactly \(F_d-D_d\). For \(q\) fixed write \(b_N=N,\ \alpha=q\mathbb E\log(\mathrm{Pois}(s/q)!)\); for \(q,L\to\infty\), write \(b_N=L,\ \alpha=s\log 2/2\). For each \(\varepsilon>0\), for \((W_d/Z)\)-probability tending to one,
\[
 D_d/W_d\ge e^{(\alpha-\varepsilon)b_N},\qquad
 F_d/D_d\le e^{-(\alpha-\varepsilon)b_N}.
 \tag{5}
\]
Indeed \(\sum F_d\le N^2\) by integrating the squared trace of a product of \(m\) physical unitary steps with independent diagonal phase variables indexed by \((a,v)\); this is an exact Fourier coefficient, not replacing the kick by an iid phase in the original dynamics. If \(L\le(\log N)^2\) in the growing-color regime the polynomial bound is insufficient, but TRACE1371's fixed-offset trace is \(L+O(N^{2L}\rho_1^{q-1})=L+o(1)\). Here the tensor degree is \(L\le N^{\epsilon_0}\), the number of columns \(q=m/L\), and the two boundary permutations are the same \(L\)-cycle, whose centralizer has size \(L\). Thus in both regimes \(\log^+\sum F_d=o(b_N)\), even for arbitrarily slowly growing \(L\). Markov's inequality controls \(F_d/W_d\) since its expectation under \(W_d/Z\) is \(\sum F_d/Z\). By (1), the conditional probability of \(\log B_q(E)\ge(\alpha-\varepsilon/3)b_N\) given \(d\) exceeds \(1/2\) on a \(W_d/Z\)-typical set. Consequently \(D_d/W_d=\mathbb E_\mu[B_q(E)\mid d]\) obeys the required lower bound; distributing the \(\varepsilon\) budget proves (5). In particular \(\sum D_d\ge e^{(\alpha-\varepsilon)b_N}\), and \(\sum(F_d-D_d)\le -e^{(\alpha-\varepsilon)b_N}\) for all sufficiently large \(N\) (use a smaller error in the intermediate bounds).

We have neither equated the quenched entropy with the generally larger annealed rate nor controlled the cancellation beyond this occupation lock. The construction also applies to the kick-eigenbasis bare map, and supplies no independent W6 stationary-phase pin, no global finite signed constant, and no Sine₂ limit. At bounded \(L\), (1) does not apply; finite-encounter switch laws are a distinct regime.
