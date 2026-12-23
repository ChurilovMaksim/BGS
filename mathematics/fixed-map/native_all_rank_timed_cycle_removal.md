# Fixed-band removal of charged tails through three sewn cycles

**BGS-TRACE-1025.**

Fix the literal zero-character map \(U=U_N\), \(\tau=10^{-80}\), \(N=41^n\). This result concerns the signed, eligible, rank-one-sewn dictionary coefficient, with all positive-gap ranks and all inactive arrivals retained as in the all-rank tail-transfer theorem. It does not evaluate the complementary event, cycles \(c\ge4\), or the full canonical variance.

Let \(f(s)=s^2w(s)\), \(w(s)=16(1-4|s-3/2|)_+^2\), and use the exact finite mixture of bounded centered dictionary cutoffs \(L(m)=\lceil .07m\rceil+O(1)\) of the clock-smoothing theorem (TRACE-1019). For each \(1\le k\le14\), set \(M=m-kL(m)\). Denote by \(\mathcal S_{k,c}^{\rm full}\), \(\mathcal S_{k,c}^{\rm nf}\), \(\mathcal S_{k,c}^{0}\) the \(c\)-cycle coefficients of the complete transfer, the no-foreign transfer, and the uncharged reference, on the angular diagonal \(x^My^M\), summed with weight \(f(m/N)\) and averaged over this exact finite mixture. The no-foreign transfer retains its actual allowed upper tail charges; the uncharged reference omits all charges but retains the inactive corner and the natural-singleton subtraction. Then for fixed \(k\) and \(1\le c\le 3\),
\[
 \left|\mathcal S_{k,c}^{\rm full}-\mathcal S_{k,c}^{0}\right|
 +\left|\mathcal S_{k,c}^{\rm nf}-\mathcal S_{k,c}^{0}\right|
 \ll_\tau (\log N)^{-1/2}+(\log N)^{-1}.
\]
This also bounds the full minus no-foreign difference. It is an estimate on the actual fixed temporal band after exact cutoff averaging, not a Tauberian inference from conjugate-ray Abel estimates. The bound is in the normalization of the sewn coefficient; the fixed inverse-Borel multiplier \((k-1)!\) is included in the implicit constant. All references to ordinary traces are in their actual physical or auxiliary spaces.

## 1. Physical factorization on tilted circles

Let \(q=xy\), \(D_x=(I-xU)^{-1}\), \(D_y=(I-yU^*)^{-1}\), \(H=D_x+D_y-2I\), and \(P=I+H=(1-q)D_xD_y\). The all-rank tail transfer \(\mathcal Q\), singleton \(s_1^{\rm full}\), and Schur–hook resummation are those of the all-rank tail-transfer theorem. We recall the ingredients needed here. On \(\mathscr H=L^2(p^{\mathbb N};\mathbb C^N)\), \(E:\mathbb C^N\to\mathscr H\) embeds the constant tails. The weighted backward shift \(S\) has \(\|S\|\le\sqrt\gamma\) and \(SS^*=\gamma I\); the cylinder equality operator \(M_u\) has \(\|M_u\|_{\rm op}\le p_*^u\) and \(\|M_u\|_{2,N}=\gamma^{u/2}\), with \(\|A\|_{2,N}=N^{-1/2}\|A\|_{\rm HS}\) and \(\|A\|_{1,N}=N^{-1}\|A\|_1\). These normalizations also apply to rectangular maps with one physical endpoint. Here \(p_*=\max_v p_v\), \(\gamma=\sum_v p_v^2\), \(B=\sum_v p_vW_v\). The native inputs are
\[
 p_*\ll_\tau \log N/N,\qquad \gamma\le p_*,\qquad \|B\|_{2,N}\ll_\tau N^{-1},
 \qquad \mu_N(I)\ll_\tau |I|+(\log N)^{-1}
 \tag{1}
\]
for the normalized empirical eigenphase measure \(\mu_N\) and every circular arc \(I\). The last bound is the native short trace prefix discrepancy bound; no local moment or microscopic gap estimate is assumed.

