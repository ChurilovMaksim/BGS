# Complete physical partition: near-Hamming deletion and necessary far-label Abel interference

Keep the literal \(U_N\), \(\tau=10^{-80}\), zero characteristic, \(N=41^n\). Inherit the actual full-language physical synchronized nuclear cap and its degree-three corrected-branch paired trace transfer. We enlarge the permitted synchronization relation to a positive fraction of mismatched labels and obtain an exact, complete far-label complement statement for the full Abel mean. These labels are smooth local physical aperture labels: far Hamming distance does **not** by itself imply different geometric orbits or a large physical separation. Overlapping apertures can assign different labels to the same orbit.

Choose a fixed finite nonnegative Gevrey partition of unity \(\{\chi_a:a\in\mathcal A\}\) on the physical torus, with all support diameters sufficiently small for the moving-aperture theorem, and with an overlap loss set \(W\) nonempty open on which \(\sum_a\chi_a^2\le1-\epsilon_0\) for fixed \(\epsilon_0>0\). Such a partition can be built by partitioning each circle into sufficiently short intervals and convolving the indicators with a fixed normalized nonnegative compact Gevrey bump of sufficiently small radius, then taking products of the two one-dimensional partitions. Convolution on each circle preserves the exact sum 1, each enlarged interval remains local, and a transition overlap has two values strictly between zero and one; continuity gives the fixed loss on a smaller open set. The Fourier Gevrey bounds follow from the fixed bump. In particular no unresolved normalization of overlapping apertures is needed.

Set \(A_a=\mathcal A_N(\chi_a)\), the actual coherent effects. By the normalized tight coherent frame, \(\sum_a A_a=I_N\) exactly, and \(A_a\ge0\). Thus the hypotheses of the full-language physical collision theorem hold, including its nonempty loss condition. Put \(r=\lceil\log_{5.5}N\rceil+b\) with the fixed offset of that theorem, and for all alphabet words \(w=(a_1,\ldots,a_r)\) put
\[
 B_w=A_{a_r}U_N\cdots A_{a_1}U_N,\qquad
 t_w(m)=\operatorname{Tr}(B_wU_N^{m-r}),\quad m\ge r.
\]
We have the exact physical identity \(\sum_w B_w=U_N^r\) by distributing the product \(((\sum_a A_a)U_N)^r\); hence \(\sum_w t_w(m)=p_m=\operatorname{Tr}U_N^m\) at every \(m\ge r\). No independence of marks, orbit averaging or random matrix law is assumed.

**Theorem.** There are fixed \(\eta>0\), \(\delta>0\) such that uniformly for all integers \(m,n\ge r\),
\[
 \left|\sum_{d_H(w,v)\le \eta r} t_w(m)\overline{t_v(n)}\right|
 \le C N^{1-\delta},                                           \tag{1}
\]
where \(d_H\) is ordinary Hamming distance on the rooted length-\(r\) words. At equal clocks this near relation is Hermitian and the aggregate is real, but need not be nonnegative. The estimate holds after absolute summation of the word-pair trace products. More generally the same estimate holds for every deterministic pair relation whose maximum row and column degrees are bounded by \(N^{\delta_0/2}\), where \(\delta_0\) is the positive exponent in the inherited full-language nuclear bound.

Let \(a\in I=[a_0,a_1]\subset(0,\infty)\), \(x=e^{-a/N}\), and define the complete signed far-word Abel sector
\[
 \mathcal F_N(a)=N^{-2}\sum_{m\ge r}x^m
                     \sum_{d_H(w,v)>\eta r}t_w(m)\overline{t_v(m)} .
\]
Then uniformly on \(I\),
\[
 \boxed{\quad \mathcal F_N(a)=\mu_N(a)+o(1),\qquad
 \mathcal F_N(a)\ge \frac1{e^a-1}-o(1),\quad
 \mu_N(a)=N^{-2}\sum_{m\ge1}x^m|p_m|^2.\quad}                   \tag{2}
\]
Thus near-synchronous label pairs alone cannot account for the full positive Abel statistic: a complete extensive-label-mismatch signed sector is necessarily positive at the Abel scale. This is neither a CUE plateau nor an evaluation of that remaining sector above its universal floor.

