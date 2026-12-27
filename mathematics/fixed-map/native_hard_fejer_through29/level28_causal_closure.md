# True chronology at levels 28 and 29

**BGS-TRACE-1002.** At literal fixed coupling, with the original sensor \(F\), exact hard cut \(E\), native mixed stencil \(X\), clock \(T=5N/41\), horizon \(h=8T\), and analytic chronological inverse \(G\) of TRACE-995/1001, the normalized signed projected response is below \(-0.07\) at \(N=41^{28}\) and below \(-0.122\) at \(N=41^{29}\). The statements hold for frozen and phase-adapted chronology, either inverse convention, and after deleting all or any subset of the exact \(W=1\) eigenquartets. Neither result fixes the true sign at level 30 or of the unprojected sum.

The [level-28 terminal proof](level28_short_bins_and_terminal.md) and [physical power comparison](level28_physical_power_comparison.md) provide the inputs below; the [level-29 proof](level29_chronological_proof.md) establishes its different, sharper cluster-square and row estimates. The four accompanying exact replays reproduce the terminal, power, and true inverse bounds individually.

## Unchanged true response

Write \(C(z)=Q(I-zW)^{-1}Q\) on the positional complement of the two invariant lines, \(G=C^{-1}\), and \(G_0\) for the corresponding bare inverse. For terminal eigenquartet \(\psi_a\) with \(W\)-phase \(\theta_a\), define \(f_a=F\psi_a\) and \(x_a=\langle\psi_a,X\psi_a\rangle\). Use
\[
 R(G,\vartheta)=\sum_{j=0}^{h-1}(1-j/h)e^{-ij\vartheta}G_j,\qquad
 Y=h\operatorname{Re}\sum_{\psi_a\in E'}x_a\langle f_a,R(G,\vartheta_a)f_a\rangle
\]
where \(E'\subset E\) may delete any exact stationary subset and \(\vartheta_a=0\) or \(\theta_a\). The bare inverse reduces \(F\) and equals \((1-z^T)I_F\) there. Thus the already verified physical terminal with bare inverse gives at level 28 the puncture-safe upper bound \(-.1197N^2\) for both phase conventions.

## Level 28 inverse bound

Put \(U^m-M^m=L_m+R_m\), \(t=|m|/T\), \(A_m=7\cdot10^9+6\cdot10^9t\), and
\[
 \|U^m-M^m\|_2,\ \|L_m\|_2\le A_m,\quad
 \|R_m\|_2\le3.3\cdot10^7(1+t)+40(1+t)^2,\quad
 \|L_m\|_{\mathrm{entry},4}^2\le10^{-24}(1+t)^2\sqrt{g_m}.
\]
All Schatten norms are unnormalized. For \(K_m=\||U^m-M^m|^{\circ2}\|_1\) use
\[
 K_m\le\sqrt N\|L_m\|_{\mathrm{entry},4}^2+2\|L_m\|_2\|R_m\|_2+\|R_m\|_2^2.
\]
Only the linear-square term uses rank times Hilbert--Schmidt; the other terms use the entrywise absolute mass. The direct transition difference has nuclear norm \(\le2\sqrt{g_m}A_m+K_m\), while the bare transition has nuclear norm \(g_m\). Expand the two direct tensor squares; use \(K_m\le A_m^2\) only in the term linear in \(g_m K_m\). The two crossed blocks have total bound \(8\sqrt N A_m\) by the rank-one row-vector telescoping argument of TRACE-1001. Thus
\[
 \|\Delta C_m\|_1\le 8g_m^{3/2} A_m+8\sqrt N A_m+20g_m A_m^2+4K_m^2 .
\]
On every \(T\)-clock block, the exact period moment bounds are \(\overline{g_m}\le225\), \(\overline{\sqrt{g_m}}<3\), and \(\overline{g_m^{3/2}}<10\sqrt N\). Thus with monotone envelope \(A_{\mathrm{end}}\) at each block endpoint the averaged first two terms are \(\le88\sqrt N A_{\mathrm{end}}\); this is a block-averaged estimate, not the pointwise bound. This is the envelope used by the maintained exact verifier. For \(\rho=e^{-2/h}\) use damping \((4/5)^j\) in block \(j\) and monotone upper functions at \(t=j+1\). Their geometric moments are exact rational finite differences. Hence
\[
 B_{\rm rad}:=\sum_{m\ge1}\rho^m\|\Delta C_m\|_1,\qquad B_{\rm rad}/(TN)<9.04\cdot10^{-5}.
\]
Accretivity gives \(\|G\|,\|G_0\|\le2\) and \(\|G-G_0\|_1\le4B_{\rm rad}\) on this radius.

For \(P=P_T(W)\), \(E_0=P_T(W_0)\), put \(B_P=\|(P-E_0)F\|_2\). The three actual and mixed double-time terms have the same \(M^{j-k}\) bare power. Conjugation by bare powers phases the linear homogeneous multipliers without changing their band norms or entry estimate. For a shifted diagonal its linear part has squared norm at most \(\sqrt N\|L\|_{\mathrm{entry},4}^2\); the remaining squared norm is bounded by the physical Hilbert--Schmidt error. The fourth term in its two-arm comparison is bounded by \(8(N\cdot225\ell^2+R^4)\), where \(\ell=10^{-24}(1+t)^2\), \(R=3.3\cdot10^7(1+t)+40(1+t)^2\), with \(t\le1\); the lower degrees use the same period moments. This gives \(B_P^2/N<5\cdot10^{-10}\).

For the common-angle inverse difference first replace \(E'\) by \(E'P^*P\), keeping the actual hard support. The exact already-integrated Fejér inverse difference has operator norm at most 4; hence this costs at most \(16h B_H\), where \(B_H/N<.000638\) is the hard-versus-polynomial bound, without a radial kernel multiplier. After replacement the positive covariance is at most \(2F/T+2F(P-E_0)^*(P-E_0)F\). Use this common covariance at every radial point and the inequality \(|\langle f,Jf\rangle|\le\langle f,(|J|+|J^*|)f\rangle/2\). The shifted radial Fejér envelope \(K_{\rm abs}<12\) follows from the peak and second-difference bounds for \((1-|x|)e^{2|x|}\) on its compact support and shifts \(|T\theta|\le .51\). The normalized correction is at most
\[
 N^{-2}\{16h B_H+4h K_{\rm abs}(8B_{\rm rad}/T+8B_P^2)\}<.043798 .
\]
It restores the true inverse, so the puncture-safe terminal bound gives \(Y/N^2<-.0759<-.07\). The same majorants work for all allowed subsets and either inverse convention.

## Level 29

The linked proof replaces the rare-shell occupancy by the actual cluster square, exploits weighted Weyl row bounds in the quadratic nuclear cross term, and uses the shifted radial Fejér bound at \(e^{-5/h}\). It independently establishes its shadow and true inverse together, with exact worst upper bound below \(-.1228155794\). It does not extrapolate a finite bound from level 28.