Put \(R=(I-S/x)^{-1}\), \(L_{\rm tail}=(I-S^*/y)^{-1}\), and
\[
\begin{split}
 V(q)&=\sum_{u\ge1}q^{-u}(M_u-S^*M_{u-1}S),\\
 K&=(1-q)L_{\rm tail}V(q)R,\\
 Y_x&=E^*(D_x+R-I),\qquad Y_y=(D_y+L_{\rm tail}-I)E.
\end{split}
\]
The two resolvents \(D_x,D_y\) here act on the physical fiber. Substitution in the all-rank transfer gives
\[
 \mathcal Q=K+(1-q)Y_yY_x.
 \tag{2}
\]
Indeed \(L_{\rm tail}(A-q^{-1}S^*AS)R=AR+L_{\rm tail}A-A\); use this with \(A=\sum_{u\ge0}q^{-u}M_u\), then expand the four \(Y_yY_x\) terms without commuting any physical factor. By \(0\preceq M_u-S^*M_{u-1}S\preceq M_u\), the operator and Hilbert–Schmidt norms of each summand without \(q^{-u}\) are at most \(p_*^u\) and \(\gamma^{u/2}\) in the stated normalizations. In particular throughout the circles \(|x|=|y|=e^{-s/N}\) with fixed \(s>0\),
\[
 \|K\|_{\rm op}\ll |1-q|p_*,\qquad \|K\|_{2,N}\ll |1-q|\sqrt\gamma.
 \tag{3}
\]
These estimates do not require \(q\) to be real or \(V(q)\) to be positive.

For \(a\in\mathbb C\) of modulus at most a small constant times \(1/N\), write \(P_{\rm eff}(a)=(1-q)Y_x(I+aK)^{-1}Y_y\). The exact finite-rank perturbation identity is
\[
 \det\nolimits_2(I+a\mathcal Q)=
 \det\nolimits_2(I+aK)\det_N(I+aP_{\rm eff}(a))
 e^{-a\,\operatorname{Tr}_N P_{\rm eff}(0)}.
 \tag{4}
\]
In fact factor \(I+a\mathcal Q=(I+aK)(I+F)\), \(F=a(1-q)(I+aK)^{-1}Y_yY_x\). The two exponential factors from the \(\det_2\) product anomaly and from writing \(\det_2(I+F)\) as an ordinary determinant combine to \(e^{-\operatorname{Tr}((I+aK)F)}\), which is the displayed factor. Sylvester's identity converts the finite-rank determinant of \(I+F\) to \(\det_N(I+aP_{\rm eff}(a))\).

Use \(R_x=(B^*/x)(I-B^*/x)^{-1}\), \(R_y=(B/y)(I-B/y)^{-1}\). The all-rank singleton formula and constant-tail compression give
\[
\begin{split}
 P_{\rm eff}(0)&=P+(1-q)(D_xR_y+R_xD_y+R_{xy}),\\
 R_{xy}&=\frac{\gamma/q}{1-\gamma/q}(I+R_x+R_y),\\
 s_1^{\rm full}-\operatorname{Tr}_N(P_{\rm eff}(0)-I)
  &=(1-q)\operatorname{Tr}_N(T_{\rm per}-R_{xy}).
\end{split}
\tag{5}
\]
Here \(T_{\rm per}\) is the periodic same-source surplus term; the exact singleton formula gives \(\|T_{\rm per}\|_{\rm op}\ll p_*^{3/2}\) by summing \(u,d\ge1\) with probabilities at most \(p_*^u\) and word norms at most \(p_*^{d/2}\). The full Borel cycle log is \(-zs_1^{\rm full}/N+\log\det_2(I-tz\mathcal Q/N)-\log\det_2(I+(1-t)z\mathcal Q/N)\), \(0\le t\le1\). Applying (4) shows that the corrected linear factor in its exponential is
\[
 e^z\exp[-z(1-q)\operatorname{tr}_N(T_{\rm per}-R_{xy})],
 \qquad \operatorname{tr}_N=N^{-1}\operatorname{Tr}_N.
\]
The no-foreign and uncharged exponentials are \(e^z\) times the ordinary determinant ratios of \(\widetilde P=P+(1-q)D_y R_x\) and \(P\), respectively. In particular neither log has an uncorrected inactive singleton.

