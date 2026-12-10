# A fourth-moment cyclotomic obstruction to rank one in the literal family

Claim: **BGS-TRACE-382**.

For every odd \(N\ge3,\ 7\nmid N\), the rational span of the differences
of the kick eigenvalues has dimension at least two. Together with the
[rank-transfer theorem](frozen_transcendence_rank_transfer.md), every
qualifying block of actual form factors thus contains at least two
algebraically independent numbers, including at the dimensions where
the logarithmic packing bound is less than two. The scale estimate
below is an arithmetic degree, not a spectral gap.

## Nonconstant Laurent polynomial at the physical mesh

Set \(t=e^{\pi i/N}\), \(z=e^{2\pi i q}\), \(r(q)=(1-\cos14\pi q)
(1+\cos2\pi q)\). Write \(D(q)\) for the diagonal of \(4000A_N\)
at \(q=x/N\); it is a Laurent polynomial in \(z\) of radius nine.
For \(\nu=-1,1,3\) let
\[
  W_\nu(q)=\bigl(20r(q+1/2+\nu/(2N))\bigr)^2,\qquad
  D_+(q)=D(q+1/N).
\]
These are the squared magnitudes of the appropriate bonds and the
shifted diagonal. The half-turn in the bonds is the literal *modular*
midpoint: \(2^{-1}\pmod N=(N+1)/2\). The \(\pm1\) coordinate steps
in a squared matrix do not coincide for the dimensions used below.

Expanding \(\operatorname{Tr}A^4=\operatorname{Tr}(A^2)^*A^2\)
and summing diagonal, adjacent and two-step entries of the square gives,
for all odd \(N>36\),
\[
 N^{-1}\operatorname{Tr}(4000A_N)^4 = H(t) =
 \operatorname{CT}_z\left[(D^2+W_{-1}+W_1)^2+
          2W_1(D+D_+)^2+2W_1W_3\right].
\]
The total radius in \(z\) is at most \(36\), so the grid average
equals the constant term without any Fourier alias. This defines a
fixed Laurent polynomial \(H\in\mathbb Q(i)[t,t^{-1}]\), not a new
polynomial at each dimension.

In fact \(H\) has support in \([-32,32]\) and its two extreme
coefficients are exactly 2500. To check this without a table, the
extreme coefficients of \(20r(q+1/2)\) at \(\pm8\) are \(-5\), and
those of its square at \(\pm16\) are 25. Taking the \(z\)-constant
term of \(2W_{-1}W_1\) and \(2W_1W_3\) contributes \(2\cdot25^2\)
**each** to each extremity. Pure squares of one shifted \(W\) have
constant-term phase zero. Terms with just one \(W_\nu\) from the first
square have phase radius at most 16. In \(W_1(D+D_+)^2\) the two
unshifted or two shifted \(D\) factors likewise cost at most 16, and
in its mixed term the remaining exponent is the difference of two
\(D\)-frequencies, of modulus at most 18. Hence no other term reaches
the extremities.

Let \(H_N=H(\zeta_{2N})\). The algebraic integer root of unity
\(\zeta_{2N}\) solves a nonzero polynomial of degree 64 over
\(\mathbb Q(i,H_N)\), obtained by multiplying \(H(X)-H_N\) by \(X^{32}\).
Since \(N\) is odd,
\([\mathbb Q(i,\zeta_{2N}):\mathbb Q(i)]=\varphi(N)\) (the compositum
is \(\mathbb Q(\zeta_{4N})\)). Therefore
\[
                  [\mathbb Q(H_N):\mathbb Q]\ge\varphi(N)/64 .
\]
In particular the degree of the actual generator fourth moment is
unbounded along all odd \(N\to\infty\).

## From degree to two independent directions

Every odd \(7\nmid N\ge103\) has \(\varphi(N)>64\). For at least three
distinct prime factors, \(\varphi(N)\ge(3-1)(5-1)(11-1)=80\). For at
most two, \(\varphi(N)/N\ge(1-1/3)(1-1/5)=8/15\), sufficient for
\(N\ge121\). Between 103 and 119 the permitted composites are 111,
115 and 117, of totients \(72,88,72\); the permitted primes are immediate.
Thus \(H_N\) is irrational at every one of these dimensions. On the other
hand \(N^{-1}\operatorname{Tr}A_N^2=66033/160000\) for \(N\ge19\)
by [FM-005](frozen_kick_rank_boundary.md). The [exact centered trace](frozen_projective_kronecker.md)
is zero for odd \(7\nmid N\ge5\).
If all the eigenlevels lay on one rational line, write \(a_j=q_j b\).
The positive rational second moment would force \(b^2\) rational, and
then the fourth moment would also be rational, a contradiction. Since
the levels are centered, their span is that of their differences.
The smaller admissible dimensions already have projective rank at least
two by their [finite Galois certificates](frozen_projective_kronecker.md).
