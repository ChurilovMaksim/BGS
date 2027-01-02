# Anisotropic uncertainty with an algebraically vanishing fast Poisson bracket

The nonseparable FUP e65e7037/35d555c1 assumes a uniform complementary slow pivot. We give an explicit positive-power regime when that pivot tends to zero as \(h^\kappa\), while the full mixed phase remains uniformly nondegenerate. A genuine small Poisson pairing is different from an identically zero pairing; no conclusion is obtained by declaring unmatched native tensor legs generically coupled. The theorem is uniform for a smooth \(h\)-dependent phase family and has a sharp necessary dual-scale obstruction already for a constant-in-space linear matrix family.

## 1. Assumptions and conclusion

Use arbitrary fixed dimension \(d\ge2\) and respective anisotropic sets on the two shores as in the asymmetric theorem, with \(0<\alpha_\pm<1\), \(0<\sigma_\pm\le1\). The smooth phases \(\Phi_h\) and compact amplitudes have uniform fixed-order derivative bounds on a fixed product region, the full mixed Hessian \(A_h=\partial_x\partial_y\Phi_h\) has smallest singular value bounded below, and its slow block \(B_h\) satisfies on the amplitude region
\[
  \|B_h^{-1}\|\le C h^{-\kappa},\qquad
  c h^\kappa\le|\det B_h|\le C h^\kappa,\qquad \kappa\ge0.
\tag{1}
\]
Equivalently the fast Poisson bracket is of order \(h^\kappa\) in the nondegenerate canonical chart; the norm bound is also implied by the determinant lower bound and uniformly bounded entries in fixed dimension. The phase may have genuine cross terms of order one.

Choose \(A_\pm<\sigma_\pm\), \(B_\pm^{\rm scale}=\alpha_\pm A_\pm\), and isotropic cell exponents \(\theta_\pm\), satisfying
\[
\begin{gathered}
  A_++A_->1+\kappa,\qquad
  \alpha_\pm A_\pm+\kappa<\theta_\pm<A_\pm,\qquad
  \theta_\pm+A_\mp<1,\\
  (d/2+1)(\theta_++\theta_-)+\min(\theta_+,\theta_-)>d/2+1 .
\end{gathered}
\tag{2}
\]
Then the same true smooth FIO restricted to the two porous shores has uniform norm \(O(h^\beta)\) for some \(\beta>0\). The explicit inequalities are sufficient, not claimed optimal for every vanishing pivot geometry. Whenever the asymmetric nonseparable uniform-pivot theorem has strictly feasible parameters, they remain feasible for every sufficiently small fixed \(\kappa>0\) by continuity (increase the original positive margins if needed). In particular this is a genuine open algebraic-vanishing regime, not just \(\kappa=0\).

## 2. A uniformly correct slanted-hole lemma even for diverging shears

The original shear \(x_1'=x_1,\ x_s'=x_s+t_hx_1\) now has \(\|t_h\|\le C h^{-\kappa}\). Work on the actual fast scales \(Ch^{A_\pm}\le l\le C'h^{\theta_\pm}\) in each block. Under (2),
\[
 \theta_\pm(1-\alpha_\pm)>\kappa,\qquad
 A_\pm-\kappa>\alpha_\pm A_\pm,\qquad
 \theta_\pm-\kappa>\alpha_\pm A_\pm .
\tag{3}
\]
The first follows from \(\theta_\pm>\alpha_\pm A_\pm+\kappa\) and \(A_\pm>\theta_\pm\). For a fast query in the new coordinates, its slanted preimage drifts in slow position by at most \(C h^{-\kappa} l\). Relative to the ample original slow hole thickness \(l^{\alpha_\pm}\), this is \(O(h^{\theta_\pm(1-\alpha_\pm)-\kappa})=o(1)\), uniformly on these scales. The original horizontal query at the midpoint height and central fixed-fraction subsegment therefore supplies a new fast-centered empty anisotropic box with uniform smaller constants, exactly by the inverse-rectangle containment argument of the symmetric theorem. No diverging shear is asserted to preserve global scale-one anisotropic porosity.

The smoothed support's original fast enlargement \(h^{A_\pm}\) produces additional slow enlargement only \(O(h^{A_\pm-\kappa})=o(h^{\alpha_\pm A_\pm})\); after shear the actual cell has slow extent \(O(h^{\theta_\pm-\kappa})=o(h^{\alpha_\pm A_\pm})\). Thus the projected fast support is uniformly porous at every scale \([C h^{A_\pm},c'h^{\theta_\pm}]\) by using the sheared holes at the slow midpoint and subtracting the original fast and slow thickenings. This is precisely the range required after fast rescaling. All original query scales remain above \(h^{\sigma_\pm}\) after constants because \(A_\pm<\sigma_\pm\).