## 2. Uniform log control on the full twist

Set \(r=e^{-s/N}\), \(x=re^{i\theta}\), \(y=re^{-i\theta+i\omega/N}\), \(|\omega|\le\pi N\), and \(\eta=|1-q|\). Let \(J_x,J_y\) denote the empirical means of the Poisson kernels at the angles of the two resolvents, so \(\|D_x\|_{2,N}^2=J_x/(1-r^2)\), and similarly for \(D_y\). Write \(J=J_x+J_y\). By (1) and the dyadic bound for \(N/(1+N^2\operatorname{dist}(\theta,0)^2)\),
\[
 \sup_{\theta,\omega}J\ll N/\log N,\qquad
 \|Y_x\|_{2,N}\|Y_y\|_{2,N}\ll N(1+J).
 \tag{6}
\]
For \(a=-tz/N\) or \((1-t)z/N\), \(\|(I+aK)^{-1}\|_{\rm op}\le2\) on a fixed small \(z\) disk. From (3) and (6),
\[
\begin{split}
 \|P_{\rm eff}(a)-P_{\rm eff}(0)\|_{1,N}
 &\ll |a|\eta^2p_*N(1+J)\ll\eta^2,\\
 \|P_{\rm eff}(0)-P\|_{1,N}
 &\ll \eta\big(\|B\|_{2,N}\sqrt{N(1+J)}+\gamma\big)
 \ll \eta/\sqrt{\log N}.
\end{split}
\tag{7}
\]
For the first line use the resolvent identity and two rectangular Hilbert–Schmidt factors. For the second, apply Schatten Cauchy to (5); the no-foreign matrix difference has the same bound. The uncharged matrix has \(\|P\|_{\rm op}\ll N\) by \(P=I+H\); the feedback from the first line in operator norm is \(O(|z|\eta^2Np_*)=o(N)\) and the second-line perturbation is \(O(\eta(N\sqrt\gamma+\gamma))=o(N)\). Thus \(I+aP\), \(I+aP_{\rm eff}(a)\), and \(I+a\widetilde P\) are invertible on a single fixed sufficiently small \(z\) disk. This conclusion is obtained through the physical factors, not by assuming an \(O(N)\) operator bound for \(\mathcal Q\) off conjugacy.

The determinant log differences on this disk are bounded by the nuclear norms in (7) times \(N|a|=O(1)\), using the analytic branch zero at \(z=0\). The pure covariance log from (3)–(4) is \(O(|a|^2N\eta^2\gamma)=O(\eta^2\gamma/N)\) and the corrected extra singleton is \(O(\eta(p_*^{3/2}+\gamma))\). Both fit the following uniform bound on the cycle log defect of either charged model from the uncharged one:
\[
 D(\omega)\ll \eta/\sqrt{\log N}+\eta^2 .
 \tag{8}
\]

To control the other factors in a fixed power of the logarithm put \(A(\theta,\omega)=\operatorname{tr}_N|D_x-I|+\operatorname{tr}_N|D_y-I|\). The uncharged log is bounded by \(C(1+A)\). Each summand is bounded by a convolution of \(\mu_N\) with a translate or reflection of \(K_N(u)=(N^{-1}+\operatorname{dist}(u,0))^{-1}\) on the circle. The autocorrelation of this kernel satisfies
\[
 (K_N*K_N)(d)\ll \frac{N\log(2+Nd)}{1+Nd},\qquad 0\le d\le\pi .
\]
For \(d\le 2/N\) use the squared \(L^2\) norm; otherwise isolate the two \(d/2\) neighborhoods of the kernel peaks and integrate the reciprocal singularity there, bounding the complement by the inverse-square tail integral. Dyadic annuli and (1) give \(\int A^2\,d\theta/(2\pi)\ll N/\log N+\log^2N\ll N/\log N\), uniformly in \(\omega\). A difference of \(c\)-th log powers is therefore bounded in angular mean by \(C D(\omega)N/\log N\) for \(c\le3\), since \(D=O(1)\). Cauchy on the fixed \(z\) disk bounds each fixed \(z^k\) coefficient by the same estimate up to a constant; the \(t\)-integral, \(1/c!\), and inverse Borel multiplier are harmless.

