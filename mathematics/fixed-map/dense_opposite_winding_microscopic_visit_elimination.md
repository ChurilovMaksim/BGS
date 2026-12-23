# Actual opposite-sign dense winding: exponential removal of many macro-deck low–low visits

**Claim:** BGS-TRACE-1145.

Proof for original \(U_N\), \(\tau=10^{-80}\), zero character on \(N=41^n\), fixed \(0<a_0\le m/N\le b_0<\infty\). Uses the **full rooted** exact Bloch opposite-sign coefficient \(C_m(a)=\sum_{x\in G_m}\overline{\beta_{N,m}(x)}\beta_{N,m}(x+a)\), including primitive repeats and all exact phases, in [the long-blank winding proof](physical_logarithmic_blank_winding_suppression_2026-12-04.md) §§1–2. No source-dependent selection on pairs and no assertion for a separately primitive-filtered matrix. Let \(B\) be sufficiently large and \(\mathcal D_m\) the nonzero \(a\in G_m=\operatorname{Fix}L^m\) with no cyclic zero digit blank of length \(L_0=\lceil B\log(2N)\rceil\). For any fixed \(0<\alpha<1/42\), \(0<\eta<1\), the actual dense signed sum admits the following precise reduction: in the affine Weyl winding representation, the part with both incoming and outgoing **recentered** Weyl labels bounded by \(N^\alpha\) at at least an \(\eta\) fraction of its macro-deck dates is \(O(e^{-cN})\) in signed aggregate. The complementary part is not bounded. This is a trajectory selection in the exact affine transfer, not a spectral law.

## 1. Integer recentering at every winding, with endpoint retained

Write \(a_j\) for the centered lift of \(L^ja\), cyclic in \(j\), and \(n_j=a_{j+1}-La_j\). Write \(A=S^T\), \(AJ=JL\). Exact full Bloch projection, per the above reference, lifts each contributing finite jump monomial uniquely to integer \(w_j\) with
\[
 w_{j+1}=Aw_j+u_j,\qquad
 w_m-w_0=N\kappa,\qquad \kappa=J(L^m-I)a_0^{\rm lift}.
\]
Here \(a_0^{\rm lift}\) means the chosen centered lift at date zero, not the clock-band lower endpoint. The exact untwisted Weyl closure introduces a diagonal unimodular endpoint factor (from \(V_{w+N\kappa}\)); retain it. Define cyclic integers \(d_j=\operatorname{round}(NJa_j)\), componentwise with any fixed half convention, and
\[
 c_j=NJ(a_j-L^j a_0^{\rm lift})-d_j,\qquad \ell_j=w_j+c_j.
\]
The term before \(-d_j\) belongs to \(N\mathbb Z^2\). Thus \(c_j\equiv-d_j\bmod N\), \(c_m-c_0=-N\kappa\), and \(\ell_m=\ell_0\). The shifted recurrence is
\[
 \ell_{j+1}=A\ell_j+u_j+b_j,\qquad
 b_j=NJn_j-d_{j+1}+Ad_j.
\]
Writing \(E_j=NJa_j-d_j\) gives \(b_j=E_{j+1}-AE_j\), hence \(|b_j|_*<4\) in the referenced adapted max norm \(|u|_*=\max(|u_1|,|u_2|/\sqrt2)\), since \(|E_j|_*\le1/2\), \(\|A\|_*=\lambda<6\). This removes any need for a blank in the integer shift construction; it does not set the kick deck to zero. The change is an integer translation on each step's \(\ell^2(\mathbb Z^2)\); all existing Weyl lift signs remain, including the endpoint diagonal after translating its index by \(c_0\).

