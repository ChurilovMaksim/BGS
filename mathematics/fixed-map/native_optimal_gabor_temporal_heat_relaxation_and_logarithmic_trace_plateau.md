# Exact dissipation time of the true temporal Gabor unitary heat, uniformly down to vanishing strength

Use the original closed fixed-coupling \(U_N\), actual contact \(B\), \(a_N=b_N(0)\), and chronological unitary heat law \(\mathcal F_N(m,s)=\mathbb E|\mathrm{Tr}(K_m U_N\cdots K_1 U_N)|^2=\mathrm{Tr}T_s^m\) of 9600c4c1. The kicks are independent between dates, the two legs sharing each kick at its own date. For the actual traceless HS norm, for system-only \(C,c>0\), uniformly for all sufficiently large native levels, all \(0<s\le1\), and every \(m\ge0\),
\[
 \Vert T_s^m\Vert_\perp\le \exp\{-c s(m-C\log N)_+\},\qquad
 t_{1/2}(N,s):=\min\{m:\Vert T_s^m\Vert_\perp\le1/2\}
       \asymp \log N+1/s .                                         \tag{1}
\]
For every fixed \(A>0\) the **full unitary product trace** consequently obeys
\[
 \sup_{m\ge C_A\log N/s}|\mathcal F_N(m,s)-1|\le N^{-A}.            \tag{2}
\]
Together with the absolute short-time signed interpolation in 9600c4c1, this gives its early periodic-root response and its all-later true plateau already beyond a sufficiently large logarithmic clock at **fixed** temporal strength, without a \((\log N)^2\) transient. It is not a trace formula for a once-perturbed static \(U(s)^m\), nor an unmarked BGS conclusion.

## Uniform spectral estimate for the actual hard monitored heat

Write \(D=D_s=e^{-s(a_N I-B)}\), \(Q=\mathrm{Ad}\,U_N,\ T_s=DQ\). Use the same fixed no-wrap hard chart \(P_0\) as in definitive observation 1199cc10, restricted to traceless. For \(M_s=P_0 DQ P_0\) there exist the fixed polynomial conic weights \(q_{p,N}\) and \(\rho<1,C\) such that, uniformly for \(0<s\le1\),
\[
 \Vert q M_s^k q^{-1}\Vert\le C \rho^k .                            \tag{3}
\]
Here is the small addition to (3) of 1199cc10. In the actual hard conic high-block proof of TRACE1325, insertion of \(D^{1/2}\) at both ends leaves every admitted block a contraction and only decreases the absolute disallowed column and row bounds. The kernel is supported inside the hard chart. At every fixed integer label its multiplier tends to one *uniformly* \(0\le s\le1\), because \(a_N-b_N(d)=O_d(1/N)\). The finite low rows and columns therefore have the identical limits, with the same uniform bounds on their tails. The high-high resolvents still have the same uniformly convergent Neumann series away from the high disk. Thus the finite low Schur matrices converge locally uniformly to exactly those in 1199cc10, also along arbitrary varying \(s=s_N\). The limiting Schur determinant has no zeros on or outside a fixed circle of radius \(\rho\in(\rho_{\rm cl},1)\). Exact high-block elimination, the uniformly bounded full weighted norms and compactness of the remaining annulus exclude all eigenvalues outside that circle, with uniformly bounded resolvents on it. Cauchy integration yields the bounded weighted powers of the symmetric hard matrix. Since \(D\) commutes with the projections and weights and \(e^{-C}I\le D\le I\), similarity by \(D^{1/2}\) and its inverse costs only a uniform factor and gives (3) for the stated nonsymmetric \(M_s\). In particular no full-space macroscopic suppression of \(D\), which is false, is assumed.

## Bernoulli expansion with localized nonempty impulses

There is an exact convex operator decomposition
\[
 D=r I+(1-r)V_s,\qquad
 r=e^{-s a_N},\qquad V_s={e^{sB}-I\over e^{s a_N}-1}.
\]
In the ordinary finite Weyl basis \(0\le V_s\le I\) since \(0\le b_N(d)\le a_N\) (the associated channel \(B/a_N\) is unital trace preserving and a Weyl mixture); also
\(0\le V_s(d)\le C b_N(d)\) uniformly \(0<s\le1\), by the mean value theorem and \(a_N\asymp1\). Hence for \(H=\mathbf1_{u_N(d)\le N^{3/5}}\) the true Gram formula gives \(\|(I-H)V_s\|\le C e^{-c N^{1/5}}\). Replace \(V_s\) by this hard-truncated multiplier when estimating leakage, paying an exponentially small error per insertion. For \(S_0=P_0 Q P_0\), the actual modular analytic finite-speed estimate (4)–(6) of 1199cc10, applied with \(R=N^{3/5}\), gives uniformly for all integers \(0\le l\le 2h,\ h=\lfloor\kappa\log N\rfloor\) with \(\kappa>0\) sufficiently small,
\[
 \|(Q^l-S_0^l)V_s\|_\perp + \|(I-P_0) V_s\|_\perp
       \le C e^{-c N^\delta}                                      \tag{4}
\]
for a fixed \(\delta>0\), absorbing the at most logarithmic time prefactor. At \(l=0\) powers mean the identity; as needed the separate estimate on \((I-P_0)V_s\) permits replacing the endpoint multiplier by its hard projection. This is a true finite quantum comparison, not an Egorov estimate at time growing with the entire horizon.

