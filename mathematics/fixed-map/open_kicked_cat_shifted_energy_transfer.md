# Shifted-window energy transfer in an open kicked-cat class

**Claim:** `BGS-TRACE-1113` (open-class extension of the energy-transfer theorem, not spectral universality).

Let \(h\) be any fixed real nonconstant trigonometric polynomial from the open coefficient neighborhood of the original symbol in [TRACE-1111](open_analytic_cat_observation_entropy_weyl_class.md), with Fourier support \(|k|\le9,|l|\le1\). Let \(A_{h,N}=\operatorname{Op}_N(h)\) and \(U_{h,N}=e^{iN\tau A_{h,N}}M_{S,N}\) with the same zero characteristic, fixed \(\tau=10^{-80}\), and all sufficiently large odd \(N\). Each fixed h has the stated smooth exponential area mixing and small logarithmic Egorov corridor. Constants here can depend on h. No spectral simplicity is assumed.

## Uniform exponent for analytic energy sublevels

Choose the integer direction \(v=(1,20)\). The integers \(k+20l\) are distinct across the support rectangle, since \(|k-k'|\le18\), and zero occurs only at \((k,l)=(0,0)\). Along every translated periodic line \(x+sv\), h is a real Laurent polynomial in \(z=e^{2\pi i s}\). Let d be its largest positive frequency; reality and nonconstancy give \(1\le d\le29\). The leading coefficient of \(z^d(h(x+sv)-u)\), a degree-2d polynomial, has absolute value equal to a fixed nonzero Fourier coefficient \(b_d\), independent of x and real u. For \(0<\rho\le1\), on the unit circle the polynomial's modulus equals \(|h(x+sv)-u|\); if this is at most \(\rho\), at least one of its 2d roots has distance at most \((\rho/|b_d|)^{1/(2d)}\) from z by factorization. The intersection of any disk of radius R with the unit circle has normalized arc length at most \(C\min(1,R)\), uniformly in the disk's center. A union bound over the roots, then averaging x and s using translation invariance of Haar area, gives
\[
  \sup_{u\in\mathbb R}\operatorname{vol}\{|h-u|\le\rho\}
          \le C_h\rho^{1/58}.
\]
This deliberately conservative common exponent is valid for any fixed nonconstant h in the rectangle, independently of critical values. For the original symbol the sharper exponent \(1/4\) was proved directly in [TRACE-1112](native_energy_transfer_shifted_windows_and_phase_plate_volume.md).

## General energy transfer, including degeneracies

Write \((a_i,\phi_i)\) and \((e^{i\theta_b},\psi_b)\) for any chosen orthonormal energy and Floquet eigensystems. Fix any consecutive integer window \(\mathcal I\) of length L and any real offset u. Then
\[
 \frac1{NL}\sum_{m\in\mathcal I}
 \sum_{|a_i-a_j-u|\le\delta}|\langle\phi_i,U_{h,N}^m\phi_j\rangle|^2
 \le C_h\left(\delta^{1/58}+\frac1{\min(L,c_h\log N)}\right),\quad 0<\delta\le1 .
\]
Indeed the proof of TRACE-1112, Sections 1 and 5, uses only the displayed uniform energy sublevel estimate, exponential correlations for fixed smooth regularity, and a logarithmic-time Egorov/product/trace estimate with a fixed polynomial cost in the shrinking bin scale. These inputs hold for every fixed h of the open class. More explicitly, choose the short-time bin scale \(\rho_d=\max(\delta,e^{-\epsilon |d|})\); smooth energy cutoffs functional calculus and mixing yield the positive diagonal-band transfer bound \(C_h(\delta^{1/58}+e^{-\epsilon'_h|d|}+N^{-\eta_h})\) for \(1\le |d|\le c_h\log N\). For the true width \(\delta\) form positive source and target cutoff families \(X_l=\chi_l(A_{h,N})\), \(Y_l=\chi_l(A_{h,N}-u)\). Their self-correlations are majorized by the diagonal-band transfer bound at a fixed multiple of \(\delta\), because the cutoffs have bounded overlap and supports of width \(O(\delta)\). A box average \(G_L\) of \(\operatorname{Ad}_{U_{h,N}}\) gives each family squared norm \(O_h(\delta^{1/58}+L^{-1})\) for \(L\le c_h\log N\). Its exact translated triangular cross-correlation is bounded by the product of these norms, and each summand is nonnegative. Centering in the target interval and partitioning longer windows proves the estimate. No long-time semiclassical approximation is used.

The same centered tensor-square proof of TRACE-1112 gives
\[
 \operatorname{Avg}_{m\in\mathcal I}
 |\operatorname{tr}_N(F_NU_{h,N}^{m}G_NU_{h,N}^{-m})|^2
 \le C_{h,f,g}/\min(L,c_h\log N)
\]
for fixed smooth real energy tests \(f,g\) and their centered operators. Hence the joint energy-transfer law converges to \((h_*\mathrm{area})^{\otimes2}\) in probability over any sequence of growing contiguous windows. The two marginals follow by unitarity and the trace calculus. At fixed N, letting \(\delta\) decrease to zero gives the exact energy-difference version of the first estimate. Grouping by spectral projections makes the transition law independent of the choices of bases at repeated energy levels.

For every choice of energy and Floquet eigenbases, positivity of the short Fejér kernel yields \(N^{-1}\sum_{b,j}|\langle\psi_b,\phi_j\rangle|^4\le C_h/\log N\). Grouping repeated Floquet phases only strengthens the Fejér diagonal bound. Ungrouped overlap entries can depend on the chosen bases, but the stated bound is uniform in those choices.

The grouped, basis-free assertion is stronger. Let \(P_E\) and \(Q_\lambda\) be the spectral projections of A and U, respectively, and use the ordinary Hilbert--Schmidt norm. Then
\[
 N^{-1}\sum_{E,\lambda}\|P_EQ_\lambda P_E\|_{\mathrm{HS}}^2\le C_h/\log N.
\]
In fact \(B_{0,0}(d)=N^{-1}\sum_E\|P_EU^dP_E\|_{\mathrm{HS}}^2\). Expanding in the positive matrices \(P_EQ_\lambda P_E\), each mixed trace is nonnegative, so the Fejér kernel bounds the sum of their squared norms by the short weighted average of \(B_{0,0}(d)\). This proves the claimed projection bound without basis choices, and the sum of squared entries in any refined basis is no larger.

The extension establishes energy transfer on an open family of deterministic hyperbolic maps and on all sufficiently large odd dimensions. It does not assert phase-plate local regularity or volume estimates without hypotheses on simple levels. It gives no isolated Pell clock, sparse progression, unweighted microscopic spacing, or full signed canonical limit. The reusable ingredient is the positive triangular transfer from a finite logarithmic mixing corridor and an energy sublevel estimate to every translated growing window, irrespective of how large its starting clock is.
