# Boundary scalar Laplace pin and exact factorial obstruction after the weak-aperture matrix defect law

This short companion to general_weak_aperture_matrix_return_fourier_exponential_law.md SHA 1727b35646145b2cc226c70bbd0527a4e3d1ecbcb562c588cbdda355f4b1ba9c specifies exactly the remaining scalar problem. It is not a new interior pin theorem and does not claim scalar pin evaluation.

## 1. The ordinary Fourier-degree Laplace pin is the already known positive interior ratio

For \(D(z)=\det(I-zU)\), the genuine ordinary width-\(s\) inner \(B_r(z)\), \(r=e^{-s/N}\), obeys
\[
 |B_r(z)|^2=r^{2N}|D(z/r)/D(rz)|^2.
\]
At \(z=e^{-d/(2N)}e^{i\theta}\), its origin average is exactly \(\sum_m|\widehat B_r(m)|^2e^{-dm/N}\). Put \(a=\min(s,d/2), b=\max(s,d/2)\). If \(d>2s\) the displayed numerator radius lies inside the disk; if \(d<2s\) apply the ordinary unitary self-inverse symmetry \(|D(w)|=|w|^N|D(1/\bar w)|\). In both cases the radial test equals the **already established** bounded positive ratio
\[
 e^{-2a}\left|D(e^{-(b-a)/N}e^{i\theta})/
 D(e^{-(b+a)/N}e^{i\theta})\right|^2.
\]
The pin implication under marked Ward mixture is in native_bounded_ward_single_projected_positive_ratio_upper_criterion.md. Its finite matched reference requires \(b>a\); the present equality is literal in terms of the full actual determinant and adds no matched estimate.

For a Sine₂ component of intensity \(\lambda\), scale the line process by \(\lambda\); by the explicit ordinary Fourier profile native_explicit_sine_blaschke_fourier_profile_and_true_clock_band.md the reference pin is
\[
 \Phi_\lambda(d)=e^{-2s\lambda}+
 \frac{4s^2}{4s^2-d^2}\big(e^{-d\lambda}-e^{-2s\lambda}\big),\quad d\ne2s.
\]
This follows either by scaling \(s,d\) simultaneously by \(\lambda\) in the existing ratio, or by integrating the scaled explicit profile. At \(d=2s\) the removable value is
\[
 \Phi_\lambda(2s)=(1+s\lambda)e^{-2s\lambda}.
\]
The boundary case does not require the singular logarithmic test at the real axis: finite Fourier probabilities have mean \(m/N=1\), hence their Laplace transforms are 1-Lipschitz in \(d\), uniformly in \(N\). Under weak convergence to a density mixture the corresponding probability has mean at most one; equivalently the component mean is \(\lambda\), with mean mixture at most one. Approximation from \(d\ne 2s\) thus extends the bounded pin reference to the boundary. The same strict convexity/monotonicity argument applies there: \(\Phi_\lambda'(2s)=-s(1+2s\lambda)e^{-2s\lambda}<0\) and \(\Phi_\lambda''(2s)=4s^3\lambda e^{-2s\lambda}>0\) for \(\lambda>0\), where primes denote derivatives in \(\lambda\). This function is strictly convex also on \([0,\infty)\), despite the isolated zero second derivative at zero. Therefore if all marked Ward limits first identify a density mixture, a single one-sided bound on the actual boundary pin \(\limsup_N\Phi_N(2s)\le \Phi_1(2s)\) forces density one by Jensen and strictly decreasing response. Neither assumption is proved here. Nor does an arbitrary fixed interior matched reference estimate automatically extend to its singular endpoint.

## 2. First factorial obstruction is exactly the original positive Abel pair moment

Use the positive normal comparison \(H_0\) of §6 in the cited matrix law, \(\rho=e^{-s/N},q=e^{-d/N}\). Put
\[
 c_N=\frac{(1-q)(1-\rho^2)}{1-q\rho^2},\qquad \omega=\rho\sqrt q.
\]
Its exact eigenvalue multiplier is \(c_N\) times the ordinary Poisson kernel of radius \(\omega\). With one common uniform origin, and \(p_m=\operatorname{Tr}U^m\),
\[
 \operatorname{Tr}H_0(\theta)
   =c_N\big[N+2\Re\sum_{m\ge1}\omega^m p_m e^{im\theta}\big].
\]
The series is absolutely convergent at each \(N\). Parseval gives the exact square:
\[
 \int(\operatorname{Tr}H_0)^2=c_N^2
       \big[N^2+2\sum_{m\ge1}e^{-(2s+d)m/N}|p_m|^2\big].
\]
On the other hand \(\int\operatorname{Tr}H_0^2\to s^2d^2/(s+d/2)^3\) now follows by unit intensity alone. Hence the second elementary symmetric function satisfies
\[
 \int e_2(H_0)=\tfrac12\left(c_N^2
  [N^2+2\sum_{m\ge1}e^{-(2s+d)m/N}|p_m|^2]
   -\int\operatorname{Tr}H_0^2\right).
\]
Since \(Nc_N\to 2sd/(d+2s)>0\), evaluation of this first nonlinear symmetric coefficient at a nonzero fixed width would already evaluate the original Abel positive pair energy at width \(s+d/2\). The actual weak-aperture law establishes trace-norm equivalence of \(H\) and \(H_0\) in expected first norm, and all single-trace power means. It transfers bounded tests (including the full determinant at \(v=1\) and all fixed \(0\le v\le1\) for \(\det(I-vH)\)), but creates no square UI in general. Therefore an untruncated factorial expansion is not justified by these means. The clustered cycle comparator 15ce878c is again a sharp logical obstruction: it has all the new matrix trace-norm/positive moment laws and its scalar pin tends to one while the target Sine₂ pin is strictly smaller.

No new all-order scalar signed estimate is asserted. The exact factorial identity explains why the strong actual matrix law cannot itself close the old scalar Ward/upper-pin problem.
