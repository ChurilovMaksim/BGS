# Signed post-Heisenberg minors and macroscopic transition weights

Reviewed intake, 2 December 2026. The signed-minor identity is from §9 of
the supplied Work calculation. This note verifies its finite form, records a
continuum Haar variance check and gives a separate extension of the mixed
trace calculation in §10. The fixed-word freeness at the prescribed pin is
already in [the project](literal_fixed_word_freeness.md). This note does not
promote the attached finite physical certificates or close
[BGS-TRACE-005](../open_questions.md) or BGS-BGS-001.

## 1. Exact signed identity

Let \(V\) be any \(N\)-dimensional unitary, let \(P(X)=\det(XI-V)\), and let
\(r_{s,i}\) be the coefficient of \(X^i\) in the unique Laurent remainder of
\(X^s\) modulo \(P\), in degrees \(0,\ldots,N-1\). This allows repeated
eigenvalues and negative \(s\) because \(P(0)\ne0\). Put
\(X_m=|\operatorname{Tr}V^m|^2-N\). Let \(F\) be any finite time mask supported
on integers \(m>N\). For \(M>n\ge1\), \(d=M-n<N\), set
\[
 J_a(M,n)=r_{a+M,a}r_{a+d-M,a+d}-r_{a+M,a+d}r_{a+d-M,a}.
\]
Then
\[
 \sum_m F_m X_m
 =\sum_{M>n\ge1,\ M-n<N}(F_M-F_n)\sum_{a=0}^{N-1-d}J_a(M,n).
 \tag{1}
\]
Only edges touching the support are used. In particular there is no assumption
of smoothness across the left boundary of the physical mask.

For simple eigenvalues, multiply the Vandermonde alternant by p_m p_{-m}.
Multiplication by p_m replaces one row exponent i by i+m and sums over i.
The second factor replaces one row exponent j by j−m. Terms acting on the
same row give N times the original alternant. For different rows a<b put
d=b−a. Raising a and lowering b at time M gives exponents a+M and b−M in
those rows. The same exponents in opposite rows occur by raising b and
lowering a at time n=M−d. They have opposite signs exactly. The ratio
of each resulting alternant to the original is the two-by-two remainder
minor, by multilinearity. All orientations are accounted for this way,
including those for which the opposite time has zero weight. The identity
extends by continuity, without dividing by eigenvalue differences at a
multiple root.

For odd \(N=2k+1\), the first \(k\) traces and the determinant determine all
remainders in (1). Indeed, writing \(\det(I-zV)=\sum_{j=0}^N d_j z^j\),
\[
 d_j=[z^j]\exp\!\left(-\sum_{r=1}^k p_r z^r/r\right)\quad(0\le j\le k),
 \qquad d_{N-j}=d_N\overline{d_j}.
\]
Laurent division then gives the remainders. This is informational sufficiency,
not cancellation. In particular the unweighted identities impose no estimate
on the signed sum for the physical V=U_N.

## 2. Haar variance and the continuum weight

For every nonzero edge term in (1), the high exponent a+M is at least N and
the low exponent b−M is negative, because M>N. The other N−2 exponents
are unchanged. Ordering the exponents gives a nontrivial unitary character up
to sign. The sorted list uniquely identifies the missing a,b and the larger
time M, so different triples (M,n,a) give different characters. Orthogonality
under Haar therefore gives mean zero and the exact second moment
\[
 \mathbb E_{\rm Haar}\left|\sum_m F_m X_m\right|^2
  =\sum_{M>n\ge1,\ M-n<N}(N-M+n)|F_M-F_n|^2.             \tag{2}
\]
For \(F_m=f(m/N)\), where \(f(t)=w(t)\mathbf 1_{1<t<2}\), this identity
has the following continuum limit:
\[
 N\,\mathbb E_{\rm Haar}|Q_N(V)|^2
 \longrightarrow \int_{0}^{1}(1-d)\int_{\mathbb R}
             |f(t+d)-f(t)|^2\,dt\,dd.
 \tag{3}
\]
Indeed \(Q_N=N^{-2}\sum_m F_m X_m\). Dividing (2) by \(N^3\) yields a
Riemann sum in d=(M−n)/N and t=n/N. The integrand is bounded and
has only finitely many jump lines, and the extension to t<0 adds zero
for d<1. The integral is positive because f is nonzero and compactly
supported. This is a comparator for the original mask, including its
left endpoint jump, not an estimate for the deterministic U_N.