## 3. Exact timed extraction

For fixed \(k\), let \(d_{j,\ell}\) be Laurent coefficients of the difference of the two cycle coefficients being compared before time extraction. The geometric extensions of the signed tail terms are absolute in the coefficient annulus; the finite suffix cap errors of the all-rank theorem are uniform on the chosen circles. Integrating \(\theta\) at fixed twist gives
\[
 A_N(\omega)=\int [\text{cycle coefficient difference}](x,y)\frac{d\theta}{2\pi}
   =\sum_M d_{M,M} r^{2M}e^{i\omega M/N}.
 \tag{9}
\]
For \(2\le k\le14\) write \(\widetilde W_{k,M}=\mathbb E\sum_{m:m-kL(m)=M} f(m/N)\), the exact weight of the common cutoff mixture. Thus
\[
 \sum_M\widetilde W_{k,M}d_{M,M}
 =\frac{1}{2\pi}\int_{-\pi N}^{\pi N} A_N(\omega)\widehat G_N(\omega)\,d\omega,\quad
 \widehat G_N(\omega)=\frac{1}{N}\sum_M r^{-2M}\widetilde W_{k,M}e^{-i\omega M/N}.
 \tag{10}
\]
This is ordinary exact finite-weight Fourier inversion. The cutoff theorem gives an \(\ell^1\) error \(O(N^{-1})\) from the sample \(c_k f(c_kM/N)\), \(c_k=(1-.07k)^{-1}\): pointwise \(O(N^{-2})\) except at \(O(1)\) junction ticks with pointwise \(O(N^{-1})\). Multiplying by \(r^{-2M}\) preserves this error on the compact band, so the transform error is \(O(N^{-2})\). The smooth sample multiplied by \(r^{-2M}\) has \(\ell^1\) second difference \(O(N^{-1})\), since its derivative has bounded variation. Two differences and \(|e^{i\omega/N}-1|\gg|\omega|/N\) yield the bound \(C/(1+\omega^2)\) for \(\widehat G_N\), including the exact-weight error. No bound on \(\sum |d_{M,M}|\) is needed.

Now \(\eta=|1-r^2e^{i\omega/N}|\ll(1+|\omega|)/N\). Integrating with the transform envelope gives
\[
 \int\frac{\eta\,d\omega}{1+\omega^2}\ll\frac{\log N}{N},\qquad
 \int\frac{\eta^2\,d\omega}{1+\omega^2}\ll\frac{1}{N}
 \quad (|\omega|\le\pi N).
\]
Using (8)–(10) and the angular bound \(N/\log N\) proves the stated rate. At \(k=1\) there is just the singleton. Its formula has no angular-diagonal coefficient with \(M>0\): \(H\) is one-shore, \(R_yD_x\) and \(D_yR_x\) have a strictly negative shore before multiplying by \(1-q\), and the \(q^{-u}x^{-d}\) and \(q^{-u}y^{-d}\) terms have \(u,d\ge1\). The multiplier \(1-q\) cannot make both exponents positive. The corresponding no-foreign and uncharged singleton diagonals vanish as well. In particular this endpoint requires no cutoff smoothing for \(k=1\).

