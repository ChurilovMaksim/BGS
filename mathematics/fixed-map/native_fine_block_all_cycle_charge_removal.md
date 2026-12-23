# Fixed-block fine alphabet: removal of all sewing charges

**BGS-TRACE-1037.**

Fix the literal map \(U=U_N\), \(\tau=10^{-80}\), \(N=41^n\), its zero-character quantization, and the canonical weight
\[
w(t)=16(1-4|t-3/2|)_+^2,\qquad V_N=\sum_{m\ge1}w(m/N)|q_m|^2,\quad q_m=\operatorname{tr}_N U^m.
\]
There is an alternative, exact decomposition of this **same** physical statistic in which all charged eligible/sewn cycles vanish asymptotically at cutoff fraction \(.07\), without cutoff smoothing. The uncharged reference and true complement of the new dictionary events are not evaluated. This does not imply removal of all charges in the original one-step dictionary expansion.

## 1. Exact fine-block grouping and signed sewing

Write \(U=\sum_v W_v\) with \(W_v=\kappa_v F_v\), \(F_v=D_vM\) unitary, \(p_v=|\kappa_v|^2\), \(\sum p_v=1\). For a fixed integer \(b=40\), use distinct ordered tuple labels \(a=(v_1,\ldots,v_b)\), even when their affine products coincide. Define
\[
 W_a=W_{v_1}\cdots W_{v_b},\quad
 F_a=F_{v_1}\cdots F_{v_b},\quad
 p_a=\prod_{i=1}^b p_{v_i},\quad V=U^b=\sum_aW_a .
\]
Each \(F_a\) is a phased Weyl translation followed by \(M^b\). By finite ordered expansion,
\[
 B_b=\sum_a p_aW_a=B^b,\quad
 p_{*,b}=p_*^b,\quad \gamma_b=\gamma^b,\quad
 \sum_a W_a\otimes\overline{W_a}=\left(\sum_v W_v\otimes\overline{W_v}\right)^b,\quad
 \sum_a W_a\otimes W_a=\left(\sum_v W_v\otimes W_v\right)^b.
\]
Here \(B=\sum_v p_vW_v\), \(p_*=\max_v p_v\) and \(\gamma=\sum_v p_v^2\). In particular the opposite-shore rank-one invariant and its strict complementary contraction, and the same-shore contraction, persist. These are tuple labels, not the coherently recompressed Weyl alphabet; **no** orthogonality identity for the tuple products is assumed.

Use the signed eligibility, collar and all-positive-gap-rank sewing of [TRACE-1021](native_foreign_three_cycle_cancellation.md) and [TRACE-1024](native_all_rank_tail_transfer.md) at the grouped time \(r\) in the band \(5N/(4b)\le r\le7N/(4b)\), with \(L=\lceil.07r\rceil+O(1)\). The geometry and bound \(k\le14\) on eligible elementary orders are unchanged. Equality in every constraint is equality of the ordered tuple. All free arcs still complete coherently to powers of \(V\), the paired-core tensor is the preceding exact tensor power, and the joint position sieve applies with the new maximum probability and same-shore contraction. Fixed-length bare affine normalized traces have the \(O_{b,d}(N^{-1})\) bound for exponent \(bd\ne0\). The geometric tail bounds, ordinary singleton with periodic constraints, rectangular covariance and all-rank tail transfer use only \(W_a^*W_a=p_a I\), the tuple labels, their probabilities and these core/fixed-length inputs. Coinciding products do not identify labels. In particular no expression \(\|B_b\|_{2,N}^2=\sum_a p_a^3\) is used.

For real deformations \(V_{s,H}=e^{isH/N}V\), where \(H=\operatorname{Re}(U^j)\) or \(\operatorname{Im}(U^j)\), \(1\le j<b\), multiply every \(W_a\) by the same unitary on the left. Probabilities are unchanged; the matched tensor's complementary contraction and same-shore operator norm are unchanged, since the common unitary conjugation fixes the rank-one invariant. The new charge is \(e^{isH/N}B^b\), with unchanged Schatten norms. The uniform fixed-length input is established in Section 3.

## 2. Uniform all-rank determinant bound

Use the normalized Schatten norms of [TRACE-1025](native_all_rank_timed_cycle_removal.md). The native one-step estimates \(p_*\ll_\tau\log N/N\), \(\gamma\le p_*\) and \(\|B\|_{2,N}\ll_\tau N^{-1}\) yield
\[
 \|B\|_{\mathrm{op}}\le\sqrt N\|B\|_{2,N}\ll N^{-1/2},\qquad
 \|B^b\|_{1,N}\le\|B\|_{\mathrm{op}}^{b-2}\|B\|_{2,N}^2=O_{\tau,b}(N^{-21}).
\]
Also \(p_{*,b},\gamma_b=O_{\tau,b}((\log N/N)^{40})\). This charge estimate does not require the stronger stationary-phase moments obtained for the coherently recompressed two-kick alphabet.