The same near-Hamming relation has a genuine degree-three corrected lifted branch estimate \(O(N^{1-\delta'})\) uniformly at the two proportional clocks of the established paired transfer, with \(\delta'>0\), and its entire near contribution to the canonical weighted energy is \(o(1)\). Because the selected partition has exact sum 1, the full remaining corrected branch pair sum at those clocks is the original corrected unmarked squared trace minus this negligible sector. The slope/vertical mark corrections remain mandatory, not silently identified with the old uncorrected TRACE-765 orbit product.

## 1. Physical Hamming/degree estimate without a word count loss

The inherited nuclear collision theorem, applied to this fixed aperture family and the critical \(r\), gives some fixed \(\delta_0>0\) such that
\[
                  \sum_w\|B_w\|_1^2\le C N^{1-\delta_0}.       \tag{3}
\]
The bound does not require the clock window: by exact unitarity, \(|t_w(m)|\le\|B_w\|_1\) for every \(m\ge r\). For any relation \(\mathcal R\) of maximum row and column degree \(D\), put \(b_w=\|B_w\|_1\). The arithmetic-geometric inequality \(2b_wb_v\le b_w^2+b_v^2\) gives
\[
 \sum_{(w,v)\in\mathcal R}|t_w(m)\overline{t_v(n)}|
 \le D\sum_w b_w^2\le C D N^{1-\delta_0}.                       \tag{4}
\]
For \(A=|\mathcal A|\ge2\) and fixed \(0<\eta<1/2\), the Hamming relation degree is
\[
 D_\eta=\sum_{j=0}^{\lfloor\eta r\rfloor}\binom rj(A-1)^j
 \le (r+1)\exp(r[H(\eta)+\eta\log(A-1)]),
\]
where \(H(t)=-t\log t-(1-t)\log(1-t)\). The elementary binomial entropy bound follows by extracting the \(j\)-th term from \((t+(1-t))^r=1\) at \(t=j/r\), and \(H\) is increasing below \(1/2\). Choose \(\eta>0\) so small that
\([H(\eta)+\eta\log(A-1)]/\log 5.5<\delta_0/4\). Since \(r=(\log N)/\log 5.5+O(1)\), the polynomial logarithmic factor gives \(D_\eta\le N^{\delta_0/2}\) eventually. This proves (1), with \(\delta=\delta_0/2\), as well as (4) for all stated sparse relations. No cancellation between separate word operators is needed for this deletion.

## 2. Full Abel complement and forced coherent amplification

Take \(a\in I\). Summing (1) at all equal clocks \(m\ge r\) with \(N^{-2}x^m\), and using \(\sum_{m\ge r}x^m\le C_I N\), proves that the entire near contribution to \(\mu_N(a)\) is \(O_I(N^{-\delta})\). By the exact complete partition identity, the far sector differs from the full Abel mean only by this term and the short-clocks before \(r\). Those clocks are genuinely negligible: TRACE-632 C4 bounds \(|p_m|\le C e^{Pm}\) for \(m<q=\lfloor\log N/P\rfloor\), where \(P=P_F(-\phi/2)\). The actual topological entropy is \(\log\lambda_{\rm bare}\) and the expanding Jacobian is at least 5 in the adapted cone, giving \(P\le\log\lambda_{\rm bare}-\frac12\log5<1<\log5.5\) by the pressure variational formula (or use the maintained half-pressure bounds). Thus \(r<q\) eventually and
\[
 N^{-2}\sum_{m<r}x^m|p_m|^2
       \le C N^{-2}e^{2Pr}
       =O(N^{-2+2P/\log5.5})=o(1).
\]
Finally the universal sharp Abel clock floor TRACE-1138, with its radial parameter \(a/2\) in the conventions here, gives \(\mu_N(a)\ge1/(e^a-1)\) for every unitary. Equation (2) follows.

This also gives an exact relation to the positive logarithmic energy of the actual determinant. If \(E_N(a)=\sum_{m\ge1}e^{-am/N}|p_m|^2/m\), then \(E_N'(a)/N=-\mu_N(a)\). For fixed \(a<b\) in the compact interval,
\[
 \frac{E_N(a)-E_N(b)}N=\int_a^b\mathcal F_N(t)\,dt+o(1),\qquad
 \liminf_N\int_a^b\mathcal F_N(t)\,dt
       \ge\log\frac{1-e^{-b}}{1-e^{-a}} .
 \tag{5}
\]
Uniformity of (2) justifies integration. Since the expected full positive Schur Cauchy partition size divided by \(N^2\) is exactly \(\mu_N(a)\), (2) also identifies that unknown mean, up to \(o(1)\), with the complete far-label signed Abel sector. The result gives no constant upper bound on this mean.

There is a positive Gram formulation quantifying coherent amplification. Put
\[
 G_{wv}(a)=N^{-2}\sum_{m\ge r}x^m\overline{t_w(m)}t_v(m).
\]
It is positive semidefinite on the finite word space, since it is a Gram of the actual clock sequences. Equation (3) and unitarity give \(\operatorname{Tr}G(a)\le C_I N^{-\delta_0}\). The distinguished all-ones vector satisfies \(\mathbf1^*G(a)\mathbf1=\mu_N(a)+o(1)\ge c_I>0\) by the exact complete partition identity and the short-clock estimate. Consequently
\[
              \frac{\mathbf1^*G(a)\mathbf1}{\operatorname{Tr}G(a)}
                      \ge c_I' N^{\delta_0}                 \tag{6}
\]
for large \(N\), with nonzero denominator. This rules out a uniformly bounded unnormalized coherent-sum versus diagonal ratio for this actual word representation; an argument replacing the complete word sum by incoherent same-word probabilities misses a necessary amplified direction. It does not bound that direction above.

## 3. Corrected lifted pair extension to a positive fraction of mismatches

Use the original degree-three corrected multiplicative mark construction in its scaled fibre realization \(R=L_0N^{.01}\), \(\varepsilon=\sqrt h R\), \(h=1/N\), Fourier cutoff \(|d|_\infty\le N^{.01}\). Its actual lifts are \(T_a=\mathcal M_{a,N}E_N\), with coefficient polynomials \(\mathcal T_a(\zeta)\); the unmarked lift is denoted \(E_N\) here only in this section (the scalar logarithmic energy above is a different object). Use independent Fourier controls on each copy and bar on polynomial coefficients, not on the complex variable \(\zeta\).

For each date define the SAME and DIFFERENT tensor steps
\[
 S_N=\sum_a T_a\otimes\bar T_a,\qquad
 D_N=\sum_{a\ne b}T_a\otimes\bar T_b .
\]
Both are finite sums with bounded coefficient operators and \(O(\varepsilon^4)\) one-step polynomial comparison errors by the same radius-gap estimates as the established synchronized pair theorem. Their degree-zero guiding parts, before the common adjoint unitary factor and the bare double contraction, are the two masks
\[
 M_s=\sum_a A_a\otimes\bar A_a,\qquad
 M_d=\sum_{a\ne b} A_a\otimes\bar A_b=I-M_s .
\]
Both are positive contractions on the doubled *Hilbert space*: each summand is positive, their sum is \(I\) by the exact complete coherent partition. We do not need either mask to be a trace-preserving positive map on operators. The actual truncated coefficients differ only superpolynomially from these finite guiding matrices. The uniform degree-zero perturbation from the scaled fibre is \(O(R^{-1})\) plus the same fixed tiny literal kick cost. Thus on a sufficiently small fixed complex coefficient disk, both polynomial steps and actual values have adapted norm at most \(1+\gamma\), \(\gamma=.001\), exactly as in the synchronized pair theorem. Their coefficient-zero comparisons use the guiding positive contraction norm, not the alphabet triangle count.

For each binary mismatch pattern of length \(r\), form the ordered product of these two polynomial steps. Its corrected double-vacuum coefficients through degree three equal the physical guiding word sum for that exact pattern: expand in the fixed common relation (same or different) and independent Fourier label controls, and apply the established one-copy corrected scalar-path vacuum identity separately on the two copies. All positive total degrees through three vanish for each finite word pair, so also for the relation and the two annular outer contour projectors. These are precisely the coefficient identities used in the full synchronized pair source; the label relation does not enter the one-copy correction recursion.

Apply Cauchy on the fixed complex disk and telescope one-step and outer projection errors. The resulting outer operator comparison for one pattern has error at most \(C(1+r)\varepsilon^4(1+\gamma)^r\), before the \(N^2\) outer nuclear factor. Now sum over just the binary patterns with at most \(\eta r\) mismatches. Their number is bounded by \((r+1)e^{rH(\eta)}\). Thus the complete near-relation nuclear comparison error is at most
\[
 C(1+r)^2 N^{.04}(1+\gamma)^r e^{rH(\eta)} .
 \tag{7}
\]
Here \(N^2\varepsilon^4=L_0^4N^{.04}\). Decrease the fixed \(\eta\) further if necessary so that
\(.04+(\log(1+\gamma)+H(\eta))/\log5.5<1/2\); the bound in (4) is unchanged or improved. Then (7) is \(O(N^{1/2+o(1)})=o(N)\) and indeed \(O(N^{1-\delta'})\) for some fixed \(\delta'>0\). The physical near-relation outer operator itself has nuclear norm bounded by the right side of (4), because the tensor trace norm of \(B_w\otimes\overline{B_v}\) is \(\|B_w\|_1\|B_v\|_1\). Combining gives the same inverse-power saving on the actual outer compression.

At \(5N/4\le m,n\le7N/4\), the unmarked returns \(E_N^{m-r}\otimes\bar E_N^{n-r}\) are exactly sector-diagonal in the two original outer/inner decompositions. Their outer norm is uniformly bounded and each other sector has exponentially small nuclear return norm by the inherited scaled band and fixed contour bounds. The near-pattern product sum grows at most polynomially in \(N\), so its inner-sector trace is negligible. Hence the full near-relation paired-lift trace satisfies
\[
 \left|\sum_{d_H(w,v)\le\eta r}
       \operatorname{Tr}(T_w E_N^{m-r})
       \overline{\operatorname{Tr}(T_v E_N^{n-r})}\right|
                           \le C N^{1-\delta'}.                \tag{8}
\]
All clocks here belong to the inherited proportional corridor. The exact branch trace identity and its simplification apply as in the synchronized source, separately for each copy: the exponentially small one-copy vertical determinant error multiplies the bounded polynomial signed other-copy word trace, not its exponential unsigned orbit count. There are at most \(A^{2r}\) word pairs, a fixed polynomial, so the complete summed simplification error remains exponentially small. Thus (8) holds for the corresponding explicit corrected-branch pair graph sums as well.

Finally the sum of corrected marks is exactly the original unmarked step. Indeed the coherent Fourier coefficients of the complete partition sum to the coefficient 1 at label zero and 0 at all nonzero labels; the common truncation retains zero. The corrected multiplicative Fourier mark at label zero is exactly identity: \(S_0=0\) in the correction recursion, the normalized order-two constant was zero, and the vertical update and scalar reset are therefore both identity. Linearity in these truncated coefficients now gives \(\sum_aT_a=E_N\). Consequently the complete paired-lift sum over all label pairs is the unmarked product \(\operatorname{Tr}E_N^m\overline{\operatorname{Tr}E_N^n}\), exactly. The far complement at equal proportional clocks differs from that full product by (8), and multiplication by the original bounded canonical weights and \(N^{-2}\) summation costs \(O(N^{-\delta'})\). The unchanged TRACE-765 unmarked graph comparison identifies that full corrected canonical statistic with the actual physical one up to \(o(1)\); the scaled fibre coordinates are just a coordinate change for the unmarked operator. This establishes the corrected far-complement reduction, not a value for the canonical statistic.

The corresponding result for the **old uncorrected** marked orbit weights does not follow by dropping the degree-three correction. Its whole-pair dimension is \(N^2\); a degree-two outer comparison error of order \(h=N^{-1}\) alone already costs \(O(N)\) in nuclear norm even before the number of patterns. A separate direct weighted nuclear defect estimate is needed. The established physical and corrected-branch estimates above use neither that unproved assumption nor a reinterpretation of smooth label mismatch as sharp orbit separation.