Choose a fixed integer \(J\ge4\), large as specified below, and \(L=Jh\). Represent \(T_s^L\) as the exact average of operator words, with at each of the \(L\) dates the factor \(V_s Q\) with probability \(1-r\), and \(Q\) with probability \(r\), independently. All factors are contractions. Partition the dates into \(J\) adjacent blocks of \(h\) dates. Call a word bad if any block is empty of insertions; its probability is \(\le J r^h\), independent of how many dates \(L\) contains. On every other word its first insertion is at a date \(i\le h\), its last at \(j\ge L-h+1\), and the gaps between consecutive inserted dates are at most \(2h\).

For precision, compare to an auxiliary word retaining the original exterior \(Q^{L-j}\) and \(Q^i\), with the true \(V_s\) at the ends, but compressing every \(Q\) between the first and last insertions to \(S_0\); equivalently compress all intermediate factors to the chart, with the two exposed endpoint multipliers projected there. On a nonbad word (4), telescoping **between consecutive nonempty insertions**, bounds the ordinary norm change by \(C L e^{-cN^\delta}\); each error factor has a \(V_s\) on its input and gap \(\le2h\). The extra projections on the endpoints cost the same. On any bad word both realizations are contractions; use the trivial difference bound 2. Words lacking first/last positions in the prescribed end blocks are omitted from this auxiliary average; their norm contribution is also bounded by the bad probability.

It remains to bound the unconditionally averaged *interior* instead of the absolute norm of each trajectory. Condition only on \(i,j\) being the first and last insertions with \(i\le h,\ j\ge L-h+1\), **not** on every interior block having a mark. All intermediate Bernoulli choices are again independent with the original law, so their compressed expectation is exactly \(M_s^{j-i-1}\), with at most one extra chart unitary compression \(S_0\) between the right or left endpoint multiplier and that power. For example in descending chronological order the interior operator is \(V_s S_0 M_s^{j-i-1} P_0 V_s\), up to moving a commuting \(P_0\) to its endpoints; \(Q^{L-j}\) and \(Q^i\) stay exterior contractions. Bounding the entire hard power in ordinary norm already suffices: the conic weight and its inverse cost at most \(C N^{2p}\) on the chart. Thus (3) bounds each such conditional expectation in norm by \(C N^{2p}\rho^{L-2h-1}\); no positivity of an individual signed trace, operator norm of a single hard word, or independence after imposing the good event has been inferred. Multiply by their total probability at most one, restore differences as above and obtain
\[
 \|T_s^L\|_\perp\le C J e^{-s a_N h}+C N^{2p}\rho^{L-2h-1}
                           +C L e^{-cN^\delta}.                    \tag{5}
\]
Choose \(J\) sufficiently large once to make the middle term \(O(N^{-2})\). Since \(L\asymp\log N,\ s\le1\), (5) now yields \(C_1 e^{-c_1sL}\). For \(sL\) above a sufficiently large fixed \(A_0\) the fixed prefactor is absorbed at the cost of halving the exponent. The cutoff event is essential: the number of blocks \(J\), unlike the total number of dates, does not grow.

## An intermediate intensity cannot destroy the block gap

This also covers the range \(0<sL\le A_0\) without demanding \(sL\ll1\). On the original unitary orbit of any unit traceless \(v\), the mean over \(L\) dates of \(\|(I-H_{\sqrt N}) Q^j v\|^2\) is bounded below by \(c_*>0\) by 1199cc10, increasing \(J\) if necessary and partitioning/dropping a terminal remainder. Let \(\ell=1-\|T_s^L v\|^2\). The actual heat defect controls the mean high-label mass of \(\psi_j=QT_s^{j-1}v\) by \(C\ell/(sL)\), since \(I-D^2\ge c s(I-H_{\sqrt N})\) and its losses telescope. Further on each label
\[
 (I-D)^2\le C s(I-D^2)
\]
because \(D\ge e^{-s a_N}I\). Duhamel comparison with the true unitary and Cauchy across dates show \(\|\psi_j-Q^jv\|\le C\sqrt{sL\ell}\) simultaneously for \(1\le j\le L\). Taking the direct-sum norm of the observed high components over these dates yields
\[
 \sqrt{c_*}\le C\sqrt{\ell/(sL)}+C\sqrt{sL\ell},\quad
 \ell\ge {c sL\over1+(sL)^2}.
\]
The mixed term is absorbed by \(2x\le1+x^2\). On \(sL\le A_0\) this gives \(\|T_s^L\|_\perp\le e^{-c_{A_0}sL}\). Combine with (5), iterate whole blocks, and use contractivity on the last incomplete block to obtain the first bound of (1). The upper half-time and (2) follow by \(|\mathrm{Tr}T_s^m-1|\le (N^2-1)\|T_s^m\|_\perp\).

For the matching lower half-time, minimal singular values satisfy \(\|T_s^m v\|\ge e^{-s a_N m}\|v\|\), uniformly. Also use any fixed nonzero original Weyl \(v\) of unit norm. Uniformly \(s\le1\), the actual Gram profile gives \(0\le I-D\le C F/\sqrt N\) in the Fourier basis, where \(F=1+u_N\). The first modular Sobolev estimate \(\|FQ^j v\|\le C^j\|Fv\|\) follows by the same commutator proof as (4) of 1199cc10 (equivalently direct first power weight, whose difference per jump is bounded). Ordinary telescoping gives \(\|T_s^m v-Q^m v\|\le N^{-1/2} C^{m+1}\|Fv\|=o(1)\) for \(m\le c_0\log N\), with \(c_0\) small. Thus the half-time is at least \(c\max(\log N,1/s)\), equivalent to the claimed sum. The logarithmic initial delay cannot in general be removed. This strong uniform rate uses both the fresh temporal kicks and the original deterministic propagation.