The theorem removes charges from the all-rank signed coefficients through three cycles in the stated averaged bookkeeping. It leaves the canonical band coefficient of the uncharged reference
\[
 e^z\,\frac{\det_N(I-tzP/N)}{\det_N(I+(1-t)zP/N)}
\]
unevaluated in general. No conclusion on the complete unmarked \(V_N\), the remaining higher-cycle terms, or the unsmoothed individual cutoff follows.


---

## Supplement: Four-cycle physical feedback: cyclic fusion removes every term except the linear Weyl charge

This is an analytic supplement to the all-rank tail Fredholm factorization and timed three-cycle transfer. It is for the original map and the same eligible/sewn signed coefficient, fixed \(2\le k\le14\), with exact bounded cutoff averaging. It does not evaluate the linear \(B\) coefficient of TRACE-1022 or the uncharged four-cycle baseline, and does not settle a complete four-cycle or form-factor estimate.

Use \(r=e^{-s/N}\), \(x=re^{i\theta}\), \(y=re^{-i\theta+i\omega/N}\), \(q=xy\), \(\eta=|1-q|\), \(|\omega|\le\pi N\). Use ordinary physical \(\operatorname{Tr}\) and \(\|\cdot\|_{p,N}=N^{-1/p}\|\cdot\|_p\). Define \(P=(1-q)D_xD_y=I+H\), \(D_x=(I-xU)^{-1}\), \(D_y=(I-yU^*)^{-1}\), \(H=D_x+D_y-2I\). Let \(L=\operatorname{tr}_N|D_x-I|+\operatorname{tr}_N|D_y-I|\). We use the existing c≤3 angular estimates, which also give \(\sup L\ll N/\log N\): each absolute resolvent has kernel \((N^{-1}+\mathrm{dist})^{-1}\), and dyadic mass \(O(2^j/N+1/\log N)\) gives \(O(\log N+N/\log N)\). In particular
\[
 \int (1+L)^j\,d\theta/(2\pi)
 \ll (N/\log N)^{j-1}\quad (j=2,3,4).
\]
Here \(j=2\) is the already audited autocorrelation argument, and \(j>2\) follows by the supremum. The exact cutoff weight has transform \(O((1+\omega^2)^{-1})\) with the normalization of the timed c≤3 proof. In particular its absolute transform times \(\eta\) integrates to \(O(\log N/N)\), and times \(\eta^j\) for any fixed \(j\ge2\) to \(O(1/N)\). These statements also hold for the strengthened polynomial cutoff of TRACE-1022: its exact weight differs in \(\ell^1\) by \(O(1/N)\) from the smooth sample by its first moment zero and bounded junction error.

At fixed small \(z\), with \(a=-tz/N\) or \((1-t)z/N\), write \(P_{\rm eff}(a)=P+\Delta_0+\Delta_f\). Here \(\Delta_0=(1-q)(D_xR_y+R_xD_y+R_{xy})\) and
\[
 \Delta_f=-a(1-q)^2Y_x M_a Y_y,\qquad
 M_a=(K/(1-q))(I+aK)^{-1},\qquad \|M_a\|_{\rm op}\ll p_*.
\]
Use \(Y_x=D_x E^*+e_x\), \(Y_y=ED_y+e_y\) with \(\|e_x\|_{\rm op}+\|e_y\|_{\rm op}\ll\sqrt\gamma\). The rectangular normalized Hilbert–Schmidt norms of the \(Y\)'s are \(O(N/\sqrt{\log N})\), and their operator norms are \(O(N)\). These are uniform on the full twist.

