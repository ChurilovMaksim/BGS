# The exact circular-beta upper tail of the whole signed spatial band, from arbitrary growing deviations to saturation

Use the original positive canonical weight, or the nonnegative weight class of 3d63c5e4, with \(b_N=N^{-1}\sum_m w(m/N)\to b>0\). For *every* fixed \(\beta>0\) let the \(N\) eigenangles have the genuine circular beta law, of density proportional to the circular Vandermonde to power \(\beta\) relative to labelled uniform angles in turns. If \(q_N\) are arbitrary real numbers satisfying \(q_N\to\infty\) and \(q_N<N\), then
\[
 \boxed{\displaystyle
 -\log\Pr\{V_N\ge b_N q_N\}
 \sim \frac{\beta}{2}\,N q_N\!
   \left(\log q_N+\frac12\log\frac{N}{N-q_N}\right).}                   \tag{1}
\]
Here \(V_N=N^{-2}\sum_m w(m/N)|p_m|^2\) includes all ordered point pairs after Fourier conversion. In particular (1) holds even for arbitrarily slowly diverging \(q_N\), for \(q_N/N\to x\in(0,1)\), and if the deficit \(1-q_N/N\) is arbitrarily tiny but positive. It is not a fixed-threshold central-limit or small-deviation claim. Any absolutely continuous Gibbs perturbation whose log-density oscillation is little-oh of the right side of (1) leaves (1) unchanged, by likelihood comparison. The normalizer \(b_N\) is the true finite CUE mean for the canonical post-Heisenberg band, not an asserted mean for every beta.

## 1. Uniform true density budget in a prescribed coarse partition

Let \(v(x)=N^{-1/2}(e^{2\pi i jx/N})_{j=0}^{N-1}\), where \(x=N\theta\) is the unfolded coordinate. For every fixed finite length \(L\), the determinant of the feature Gram matrix of \(k\) points in an unfolded interval of length at most \(L\) is at most
\[
                      \exp[-k^2\log k+C_L k^2] .                          \tag{2}
\]
Interpret the exponent as zero for \(k=0\). Indeed \(\|v^{(j)}\|\le(2\pi)^j\). At step \(j\), the distance of the next vector from the preceding span is at most \((2\pi L)^j/j!\) by the polynomial interpolation error: the vector-valued divided difference of order \(j\) is an average of \(v^{(j)}\) with simplex volume \(1/j!\), by repeated integration of the first difference; multiply by the \(j\) node differences. Repeated nodes only reduce the determinant to zero. Gram–Schmidt squares and multiplies these bounds from \(j=0\) to \(k-1\). Finally \(2\sum_{j<k}\log(j!)=k^2\log k+O(k^2)\) by elementary integral comparison. Folding across a circle seam uses the corresponding unwrapped arc.

In any partition into arcs of length at most \(L\) with counts \(n_i\), the full circular Vandermonde obeys a *deterministic* simultaneous bound, for every configuration,
\[
 |\Delta|^\beta\le N^{\beta N/2}
 \exp\!\left[-\tfrac\beta2\sum_i n_i^2\log n_i+C_{\beta,L}\sum_i n_i^2\right].       \tag{3}
\]
In fact \(|\Delta|^2=N^N\det\operatorname{Gram}(v(x_1),\ldots,v(x_N))\). The full Gram determinant is at most the product of the principal Gram determinants in the cells: in Gram–Schmidt, retaining all earlier cells can only decrease each residual compared with using its own preceding cell vectors. This argument works even for \(\beta\ne2\); it does not assert determinantal negative association in such ensembles.

The labelled normalizer \(Z_{N,\beta}\) lies between \(N^{\beta N/2}e^{-C_\beta N}\) and \(N^{\beta N/2}\). The upper bound is Hadamard. For the lower bound center one box of length \(c/N\) at each of the \(N\)-th roots in turns, with small fixed \(c\). Their centers have squared Vandermonde \(N^N\) by Fourier orthogonality. Choose independent uniform centered displacements in the boxes. For \(\ell(d)=\log|2\sin\pi d|\), the first Taylor term about each centered difference has zero mean, and \(|\ell''(d)|\le C/\operatorname{dist}(d,\mathbb Z)^2\). Since the centers are separated by \(1/N\), a pair's perturbed distance stays comparable to its center distance throughout. The sum of reciprocal squared distances over other centers for each center is \(O(N^2)\); multiplying by jitter variance \(O(N^{-2})\) gives expected log-Vandermonde loss only \(O(N)\) in total. Jensen transfers this to the integral of the positive Vandermonde power. All \(N!\) assignments to the disjoint boxes give the same integral, and \(N!(c/N)^N\ge e^{-C N}\). This elementary normalization agrees with the classical Dyson integral but does not require it. Retaining this order-\(N\) error is essential for arbitrarily slow \(q_N\).

