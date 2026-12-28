# TRACE1598 current-source independent audit

Scoped analytic PASS, not the literal native spectrum. The current TRACE1597
criterion p*lambda <= p follows from the real strip kernel, whose Fourier
transform after rescaling x/H, H=pi/2, is tanh(xi)/xi. The exponential
tail yields the analytic continuation and moment generating function
tan(s)/s on |s|<pi/2. TRACE1598's even rational coefficients follow directly
from the tangent derivative identity and independently from sin(s)/(s cos(s)).
The nonnegative defect measure gives necessity by moment expansion; conversely
positive Hankel diagonals bound every even convolution moment by its
reference moment. Monotone convergence for cosh supplies an absolute
exponential moment of the signed defect, no input determinacy assumption.
The Fourier-Laplace transform of f |w| when f is in L2(|w|) is holomorphic
in the smaller strip by Cauchy-Schwarz, with all derivatives justified by
smaller positive margins. A function orthogonal to polynomials has all
derivatives zero, hence zero transform and is zero by uniqueness. Real
polynomial approximation to indicators in L2(|w|) implies convergence of
squares in L1(|w|) via Cauchy-Schwarz and therefore positivity of w.
This proves the full abstract criterion and rational finite-witness implication,
not convergence of unbounded spatial moments of actual finite spectra.

Independent exact tests: recurrence vs quotient for 33 coefficients,
all 15 strictly positive principal minors of the degree-three control,
quartic witness -52793/6300, 880 rational atomic convolution moments,
1,280 nonnegative atomic Gram forms. Both Python modes agree.
Wrong reference and wrong witness are rejected in both modes. Lean scope
and original analytic proof status unchanged; the old submitted TRACE1597
digest remains an unrecovered historical locator; current proof and direct
interface are independently reviewed and hash-bound.