**The cyclic gain.** Put \(G=(I+aP)^{-1}\). The contribution of the two bare endpoints to \(\operatorname{Tr}(Ga\Delta_f)\) is
\[
 -a^2(1-q)^2\operatorname{Tr}(G D_x E^*M_a E D_y)
   =-a^2(1-q)\operatorname{Tr}(G P E^*M_a E).
\]
This uses cyclic trace and commutation of \(D_x,D_y,G\), not commutation of \(M_a\) with any physical matrix. Its absolute value is at most \(C\eta p_*(1+L)/N\). After multiplying by three uncharged logarithms and taking the timed coefficient by the tilted Fourier inversion, the bound is
\[
 C\,\frac{p_*}{N}\left(\frac{N}{\log N}\right)^3
            \frac{\log N}{N}
 = C\,\frac{Np_*}{(\log N)^2}=o(1).
\]
The cross and quadratic endpoint errors in \(\|\Delta_f\|_{1,N}\) are at most \(C\eta^2 p_*\sqrt\gamma/\sqrt{\log N}\), by one \(O(\sqrt\gamma)\) endpoint and one rectangular Hilbert–Schmidt endpoint. The outside factor \(N|a|=O(1)\) leaves the same bound for the linear trace. Their timed bound with the angular cubic is \(O(Np_*\sqrt\gamma/(\log N)^{5/2})=o(1)\).

**Log and cycle-power errors.** On the fixed disk \(\|aG(\Delta_0+\Delta_f)\|_{\rm op}\le1/2\). The ordinary matrix bound \(|\operatorname{Tr}\log(I+T)-\operatorname{Tr}T|\le C\|T\|_{\rm HS}^2\) follows by using two Hilbert–Schmidt factors in every degree at least two. Directly
\[
 \|a\Delta_0\|_{\rm HS}^2\ll
     \eta^2\big(N\|B\|_{2,N}^2+\gamma^2/N\big)\ll\eta^2/N,\quad
 \|a\Delta_f\|_{\rm HS}^2\ll
     \eta^4 p_*^2N/\log N\ll\eta^4\log N/N .
\]
For the latter use one \(Y\) in operator norm and the other in normalized Hilbert–Schmidt norm. Both errors are \(o(1)\) after multiplying by the cubic log, since the angular moment is \(O(N^2/\log^2 N)\) and each twist factor integrates to \(O(1/N)\). The full uniform log defect \(D(\omega)\ll \eta/\sqrt{\log N}+\eta^2\) from the c≤3 proof also gives \(o(1)\) for the quadratic and higher terms in the expansion of the fourth power about the uncharged log: they are bounded by \(C(1+L)^2 |D(\omega)|^2\).

In the remaining linear trace, \(R_y-B/y\) and \(R_x-B^*/x\) have nuclear norms \(\ll\|B\|_{2,N}^2\). With a physical \(D_x\) or \(D_y\) in operator norm, their contributions are \(O(\eta/N)\), and their timed coefficients are \(O(1/\log N)\). The \(R_{xy}\) and corrected singleton terms, including \(T_{\rm per}\), are bounded by \(C\eta(\gamma+p_*^{3/2})\). Their timed bound is \(O(N(\gamma+p_*^{3/2})/\log N)=o(1)\), using native \(\gamma=O(1/N)\) (the actual published bound has a power gain). The pure covariance determinant factor is already independently controlled in the all-rank analysis. The no-foreign case has no \(K\), and the same estimates apply to its one constant-tail term.

**Identification of the one remaining term.** Put \(A=BU^*\), \(F_0=D_x-I\), \(G_0=D_y-I\). Under trace against any function of \(P\), the two linear terms \((1-q)D_xB/y\) and \((1-q)B^*D_y/x\) become cyclically \((q^{-1}-1)F_0A\) and \((q^{-1}-1)G_0A^*\), respectively. Full-minus-no-foreign keeps only the former; full-minus-uncharged retains both. To compare directly with the maximal positive single mark, replace \(P=I+H\) by \(H\) in the uncharged log and its Fréchet derivative. In the log the \(e^z\) singleton factor cancels the leading shift \(N(a_--a_+)=-z\); the remaining log error is \(O((1+L)/N)\) by the trace identity \(\operatorname{Tr}\log(I+a(I+aH)^{-1})=aN+O(|a|^2N(1+L))\). In the derivative the two inverse resolvents differ by \(O_{\rm op}(1/N)\), giving an error \(O(\eta/(N\sqrt{\log N}))\) by the c≤3 input \(\|B\|_{2,N}=O(1/N)\). Both errors after multiplication by the other log powers and exact timed Fourier integration are \(o(1)\). The factor \(q^{-1}-1\) produces precisely \(\widetilde W_{k,J-1}-\widetilde W_{k,J}\); the derivative marks the selected upper or lower occurrence and gives the count-weighted coefficients of TRACE-1022.