## 2. Sharp upper cost for a diverging band

Let \(K_N(y)=N^{-1}\sum_m w(m/N)\cos(2\pi m y/N)\). As in 3d63c5e4, \(|K_N(y)|\le b_N\) and \(|K_N(y)|\le C/(1+\operatorname{dist}_N(y,0)^2)\). Fix any \(\zeta>0\). We show that for all large \(N\) and any configuration, there is a partition into intervals of length at most a fixed \(S_\zeta\) such that, with \(S_2=\sum_i n_i^2\),
\[
                              V_N\le (b_N+\zeta) S_2/N.                  \tag{4}
\]
First use the cyclic partition into unit bins with counts \(m_i\). For a large fixed \(R\), the absolute sum of kernel values of pairs at unfolded distance greater than \(R\) is at most \((C/R)\sum m_i^2\). Indeed only bin-index distances greater than \(R-1\) can contribute, and the absolute bin envelope has corresponding row sum \(O(1/R)\); use \(2m_i m_j\le m_i^2+m_j^2\). Now take a coarser cyclic partition into equal intervals of length \(s=N/\lfloor N/L\rfloor\in[L,2L]\) for a fixed \(L\gg R\) and all sufficiently large \(N\). Average its offset uniformly over one cell. Two points of distance at most \(R\) lie in the same coarse cell with probability at least \(1-R/s\), by measuring offsets that put a boundary between them. Also the averaged coarse square sum is at least \((1-1/s)\sum_i m_i^2\) by applying this to pairs in a common unit bin. Hence the full pair sum divided by \(N\) is bounded by the averaged coarse square sum divided by \(N\) times
\[
                   b_N/(1-R/s)+(C/R)/(1-1/s).
\]
First choose \(R\) large, then \(L\) large, to obtain (4) for some offset with \(S_\zeta=2L\). No union bound on random partitions is needed: (3) is a pointwise upper bound on the same density in *every* such partition, including the offset chosen for a particular configuration.

By convexity of \(z\log z\) in the size-biased probability weights \(n_i/N\),
\[
              \sum_i n_i^2\log n_i\ge S_2\log(S_2/N).                    \tag{5}
\]
Combine (3)–(5) and the true normalizer bound. If \(V_N\ge b_N q\), then \(S_2/N\ge b_Nq/(b_N+\zeta)\), on which the density bound exponent is decreasing for diverging \(q\). Integrating this pointwise density bound over a domain of Lebesgue product measure at most one yields
\[
 \liminf_{N\to\infty}\frac{-\log\Pr(V_N\ge b_Nq_N)}{Nq_N\log q_N}
                    \ge \frac\beta2\frac b{b+\zeta}.
\]
Send \(\zeta\downarrow0\). This leading upper probability estimate applies to all diverging \(q_N<N\); very close to saturation we will sharpen it.

## 3. Sharp lower cost when \(q_N=o(N)\): incomplete clocks and genuine continuous neighborhoods

Fix small \(\rho>0\), and let \(L=\lfloor N/[(1+\rho)q_N]\rfloor\), \(Q=N/L\sim(1+\rho)q_N\), \(k=\lfloor Q\rfloor\), \(R=N-Lk<L\). Here \(L\to\infty\), \(Q\to\infty\). Make \(k\) full tracks of \(L\) equally spaced points in angular turns
\[
            a/L+x_j/N\quad (0\le a<L,\ 1\le j\le k)
\]
and, when \(R>0\), a partial track of \(R\) of the same tooth locations with offset \(x_{k+1}/N\). The \(x_j\) are equally spaced at spacing \(h/(k+1)\) in \([-h,h]\) for a small fixed \(h=h(\rho)>0\). Choose the partial subset of \(L\)-th roots with squared Vandermonde at least \(L^R/\binom LR\); Cauchy–Binet for the \(L\times R\) matrix of the first \(R\) Fourier columns gives that exact average. For \(R=0\) interpret it as one.