On \(|x|=|y|=e^{-s_0/N}\), \(s_0>0\) fixed, set \(q=xy\), \(\eta=|1-q|\). All angles on both circles are allowed. Replace \(U\) by \(V_{s,H}\) in the all-rank identities of TRACE-1025 (2)--(5). Write \(D_x=(I-xV_{s,H})^{-1}\), \(D_y=(I-yV_{s,H}^*)^{-1}\), \(P=D_x+D_y-I=(1-q)D_xD_y\). The two rectangular factors \(Y_x,Y_y\) have normalized Hilbert--Schmidt norm \(O(N)\); physical resolvents and \(P\) have operator norm \(O(N)\). Auxiliary tail resolvents are bounded by 2. The covariance operator \(K\) has
\[
 \|K\|_{\mathrm{op}}\ll\eta p_{*,b},\qquad\|K\|_{2,N}\ll\eta\sqrt{\gamma_b}.
\]
At \(a=O(z/N)\) on a sufficiently small fixed complex \(z\)-disk, the physical effective matrix then obeys
\[
\begin{split}
 \|P_{\rm eff}(a)-P_{\rm eff}(0)\|_{1,N}
 &\ll |a|\eta^2p_{*,b}N^2\ll Np_{*,b},\\
 \|P_{\rm eff}(0)-P\|_{1,N}
 &\ll N\|B^b\|_{1,N}+\gamma_b .
\end{split}
\]
For the first line use the resolvent identity for \((I+aK)^{-1}\), sandwiched between the two normalized Hilbert--Schmidt factors. For the second, the two ordered charge-resolvents in TRACE-1025 (5) have nuclear norm at most \(2\|B^b\|_{1,N}\); the scalar-tail part has nuclear norm \(O(\gamma_b)\). The same bound holds for the no-foreign physical matrix. Both physical perturbations are therefore \(O(N^{-20})\) in normalized nuclear norm and \(O(N^{-19})\) in operator norm. On the common small disk all ordinary determinant inverses are uniformly bounded. Integrating their logarithmic derivatives on the straight interpolation between matrices costs at most \(CN|a|\) times the nuclear defect, hence \(O(N^{-20})\).

The pure auxiliary regularized determinant contributes \(O(|a|^2N\eta^2\gamma_b)\); the corrected singleton contributes \(O(\eta(p_{*,b}^{3/2}+\gamma_b))\), by precisely the periodic singleton treatment of TRACE-1024, which uses ordered equality probabilities, not orthogonality. These also fit \(O(N^{-20})\). Thus both charged Borel logarithms differ from the uncharged one uniformly by \(O(N^{-20})\). All three logs are \(O(N)\) on the same small disk. For every \(1\le c\le k\le14\), the difference of \(c\)-th powers is \(O(N^{c-21})\), at most \(O(N^{-7})\). Cauchy extraction on the \(z\)-disk bounds each fixed order \(k\); the fixed factorials and the inverse-Borel multiplier do not affect the rate.

Now extract each diagonal Laurent coefficient \(x^My^M\) by the two-circle Cauchy formula, where \(M=r-kL=O(N)\). The radial factor is at most \(e^{2s_0M/N}=O(1)\), even for a deterministic cutoff. Its error is \(O(N^{-7})\) per clock. Summing \(O(N)\) clocks against a bounded rooted weight gives \(O(N^{-6})\) for each \((k,c)\) in the all-rank analytic representation, with no cutoff smoothing, spectral arc bound, or absolute sum of individual unrestricted word amplitudes. Reinstating the controlled eligibility and sewing errors gives \(o(1)\) for the corresponding physical signed coefficient. Full minus no-foreign likewise tends to zero, and both agree with the uncharged reference \(P\) including its natural-singleton subtraction. Since the cycle and order sets are finite, this removes every charged eligible/sewn order in the fine-block expansion.

## 3. Uniform affine singletons under the residue deformation

The fixed-length premise for the twisted signed sewing can be checked directly. For fixed \(d\) expand the \(d\) common unitary deformation factors to first order in \(t=s/N\), with \(|t|\le N^{-.99}\). Zeroth order is a fixed affine word of exponent \(\pm bd\); its trace cap is unchanged. Every first-order term contains \(U^{\pm j}\), cyclically placed before the outer affine factor. Write \(U^j=P_jM^j\), with \(P_j=\prod_{a=0}^{j-1}M^aKM^{-a}\), and \(U^{-j}=M^{-j}P_j^*\); absorb the corresponding metaplectic into the affine exponent \(\ell=\pm bd\pm j\ne0\). No generator is conjugated by the length \(d\) of the collar. The resulting product consists of at most 39 small kicks followed or preceded by a single affine map. On the classical torus its kick-stack lift is identity plus a periodic displacement \(\epsilon\) with small derivative. Indeed the native generator has flow-displacement derivative at most \(3\cdot10^5\tau\) at this time, and the \(S\)-conjugations cost at most \(7^{2a}\) for \(0\le a\le38\). Their sum is bounded by \(3\cdot10^5\tau(49^{39}-1)/48<6.25\cdot10^{-11}\), so the composition derivative defect is below \(1.3\cdot10^{-10}\). These constants are for the literal fixed \(\tau\), not a limit in \(\tau\).

