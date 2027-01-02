# The sharp dual-resolution and Poisson-bracket criterion for asymmetric nonseparable anisotropic FUP

Extend the final symmetric nonseparable theorem e65e7037 to two different primary resolution exponents. The output and input sets have anisotropic line holes of rates \(0<\alpha_+,\alpha_-<1\), respectively, at scales from \(h^{\sigma_+}\), \(h^{\sigma_-}\) to one, with arbitrary fixed positive \(\sigma_\pm\). Assume the same genuine full mixed-Hessian and complementary slow-block lower bounds on a fixed smooth nonseparable phase, in any fixed dimension \(d\ge2\).

If \(\sigma_++\sigma_->1\), the operator has a uniform positive power gain. If either \(\sigma_\pm>1\), no slow-block hypothesis is required by d03ab95a. For constant invertible bilinear mixed matrices, when both resolution exponents are at most one, the combination \(\sigma_++\sigma_->1\) and a nonzero fast Poisson bracket is sharp for a universal positive power on this anisotropically porous class. As before the necessity is for sufficiently small fixed porosity constants and appropriate adversarial sets, not for every particular native stratum.

## 1. Choice of genuinely asymmetric scales

Suppose first \(0<\sigma_\pm\le1\) and their sum exceeds one. Pick \(a_+,a_-\in(0,1)\) with \(a_++a_-=1\) and \(a_\pm<\sigma_\pm\), possible by the strict sum condition. Choose a sufficiently small common \(\varepsilon>0\), set \(A_\pm=a_\pm+\varepsilon\), \(B_\pm=\alpha_\pm A_\pm\), and \(\theta_\pm=a_\pm-2\varepsilon\). Decrease \(\varepsilon\) so
\[
 0<B_\pm<\theta_\pm<A_\pm<\sigma_\pm,\quad
 A_++A_->1,\quad \theta_++\theta_-<1,\quad
 \theta_\pm+A_\mp<1.
\tag{1}
\]
This is feasible since \(\alpha_\pm<1\). Also require
\[
 (d/2+1)(\theta_++\theta_-)+\min(\theta_+,\theta_-)>d/2+1 .
\tag{2}
\]
At \(\varepsilon=0\) the left exceeds the right by \(\min(a_+,a_-)>0\), so the strict inequality persists for small positive \(\varepsilon\). It implies the weaker amplitude condition \((d/2)(\theta_++\theta_-)+\min\theta>d/2\).

Use thickened porous masks on the respective shore scales \(h^{A_\pm}\) fast and \(h^{B_\pm}\) slow, and isotropic cells of widths \(h^{\theta_\pm}\) on their own shores. All derivatives there cost at most \(h^{-A_\pm}\). The slow shear lemma of e65e7037 applies separately to the two \(\alpha_\pm<1\) and yields projected fast porosity in each sheared cell at scales \([C h^{A_\pm},1]\) since \(\theta_\pm>B_\pm\).

## 2. Coupled local mixed error and crossed almost orthogonality

Freeze the full mixed Hessian in each asymmetric cell pair. Subtract the separated pure terms. The mixed Taylor remainder is bounded by
\[
 C h^{\theta_++\theta_-+\min(\theta_+,\theta_-)}
\]
by integrating the mixed derivative difference over both cell segments. The kernel normalization \(h^{-d/2}\), square root of the cell-pair volume \(O(h^{d(\theta_++\theta_-)/2})\), and phase loss \(1/h\) yield a Hilbert–Schmidt power
\[
 (d/2+1)(\theta_++\theta_-)+\min(\theta_+,\theta_-)-d/2-1>0.
\]
Freezing the amplitude similarly costs a positive power by the weaker condition in §1. Apply the same volume-preserving slow-coordinate Schur-complement shears to the frozen bilinear phase. Each formal product projection remains porous as above, and the slow Fourier factor is bounded. The fast effective parameter after separately rescaling the two primary cells is \(h'=h^{1-\theta_+-\theta_-}/|s_*|\) up to a uniformly bounded nonzero Schur-complement factor. The available porosity exponents
\[
 q_\pm^*=\frac{A_\pm-\theta_\pm}{1-\theta_+-\theta_-}
\]
are positive and sum to more than one, and are strictly less than one by the crossed inequalities in (1). Choose \(q_\pm<q_\pm^*\) with sum greater than one. The true relaxed-scale DJN Prop.2.10 yields the uniform power gain on the fast factor. Hence all local cell pairs have small norm, including the two frozen-replacement errors.

For almost orthogonality keep the original smooth nonseparable phase and patch its full mixed Hessian near fixed invertible matrices as in e65e7037. Far input-cell distance \(D\) gives actual gradient of the difference in the output variables at least \(cD h^{\theta_-}\). Mask derivatives in output variables cost \(h^{-A_+}\), and repeated integrations by parts yield arbitrary-order \(C_Mh^{-d}(h^{1-\theta_--A_+}/D)^M\). The opposite product exchanges the two indices and exponents. Both crossed powers are strictly positive. Disjoint common-shore cells give zero, and near index pairs use the already small local norms. Cotlar–Stein sums on the fixed lattice prove the positive norm gain, just as in the final symmetric nonseparable source. Thus both shore resolutions may straddle the half power; a separate separability assumption is unnecessary.

## 3. Sharpness in the constant linear model

Fix \(0<\sigma_\pm\le1\) and constant invertible \(A\). Use thin fast strips of respective half-widths \(\gamma h^{\sigma_\pm}\) and fixed bounded slow boxes, as in the prior counterexample. These sets satisfy the stated anisotropic hole conditions for sufficiently small fixed porosity parameters regardless of the two \(\alpha_\pm<1\). Choose normalized input \(h^{-\sigma_-/2}g(y_1/h^{\sigma_-})q(y_s)\), with smooth compact factors having nonzero Fourier transform near zero. In rescaled momentum \((h^{\sigma_--1}\xi_1,\xi_s/h)\), its Fourier density is fixed with positive mass on a sufficiently small fixed neighborhood of zero. The output coordinate is \(x=A^{-T}\xi\).

If \(\sigma_++\sigma_-\le1\), the fast output \(x_1\) on this fixed small rescaled momentum box is \(O(h^{1-\sigma_-})+O(h)\), hence at most the allowed fast width by choosing the fixed box sufficiently small at equality. Slow outputs are \(O(h^{1-\sigma_-})+O(h)\) and lie in the bounded slow box (at \(\sigma_-=1\) use the fixed small restriction, likewise). Hence a fixed positive mass persists for any invertible constant \(A\), even with nonsingular pivot. If instead the slow block is singular, then \((A^{-T})_{11}=0\) and the fast output scale is only \(O(h)\); it fits for every \(\sigma_+\le1\), including equality after the same fixed small restriction. The slow coordinates again lie in the fixed box. Both adverse cases preclude any universal positive power. This proves sharpness of the sum-and-pairing criterion in the claimed class, with the separate over-Planck regime already handled by d03ab95a.

The theorem advances the maintained asymmetric separable FUP (TRACE1433) under \(\alpha_\pm<1\) but not its \(\alpha>1\) one-shore narrow slow-hole regime, where slow shearing can fail. The actual native rate labels still require the appropriate pair, transversality and stopped support; in a tensor chart incompatible labels still have zero bracket. No full cold BGS consequence follows without those hypotheses.