The squared Vandermonde of the complete set of centers has logarithm at least
\[
            N\log L - NQ\log Q - C_h NQ .                                \tag{6}
\]
Each full track contributes \(L^L\) to its internal squared Vandermonde and the subset contributes its preceding bound, with \(\log\binom LR\le L\log 2\). Between complete tracks \(j,j'\), the squared product of cross-chords is \(|1-e^{2\pi i(x_j-x_{j'})/Q}|^{2L}\), by evaluating the monic full-clock polynomial at the other track; between a complete and the partial track the exponent is exactly \(2R\). In those factors the modulus is bounded below by \((c h/Q)|j-j'|/(k+1)\). The total exponent of \(Q^{-1}\) is \(Lk(k-1)+2kR\le NQ\). The summed extra logarithms of relative separations cost \(O_h(Lk^2+Rk)=O_h(NQ)\), using \(\sum_{j=1}^k\log((k+1)/j)\le C k\). This proves (6) even if the partial subset is appreciable. Using the smallest spacing as a bound for every difference instead would incorrectly double the leading logarithm.

Independently jitter every center in a box of length \(c_h/[N(k+1)]\), with \(c_h\ll h\). The minimum center spacing is at least \(c'h/[N(k+1)]\). On any circle with minimum gap \(d_0\), the sum of reciprocal squared pair distances from any center is \(O(d_0^{-2})\) by ordering both directions. The Taylor/Jensen argument of §1 therefore costs only \(O_\beta(N)\) in the averaged log density for this arbitrary center set. All these boxes are disjoint, and the probability of one point per box includes **all** \(N!\) label assignments. By (6), the normalization upper \(N^{\beta N/2}\), and \(N!\ge(N/e)^N\), this event has probability at least
\[
     \exp[-(\beta/2)NQ\log Q-O_{h,\beta}(NQ+N\log(2Q))].                \tag{7}
\]
In particular no \(N\log N\) penalty has been silently discarded.

On the entire event, not only at its centers, at each \(m=lL\) in the support of \(w(m/N)\) the normalized trace has real part at least \(1-C_w h^2\): the tooth phases are integral and all small offsets have absolute size at most \(2h/N\) in turns. The nonresonant summands are nonnegative in the spectral definition of \(V_N\). Hence
\[
        V_N\ge (1-C'_w h^2)\sum_l w(l/Q)
                  =(1-C'_w h^2)Q (b+o(1)).
\]
Given \(\rho\), choose \(h\) small enough to exceed \(b_Nq_N\) for all large \(N\). Equation (7), then \(\rho\downarrow0\), matches the upper cost in §2 for all diverging sublinear \(q_N\), with no divisibility assumption and no change of ensemble.

## 4. Arbitrarily near the absolute upper edge

Suppose \(\epsilon_N=1-q_N/N\downarrow0\). The nonnegative weight with positive width gives constants \(c,C>0\) such that for every sufficiently large \(N\), uniformly for the unfolded separation \(y\),
\[
 c\min(1,\operatorname{dist}_N(y,0)^2)
 \le 1-K_N(y)/b_N
 \le C\min(1,\operatorname{dist}_N(y,0)^2).                               \tag{8}
\]
Near zero compare \(1-\cos(2\pi m y/N)\) with \((m y/N)^2\) on the compact band; the positive second frequency moment converges to \(\int t^2w(t)dt>0\). Away from zero use uniform convergence on compact sets and the summable envelope, as in 3d63c5e4. On \(X_N=V_N/(Nb_N)\ge1-\epsilon_N\), all but \(o(N^2)\) ordered pairs have unfolded distance at most \(s_N=\sqrt{\epsilon_N}\log(1/\epsilon_N)\) by (8), since the exceptional fraction is at most \(C/\log^2(1/\epsilon_N)\) eventually. Each of the remaining off-diagonal pairs costs at least \(\log N+\log(1/s_N)-O(1)\) in the negative log-chord. Other pairs cost at worst \(-\log 2\). Uniformly the density thus costs at least
\[
              (1-o(1))(\beta/2)N^2
                      [\log N+\tfrac12\log(1/\epsilon_N)].
\]
The pure normalizer contributes only \(O_\beta(N\log N)\) here. The logarithm of the extra log in \(s_N\) is negligible relative to the bracket for any rate \(\epsilon_N\to0\).

Conversely, inside one turn-arc of length \(h_N=c'\sqrt{\epsilon_N}/N\) put \(N\) respectively labelled boxes around equally spaced interior positions, with width a small fixed fraction of \(h_N/N\). By (8) every configuration in the boxes meets the event for sufficiently small absolute \(c'\). Its Vandermonde logarithm is bounded below by
\[
 (\beta/2)N(N-1)\log h_N-O_\beta(N^2):
\]
each chord is at least \(c h_N |i-j|/N\), and summing the remaining relative logarithms costs only \(O(N^2)\). Even the labelled box-volume loss is only \(O(N[\log N+\log(1/\epsilon_N)])\); it is negligible relative to \(N^2[\log N+\frac12\log(1/\epsilon_N)]\), with no lower restriction on the deficit. This proves the matching near-edge rate.

If \(q_N/N\to x\in(0,1)\), the exact full rate from 3d63c5e4 yields \(-\log\Pr(V_N\ge b_Nq_N)\sim(\beta/2)xN^2\log N\) by squeezing the moving threshold between \(x\pm\eta\) before sending \(\eta\downarrow0\). Every subsequence has a further subsequence with \(q_N/N\) converging in \([0,1]\). The sublinear, interior, and saturation answers are exactly the relative equivalents of the single right side of (1) in these three cases. This finishes the proof for arbitrary moving thresholds.

**Scope and prior work.** The exact one-window all-beta finite overcrowding and fused-charge screening theorem in the maintained all_beta_fused_charge_screening_and_overcrowding.md, and Holcomb–Valkó's [Sine-beta overcrowding law](https://arxiv.org/abs/1506.07117), concern a *specified* local count. They do not measure this whole moving signed spatial pair band across the full spectrum. Equations (3)–(7) address that global cost, with a matching many-packet construction. Circular-beta pair statistics have been studied extensively; no external novelty certificate is claimed. This is a true all-beta reference law, not a proof of the unheated deterministic BGS hypothesis.

## 5. Deterministic sharp variational law for the actual unheated discriminant

Write \(D_N=N\log N-\log|\operatorname{Disc}\det(zI-U)|\), infinite at a repeated root. Thus \(D_N=N\log N-\log|\Delta|^2\), nonnegative by Hadamard. Let \(B_N=Nq_N[\log q_N+\tfrac12\log(N/(N-q_N))]\) for the moving thresholds in (1). Then
\[
                  \inf_{V_N(U)\ge b_N q_N} D_N(U)\sim B_N.                \tag{9}
\]
This is a deterministic constraint on *every* closed unitary, including the actual BGS matrix if its individual band reaches that threshold. Conversely, simple configurations attain this cost to leading order. For \(q_N=o(N)\) the lower bound on \(D_N\) is the pointwise argument (3)–(5) before integration. The simple packet centers of (6) themselves give the matching upper, including \(N\log(N/L)=O(N\log(2Q))\). At \(q_N/N\to x\in(0,1)\) the close-pair count and Vandermonde argument of 3d63c5e4 §1 is pointwise; its §2 simple boxes with \(k=\lfloor\sqrt{y}\,N\rfloor\), \(y>x\), realize upper cost at most \((y+o(1))N^2\log N\), then send \(y\downarrow x\). Near saturation both bounds in §4 already bound the pointwise discriminant, up to \(O(N\log N)\). Subsequence gluing proves (9). In particular (1) is \((\beta/2+o(1))\) times the actual minimum unheated discriminant cost: available phase volume has no leading penalty in this regime. Existing maintained results native_discriminant_log_count_compactness_and_two_endpoint_defect_budget.md and native_discriminant_quantitative_canonical_pair_transfer.md already prove the logarithmic count-UI and bounded-discriminant transfer to the true canonical band; (9) is a sharp high-band variational refinement. Neither bounded discriminant nor a growing band is asserted for the original fixed native subsequence.

## 6. Every near-optimal configuration has the same local pair-count scale

There is deterministic conditioned geometry at *all* diverging sublinear levels, not just for a construction. Suppose \(q=q_N\to\infty\), \(q=o(N)\), \(V_N(U)\ge b_Nq\) and \(D_N(U)\le(1+o(1))Nq\log q\). Then for every fixed \(\delta,\gamma>0\),
\[
 \frac{\#\{i\ne j:q^{-\gamma}<N d_{ij}\le\delta\}}{Nq}\longrightarrow1,
 \qquad \frac{\#\{i\ne j:N d_{ij}\le q^{-\gamma}\}}{Nq}\longrightarrow0.      \tag{10}
\]
Moreover one can use a partition into neighboring cells of length of order \(\log^2(2+q)\) unfolded such that \(S_2/(Nq)\to1\) and the weights \(n_i^2/S_2\) give convergence in probability of \(\log(1+n_i)/\log q\) to one. This describes the occupancy scale carrying the quadratic mass, not a unique number of equally sized equally spaced packets.

Indeed in (2) its error has the explicit form \(C_L\le C[1+\log(2+L)]\), by its displayed Gram product. Choose \(L=\log^2(2+q)\), \(R=\sqrt L\), and average as in (4) over coarse shifts. Equations (3) and (5) with \(C_{2L}=o(\log q)\) show *uniformly in every such shift* that \(S_2/(Nq)\le1+o(1)\); otherwise the monotone lower bound \(S_2[\log(S_2/N)-C_{2L}']\) contradicts the assumed discriminant ceiling. The same holds for the fixed unit partition. By the averaged version of (4), the average coarse \(S_2\) is at least \((1-o(1))Nq\). In particular one shift has \(S_2/(Nq)\to1\). Its total square-count mass from bins with \(n_i\le q^{1-\eta}\) is at most \(N q^{1-\eta}=o(S_2)\) for every fixed \(\eta>0\). By (3), its square-weighted mean log occupancy is at most \((1+o(1))\log q\). Applying the latter bound after discarding the vanishing lower tail, first with a smaller positive exponent tolerance and then sending that tolerance down to zero, proves the claimed weighted convergence. Using \(1+n_i\) instead of \(n_i\) changes the normalized mean by \(O(1/\log q)\).

Write \(T_R\) for the total ordered-pair count with \(Nd_{ij}\le R\), temporarily including diagonals. The far part of the signed kernel costs at most \(O(R^{-1})\) times the unit-cell square sum, hence \(o(Nq)\). Thus \(T_R\ge(1-o(1))Nq\) by the band lower bound. Conversely the averaged coarse square sum is at least \((1-R/s)T_R\), as before; therefore \(T_R/(Nq)\to1\). The strictly positive off-zero kernel gap in 3d63c5e4 §1, uniformly outside any fixed \(\delta\), now gives \(\#\{\delta<Nd_{ij}\le R\}=o(Nq)\); otherwise the true band would miss its lower bound. Diagonals are negligible since \(q\to\infty\).

For the lower separation cutoff, retain the individual node differences in the Gram interpolation bound. In one unwrapped coarse cell of length at most \(2L\), its determinant is at most
\[
   \prod_{j=0}^{k-1}\frac{(2\pi)^{2j}}{(j!)^2}
                   \prod_{u<v}|x_u-x_v|^2 .
\]
Bound every difference by \(2L\), with the improvement to \(q^{-\gamma}\) for each pair that close in this cell (its length is eventually less than half the circumference, so shortest and unwrapped distances agree). Relative to (2), such a pair saves at least \(2\gamma\log q\) in the upper log determinant. If \(T_{\rm tiny}^{\rm same}\) counts **ordered distinct** tiny pairs in the same cell, one thus has
\[
 D_N\ge S_2\log(S_2/N)-C_{2L}' S_2 +\gamma\log q\;T_{\rm tiny}^{\rm same}.
\]
Average over grid shifts; \(S_2\log(S_2/N)\) is convex in \(S_2\), and the previous averages already cost \((1-o(1))Nq\log q\). A tiny pair is retained with probability at least \(1-q^{-\gamma}/s\). The assumed energy ceiling leaves only \(o(Nq)\) tiny pairs. This proves (10).

Finally these deterministic statements hold **in probability conditioned on** \(V_N\ge b_Nq_N\) under the genuine circular beta law, including a Gibbs perturbation of oscillation \(o(Nq\log q)\) in the sublinear regime. Indeed its density is at most \(\exp[-(\beta/2)D_N+O_\beta(N)+\operatorname{osc}R_N]\) relative to labelled uniform angles, by §1. The probability of \(D_N>(1+\eta)Nq\log q\) divided by the band-event probability (1) tends to zero for every fixed \(\eta>0\), while (9) gives the uniform lower bound on the event. The deterministic sequential assertion therefore transfers to conditional probability (or apply a subsequence and choose vanishing tolerances). This expressly does not assign that conditional law to any native deterministic input.
