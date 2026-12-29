# Audited mixed-moment refinement of the complete finite native raw upper

The preceding [occupied-comb upper](native_finite_raw_occupied_upper_through32.md) has been replayed from its sealed source with both rational and independent directed Arb implementations, including the optimized interpreter runs. The upper at the largest of the three isolated levels is valid. Its one-sided reasoning is essential: for the real sample kernel with nonnegative weights, \(K_N(y)-K_N(0)\le0\) and \(K_N'(0)=0\) at an equal bare center, with no restriction on the lifted difference. Such pairs contribute nonpositively to the signed Taylor remainder, so dropping them is valid for an **upper**. It is not valid for an absolute remainder or a lower. The exact controls include an all-equal bare center split into two opposite phases using a positive odd-clock weight: the signed difference is strictly negative although every initial derivative is zero. The control is an elementary test of the inference, not a model of the native map.

With the same map, \(\tau=10^{-80}\), \(N=41^n\), \(n=30,31,32\), complete unmarked statistic and original squared tent, we can further tighten the upper, leaving the earlier all-layer native lower unchanged:
\[
\begin{array}{c|cc}
n&V_N\ \mathrm{lower}&V_N\ \mathrm{upper}\\\hline
30&21.740141044801&21.740141044832\\
31&21.740140428751&21.740142454080\\
32&21.714780514765&21.864331842276
\end{array}
\]
The complete finite interval at n=32 is now about 0.1496 wide. This is only a finite strengthening of TRACE1013 and its existing full raw proof. There is no new asymptotic, n=33, primitive inverse, or Lean claim. All existing lower consequences of TRACE1013 and TRACE1017 remain intact.

## 1. Extend the bounded-displacement row regime without extending the gauge

Use the exact unchanged transport budgets \(u,v_2,Y\), the kernel and occupancy parameters \(\rho=41/5\), \(B=8n+1\), and the majorants \(R_r(c)\) of the preceding occupied-comb upper. Those majorants used the atom-smooth inverse-square constants \(\widetilde B_r^{\mathrm{loc}},\widetilde B_r^{\mathrm{glob}}\) for distances at least \(3\lambda_0/4\), where \(\lambda_0=51.5<\lambda<52\). Let \(R_r^{\mathrm{old}}(c)\) be the identical occupancy majorant, substituting the original full variation inverse-square constants of the [first complete raw proof](native_finite_raw_two_sided_through32.md), \((514,770,1155)\) locally and \((1265,1897,2845)\) globally. Those old envelopes have no positive lower cutoff other than nonzero circular distance; all local arguments below stay below \(10^4\). Thus they also hold when \(c=1/2\) and the displacement is as large as \(\lambda/2\), even though the improved atom-smooth coefficient with fixed cutoff was not asserted there.

Keep equal-bare-center pairs out of the one-sided upper row remainder, exactly as previously justified. For the remaining row, put \(D_1=R_1(0)\), \(H=5/2\). The quadratic cap for \(h\le3\) is unchanged, \(R_2(3/\lambda_0)h^2/2\). The following four positive coefficients bound the signed upper remainder divided by \(h\) throughout the stated regimes:
\[
\begin{array}{c|l}
0<h\le H &R_1(H/\lambda_0)+D_1\\
H\le h\le\lambda/4 & (R_0(1/4)+R_0(0))/H+D_1\\
\lambda/4\le h\le\lambda/2 & 4(R_0^{\rm old}(1/2)+R_0(0))/\lambda_0+D_1\\
h\ge\lambda/2 &
 A_0[2\rho+2(2\rho+B-8)]/\lambda_0
 +2(F+R_0(0))/\lambda_0+D_1
\end{array}
\]
Here \(A_0=2.667\), \(F=\widetilde B_0^{\mathrm{glob}}(4\rho+2B)/\lambda_0^2\). The first uses integrated derivatives, the two middle regimes use endpoint magnitudes, and all add the initial derivative row. The third uses the old envelope for the possibly closer new endpoint but the improved envelope at the original endpoint. The fourth is exactly the preceding large-displacement estimate with its threshold increased to \(\lambda/2\): nearby off-center label mass is at most \(2\rho h/\lambda+2\rho+B-8\), new values cost at most \(A_0\) there, and the distant positive contribution is bounded by \(F\) using the shifted-ray discrepancy. Dividing by \(h\ge\lambda/2\) gives the displayed coefficient. All circular distances are controlled by the metric triangle inequality even for wrapped paths; the full-circle near case is valid as before.

The exact rational and independent Arb guards give quadratic and linear row constants
\[
 (a_n,b_n)=(41,95),\ (43,98),\ (44,102)
\]
for n=30,31,32, respectively. One checks \(b_n/a_n<3\) in each case. Therefore the global occupied, multiplicity-included signed upper row is \(\phi_n(h)=\min(a_n h^2,b_n h)\), with no underestimated intermediate region. In particular this extends an analytic *row* regime, not the previously proved finite physical gauge regime or the set of dimensions. The sample-height and original and improved inverse-square constants have fresh exact guards in the replay.

## 2. Exact mixed L1/L2 allocation instead of a worst Lipschitz bound

Let \(s,t\ge0\), \(a,b>0\), \(1<q\le2\), and set \(C=2b\), \(D=4a\), \(z_0=C/D\). The following elementary bound is useful when one displacement is controlled in L1 and the other in L2:
\[
 \min(4a(s+t)^2,2b(s+t))\le2bq\,s+\frac{a q^2}{q-1}\,t^2. \tag{1}
\]
To prove it, subtract \(Cq s\) and write \(z=s+t\ge t\). For \(z\ge z_0\) the result is affine decreasing as a function of \(z\); for \(t\le z\le z_0\) it is convex quadratic, so its maximum occurs at an endpoint. If \(t\ge z_0\), the maximum is \(Ct\le Dt^2\). Otherwise the candidates are \(Dt^2\) and \(Cq t-C(q-1)z_0\). Put \(L=Dq^2/[4(q-1)]\ge D\). The quadratic \(Lt^2-Cq t+C(q-1)z_0\) has exactly zero discriminant and positive leading coefficient, hence is nonnegative. This proves (1) including its crossover and arbitrary large displacements. Equality is attained at \(t=2(q-1)z_0/q\), \(s=z_0-t\), for each \(1<q\le2\), so the static coefficient cannot be improved given this exact dynamic coefficient solely from the scalar mixed inequality.

Apply (1) on the charged endpoint of larger \(|x_a|\), using \(h=2|u_a+v_a|\le2(|u_a|+|v_a|)\), and choose the rational \(q_n=119/100,59/50,29/25\) for n=30,31,32. Monotonicity of the majorant, and restoring both ordered orientations with the factor \(1/N\), give the refined upper remainder
\[
 \mathcal R\le2\left[2b_nq_n,u+
             \frac{a_n q_n^2}{q_n-1}v_2\right].
\]
As before, the row already includes bare multiplicities. At n=32, the two coefficients in the bracket are \(5916/25\) for the L1 part and \(9251/25\) for the L2-square part. This allocation is significantly less costly than the prior worst-case Lipschitz linear bound on the same L1 budget. No pointwise bound on an individual shift is assumed. Equal-bare-center deletion is still used only for the one-sided upper.

## 3. Exact signed cancellation of complete longest bare clocks in the dynamic linear term

The complete derivative row in the *linear* dynamic term is signed:
\[
 \mathcal L_u=2N^{-1}\sum_a u_a\sum_b K_N'(N(\bar\theta_a-\bar\theta_b)).
\]
Each of the eight longest bare clocks supplies exactly one of every tooth. Their combined derivative row vanishes, because \(T\) is odd, \(K_N'\) is odd and periodic, and the relative differences consist of zero and the paired \(\pm j\lambda\). This exact cancellation must be distinguished from the absolute derivative row in the remainder bounds, where these labels cannot be removed. The residual bare comb has density \(\rho'=\rho-8=1/5\) and discrepancy \(B'=B-8\): remove the eight longest clock components from the elementary sum of clock interval counts. Its symmetric off-center partial count is at most \(2\rho' k+B'\), since the center multiplicity is now only known to be nonnegative. Each residual suffix has discrepancy \(B'\). The same Abel summation with these constants gives \(D_1'\), namely the formula for \(R_1(0)\) but with density \(\rho'\), symmetric correction \(B'\) and twice-suffix correction \(2B'\). Hence the exact dynamic linear upper is \(2D_1'u\). The static term retains the unchanged primitive Weyl cancellation and previous complete sums:
\[
 |\mathcal L|\le2[D_1'u+SY+1.151N\tau S_{\not5}].
\]
Adding the refined one-sided remainder and this linear bound to the exact complete bare energy proves the displayed upper endpoints. The previous rational and Arb upper implementations are also freshly replayed in both modes; the new independent implementations agree byte-for-byte on all row guards and complete upper endpoints. The [reproducible package](../../record/audits/editorial_review_cycle40_20261229/native_raw_mixed_upper/README.md) binds all predecessor archive manifests and exact members, verifies the earlier rational/Arb outputs anew, and contains exact hostile controls for the signed equal-center logic, all-pair normalization, ordered orientation factors, arbitrary integer lifts, mixed inequality with equality, and residual clock cancellation. The positive lower endpoints quoted at the beginning are exactly those already proved via the all-layer native trace comparison, not deduced from any one-sided upper argument.
