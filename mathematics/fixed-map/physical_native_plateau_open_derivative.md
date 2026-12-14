# An off-clock energy estimate from the characteristic derivative

**BGS-TRACE-719.** A positive open critical-energy criterion.

Let U be the **actual** finite unitary, including in particular the
original fixed \(\tau=10^{-80}\), zero character example. The inequalities
below hold for any unitary in every dimension \(N\ge2\), without simplicity
or a gap assumption. They do not prove that the required open-system
energy is small on the original sequence.

## O1. A distinct, positive criterion

Use \(z_m=\operatorname{Tr}(U^m)/N\),
\(V_N=\sum_m 16(1-4|m/N-3/2|)_+^2|z_m|^2\).
Let \(p(\xi)=\det(\xi I-U)\), and let \(\alpha_1,\ldots,\alpha_{N-1}\)
be the roots of \(p'\) with multiplicity. For fixed \(c>0\) put
\(r=e^{-c/N}\), \(P_a(t)=(1-|a|^2)/|1-ae^{it}|^2\), and define
\[
 \begin{split}
 E_N(c)&=\frac1{N^2}\sum_{m\ge1}r^{2m}
                       \left|\sum_j\alpha_j^m\right|^2\\
 &=\frac12\int_0^{2\pi}
 \left(\frac{1+\sum_jP_{r\alpha_j}(t)}N-1\right)^2\frac{dt}{2\pi}.
 \end{split}                                                       \tag{O1}
\]
The Poisson identity follows by Fourier series. All critical roots
are in the closed disk, also by the compression below. Define
\(A_c=16\pi^2(1+2/c)^4+36\). Then
\[
 \boxed{
 \begin{split}
 \sum_{m\ge1}4\sin^2(\pi m/N)r^{2m}|z_m|^2&\le A_c E_N(c),\\
 V_N&\le 8 e^{7c/2} A_c E_N(c).
 \end{split}}                                                      \tag{O2}
\]
Thus an open critical-energy bound
\(\limsup E_N(c)<1/(3e^{7c/2}A_c)\) at even **one** microscopic
radius suffices for a strict asymptotic deficit against \(8/3\).
If \(V_N\to8/3\) one necessarily has
\(\liminf E_N(c)\ge1/(3e^{7c/2}A_c)\) at **every** fixed c.
In particular open critical power \(o(N^2)\) in this regularization
would force \(V_N\to0\), not the CUE band. The constants are not
claimed optimal.

## O2. Exact original-matrix compression and differential equation

Write \(Q(z)=\det(I-zU)\). Choose any orthonormal eigenbasis and
a unit vector v with all coordinate moduli \(N^{-1/2}\) in that
basis. Let C be the compression of U to \(v^\perp\). This choice
makes \(v^*(I-zU)^{-1}v=Z(z)=\operatorname{tr}_N(I-zU)^{-1}\).
Cofactor expansion gives, for \(|z|<1\),
\[
 D(z)=\det(I-zC)=Q(z)Z(z)=Q(z)-\frac zN Q'(z).
                                                                    \tag{O3}
\]
Equivalently \(D(z)=z^{N-1}p'(1/z)/N\), so \(\operatorname{spec}C\)
is exactly the critical multiset. No eigenvector computation is
needed: D is also the arithmetic mean of the N codimension-one
principal minors of \(I-zU\) in **any** basis by the adjugate trace.
The comparison retains the square of the open trace after all
critical roots have been summed; it is not a sum of their moduli.

Set \(S=Z-1\), \(L=-(z/N)D'/D\), \(B=1-1/Z\).
Here \(S=\sum_{m\ge1}z_m z^m\),
\(L=\sum_{m\ge1}\operatorname{Tr}(C^m)z^m/N\), and
\(\operatorname{Re}Z>1/2\), so B maps the disk into itself.
Taking a logarithmic derivative in (O3) and differentiating B yields
\[
 S-L=\frac zN\,\frac{Z'}Z,\qquad
 \frac zN B'=B-(1-B)L.                                            \tag{O4}
\]
The essential point on \(|z|=r\) is the uniform bound
\[
 \left|S-L\right|
 \le\frac{r}{N(1-r^2)}
             \frac{2\operatorname{Re}Z-1}{|Z|}
 \le\frac{2r}{N(1-r^2)}
 =\frac1{N\sinh(c/N)}\le\frac1c .                                 \tag{O5}
\]
Indeed \(|Z'|\le N^{-1}\sum_j|1-z\lambda_j|^{-2}\) and
\((1-r^2)|1-z\lambda_j|^{-2}=2\operatorname{Re}(1-z\lambda_j)^{-1}-1\)
for the true eigenvalues \(\lambda_j\). This avoids any uniform
lower bound on the separation of the critical roots from the circle.

## O3. Recover the one-cell difference before undoing the Schur transform

Use normalized angular \(L^2\) on this same radius. Multiplication
by \(e^{-iNt}\) and (O4) give
\[
 \partial_t[e^{-iNt}B(re^{it})]
       =-iN e^{-iNt}(1-B(re^{it}))L(re^{it}).
\]
Write \(\Delta f(t)=f(t+2\pi/N)-f(t)\) on that circle.
The integrating factor is unchanged over one full cell. Minkowski,
rotation invariance of the norm and \(|1-B|\le2\) therefore give
\(\|\Delta B\|_2\le4\pi\|L\|_2\).
Call t good if both endpoint values of \(|L|\) are at most \(1/c\).
On good t both values of \(|Z|\) are at most \(1+2/c\) by (O5);
hence \(|\Delta S|\le(1+2/c)^2|\Delta B|\).
On the complement, writing \(L_+=L(re^{i(t+2\pi/N)})\),
\[
 |\Delta S|\le |L|+|L_+|+2/c\le3(|L|+|L_+|).
\]
The two disjoint costs in squared norm are at most
\(16\pi^2(1+2/c)^4\|L\|_2^2\) and \(36\|L\|_2^2\).
Parseval now gives the first line of (O2). On the prescribed
plateau \(4\sin^2(\pi m/N)\ge2,\ r^{2m}\ge e^{-7c/2}\)
and \(w\le16\), proving the second line.
The sine factor is intrinsic: for a regular N-clock, D is one
and all nonzero trace powers occur at multiples of N.

## O4. The open criterion is strictly stronger than a single low plateau

This is a comparison example, **not** the kicked map. For \(N=2q\)
use two regular q-clocks, with \(\omega=e^{2\pi i/6}\),
\[
             Q(z)=(1-z^q)(1-\omega z^q).
\]
Of the multiples of q only \(3q\) occurs on the positive plateau
and \(1+\omega^3=0\), so \(V_N=0\).
Yet \(D=1-(1+\omega)z^q/2\); the \(m=q\) term alone gives
\(E_N(c)\ge(3/16)e^{-c}\).

For **every odd dimension** \(N=2q+1\), including \(N=7^n\), multiply
the displayed Q by \(1-\xi z\) with \(|\xi|=1\) and \(\xi\) distinct
from the two q-clocks. For \(q\ge4\), only \(3q\) among multiples
of q occurs strictly inside the plateau, so only the extra atom
survives and \(V_N\le8/(3N)\) by the odd weight sum in TRACE-672.
On the other hand, the open coefficient identity gives
\[
 \operatorname{Tr}(C^q)=((1-1/N)\xi)^q+
                            q(1-q/N)(1+\omega).
\]
Indeed through degree q the polynomial D is
\(1-(1-1/N)\xi z-(1-q/N)(1+\omega)z^q\); take its log derivative.
Thus \(\liminf E_N(c)\ge(3/16)e^{-c}\). No inverse estimate from
this one plateau to the open budget can hold even for simple odd
spectra. The outstanding physical estimate is a bound for the
joint angular and radial distribution of the critical roots of the
**original** characteristic polynomial at distance \(O(1/N)\)
from the circle, not just orthogonality of first-return powers
on the entire infinite time axis.
