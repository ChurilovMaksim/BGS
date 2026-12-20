# The native canonical kick tangent is nonzero at nonzero algebraic coupling

Registered scope: **BGS-TRACE-969**.

Let \(N\geq 3\) be odd, \(7\nmid N\), and keep the original zero-character
matrices \(A_N,M_N\). Write \(U_N(t)=e^{iNtA_N}M_N\),
\(w(u)=16(1-4|u-3/2|)_+^2\), and
\[
\mathcal V_N(t)=\sum_{m\geq1}w(m/N)
                 |\operatorname{tr}_N U_N(t)^m|^2,
\qquad \operatorname{tr}_N=N^{-1}\operatorname{Tr}.
\]
Assume the clock support contains an integer of positive weight, as it
does for every \(N=41^n\), \(n\geq1\). For any real nonzero algebraic
\(t_0\) and any integer \(r\geq1\), the real derivative
\(\mathcal V_N^{(r)}(t_0)\) is transcendental and hence nonzero.
The assertion also holds for each separately weighted positive-clock
trace square, provided that clock has nonzero weight. This is a finite
statement without a uniform lower bound.

## Exact derivative and normalization

At \(s=N^2(t-t_0)\) cyclicity yields
\[
\frac{d}{ds}\operatorname{tr}_N U_N(t)^m
=i\frac{m}{N}\operatorname{tr}_N(A_N U_N(t)^m).
\]
Consequently the canonical derivative at the pin, in the \(s\) scale, is
\[
J_N=-2\sum_m w(m/N)\frac{m}{N}
       \Im\big(\overline{\operatorname{tr}_N U_N(t_0)^m}\,
                 \operatorname{tr}_N(A_N U_N(t_0)^m)\big).
\]
In particular no trace-intensity-preserving reflection about the
literal \(t_0=10^{-80}\) can make \(\mathcal V_N\) even about that point.
This does not rule out symmetries not imposing that reflection.

## Extreme frequency and algebraic evaluation

The extreme-frequency argument is the mechanism of TRACE-383; its
new use here is the differential corollary, not a second theorem for
the previously recorded order-zero independence.

By FM-008 the native \(A_N\) is algebraic with simple spectrum and
the two diagonal entries of \(M_N\) in the extreme eigendirections of
\(A_N\) are nonzero. An orthonormal eigenbasis can be chosen algebraic.
Write \(a_-<a_+\) for the extreme eigenvalues and \(D\) for \(M_N\)
in that basis. At a positive integer clock \(m\), the exponential
polynomial
\[
p_m(t)=\operatorname{Tr}U_N(t)^m=
\sum_{i_1,\ldots,i_m}
\left(\prod_{j=1}^m D_{i_j,i_{j+1}}\right)
e^{iNt(a_{i_1}+\cdots+a_{i_m})},\qquad i_{m+1}=i_1,
\]
has unique extreme frequencies \(m a_-,m a_+\), with coefficients
\(D_{--}^m,D_{++}^m\). Therefore the real-axis square
\(|p_m(t)|^2\) has unique largest frequency difference
\(m(a_+-a_-)\), with coefficient
\(D_{++}^m\overline{D_{--}}^m\ne0\).
For the clock sum, the largest active clock owns this extreme frequency;
smaller clocks cannot cancel it. The weight samples are rational.
After \(r\) differentiations the extreme coefficient remains a nonzero
algebraic number; the zero-frequency coefficient is gone. Group all
remaining identical frequencies. At \(t_0\) the exponents are distinct
nonzero algebraic numbers. Subtracting a purported algebraic value
would add only the exponent zero; Lindemann–Weierstrass linear
independence ([Popescu, Theorem 3.2](https://arxiv.org/pdf/2306.14352v2)),
in the same form used in FM-008, excludes the resulting
nontrivial linear relation. Rational nonzero rescaling to the
\(s\)-derivatives preserves transcendence.

More generally, choose one derivative order \(r_m\geq0\) for each
distinct positive clock \(m\). The constant \(1\) and the selected
values \((|p_m|^2)^{(r_m)}(t_0)\) are linearly independent over the
algebraic numbers: in any finite purported relation retain its largest
clock with nonzero coefficient. Its extreme frequency survives
regardless of the orders at the other clocks. This is not joint
independence of arbitrarily many orders at the same clock, whose
exponential polynomial has finite frequency support.

This excludes exact stationarity at each literal finite dimension.
It does not supply a sign stable in \(N\), a nonzero limiting tangent,
or the value of the canonical form factor. In particular a separate
identity of the form “outer frozen-sector tangent = \(J_N+o(1)\)”
does not imply finite or asymptotic nonvanishing of that sector.