The exact replay uses finite fields and repeated nonzero roots. It checks the
remainder identity and half-trace reconstruction, not character orthogonality
or the physical signed limit.

## 3. Physical fixed-map extension: two-variable transition weights

Use the original \(M_N,\ U_N=\exp(i\tau NA_N)M_N\), odd \(N\), and any
fixed real \(\tau\ne0\). Fix a nonzero integer \(b\) and put \(B_N=M_N^b\).
Let \(P_\theta\) be the orthogonal eigenprojections of \(U_N\), for angles
in radians, with their full multiplicities. Define the probability measure
\[
 \nu_N=\sum_{\theta,\varphi} N^{-1}\|P_\theta B_NP_\varphi\|_{\mathrm{HS}}^2
                   \delta_{(\theta,\varphi)}
\]
on the product of two circles. Then \(\nu_N\) converges weakly to the
product of the two uniform circle laws. This is a weighted transition law at
macroscopic angular scale, not a local law for the eigenvalues.

For integers \(r,s\) its Fourier coefficient is
\(\operatorname{tr}_N(U_N^r B_N U_N^s B_N^*)\). On homology the underlying
classical word has action \(L^{r+s}\), where \(L=S^{-1}\). If \(r+s\ne0\)
the classical word cannot be the identity. If \(r+s=0\) and \(r\ne0\), it is
nonidentity by the following direct argument, covering even exceptional real
\(\tau\) outside the free-word theorem.

Every continuous torus map commuting with \(L^b\) is affine: write its lift as
\(Ax+f(x)\), with \(f\) periodic and bounded. Commutation gives
\(A L^b=L^b A\) and \(f(L^b x)-L^b f(x)\) constant. Subtract the constant
solution (\(I-L^b\) is invertible). Boundedness along both integer directions
forces the remaining function to vanish by hyperbolicity. The same holds for
affine hyperbolic maps after translation to a fixed point. Hence if \(\Psi^r\),
for \(\Psi\) the physical classical map, commuted with \(L^b\) it would be
affine with linear part \(L^r\), and \(\Psi\) itself, commuting with
\(\Psi^r\), would also be affine. The kick \(\Psi L^{-1}\) would be affine,
isotopic to the identity and fix the origin, so it would be the identity.
But its derivative at the origin is \(I-(9803/125)\pi\tau E_{21}\), nonidentity
for every \(\tau\ne0\). The derivative follows by differentiating the physical
symbol at the common equilibrium and using the nilpotent linearization of
the fixed-time flow.

Each nonidentity word is real analytic, so its fixed set has zero area.
The operator-norm fixed-time Egorov law and
[the normalization and zero-area overlap lemma](egorov_overlap_rigidity.md)
give vanishing normalized trace for these words. Fixed τ requires only finite
classical times in this argument. The constant Fourier coefficient is one
by unitarity. Trigonometric approximation proves the asserted weak limit.

In particular, for every sequence \(\varepsilon_N\to0\) the normalized squared
transition weight with circular distance between \(\theta\) and \(\varphi\)
at most \(\varepsilon_N\) tends to zero: dominate by a fixed closed strip
and then let its width shrink in the product limit. This includes the equal-angle
blocks and gives the uniform bound
\[
 \sup_{m\in\mathbb Z}|\operatorname{tr}_N(M_N^b U_N^m)|=o(1)
\]
by projecting onto the commutant of U_N and using Hilbert–Schmidt
Cauchy–Schwarz. The strip conclusion controls total mass only, with no rate or
rescaled local density. It cannot be used to replace the signed primitive
pair sum in (1) by its Haar mean.

## 4. Remaining physical estimate

The unsettled step is still that the right-hand side of (1), for the exact
physical half-trace data and original open weight, is o(N²). The submitted
Work calculation gives no such estimate. Its shrinking-coupling series and
the finite N=11^36 sign comparison concern different quantifiers. The
positive and negative signed orbit subfamilies cannot stand in for the
distinct-primitive complement; the exact identity and the Haar comparator
do not decide its net contribution.