## 3. Correct normalization through the small pivot and fixed-product cells

Freeze the mixed Hessian at each actual asymmetric cell pair and remove the separated pure terms. The Hilbert–Schmidt replacement and amplitude errors still have the same powers as 35d555c1; uniform original phase derivatives suffice, and positivity of the original mixed-phase power follows from (2). No differentiation of a diverging shear occurs in those original-coordinate bounds. The frozen bilinear phase has the exact slow Schur-complement decomposition, with slow shear slopes \(O(h^{-\kappa})\) by (1), and scalar fast coefficient \(s_h=\det A_h/\det B_h\) of magnitude comparable to \(h^{-\kappa}\). Apply the shear and projected fast support comparison in §2.

It is important that the original \((2\pi h)^{-d/2}\) normalization gives determinant factor \(|s_h\det B_h|^{-1/2}=|\det A_h|^{-1/2}\), uniformly bounded, when separating the correctly normalized unitary fast and slow Fourier factors. The large norm of the unnormalized slow block alone cannot be charged separately without the compensating fast factor. After rescaling fast cells by \(h^{\theta_\pm}\), effective fast parameter satisfies
\[
                     h'\asymp h^{1+\kappa-\theta_+-\theta_-}.
\]
It tends to zero by the crossed constraints in (2). Available porous exponents are
\[
 q_\pm^*=\frac{A_\pm-\theta_\pm}{1+\kappa-\theta_+-\theta_-}.
\]
They lie in \((0,1)\) by the crossed constraints, and sum to more than one by the first condition in (2). Choose fixed smaller exponents with sum greater than one; the exact relaxed-scale DJN Prop.2.10 applies to the two rescaled fast sets with fixed-factor ranges absorbed by the strict margins. Thus each cell pair has a uniform positive power gain.

Finally almost orthogonality is entirely in the original coordinates and uses the uniformly nondegenerate full mixed Hessian, not its slow block. On a fixed small product patch, for far input cells separation \(D h^{\theta_-}\), the original gradient difference in output variables is at least \(cD h^{\theta_-}\); mask derivatives cost \(h^{-A_+}\). The bound is \(C_Mh^{-d}(h^{1-\theta_--A_+}/D)^M\), and the reverse bound interchanges shores. The positive crossed powers in (2), overlap counts and uniform cell gain prove the result by Cotlar–Stein exactly as before. No constants growing with the number of cells are lost.

## 4. A necessary dual scale at a vanishing bracket

For every \(\kappa\ge0\), take the spatially constant bilinear matrix family
\[
 A_h=\begin{pmatrix}0&1\\1&h^\kappa\end{pmatrix}
                    \oplus I_{d-2}.
\]
It satisfies (1) with determinant magnitude one and \(|(A_h^{-T})_{11}|=h^\kappa\). Suppose \(\sigma_\pm\le1\) and \(\sigma_++\sigma_-\le1+\kappa\). Place porous input/output thin strips of fast half-widths \(\gamma h^{\sigma_-}\) and \(\gamma h^{\sigma_+}\), with fixed bounded slow boxes and sufficiently small fixed hole constants. Use the same normalized compact smooth product input as in the preceding sharp linear proofs. Its semiclassical Fourier momentum has scale \(h^{1-\sigma_-}\) in the fast coordinate, \(h\) in the slow ones, and fixed positive mass on every sufficiently small corresponding rescaled rectangle. Since \(x=A_h^{-T}\xi\), fast output magnitude there is \(O(h^{1-\sigma_-+\kappa}+h)\). This fits the output fast width by precisely the two displayed scale restrictions, shrinking the fixed rectangle at equality; slow output lies in the fixed box with positive mass. With fixed amplitude one on those supports, the projected operator norm does not tend to zero. Consequently any universal positive-power result for a bracket of order \(h^\kappa\) in this class must at least overcome the dual-scale threshold \(1+\kappa\) when the individual resolutions do not exceed one. The sufficient conditions (2) also ensure the diverging-shear projection and original smooth-phase cell errors; they are not asserted equivalent solely to the necessary scale inequality.

For actual BGS product charts with exactly zero fast bracket no finite \(\kappa\) applies. For new mixed charts whose bracket is demonstrably small but nonzero this provides an explicit regime without replacing the actual phase by a separable one on macroscopic supports. It remains an operator theorem, not an actual cold trace or universality claim.
