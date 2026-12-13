# Balanced complementary classes obstruct absolute column bounds

**BGS-TRACE-698.**
Use the actual fixed map, labels, signs, lag cutoff
and operator \(A=\Pi U^*\) of (R1)–(R8), with \(k=m+1\).
The residual pair set consists of distinct primitive bare orbits after
deleting the translated family \(\mathcal R_k(H)\) of that theorem.
This note concerns a method for estimating this residual, **not**
a lower bound on its signed value.

## Z1. The balanced sector test

In the lag-zero decomposition group pairs by
\(Y=X+Z_w\), i.e. by \([w]\in\mathbb Z^2/(T^k-I)\mathbb Z^2\).
Use the canonical representatives
\[
  h=\lfloor k/2\rfloor,\quad B=(T^k-I)T^{-h},\qquad
  w_{\rm can}=B\{B^{-1}w\}_{\rm cen},
\]
where the fractional part is in \([-1/2,1/2)^2\).
This is a representative in the same integer quotient because
\(T^{-h}\) is unimodular. There is a definite \(\eta>0\) and a
family \(\mathcal C_k\) of at most \(4N^2\) distinct nonzero classes,
with
\[
  c\eta\,\lambda^{k/2}\le |u(w_{\rm can})|,\ |s(w_{\rm can})|
                                  \le C\lambda^{k/2},                 \tag{Z1}
\]
where both bounds apply to **each** eigencoordinate. For each of
these classes the residual signed subtotal differs by \(O(e^{-c'k})\)
from the full unrestricted lag-zero signed subtotal. Nevertheless
the exact expansion (R3) of these unrestricted classes, tested with
the actual coefficients of A, has **total absolute mass of the
degree-zero Lie words alone** at least \(c'' N^2\) at each clock.
In fact \(\gg N^2\) distinct balanced classes have at least a
fixed positive such absolute mass each. Thus with the canonical
nonnegative weights \(w_*(m/N)\), after division by \(N^2\) and
summing the clocks, the absolute contribution of those words alone
is \(\gtrsim N\). The error from replacing those classes by the
residual classes is exponentially small at the signed level.

## Z2. Proof

Let \(G=(\mathbb Z/N)^2\), let \(a_n\) be the actual centered
coefficients of A as in R1 and set \(a_0=0\). In (R3) at \(j=0\)
choose no Lie shift in any kick. This is one actual monomial of
the **literal** Taylor expansion, with coefficient of modulus one
before the exterior weights. It is not a substitution of bare
coefficients for a. If the label after the initial left multiplication
is \(t\in G\), the closing condition for the two insertions is
\[
 n'=n+(T^k-I)t\bmod N .
\]
For a lift of t and centered lifts of \(n,n'\), start at \(v=t-n\).
The ending integer label is \(T^kt-n'\), so its class is
\[
                       Nw=(T^k-I)t+n-n'.                            \tag{Z2}
\]
Changing t by N times an integer just rebases the path. Conversely
each pair \(t,n\) determines one such word in exactly one class,
with the ordinary phase and alias sign of (R3). Its absolute tested
weight is \(|a_n a_{n'}|\).

Put \(D=(T^k-I)G\) and \(d=|G/D|=|\ker(T^k-I:G\to G)|\).
No invertibility modulo N is required. The total absolute mass is
\[
 \sum_t M_t,\qquad
 M_t=\sum_n|a_n a_{n+(T^k-I)t}|\le\|a\|_2^2\le1,\qquad
 \sum_t M_t=d\sum_{C\in G/D}\left(\sum_{n\in C}|a_n|\right)^2
                  \ge\|a\|_1^2\gtrsim N^2.                          \tag{Z3}
\]
Here \(\|a\|_2^2=1-|z_1|^2\to1\), and
\(\|a\|_\infty\le C/N\) by [TRACE-671](physical_native_adjacent_coherent_phase_gate.md).
The bound on \(M_t\) is Cauchy. The coset sum follows by first
summing over the image D, each image point taken d times.

Write z for the centered integer representative of \(T^h t\bmod N\).
By (Z2),
\[
 B^{-1} w\equiv z/N+
       T^h(T^k-I)^{-1}(n-n')/N\pmod{\mathbb Z^2}.
\]
The second term is \(O(\lambda^{-k/2})\) in both coordinates, by
the expansion and contraction along the fixed axes. Since N is odd,
\(z/N\) is at least \(1/(2N)\) from the boundary of the centered
square in each ordinary coordinate. For large N the displayed
right side is therefore the actual centered lift.
Drop t for which \(|u(z)|<\eta N\) or \(|s(z)|<\eta N\).
At most \(C(\eta N^2+N)\) labels are lost by the lattice cell bound
and bijectivity of \(T^h\) modulo N. Choose \(\eta>0\) sufficiently
small using (Z3). The retained mass is still \(\gtrsim N^2\).
Applying B, whose two eigenvalues have absolute sizes comparable
to \(\lambda^{k/2}\), gives (Z1).

Take the set of classes of these retained assignments.
For fixed t, each coordinate of \(n-n'\) is fixed modulo N and
has absolute value \(<N\), so there are at most four possible w.
For a fixed class, the centered formula for \(B^{-1}w\) determines
z uniquely since the error is \(o(1/N)\). Hence it determines t,
and its total degree-zero absolute mass is at most \(M_t\le1\).
Together with (Z3) this gives the claimed number of classes with
positive bounded-below mass.

It remains to check that the full signed sums used in this argument
represent actual complementary subtotals to the stated precision.
For a fixed nonzero class, either imprimitive shore costs at most
\(C k\lambda^{k/2}\) assignments by bijectivity of translation.
Coincidence with a same-orbit lag \(l\ne0\bmod k\) gives at most
\(\lambda^{\gcd(k,l)}\le\lambda^{k/2}\) solutions by the kernel
count; lag zero is impossible. Coincidence with any one signed
translated lag \(\pm j\) and one of its offsets similarly costs at
most \(\lambda^{\gcd(k,j)}\le\lambda^{k/2}\) assignments.
There are \(O(\lambda^{\gamma k})\) such offsets per lag.
Thus the total absolute cost of all excluded pairs in this class
is exponentially small by (R8), since
\((1/2-\gamma)\log\lambda>2\cdot10^{-68}\).
This remains true after summing the polynomially many tested classes.

Therefore an upper-bound strategy taking absolute values of
individual ordered Lie words and exterior coefficients, even
restricted to these balanced classes and after accounting for the
already proved pair deletions, cannot yield the desired small
band bound. The argument does **not** preclude a signed estimate
within each matrix entry, between inserted labels, or between
different classes. In particular it gives no lower bound for
the signed sum of the degree-zero words or for the signed residual.
