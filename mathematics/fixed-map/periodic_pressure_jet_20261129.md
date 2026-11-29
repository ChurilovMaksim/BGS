# Periodic multiplier jets and an arithmetic first-return criterion

This note separates a **classical pressure calculation** from the
**quantum trace input** needed for an application. It does not promote
a log-time formula to the Heisenberg scale.

Let \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\),
\(\lambda=3+2\sqrt2\), \(h_0=\log\lambda\), and let \(G_\kappa\) be
a real-analytic one-parameter family of area-preserving torus maps near
\(S\), with \(G_0=S\). Assume the lift \(G_\kappa(x)=Sx+R_\kappa(x)\)
is jointly analytic on a fixed neighborhood of the real torus.
Let \(p_\kappa=P_{G_\kappa}(-\tfrac12\log J^u_{G_\kappa})\).

If \(m\) is the first positive Taylor order at which any continued
periodic unstable log multiplier changes, then
\[
 h_0/2-p_\kappa=\frac{\sigma_m^2}{8}\kappa^{2m}
                  +O(\kappa^{2m+1}),\qquad \sigma_m^2>0.
\]
The variance is that of the order-\(m\) Hölder multiplier potential
on the unperturbed cat map with respect to Haar measure. Adding a
coboundary to that potential does not change the variance.

## Proof

Work on \(C^\alpha\), \(0<\alpha<1\), in an eigenbasis norm. The lifted
conjugacy \(H_\kappa=x+u_\kappa(x)\) solves
\(u_\kappa\circ S-Su_\kappa=R_\kappa(x+u_\kappa(x))\).
The linear operator on the left is invertible by the two geometric
Green series, since composition by \(S^{\pm j}\) grows in the Hölder
norm by at most \(\lambda^{\alpha j}\) whereas the stable and inverse
unstable geometric rates are \(\lambda^{-j}\). Analytic substitution
is valid on a small complex Hölder ball by uniform Cauchy derivative
bounds and the Hölder product inequality. The implicit function
theorem yields analytic dependence of \(u_\kappa\). On the real
interval the small solution agrees with the structural conjugacy.

The unstable slope for \(DG_\kappa(H_\kappa x)\) in the same basis is
analytic by a second implicit function theorem: the linearization
of its backward graph transform is \(\lambda^{-2}C_{S^{-1}}\).
The unstable graph vector normalized by its first coordinate gives a
multiplier near \(\lambda\). Its logarithm minus \(h_0\) is an analytic
\(C^\alpha\) potential \(\psi_\kappa\); changing to the Euclidean
normalization only adds a coboundary. Its sums over periodic orbits
are exactly the corresponding log-multiplier shifts.

By the Livšic theorem the jets of order less than \(m\) are Hölder
coboundaries; use their finite sum to replace \(\psi_\kappa\) by
\(\chi_\kappa=\kappa^m f_m+O(\kappa^{m+1})\) in pressure. These
are the standard Hölder Livšic and equilibrium-pressure facts for
mixing Anosov systems. Haar is the maximal-entropy measure of \(S\),
and pressure of the negative full unstable Jacobian is zero by
the entropy inequality and the entropy formula for invariant area.
Consequently, for \(s=1,1/2\), the second-order expansion of pressure
on \(S\) gives
\[
 P_{G_\kappa}(-s\log J^u)=
 (1-s)h_0-s\int\chi_\kappa+
 \frac{s^2}{2}\kappa^{2m}\sigma_m^2+O(\kappa^{2m+1}).
\]
Use \(s=1\) to eliminate \(\int\chi_\kappa\) and in particular see
that \(f_m\) is centered; then use \(s=1/2\) for the claimed
coefficient. The pressure variance vanishes exactly when the centered
potential is a coboundary. A nonzero periodic jet rules this out.
If every periodic average agrees to all Taylor orders, the common
analytic neighborhood gives zero periodic differences at each small
parameter; Livšic then gives \(p_\kappa=h_0/2\). No quantum equivalence
follows from this classical fact alone.

For a Hamiltonian kick \(G_\kappa=S\circ\Phi_g^\kappa\) with
\(X_g=(\partial_p g,-\partial_q g)\), the order-one coefficient is
\[
 b_g=\frac{g_{pp}-2g_{qq}}{2\sqrt2}.
\]
Indeed the left unstable covector is \((1/(2\sqrt2),1/2)\), and
the normalized right vector is \((\sqrt2,1)^T\); their contraction
with \(DX_g\) gives the formula. For the literal midpoint symbol
in the [model note](fixed_map_path_model.md), the \((7,0)\) Fourier
coefficient is \(9/20\). On the support \(|l|\le1\) the invariant
\(2k^2-l^2=98\) occurs only at \((\pm7,0)\), on distinct
\(S^T\)-orbits. The Green–Kubo variance is the sum of squared absolute
Fourier orbit sums (by orthogonality applied to the finite support).
Thus \(\sigma_1^2\ge(441\pi^2/5)^2>0\).
This expansion at \(\kappa=0\) does not by itself give an explicit
Taylor remainder bound at the numerical pin.

## First arithmetic return: existing literal bound and a family criterion

Let \(r\) be odd and \((1+\sqrt2)^r=N+v\sqrt2\).
Then \(r=(2/h_0)\log N+O(1)\). If the odd-torus quantization
at a given fixed coupling has the logarithmic-time bound
\(\lvert\operatorname{tr}_N U_N^r\rvert\ll_\kappa e^{p_\kappa r}/N\)
with \(p_\kappa<h_0/2\), its first Pell return decays as
\(O_\kappa(N^{-(1-2p_\kappa/h_0)})\).
For a rotated \(r\)-grid, if a fraction \(f\) of all phases lie
within \(a/r\) turns with \(0\le a<1/2\), folding the phases and
taking a real part gives
\((1+\cos(2\pi a))f\le1+\lvert\operatorname{tr}_N U_N^r\rvert\).
Thus the maximal captured fraction at shrinking \(a\) is at most
\(1/2+o(1)\) under the trace input. Two antipodal folded concentrations
show why the first harmonic by itself cannot improve the constant.

For the literal family there is already a separate
[TRACE-113 uniform bound](fixed_kick_uniform_trace_bound.md)
\(\lvert\operatorname{Tr}U_N^m\rvert\le Ca^m\), \(a<\sqrt\lambda\).
Applied at \(m=r\), it proves the \(1/2+o(1)\) conclusion above
without identifying the precise quantum exponent with \(p_\kappa\).
In particular it applies at radius \(16/N\) in turns, because
\(16r/N\to0\). This is a geometric corollary of the existing
first-return theorem, not a new proof of trace decay for the pin.

A relevant external trace construction is [Faure, 2007,
Theorem 6.1](https://doi.org/10.5802/aif.2341); applying it requires
matching the quantum lift and its principal and remainder estimates.
No claim is made here of a uniform coupling interval, a quantitative
effective onset at the literal pin, or a signed estimate at the second
Pell return.