Thus this determinant route independently reduces the all-rank c=4 charge to the explicit one-insertion native spectral sum, without a polynomial occupancy assumption for covariance, tail endpoints, or nonlinear determinant effects. It gives no new estimate for that one linear \(B\) sum. In particular the unweighted arc cap, Weyl purity, and the cyclic two-resolvent gain are not by themselves a c=4 cancellation theorem.

## Explicit generating functions and exponent ledger

For \(\mathsf M\in\{\mathrm{full},\mathrm{nf}\}\), define \(\mathsf C_\mathrm{full}=F_0A+G_0A^*\), \(\mathsf C_\mathrm{nf}=G_0A^*\). Write
\[
 a_-=-tz/N,\qquad a_+=(1-t)z/N,\qquad
 \ell_H=\log\det(I+a_-H)-\log\det(I+a_+H).
\]
For \(D\) a physical matrix define the exact derivative
\[
 \mathfrak D_H(D)=a_-\operatorname{Tr}\big[(I+a_-H)^{-1} D\big]
                 -a_+\operatorname{Tr}\big[(I+a_+H)^{-1}D\big].
\]
The complete timed \([v^4 z^k]\) charge difference \(\mathsf M-0\) equals the exact timed extraction of
\[
 \frac{(k-1)!}{3!}[z^k]\int_0^1
         \ell_H^3\, (q^{-1}-1)\mathfrak D_H(\mathsf C_\mathsf M)\,dt
\]
plus \(o(1)\). Here the timed extraction is the weighted angular diagonal at each \(M\), not an Abel coefficient or an unsigned spectral sum. Consequently the genuine-foreign difference full minus no-foreign has \(\mathsf C=F_0A\), exactly the upper-duration count in TRACE-1022 (9). The joint full-minus-uncharged has the sum of both marks, giving the Hermitian/skew counts in (10). The factor \(1/3!\) differentiates \(\ell^4/4!\), and the factor \((k-1)!\) undoes the same hook/Borel normalization as the all-rank theorem. For \(k<4\) the four-cycle coefficient is zero.

In the actual certified fixed-map input, if the purity exponent is denoted by \(\delta_\tau>0\), then \(\gamma=O_\tau(N^{-1-\delta_\tau})\) and \(\|B\|_{2,N}^2\le p_*\gamma=O_\tau(N^{-2-\delta_\tau}\log N)\). For example taking the common exponent \(\epsilon_\tau=\delta_\tau/2\) gives \(\gamma=O_\tau(N^{-1-\epsilon_\tau})\) and \(\|B\|_{2,N}=O_\tau(N^{-1-\epsilon_\tau/2})\). No inference depending on how large this potentially tiny fixed exponent is occurs above: the comparison proof uses only \(\gamma=O_\tau(N^{-1})\) and \(\|B\|_{2,N}=O_\tau(N^{-1})\) independently, plus \(p_*=O_\tau(\log N/N)\). The pure covariance log contributes directly \(O(N\gamma\cdot N^{-1}/(\log N)^2)=O(\gamma/(\log N)^2)\) after the extra twist and cubic moments: explicitly its pointwise size \(O(\gamma\eta^2/N)\) multiplies \(O(N^2/\log^2 N)\) and \(O(1/N)\). The largest listed error rates are \(O(1/\log N)\) from cyclic fusion, \(\Delta_f\) Hilbert–Schmidt squares, higher \(B\) powers, and log-power cross terms. No signed control of \(\mathfrak D_H(\mathsf C)\) or of the uncharged reference is asserted.
