# Finite checks for the edge thermodynamics packet

The [operator theorem](../../../../mathematics/fixed-map/physical_edge_operator_thermodynamics.md) is an analytic statement. The finite replay does **not** numerically establish mixing, a Gaussian law, concentration at a logarithmic time, or any microscopic eigenphase statistic.

Run from the repository root:

~~~sh
python -B -O computations/verification/replay_edge_tight_frame.py
python -B -O computations/verification/replay_edge_tight_frame.py --matrix
~~~

The default path is pure Python using only integer and rational arithmetic. It forms the actual clock/shift tent frame and compares the directly summed matrix \(N\|u\|^2 Q_N(e_m)\) with \(N\|u\|^2\overline{\gamma_m}\widetilde W_m\) entry by entry in \(\mathbb Z[X]/\Phi_N(X)\). There are 6,630 ordered matrix entries over dimensions \(3,5,7,9,11,15\) and 13 native modes in each, including aliases in odd composite fibres. The raw-to-midpoint factor \((-1)^{kl}\), the two integer tent sums, frame tightness (the zero mode) and the displaced-vector phases are all explicitly tested. None of the checks disappear with Python optimization.

The optional matrices use mpmath at 215 decimal digits on the literal kick \(\tau=10^{-80}\), \(N=3,5,7\), \(T=3,R=10\) with the actual raw modular Weyl coefficients, actual metaplectic factor and translated finite edge products. For numerical conditioning the plotted operator is \(B_{N,R,T}/\tau^2\), using \(\alpha=V/2\) in place of its centered constant \((1-\mu)/\tau^2\); the [physical normalization](../../../../mathematics/fixed-map/primitive_edge_normalization.md) bounds this scalar error by \(10^{-31}\). Use the exact identity
\[
  \operatorname{Re}E-I=-\tfrac12(E-I)^*(E-I)
\]
for each genuine unitary sign separately, so the double subtraction at scale \(10^{-160}\) is not needed. The independently formed direct Hermitian part is checked too, as are the finite quadratic jet obtained by differentiating the translated words at \(\tau=0\), diagonal preservation in an independently checked eigenbasis of \(U_N\), scalar exponential Jensen at both real tilts, and the conditional second-moment coupling identity at every finite phase cell.

For completeness the *analytic* tail budget for these optional rows is sharper than the absolute one-edge norm tail. The direct translated kick bound gives \(2\pi(7491/1000)|\tau|\|w\|_\infty\) for each relative factor minus identity. The two infinite arms have total displacement \((1+\lambda^{-1})/[2(1-\lambda^{-1})]=1/\sqrt2\); both \(\|E-I\|\) and \(\|E_R-I\|\) are at most \(34|\tau|\), and \(\|E-E_R\|\le34|\tau|\lambda^{-R}\). Apply the quadratic identity to both unitary matrices:
\[
 \|\operatorname{Re}E-\operatorname{Re}E_R\|
  \le\tfrac12(\|E-I\|+\|E_R-I\|)\|E-E_R\|
  \le1156\tau^2\lambda^{-R}.
\]
Thus at \(R=10\) the exact cutoff and centering budget per clock after division by \(\tau^2\) is less than \(1156(5/29)^{10}+10^{-31}<0.000027\). This estimate does not certify the floating-point diagonalization, which remains a high-precision regression, not directed interval arithmetic. The observed minima/maxima in these three small cases are respectively approximately \((262.8731,289.6775)\), \((228.4417,270.0436)\), and \((-37.9850,30.7421)\). Such small matrices are not supposed to display an asymptotic Gaussian, and their dimension or time is not used to select the Ehrenfest constant in the theorem.

[The joint companion](../../../../mathematics/fixed-map/physical_edge_joint_law.md)
separates the fixed point and literal continued period-two mean vectors.
Its exact rational and finite Lean kernels can be replayed as follows:

```sh
python -O computations/verification/replay_edge_joint_periodic_witness.py
cd formalization
lake env lean Bgs/EdgePressurePeriodicGuard.lean
```
