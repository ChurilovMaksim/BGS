# The geometric cutoff rate is sharp for the actual early-edge operator

This is a finite-dimensional, uniform-in-cutoff estimate at the literal
\(\tau=10^{-80}\), not a lower bound for a marked trace error. Use the
original \(U_N=K_0M_0\) and the [early endpoint operators](physical_full_pair_equivalence_two_primitive_marks_20261209.md)
for charge \(+1\), with \(u=(1/2,-1/(2\sqrt2))\) and
\(\lambda=3+2\sqrt2\). Write \(\|X\|_{2,N}=N^{-1/2}\|X\|_{\mathrm F}\).
For every odd \(N\ge1025\) and every integer \(R\ge0\),
\[
 9|\tau|\lambda^{-R} <
 \|B^E_{1,R+1}-B^E_{1,R}\|_{2,N}
 <24|\tau|\lambda^{-R}.
\]
In particular a uniform improvement to \(o(\lambda^{-R})\) of all
successive cutoff errors in operator norm or normalized Hilbert--Schmidt
norm is impossible at fixed nonzero \(\tau\). Indeed, among the errors
of \(R\) and \(R+1\) relative to the infinite endpoint, at least one
has norm greater than \((9/2)|\tau|\lambda^{-R}\).
This theorem concerns the early endpoint alone; it neither excludes
cancellation against the late end nor excludes improvement in a scalar
trace or centered time-dependent energy.

## Proof

Let \(A_h=\mathrm{Op}_N(g(\cdot+h u/N))\),
\(K_h=\exp(iN\tau A_h)\), \(D_h=K_hK_0^{-1}\), and
\(J=\mathrm{Op}_N(u\cdot\nabla g)\). The exact Weyl coefficient
moments \(M_1=7491/1000\), \(M_2=51871/1000\) in the
[marked-energy comparison](marked_energy_finite_all_time.md) bound
\(\sum |c_{k\ell}|\,(|k|+|\ell|)^j\) for \(j=1,2\);
using \(|\Re c|+|\Im c|\) is sufficient.
As \(\|u\|_\infty=1/2\), the real-\(h\) Duhamel bounds are
\[
 \|D_h'\|_{2,N}\le\pi M_1|\tau|,\qquad
 \|D_h''\|_{2,N}\le\pi^2(M_1^2\tau^2+M_2|\tau|/N).
\]
They follow by differentiating each exponential once or twice in
integral form; the two ordered first-derivative regions total unit
volume. The matrices at real \(h\) are unitary.

At \(h=0\),
\[
 D'_0=i\tau\int_0^1 e^{i(1-s)N\tau A_0}J
                 e^{-i(1-s)N\tau A_0}\,ds .
\]
The centered Weyl commutator estimate
\(\|[T(v),T(w)]\|_{2,N}\le2\pi\|v\|_1\|w\|_1/N\)
and the coefficient formula for \(J\) give
\(\|[A_0,J]\|_{2,N}\le2\pi^2 M_1M_2/N\). This cancels the scale
\(N\) from the propagation:
\[
 \|D'_0-i\tau J\|_{2,N}\le \pi^2 M_1M_2\tau^2 .
\]
Distinct Fourier modes in the fixed symbol remain distinct modulo
\(N\ge1025\). In the normalized Hilbert--Schmidt orthonormal Weyl
basis the single mode \((k,\ell)=(7,0)\), with coefficient \(9/20\),
already gives \(\|J\|_{2,N}\ge63\pi/20\).
Taylor with remainder therefore gives, for \(0<h\le1\),
\[
 \frac{\|D_h-I\|_{2,N}}{|\tau|h}
 \ge \frac{63\pi}{20}
 -\pi^2 (M_1M_2+M_1^2/2)|\tau|-\frac{\pi^2 M_2}{2N}
 >9 .
\]
For the last rational comparison one may use
\(\pi>25/8,\pi^2<10,M_1<15/2,M_2<52\).
The upper bound is \(\pi M_1<24\).

The added early factor at depth \(R\) is exactly
\[
 B^E_{1,R+1}-B^E_{1,R}
    =B^E_{1,R}U_N^R(D_{\lambda^{-R}}-I)U_N^{-R}.
\]
Left/right unitarity proves the claimed two-sided size.
The case \(R=0\) uses \(B^E_{1,0}=I\). Only bounded-time
commutator algebra, not long-time Egorov, was used.
