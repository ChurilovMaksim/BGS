# Independent re-audit: RES-006 and RES-007

Base: 91d25a6b39052faefd2650cfec09c28cf475b730. This is a proof-level
internal review of the two existing statements. It supplies no new
model-specific trace estimate and does not promote BGS-BGS-001.

## RES-006 — finite exact identity, comparison and scope

The Hilbert--Schmidt conjugation operator \(A=\operatorname{Ad} U\) is unitary.
For \(0<q<1\), the geometric series in operator norm is convergent, and
\[
 P=(I-qA)^{-1}+(I-qA^*)^{-1}-I
   =(1-q^2)[(I-qA)(I-qA^*)]^{-1}.
\]
Both factors commute and are invertible. Multiplying by their product proves
the second equality without any diagonalization. With
\(D=N^2(2I-A-A^*)/4\) and \(h^2=N^2(1-q)^2/(4q)\), the exact identity is
\[
 (D+h^2I)P=\frac{N^2(1-q^2)}{4q}I .
\]
The spectral diagonalization gives the eigenvalues of \(D\) stated in the
original proof, also for repeated eigenphases. The normalized trace of
\(P\) is \(1+2L_N(s)\) with \(q=e^{-2s/N}\), since
\(\operatorname{Tr}_{HS} A^m=|\operatorname{Tr}U^m|^2\).
Then \(h=N\sinh(s/N)\), and the displayed Poisson identity gives precisely
the registered scalar resolvent normalization.

For R1 put \(a=s/N>0\), \(z=s^2/(y+s^2)\in[0,1]\),
\(v=(\sinh a/a)^2-1\ge0\), \(c=\sinh(2a)/(2a)\).
The ratio is \(c/(1+vz)\). Since
\(a\cosh a-\sinh a=\int_0^a t\sinh t\,dt\ge0\), we have
\(c\ge1+v\); thus \(1\le c/(1+vz)\le c\). Furthermore
\(\sinh x/x=\int_0^1\cosh(tx)\,dt\), and
\(\cosh(tx)-1\le t^2x^2\cosh x/2\) for \(x\ge0\); integration
gives the required \(x^2\cosh x/6\) bound. This proves the sign, uniform
constant, and equivalence at fixed s, without using the limit as a premise.
The Taylor comparison through order \(a^2\) is uniform in \(z\in[0,1]\)
and the remainder after summation is \(O_K(N^{-3})\). The leading factor
\(2z-z^2\) lies in \([0,1]\), and scalar unitaries attain the leading
constant. No pinned spectrum is assumed.

Exact rational-complex matrix replay tests 12 cases (2x2 and 3x3, repeated
eigenvalues, nonscalar spectra, and nontrivial rational orthogonal
conjugations), with three rational q values each. It checks the matrix
identity directly, trace Poisson normalization against eigenvalue pairs,
and resolvent equality. This is stronger finite coverage than the old
float64 diagonal check; it does not establish the universal analytic
asymptotic or substitute for proof. Lean contains only the finite scalar
denominator factorization, sign and normalized ratio bounds, and leading
coefficient inequality. Compilation must pass the exact-head CI before any
formal proof claim.

## RES-007 — derivative transfer

R3 is a dependent proof: apply the FM-007 phase-coupling bound to each
\(\partial_s^r h_s\). The derivatives of the rational kernel and their
x derivatives are uniformly summable on unit intervals for compact
\(K\subset(0,\infty)\); the x derivative is \(O_{K,r}(|x|^{-3})\).
The unmarked occupation bound and total coupled displacement stated in
FM-007 are essential; no independent proof of those here.

For R5 take a fixed complex neighborhood of K with \(\Re s\ge a>0\)
and \(|\Im s|\le a/2\), with bounded modulus. Then
\(\Re(s^2)\ge 3a^2/4\). Power series give
\(c_N(s)-1=O_K(N^{-2})\) and \(b_N(s)-s^2=O_K(N^{-2})\) uniformly
there. For sufficiently large N, \(\Re b_N(s)\ge a^2/2\); since
\(y\ge0\) both denominators are bounded below by a positive constant
times \(1+y\). Write the bracket as
\[
 \frac{c_N(s)-1}{y+b_N(s)}
 +\frac{s^2-b_N(s)}{(y+b_N(s))(y+s^2)}.
\]
This gives \(C_K N^{-2}/(1+y)\) without summing derivatives term by term.
There are \(N^2\) terms and the exterior \(1/N\), so Cauchy's estimates
on a smaller fixed neighborhood prove the stated \(O_{K,r}(1/N)\)
universally. Subtraction with R3 proves R4. Independent analytic review
passes conditional on the actual FM-007 coupling inputs, as registered.
No higher moments or fixed-map convergence established.
