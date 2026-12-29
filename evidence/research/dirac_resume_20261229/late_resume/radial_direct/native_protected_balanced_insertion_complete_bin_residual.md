# A fixed protected multiplier imbalance makes the complete balanced-insertion bin sector positive

**Companion candidate; conditional only on correctness of the preceding fixed-\(k\) physical insertion construction, not on any unknown spectral limit.** Keep the exact native same-clock protected insertion families and eight predetermined base classical ribbon bins from native_fixed_k_protected_balanced_insertion_polynomial_negative_sector.md (frozen SHA c8dc2d78df53bac2092e1e7c868b647e83d2f85c18d7dab9754f9816174af080). Fix \(k\ge2\) independent of \(N\). The protected choices \(p=(0,0)\), \(q=(0,1/2)\) have unequal fixed true unstable multipliers:
\[
 \operatorname{Tr} DF(p)-2=4+39212v,\qquad
 \operatorname{Tr} DF(q)-2=4+39188v,\qquad v=\pi\tau/125>0 .
\]
This is TRACE1784 §2, from the exact shear Jacobians and literal protected Hessians. For a two-dimensional area-preserving hyperbolic derivative with positive unstable multiplier \(>1\), the trace is \(\lambda+\lambda^{-1}\), strictly increasing in \(\lambda\). Hence \(\lambda_p>\lambda_q\), and
\[
 a_*=\sqrt{\lambda_q/\lambda_p}<1,\qquad \delta_*=1-a_*>0
\]
are fixed constants, however tiny.

