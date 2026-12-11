# Two different phase-randomization scales in the shrinking-kick family

**BGS-TRACE-560 (scoped).**

This is a **separate changing-coupling** consequence of the [native four-sheet proof](physical_native_four_sheet_coordinate_law.md). Here \(t=t_N\to0\) is real; it is not the fixed prescribed \(\tau\). Use all odd dimensions (along subsequences where the indicated scalar limits and, if needed, \(N\bmod8\) are fixed). Write
\[
 S_r^0=Q(x,y)+(x-3y)r/4-3r^2/8,\quad
 F_r=[t]S_r,\quad H_r=[t^2]S_r,\qquad
 A_H=\sum_{r=0}^3(-1)^r H_r.
\]
\(F_r,H_r\) are exactly (5) of the native proof at \(y+r\). At base \((j,k)\), put \(h=j-3k\bmod4,\ m=N\bmod8\) and \(\zeta_r(h,m)=e(hr/4-3mr^2/8)\). In the empirical limit \(h\) is uniform mod 4, independent of the continuous base. Fixed coordinate neighbors use the same phase vector times their **bare** gradient phases \(e(aS^0_{r,x}+bS^0_{r,y})\) and the amplitudes \(1/2\), since \(t_N\to0\). The common scalar \(e(3N/8)\) is irrelevant in the following circular laws.

1. If \(Nt_N\to a\in\mathbb R\), the four phases conditional on \((x,y,h)\) are
\[
              \xi\big(\zeta_r(h,m)e(aF_r(x,y))\big)_{r=0}^3,\quad
                   \xi\text{ uniform on the unit circle}.
\]
In particular at \(a=0\) the entry intensity is exactly one in the limiting law by the actual four-sheet Gauss sum.
2. If \(N|t_N|\to\infty\) and \(Nt_N^2\to b\in[0,\infty)\), then conditional on \((x,y,h)\) the phases have Haar probability on the three-torus coset
\[
 \prod_{r=0}^3 z_r^{(-1)^r}
          = e(-h/2+9m/4+bA_H(x,y)).                                   \tag{1}
\]
3. If \(Nt_N^2\to\infty\), the phases are full Haar on four circles, independent of the base and of \(h\). This last statement does not require \(Nt_N^3\to0\).

**Proof.** The one-step WKB bounds are uniform on the local real time interval by the [direct finite difference construction](four_branch_parametrix.md); thus (4) of the native proof and its neighbor Taylor expansion remain valid. Condition on \(j,k\bmod4\); ignoring \(O(1)\) boundary grid lines changes nothing. A nonzero sum of integer phase coefficients has fixed nonzero bare Hessian: the other smooth terms and their derivatives converge to zero before multiplication by \(N\). The gradient cutoff argument for the sampled \(N\)-phase still applies, now staying away from gradient aliases in \((1/4)\mathbb Z^2\) on the spacing-\(4/N\) subgrid. Such a character vanishes, proving uniformity of the common angular direction. When \(\sum n_r=0\) the bare character has a fixed value there, namely \(\prod\zeta_r(h,m)^{n_r}\). In the first regime the remaining factor tends uniformly to \(e(a\sum n_rF_r)\).

In the other two regimes, if \(P_n(i)\ne0\) the analytic function \(\sum n_rF_r\) is nonconstant by the first nonzero Fourier witness. The *entire* remaining phase divided by \(t_N\) converges smoothly to it. Its sampled average at frequency \(Nt_N\) tends to zero: replace the sum by the integral with error \(O_n(|t_N|+1/N)\) for smooth compact base tests since its derivative before multiplying by \(N\) is \(O_n(|t_N|)\). Off an arbitrarily small neighborhood of the limiting critical set, integration by parts is uniform because the rescaled phases converge in \(C^2\). This argument does not Taylor-truncate high oscillations. Finally if \(P_n(i)=P_n(1)=0\), \(n=a'(1,-1,1,-1)\) and its entire first-order correction vanishes identically; the residual divided by \(t_N^2\) converges in \(C^2\) to \(a' A_H\). This is nonconstant when \(a'\ne0\) by the second-order Fourier witness. Finite \(Nt_N^2\) gives exactly (1), since \(\sum(-1)^r r=-2\) and \(\sum(-1)^r r^2=-6\); diverging \(Nt_N^2\) makes that character vanish by the same integral argument with Riemann error \(O_n(t_N^2+1/N)\). Fourier uniqueness and conditioning only on \(h\) prove the three regimes.

**A scalar order distinguishing the last two regimes.** Let \(Z=\frac12\sum z_r\). When \(N|t_N|\to\infty\), its first three intensity moments (\(|Z|^{2k},\ k\le3\)) coincide in the intermediate and full-Haar laws, including \(7/4\) for the second intensity moment. Indeed a surviving unmatched monomial must have four-charge imbalance \(a'(1,-1,1,-1)\); averaging uniform \(h\) kills odd \(a'\), and \(|a'|\ge2\) needs at least four positive factors. In the full limit the next moment is
\[
 \mathbb E|Z|^8=4^{-4}\sum_{a_0+\cdots+a_3=4}\binom4{a_0,a_1,a_2,a_3}^2
             =679/64 .
\]
In the intermediate regime there are exactly two extra order-eight terms, \(a'=\pm2\). Their coefficients are \(6^2/4^4\) each; the doubled bare parity equals \(-1\) on every odd grid. Consequently
\[
 \mathbb E|Z|^8=679/64-\frac9{32}\Re\int_{\mathbb T^2} e(2b A_H(x,y))\,dx\,dy.
\]
In particular the value is \(661/64\) at \(b=0\), while it tends to \(679/64\) as \(b\to\infty\) by the genuine nonconstant second-order action. These observables distinguish two onset scales, not two ensembles of the physical fixed unitary. Intermediate models make no claim about microscopic Floquet eigenphases.