Arrange by cyclic trace that the affine part is outside the kick stack. Its displacement has form \((S^\ell-I)(z+e(z))+a\), \(e=(S^\ell-I)^{-1}S^\ell\epsilon\). Hyperbolic stable/unstable decomposition gives \(\sup_{\ell\ne0}\|(S^\ell-I)^{-1}S^\ell\|<4\); thus \(z+e(z)\) is a diffeomorphism with uniformly bounded inverse Jacobian. The integer covering \(S^\ell-I\) pushes Haar to Haar. The displacement sublevel of radius \(\delta\) has area \(O(\delta^2)\), uniformly for the affine translation. By the explicit smooth-square partition localization in [the paired derivative sewing theorem](native_paired_charge_removal_and_odd_derivative.md), using fixed-stack Egorov (finitely many fixed kicks and affine maps), the normalized trace bound is \(O_{b,d,\tau}(\delta^2+N^{-1}\delta^{-20})\). With \(\delta=N^{-1/40}\) this is \(O(N^{-1/20})\). The first-order and Taylor-remainder contributions therefore give \(O(N^{-1}+|t|N^{-1/20}+t^2)=O(N^{-1})\), uniformly on the required window. The deformed spectral arc-count bound is uniform as well: \(\theta\mapsto b\theta+t\cos(j\theta)\) or \(b\theta+t\sin(j\theta)\) is a degree \(b\) covering with derivative bounded away from zero. These observations justify the use of the grouped signed sewing, including fixed-length replacements, for all real \(|s|\le N^{.01}\).

## 4. All residues in the original statistic

For \(j=1,\ldots,b-1\), put \(H_{j,1}=\operatorname{Re}U^j\), \(H_{j,2}=\operatorname{Im}U^j\). They commute with \(V\), are Hermitian contractions, and \(H_{j,1}^2+H_{j,2}^2=I\). Define
\[
 V_{0,N}=\sum_r w(br/N)|q_{br}|^2,\quad
 G_{j,a}(s)=\sum_r\frac{w(br/N)}{(r/N)^2}
       |\operatorname{tr}_N((e^{isH_{j,a}/N}V)^r)|^2,
\]
where the ratio is used only on the positive compact support of the weight. The rooted weights are respectively \((r/N)^2w(br/N)\) and \(w(br/N)\), hence bounded. Exact differentiation gives
\[
 D_{j,N}:=\tfrac12(G_{j,1}''(0)+G_{j,2}''(0))
 =\sum_r w(br/N)\left(\frac{|q_{br+j}|^2+|q_{br-j}|^2}{2}-|q_{br}|^2\right).
\]
For the shifted negative residue reindex \(r\) by one to pair the residues \(j\) and \(b-j\). The resulting average weight at each physical clock differs from \(w(m/N)\) by \(O_b(N^{-1})\). The native Fejér trace-energy cap \(\sum_{m\asymp N}|q_m|^2=O_\tau(N/\log N)\) shows the total replacement error is \(O_b(1/\log N)\). Therefore
\[
 V_N=bV_{0,N}+\sum_{j=1}^{b-1}D_{j,N}+O_{b,\tau}(1/\log N).
\]
This recovers the complete original time band in aggregate, not a separately isolated nonsymmetric residue.

The exact finite weighted cylinder expression of any charged sector is a finite entire exponential sum in \(s\) of bandwidth at most \(2r/N\le7/(2b)\), extending complex conjugation from real \(s\) by conjugating coefficients. Its global real-axis polynomial bound follows after coherent completion of free arcs: polynomially many fixed-order schedules remain, an equality component of size \(h\ge2\) costs \(\sum_a p_a^{h/2}\le1\), and only boundedly many singleton free endpoints occur, each costing at most \(\sum_a\sqrt{p_a}\le N^b\). This also ensures a polynomial bound for the uncharged finite coefficient, whose resolvent expansion has only finitely many nonnegative terms on the extracted diagonal. For large \(N\) the charged-minus-uncharged difference is uniformly \(o(1)\) on \(|s|\le N^{.01}\), by Sections 1--3. A fixed Schwartz kernel with Fourier transform identically 1 on an interval containing \([-7/(2b),7/(2b)]\) reproduces the second derivative exactly. Integration against its second derivative is \(o(1)\) on the expanding window, and arbitrary Schwartz decay defeats the polynomial bound outside it. Thus the residue-derivative correction inherits charge removal, and the new decomposition of **all** physical times has no surviving charged eligible/sewn cycles.

For comparison, the grouped bare cyclic rotation contribution to the zero residue is \(4/b^2\), using \(\int t w(t)\,dt=4\) and the existing weighted rotation trace. Common left unitary deformations keep the invariant matched transfer and its uniform gap, so its derivative correction vanishes. The reconstructed grouped ramp is \(4/b\), not the original single-letter ramp 4. This illustrates explicitly that regrouping changes the decomposition even though the full physical observable is unchanged.

**Boundary.** The new all-cycle charge theorem leaves the uncharged determinant and the true no-common-word complement to be evaluated; it does not establish a sign or asymptotic value of their sum, the full two-point CUE comparison, or Sine\(_2\).