For sufficiently large fixed \(b=b_k\) in the critical durations \(r=\lceil\log N/\log\lambda_p\rceil+b,\ s=\lceil\log N/\log\lambda_q\rceil+b\), take the **entire** union of the A- and B-targets within each common geometric source and predetermined base phase bin, including every ordered pair of distinct targets in that union, not only positive or only negative classes. Let \(\mathcal S^{\mathrm{union}}_{k,N,m}\) consist of all these ordered pairs at actual clock \(m\). Then
\[
  c_{k,\tau}N^k \le N^{-2}\sum_m w(m/N)m^2
       \sum_{(\gamma,\gamma')\in\mathcal S^{\mathrm{union}}_{k,N,m}}
               \beta_\gamma\overline{\beta_{\gamma'}}
       \le C_{k,\tau}N^k
\]
eventually for fixed \(0<c_{k,\tau}<C_{k,\tau}\). The union includes the explicitly negative cross-family pairs and both positive same-family classes from the companion. This is a positive sign of their **complete selected same-source bin combination**, not a sign assertion for any inter-bin or inter-source pairs. No growing-\(k\) or total \(J_2\) conclusion is inferred. The lower coefficient can depend severely on the tiny fixed protected multiplier imbalance.

## 1. Uniform isolated unstable-log defect limit

Write \(\phi=\log J^u F\), a real Hölder function of some fixed positive exponent. Use the actual product charts of TRACE599/772 and their exact local covariance. Let \(x=\Psi_\alpha(u,v)\) be a cut point in the fixed aperture of either protected fixed point \(\alpha\), and \(y_l=\Psi_\alpha(u/\lambda_\alpha^l,v)\) the isolated splice of duration \(l\) used in TRACE1137/1141. It is unstable-asymptotic to the source forecast before time zero, and \(F^l y_l=\Psi_\alpha(u,v/\lambda_\alpha^l)\) is stable-asymptotic to the same source forecast after the added dates. Define the isolated defect after subtracting the \(l\) pure fixed-point logarithms by
\[
 \begin{split}
 D_{\alpha,l}(x)={}&
  \sum_{j<0}\big[\phi(F^j y_l)-\phi(F^j x)\big]\\
 &+\sum_{j=0}^{l-1}\big[\phi(F^j y_l)-\phi(\alpha)\big]\\
 &+\sum_{j\ge0}\big[\phi(F^{j+l}y_l)-\phi(F^j x)\big].
 \end{split}                                                     \tag{1}
\]
The two source tails converge absolutely, uniformly in \(l,x\): the paired points lie on the appropriate local unstable/stable leaf at their respective initial times; under backward/forward iteration the leaflet distances contract geometrically by the actual hyperbolicity, and the Hölder roof difference is bounded by the corresponding positive power. As \(l\to\infty\), \(y_l\to\Psi_\alpha(0,v)\) and \(F^l y_l\to\Psi_\alpha(u,0)\) uniformly on the fixed compact aperture. Every fixed summand in the two tails therefore converges uniformly by continuity of the finite iterates. Their uniform geometric majorants imply uniform convergence of the two tail series.

For the middle series use exact chart covariance:
\[
 F^j y_l=\Psi_\alpha(u\lambda_\alpha^{j-l},\,v\lambda_\alpha^{-j}),
 \quad 0\le j<l .
\]
Let \(f_\alpha(u,v)=\phi(\Psi_\alpha(u,v))-\phi(\alpha)\), which is Hölder of some fixed positive exponent \(\nu\) on the chart and vanishes at zero. For \(j<l/2\), replace its first argument by zero, with accumulated error \(O(l\lambda_\alpha^{-\nu l/2})\); for \(j\ge l/2\) replace its second argument by zero with the same bound. The two resulting finite sums converge uniformly to the two absolutely summable series of \(f_\alpha(0,v\lambda_\alpha^{-j})\), \(j\ge0\), and \(f_\alpha(u\lambda_\alpha^{-j},0)\), \(j\ge1\). Their tails are bounded by geometric series independently of \(x\). This proves \(D_{\alpha,l}\to D_{\alpha,\infty}\) uniformly in the aperture, in particular
\[
                   \sup_x|D_{\alpha,l+1}(x)-D_{\alpha,l}(x)|\to0 .    \tag{2}
\]
No differentiation of invariant foliations and no estimate of a derivative of the long-loop amplitude are needed.

## 2. Transfer to actual finite multi-insertion words

For the fixed-\(k\) insertion construction, the separated source collars have length at least a fixed positive fraction of \(d\). Use the same two-ended cone comparison already employed for the physical winding ribbons: on the inner collars and each inserted block the finite true target agrees with its isolated splice up to \(O(e^{-c_kd})\); elsewhere tracking differences from reference and the discarded isolated tails are exponentially small. Since \(\phi\) is Hölder, summing over at most \(m\) dates and diminishing \(c_k>0\) gives the finite log multiplier identity
\[
 \log\Lambda_{\gamma(S)}
 =\log\Lambda_\eta+\sum_{x\in S}\bigl(l_x\log\lambda_{\alpha(x)}
                   +D_{\alpha(x),l_x}(x)\bigr)+O_k(m e^{-c_k d}).
\]
Here \(\eta\) is the same literal one-copy source, \(S\) its fixed visit set, and \(l_x\) the assigned insertion lengths. Indeed each difference from source-reference \(\phi\)-sum on the two tails is included in (1), and outside the inner collars the discarded contributions are uniformly exponentially small. The entire fixed-point block's \(\phi\)-contribution is \(l_x\log\lambda_{\alpha(x)}\) plus the middle defect in (1), so no added date is double counted.

In allocations A and B of one visit set, only the \(p\)-date and the distinguished \(q\)-date have different durations, respectively one more and one less. Then (2) and the exponentially small errors give
\[
 \log\Lambda_{\gamma_A}-\log\Lambda_{\gamma_B}
           = \log\lambda_p-\log\lambda_q +o(1)
\]
uniformly over all actual eligible source/visit-set pairs. Both durations diverge. The full actual W6 ground modulus and transverse trace controls (TRACE1221 equations (2)–(3)) identify the squared magnitude with \(\Lambda_\gamma^{-1}\exp(O(m/N^2))\) up to relative \(O((.175)^m)\), so
\[
        |\beta_{\gamma_A}|/|\beta_{\gamma_B}|\longrightarrow a_*
\]
uniformly on the entire canonical band. This is stronger than the order-size comparisons needed for the separate sign sectors and uses the genuine fixed positive multiplier difference.

The physical phase comparison of the frozen fixed-\(k\) proof gives the phase ratio between A and B at the same visit set within \(O_k(N\lambda_p^{-r}+N\lambda_q^{-s})+o(1)\) of the negative unit phase, with the original protected half-circle relation. Choose \(b_k\) so large that these bounded critical-strip phase errors are far smaller than \(\delta_*\); this improves the earlier removed-run mass bound and leaves positive source/visit-set cardinalities. The uniform modulus ratio convergence then yields for all sufficiently large \(N\)
\[
 \left|\frac{\beta_{\gamma_A(\eta,S)}}{\beta_{\gamma_B(\eta,S)}}+a_*\right|
       \le\delta_*/20 .                                          \tag{3}
\]
This does not require quantitative onset at the tiny \(\delta_*\) scale, since it is a fixed positive number and all errors tending to zero are uniform.

## 3. Complete-bin Gram identity and sign

Fix the common geometric source \(\eta\) and a bin \(j\), with \(M_{\eta,j}\) visit sets. Write \(Z_{\eta,j}=\sum_{S\in j}(\beta_{\gamma_A(\eta,S)}+\beta_{\gamma_B(\eta,S)})\). By (3), each paired sum is \(\beta_{\gamma_B}(\delta_*+\varepsilon_S)\) with \(|\varepsilon_S|\le\delta_*/20\). Thus its absolute magnitude is at least \(19\delta_*|\beta_{\gamma_B}|/20\) and its relative phase is within \(1/10\) radians of \(\beta_{\gamma_B}\). The B-target phases in this bin lie in a fixed arc of width \(\pi/4+o(1)+O_k(N\lambda_q^{-s})\) around their common true source phase, by the frozen theorem's deterministic base ribbon bins. The critical error was chosen much smaller than \(\delta_*\), so all paired sums lie in a cone of opening less than \(\pi/2\). Taking real projections onto its center yields
\[
 |Z_{\eta,j}|^2\ge c_k\delta_*^2\rho_\eta N^{-k}M_{\eta,j}^2 .
\]
On the other hand the individual target magnitudes are uniformly bounded by \(C_k\sqrt{\rho_\eta}N^{-k/2}\).

All \(2M_{\eta,j}\) targets are distinct by the frozen theorem's intrinsic p/q run markers. The complete ordered off-diagonal sum over these targets is exactly
\[
 |Z_{\eta,j}|^2-\sum_{S\in j}
            (|\beta_{\gamma_A(\eta,S)}|^2+|\beta_{\gamma_B(\eta,S)}|^2).
\]
This identity combines both positive same-family sectors and the entire negative cross-family sector. Summing over the eight bins of this source gives lower bound
\[
 \rho_\eta N^{-k}
       \big[c_k\delta_*^2 M_\eta^2/8-C_kM_\eta\big],
\]
using \(\sum_j M_{\eta,j}^2\ge M_\eta^2/8\). Since every source has \(M_\eta\ge c'_k d^k\) and \(\delta_*>0\) is a fixed constant, eventually the second term is at most half the first. The upper bound \(C_k\rho_\eta N^{-k}M_\eta^2\) follows by the absolute pair sum. Sum over the actual geometric sources, whose total \(\rho_\eta\)-weight is comparable to \(1/d\), giving positive order \(N^{-k}d^{2k-1}\asymp N^{k-1}\) at every canonical clock before root multiplicities. Multiply by \(m^2/N^2\asymp1\) and sum over canonical weights to obtain the asserted positive order \(N^k\).

The outcome uses the genuine nonzero difference of the protected fixed-point linearizations despite their opposite exact leading signs. It is a selected **complete-bin family** identity, not a way to eliminate the remaining primitive pairs or to deduce a signed limit of the original full canonical statistic.