Call \(j\) a macro-deck date if \(\|a_{j+1}\|_\infty\ge1/8\). Write \(q=q(a)\) for their number and \(r=r(a)=\#\{j:n_j\ne0\}\). A nonzero digit forces at least one endpoint max norm \(\ge1/8\) because \(1+\|L\|_\infty=8\); endpoints are counted at most twice. Hence \(q\ge r/2\); the dense condition also implies \(r\ge m/L_0\). The direction is uniquely determined by the cyclic digit word (the homogeneous real recurrence has no nonzero periodic solution) and the number of possibilities at fixed r is at most \(\binom mr80^r\) using \(\|n_j\|_\infty\le4\).

## 2. Macro Weyl cap genuinely applies to this compression

Let \(P\) be the orthogonal projection \(|\ell|_*\le N^\alpha\). For pre- and post-kick **recentered** path points in \(P\) the original finite Weyl labels, in the coordinates of the long-blank proof, are \(A(\ell_j-c_j)\) and \(\ell_{j+1}-c_{j+1}\) modulo N. By the integer covariance \(AJ=JL\) each equals \(NJ a_{j+1}+O(N^\alpha)\) modulo \(N\mathbb Z^2\) (use \(a_{j+1}-La_j\in\mathbb Z^2\)). Thus at a macro date **both original input and output labels** have centered size \(\ge N/10\) for large N. Changing to the [the full-deck Weyl matrix theorem](physical_full_deck_weyl_matrix_20261208.md) labels applies a fixed integral permutation/sign such as \(-J\), hence preserves macroscopic centered size. Theorem 1 there gives
\[
 |\mathrm{tr}_N(W_u^*K_N W_vK_N^*)|
 \le C_\tau(1+d(u)+d(v))^{-1/21}
 \le C_\tau N^{-1/21}.
\]
This is **not** decay only in the difference \(u-v\), which can be small here.

For rigor in reading one infinite lifted entry, first use the jump cutoff \(J_0=\lfloor\kappa_* N\rfloor\), \(\kappa_*=10^{-3}\). From the exact weighted series in the long-blank proof, its difference from the full finite kick and from the full infinite lifted kick is norm at most \(\delta_N=\exp(12\tau N-J_0/10)\le e^{-\kappa_*N/12}\) for large N (in their respective spaces). For the two projected indices the lifted jump \(u_j=\ell_{j+1}-A\ell_j-b_j\) is \(O(N^\alpha)<J_0\). There is at most one cutoff representative of that jump residue, because \(2J_0\) is below the adapted length of every nonzero \(N\mathbb Z^2\) vector. The corresponding lifted cutoff entry therefore equals that finite cutoff entry up to unimodular representative phases. It differs from the full physical macro Weyl entry by at most \(\delta_N\) in absolute bound. This is also the exact uncut infinite entry at these indices (the jump cutoff leaves this entire entry unchanged). Thus for either operator \(T_j\) at one clock, with the original cat action and affine translation included, \(L_j=PT_jP\) at macro dates satisfies
\[
 \|L_j\|\le \operatorname{rank}(P)\,(C_\tau N^{-1/21}+\delta_N)
 \le C_\tau' N^{-\gamma},\qquad \gamma=1/21-2\alpha>0 .
\tag{M}
\]
The uncut lifted \(T_j\) is unitary (shift and exact skew-adjoint lifted kick generator); the cutoff has norm \(\le1+\delta_N\). No uniform small norm on the whole aperture is claimed.

## 3. Exponential aggregate for the actual selected low-visit transfer

At only the \(q\) macro dates split \(T_j=L_j+R_j\), \(R_j=T_j-L_j\). Expanding the product, a selection of \(L_j\) at a date keeps the matrix entries with **both** ends in \(P\); \(R_j\) keeps the complementary entries, so each path is counted exactly once. Keep monomials with at least \(\lceil\eta q\rceil\) low–low dates. This defines the uncut selected transfer without convergence ambiguity: every monomial retained contains a finite-rank factor \(L_j\), so its endpoint-diagonal trace on the infinite lifted space is trace class. It is also an absolutely convergent path sum at each fixed \(N,m\): start at one finite projection index and sum all remaining absolute matrix entries using the finite per-step row and column \(\ell^1\) bounds \(e^{12|\tau|N}\). This fixed-size absolute convergence does not assert any small total absolute mass. Choosing one such factor for the trace norm, and using \(\|R_j\|\le1+\delta_N+C_\tau' N^{-\gamma}\), bounds its full selected sum by
\[
 O(N^{2\alpha})2^q (C_\tau' N^{-\gamma})^{\lceil\eta q\rceil}
 (1+\delta_N+C_\tau' N^{-\gamma})^q(1+\delta_N)^m .
\tag{S}
\]
Use \(\delta_N=0\) in the uncut norm factors. For the cutoff, any closed path automatically lies in \(|\ell|_*\le2(J_0+4)\) by the periodic hyperbolic Green bound; compressing to that aperture therefore does not change any selected trace. Equivalently compare the infinite cutoff product directly to the infinite uncut one: the \(L_j\) blocks coincide exactly, and telescoping a non-\(L_j\) slot costs \(m\delta_N\) times the same bound, using the untouched finite-rank factor. This is an actual comparison of this selected mask, independent of any estimate for general masked cut errors.

For \(r\ge m/L_0\), \((80em/r)^r=\exp(O_B(r\log\log N))\), while \(q\ge r/2\) yields \((C_\tau'N^{-\gamma})^{\lceil\eta q\rceil}\le\exp(-c_{\alpha,\eta}r\log N)\) for large N, absorbing \(2^q\) and the displayed near-unit factors. After summing all r and directions, \(r\log N\gtrsim m/B\asymp N\), so the total selected trace and its cutoff error are \(O(e^{-c'N})\). Thus this is a signed sum over the actual exponentially many dense directions, not only a pointwise smallness assertion.

## 4. Relating the full dense sum to the complementary cut paths

Only for the **full** dense signed total, the outer \(J_0\) truncation error is controlled before taking any path predicate. Let \(E_j\) be the condition that date \(j\) starts an \(L_0\)-zero blank just after a nonzero digit. The per-event full-group Fourier Wiener norm is \(O(m^{12})\) from §6 of the long-blank proof (multiply the two endpoint-cylinder conditions); more than \(\lfloor m/(L_0+1)\rfloor\) entrances cannot coexist. The norm of the indicator of their union is at most
\[
 \sum_{q\le m/(L_0+1),q\ge1}\binom mq(Cm^{12})^q
 \le C\exp(14m/B)
\]
for large N at fixed clock band. Subtract this union and the point indicator at zero from the constant 1 to obtain the dense mask, with the same bound after a constant. The uniform full-twist trace error is \(\le N^2m\delta_N(1+\delta_N)^m\) before Fourier testing. Its dense-mask test is therefore \(O(e^{-cN})\) when e.g. \(B>1000(b_0+1)/\kappa_*\) (increase further for the known long-blank theorem). This is not a bound for an arbitrary path selection; that comparison was proved directly in §3. After the full dense cutoff and the removal in §3, the only unevaluated dense cut terms have fewer than \(\lceil\eta q\rceil\) micro low–low visits. The dense subcut proof holds on every stated fixed positive band. Combining it with the previously proved *long-blank cancellation* uses that result on its stated band \(N<m<2N\), which includes the canonical clocks. The proof does not estimate those escaping terms, the sign of \(V_N-8/3\), or the microscopic law.


## 5. Vanishing fraction of micro low–low visits suffices

The same genuine dense subcut can be made with the uniform per-direction threshold
\[
 k_0(a)=\left\lceil K r(a)\frac{\log\log(2N)}{\log(2N)}\right\rceil,\qquad K=20/\gamma .
\tag{V}
\]
The selected signed aggregate is then \(O(\exp[-c N\log\log(2N)/\log(2N)])\). In the remaining dense cut paths the micro low–low count is \(<k_0(a)=o(q(a))\), uniformly in the direction. This adds no estimate for the actual escaping remainder.

Key geometry: \(q(a)\le64r(a)\), in addition to the earlier \(q(a)\ge r(a)/2\). For \(L\) use eigencoordinates along \((1,\pm1/\sqrt2)\), with the sum norm \(|u|_{\rm split}=|u_s|+|u_u|=\max(|u_q|,\sqrt2|u_p|)\), and let \(s,u\) denote the stable and unstable coordinates, respectively. The exact centered recurrence and its unique bounded periodic solution give
\[
 a_{j,s}=\sum_{\ell\ge0}\lambda^{-\ell}n_{j-1-\ell,s},\qquad
 a_{j,u}=-\sum_{\ell\ge1}\lambda^{-\ell}n_{j+\ell-1,u},
\]
using the periodic extension of the integer digits. Summing over one cycle,
\[
 \sum_j\|a_j\|_\infty\le\sum_j|a_j|_{\rm split}
 \le\frac{\lambda}{\lambda-1}\sum_j|n_j|_{\rm split}
 < 8r ,
\]
since \(\lambda>5\), \(\|n_j\|_\infty\le4\), and \(|n_j|_{\rm split}\le4\sqrt2<6\). Each macro date contributes at least \(1/8\) to the same period sum. This proves the claimed upper bound; it does not assert every macro point is a carry, or require separated blanks. The factor \(2^q\) in (S) is therefore \(\exp(O(r))\) here, rather than a potentially much larger \(\exp(O(m))\).

Use the same finite-rank trace bound (S) for at least \(k_0(a)\) occurrences, replacing \(\lceil\eta q\rceil\) by this integer throughout; every selected term still has an \(L\) factor. At large \(N\), \(x=C'_\tau N^{-\gamma}\le N^{-\gamma/2}\), and \(\log N\ge .9\log(2N)\), so
\[
 x^{k_0(a)}\le \exp\big[-9r\log\log(2N)\big].
\]
Also the fixed-r number of dense labels is \(\le (80em/r)^r\le(80eL_0)^r\), with logarithm \(\le2r\log\log(2N)\) for sufficiently large N. The factor \(2^q\), the near-unit \((1+x+\delta_N)^q(1+\delta_N)^m\), and trace-rank factor are absorbed with room: \(q\le64r\), \(\delta_Nm=o(1)\), and \(r\log\log(2N)\gg\log N\). Thus the selected aggregate at count r is \(\le e^{-c r\log\log(2N)}\). Sum over the at most m counts and use \(r\ge m/L_0\gtrsim N/\log(2N)\). The same bound with the extra \(m\delta_N\) holds for the cut–uncut selected difference by the untouched \(L\) factor telescoping in §3. The full dense Wiener-mask error in §4 is still \(O(e^{-cN})\) and remains separate. Since \(q\ge r/2\), the remaining \(k<k_0\) implies \(k/q\le 2K\log\log(2N)/\log(2N)+2/r\to0\) uniformly. This reduction applies to the actual rooted opposite-sign transfer with the same scope as §§1–4.
