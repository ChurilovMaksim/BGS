# Logarithmic-clock balanced design for exact native closed full-vector Weyl histories

**Registry:** BGS-TRACE-2060. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**Companion to TRACE-2049.** The marks in this statement are full two-component Weyl translations, not the one-axis scalar marks of TRACE-1967 (whose observation projector has lower codimension). For any fixed balanced degree \(k\), the actual closed full-vector translation-history tensor average converges to the exact Haar projector at operator rate \(N^{2r}\theta_k^{d-1}\), where \(r\) is the number of fixed gauge anchors including the final closure and \(d\) the pulse length. Thus closure alone requires only \(O_{k,A}(\log N)\) clocks for any prescribed inverse-polynomial operator accuracy \(N^{-A}\). One dimension schedule with \(d/\log N\to\infty\) works to every fixed degree and every fixed inverse-power error (not uniformly in growing degree). This is a finite randomized preparation protocol of the literal matrices, not a result about the deterministic zero word or its BGS statistics.

Use the exact raw modular-half Weyl system of TRACE-1967 (1) on \(G_N=(\mathbb Z/N)^2\), and its scalar cocycle, for all sufficiently large odd \(N\). Write \(C\) for the invertible bare symplectic label map there. Choose full-vector marks \(b_t\in G_N\), independently uniform initially, and form \(Y=(W_{b_{d-1}}U_N)\cdots(W_{b_0}U_N)\). Let \(a_0=0\), \(a_{t+1}=C a_t+b_t\) and require \(a_{t_i}=A_i\) at fixed \(0<t_1<\cdots<t_r=d\), with \(A_r=0\). The anchor map from all marks to \(G_N^r\) is surjective: from the earlier chosen endpoint, the last full-vector mark in each nonempty interval alone realizes any required next endpoint. Thus the anchor fibre is nonempty and has probability exactly \(N^{-2r}\), with no division by a nonunit.

The gauge telescope TRACE-1967 (2)--(3) is unchanged with each \(b_tv_0\) there replaced by a full vector \(b_t\): it follows just by the Weyl law (1) and \(a_{t+1}=C a_t+b_t\). With the actual unit scalar \(\Gamma=\prod_t e_N(-\omega(Ca_t,b_t)/2)\), it gives on closure
\[
        Y=\Gamma\widetilde Y_a,\qquad
 \widetilde Y_a=\prod_{t=d-1}^{0}\big(W_{-Ca_t}K_NW_{Ca_t}M_N\big) .
\]
All translated kicks are exactly conjugations of the same original kick. The scalar cancels in any balanced tensor representation. This is not a new unbalanced or phase-conditioned design assertion.

Write \(Q_{N,k}\) and \(P_{w,N,k}\) as in TRACE-2049. Fourier expansion of the normalized anchor indicator consists of exactly \(N^{2r}\) character calendars, all coefficients of modulus one, on the full marks. Indeed if \(L(b)=(a_{t_i})_i\) denotes the linear map, its normalized indicator is \(\sum_{\xi\in\widehat{G_N^r}}\xi(L(b)-A)\) by the exact probability just proved. For any one calendar, the factor of the character on each mark selects exactly one full total Weyl character \(w_t\), because averaging the balanced tensor action of \(W_{b_t}\) against this factor is the orthogonal spectral projector for that character (a fixed sign choice merely relabels it). Independence before the expansion yields the chronological product
\[
          P_{w_{d-1},N,k} Q_{N,k}\cdots P_{w_0,N,k} Q_{N,k}.
\]
On the permutation complement its norm is at most \(\theta_k^{d-1}\) by (1) of TRACE-2049, grouping between consecutive projectors; the final unitary does not increase norm. On the permutation invariant span every full translation and the physical step are identity. Thus only calendars with every \(w_t=0\) contribute there. Exactly the zero anchor-dual element has this property: an all-zero mark character means \(\xi\circ L=1\) on all mark words, hence \(\xi=1\) by surjectivity. Its coefficient is one. The invariant projector is the Haar tensor-average projector (the usual unitary invariant tensors are the permutation span, for \(N\ge k\)). Consequently
\[
 \left\|\mathbb E\big[\widetilde Y_a^{\otimes k}\otimes
          \overline{\widetilde Y_a}^{\otimes k}\mid a_{t_i}=A_i\big]-\Pi_{\rm Haar}\right\|
                       \le N^{2r}\theta_k^{d-1} .                    \tag{1}
\]
For any fixed number of anchors and fixed k, the logarithmic pulse duration follows from \(\theta_k<1\). If the number of anchors grows, (1) still holds at each finite N,d, so the precise sufficient error condition is \(2r\log N+(d-1)\log\theta_k\to-\infty\) with any additional requested inverse-power margin; no uniformity of \(\theta_k\) in degree is inferred. Any finite-dimensional trace of the balanced moment tensor, including the radial trace moment normalized as in TRACE-1967, incurs at most the ordinary polynomial dimension loss \(N^{2k}\) times (1), which a larger fixed logarithmic clock coefficient pays. For closure alone the exact preparation uses a full two-component mark at each date (twice the scalar-coordinate count of the one-axis protocol); no smaller fixed or subpower alphabet is asserted. The zero gauge path remains a particular deterministic history not evaluated by this averaged result.
