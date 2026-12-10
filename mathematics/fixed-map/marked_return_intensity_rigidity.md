# Algebraic-coupling rigidity of the actual coherent marked return intensities

Claim: **BGS-TRACE-388**.

For the frozen cat and original unit charges, fix any odd Pell period
\(r\ge23\), \(N=u_r\). For a positive scalar-return time \(m\in r\mathbb N\)
write
\[
 A_m(\tau)=|Y_m(\tau)|^2/N^2,\quad
 C_m(\tau)=|\operatorname{Tr}U_N(\tau)^m|^2/N^2,\quad R_m=A_m/C_m .
\]
Here \(Y_m\) is the coherent arithmetic average of the two opposite
[native marked traces](marked_energy_finite_all_time.md) **before** squaring;
the common unit phase has no effect on \(A_m\).

**Theorem.** For every nonzero real algebraic \(\tau\), including
\(10^{-80}\), all the \(C_m(\tau)\) and \(A_m(\tau)\) are positive. Each
\(A_m-C_m\), each \(R_m\), and each \(R_n-R_m\) for distinct positive
scalar returns is transcendental. In particular for **any single**
normalization \(\mu>0\), even the true classical normalization, at most
one scalar return on the entire infinite grid can satisfy
\(A_m/\mu^2=C_m\). This holds in particular at all but at most one of
the strict original \(N<m<2N\) return clocks in each such dimension.
Any finite nonzero nonnegative algebraic-weighted sum of raw contrasts
\(A_m-C_m\) at returns \(m\ge2r\) is also transcendental. Such clocks
exist in the strict band for every \(r\ge23\), since \(N>3r\).

These are precisely the bare scalar returns: if \(M^m\) is scalar,
phase-free Weyl covariance forces \(C^m=I\pmod N\). Since \(C^r=I\),
also \(C^d=I\) for \(d=\gcd(m,r)\), which is odd. The bare Pell identity
\(C^d-I=2u_d P^d\), \(P=((1,1),(2,1))\) unimodular, then forces
\(N\mid2u_d\). As \(N\) is odd and \(0<u_d<u_r=N\) for \(d<r\),
necessarily \(d=r\).

The proof certifies signs of *Taylor coefficients at zero*, **not**
signs or sizes of the actual nonzero-coupling differences. Distinct
ratios may approach one another or a common reference arbitrarily closely.
No estimate on the signed full-mask score, unbounded-dimensional limit,
CUE or BGS follows from this theorem.

## 1. Rational lifted shifts and an exact identity-transfer principle

Write \(\varepsilon=1+\sqrt2\), \(\lambda=\varepsilon^2\), and
\(\varepsilon^j=u_j+v_j\sqrt2\) for integer \(j\), including negatives.
With \(k=m-2\ell\), the *exact*, not truncated, native translations are
\[
 d_\ell=
 \begin{cases}
 (u_k/(2u_m),-v_k/(2u_m)),&m\text{ odd},\\
 (v_k/(2v_m),-u_k/(4v_m)),&m\text{ even}.
 \end{cases}                                                     \tag{1}
\]
Indeed multiply the two physical geometric-arm formulas by
\(\varepsilon^m\). Their numerators become
\(\varepsilon^k-\varepsilon^{-k}\) and
\(-(\varepsilon^k+\varepsilon^{-k})/\sqrt2\), with common denominator
\(2(\varepsilon^m-\varepsilon^{-m})\). Now
\(\varepsilon^{-k}=(-1)^k(u_k-v_k\sqrt2)\).
The least common denominator for the *whole lifted word* is exactly
\(2u_m\) at odd \(m\) (use \(k=1\)), and \(4v_m\) at even \(m\)
(use \(k=0\)). In particular \((d_0)_x=1/2\). Also
\(d_{\ell+1}=C^T d_\ell\) and \(d_m=d_0-(1,0)\), with
\(C=((3,2),(4,3))\) written by rows. The first relation follows by acting
with \(C^T\) on the stable/unstable arms, the second from (1). Equivalently
\((I-(C^T)^m)d_0=(1,0)\) independently proves rationality.

At any **rational charge** every translated raw Weyl coefficient in
\(G(w)=\operatorname{Op}_N g(\cdot+w/N)\) is algebraic: the multiplier
is the root of unity \(e^{2\pi i n\cdot w/N}\), and the native coefficients,
Weyl matrices and metaplectic matrix \(M\) have algebraic entries.
Every such Hermitian \(G(w)\) has algebraic eigenvalues and spectral
projections (interpolate on the distinct eigenvalues). Consequently
every finite phase-restored marked trace and central trace is a finite
sum of \(c e^{i\gamma\tau}\), \(c\in\overline{\mathbb Q}\),
\(\gamma\in\overline{\mathbb Q}\cap\mathbb R\). Their real-axis conjugates
have the same form by conjugating coefficients and changing the
frequencies' signs. So does every polynomial in finitely many of them
over \(\overline{\mathbb Q}\), including traces at different finite
dimensions and word lengths. At any nonzero algebraic real \(\tau_0\)
such a polynomial vanishes **iff it is identically zero**: group
equal frequencies and apply [Lindemann–Weierstrass](https://arxiv.org/pdf/2306.14352v2#page=14) to the distinct
algebraic numbers \(i\gamma\tau_0\). A nonconstant such polynomial can
never take an algebraic value at \(\tau_0\), by subtracting that value.
This step does not put the infinite classical edge, its \(\mu\), or the
specified transcendental mask coefficients into the algebraic class.

## 2. A finite, exact second jet and the first scalar return

Write \(\operatorname{tr}=\operatorname{Tr}/N\) and
\[
 S_s=\sum_{\ell=0}^{m-1} M^\ell G(s d_\ell)M^{-\ell},\quad
 G^\#=r^{-1}\sum_{\ell<r}M^\ell G(0)M^{-\ell},\quad S_0=mG^\# .
\]
Since \(M^m\) is scalar and every translated symbol is traceless here
(the 32 nonzero native labels do not alias zero), the zero-order phased,
normalized traces have common value 1 and their first derivatives vanish.
After removing the common scalar, the trace of the ordered word has
coefficient \(-N^2\operatorname{tr}(S_s^2)/2\) at \(\tau^2\):
the two orders of each quadratic insertion agree **under the trace**.
Set
\[
 H_m=N^2[S_0-(S_++S_-)/2],\quad B_m=(S_+-S_-)/2 .
\]
It follows before any asymptotic replacement that
\[
 D_m=[\tau^2](A_m-C_m)=
 2m\operatorname{tr}(G^\# H_m)-N^{-2}\operatorname{tr}(H_m^2)
                                  -N^2\operatorname{tr}(B_m^2).       \tag{2}
\]
In particular the odd, first-order displacement does not silently drop
out of the second-order coherent intensity.

For the special first return there is an exact arithmetic sign:
\[
 D_r=-\frac7{10^6}N^2[1-\cos(2\pi/N)]\in(-0.00014,0).              \tag{3}
\]
To see this, expand
\(N^2[\operatorname{tr}S_0^2-(\operatorname{tr}S_+^2+
\operatorname{tr}S_-^2)/2]\) by orthogonality of native modular Weyl
labels. Every ordered pair of insertions with
\(C^\ell n=C^{\ell'}n'\bmod N\) contributes
\[
 N^2\Re(g_n\overline{g_{n'}})
 [1-\cos(2\pi(n\cdot d_\ell-n'\cdot d_{\ell'})/N)].
\]
The [native orbit calculation](uniform_orbit_overlap.md) shows that in
one period there are no self-returns except equality of times.
The only different labels sharing an orbit are
\(n=(1,-1)\), \(n'=Cn=(1,1)\), their negatives and reversals;
for each of the four ordered pairs
\(\Re(g_n\overline{g_{n'}})=-7/4{,}000{,}000\).
In the forward orientation \(\ell'=\ell-1\bmod r\).
All nonwrap phases agree since \(d_\ell=C^T d_{\ell-1}\); at the lone
wrap \(n\cdot(d_0-d_r)=1\), or \(-1\) after negation or reversal.
This yields (3); use \(1-\cos x\le x^2/2\) for the numerical lower
bound.

## 3. Distinct jets on the full infinite scalar grid

Use the compatible early and late arms
\((w,k)=(\lambda^{-j}u,j),(\lambda^{-j}s,-j-1)\) for \(j\ge0\), with
\(u=(1/2,-1/(2\sqrt2))\) and
\(s=-\lambda^{-1}(1/2,1/(2\sqrt2))\).
Let \(H_\infty,B_\infty\) be the corresponding sums of the
\(M^k\)-conjugates of
\[
 H(w)=N^2[G(0)-(G(w)+G(-w))/2],\quad B(w)=(G(w)-G(-w))/2 .
\]
The [physical Hessian computation](pell_centered_mark_contact.md)
gives \(K_N=r\operatorname{tr}(G^\# H_\infty)\ge39.69\):
all orbit contributions are nonnegative, and the two labels \((\pm7,0)\)
at \(w=u\) give this lower bound alone. The following comparison uses
only geometrically weighted *linear* sums, not the infinite
coupling-dependent edge operator.

Put \(h=\lfloor m/2\rfloor\), \(a=\lambda^{-1}<1/5\). Retain the
first \(h\) pure arms at each end, using zero at the odd midpoint.
The sum of omitted pure-arm norms is \(\le(3/4)a^h\);
the discrepancy of these truncations from the exact finite arms is
\(\le (3/4)(a^h+a^m)/(1-a^m)\). Indeed each unretained numerator
term lies in an arm tail and the common denominator changes each
retained term by \(a^m/(1-a^m)\). The total including infinite tails
is \(<4a^h\). Since \(M^m\) is scalar, an end conjugate by \(M^\ell\)
equals conjugation by \(M^{\ell-m}\) exactly. With the verified native
constants \(C_1<48,C_2<2050\), the Lipschitz bounds for \(H,B\)
on \(\|w\|_\infty,\|v\|_\infty\le1\) are \(2050\) and \(48/N\):
for \(H\) the stronger bound is
\((C_2/2)(\|w\|_\infty+\|v\|_\infty)\). Therefore
\[
 \|H_m-H_\infty\|\le8200a^h,\qquad
 \|B_m-B_\infty\|\le192a^h/N .
\]
Both versions have norms \(\le1025\) and \(\le48/N\), respectively,
because the sums of displacement norms are \(<1\).
Write \(Q_\infty=\operatorname{tr}(H_\infty^2)/N^2+
N^2\operatorname{tr}(B_\infty^2)\). Since \(\|G^\#\|<2\),
\(N\ge318281039\) and \(m\ge23\), (2) implies
\[
 |D_m-(2mK_N/r-Q_\infty)|
 \le [32800m+2\cdot1025\cdot8200/N^2+2\cdot48\cdot192]a^h
 \le 52000m5^{-\lfloor m/2\rfloor}<0.025 .
\]
The last majorant is maximal for \(m\ge23\) at \(m=23\), by
checking consecutive odd/even pairs. For any two grid times \(n>m\)
this gives \(D_n-D_m>2(39.69)-0.05>79\). In particular (3) shows
\(D_m>0\) at every \(m\ge2r\).

## 4. Eliminate the unknown common normalization before transferring

At \(\tau=0\), \(A_m=C_m=1\), all first derivatives vanish. Neither
intensity can vanish at an algebraic nonzero coupling by part 1.
For any algebraic candidate \(b\) for \(R_m\),
\(A_m-b C_m\) has nonzero constant term unless \(b=1\), and then its
quadratic coefficient is the nonzero \(D_m\). Likewise a hypothetical
algebraic value \(b\) for \(R_n-R_m\) would force
\[
 A_n C_m-A_m C_n-b C_m C_n=0 .
\]
At zero its value is \(-b\), and when \(b=0\) its quadratic
coefficient is \(D_n-D_m\ne0\). The transfer principle excludes either
identity at nonzero algebraic coupling. The raw contrast or any stated
positive-weight combination has zero constant and a nonzero quadratic
coefficient, hence is transcendental. These implications compare the
actual normalized **pointwise** scores, without transferring any
classical normalization or mask through Lindemann–Weierstrass.

For a fixed grid time even the family \(1,\ A_m(t)-C_m(t)\) over
**distinct positive algebraic** \(t\) is linearly independent over
\(\overline{\mathbb Q}\): the nonconstant real exponential polynomial
has a nonzero largest positive frequency, which only the largest dilation
can produce in a proposed finite relation among the functions at \(ts\).
Apply the same identity-transfer at \(s=1\). This compares varying
couplings, not distinct times at a single coupling.

**Reproducibility.** [The exact replay](../../computations/verification/replay_marked_return_intensity_rigidity.py) compares
6,105 shifts with the geometric words in exact quadratic-field arithmetic,
checks the 110 exact minimal denominators, and independently expands the
raw Weyl squares for 16 actual returns in six Pell dimensions (including
\(r=105\)). It verifies the first-return cosine coefficient exactly and
ten separated return jumps by rational cosine enclosures, not huge matrix
diagonalization or floating subtraction. [The Lean module](../../formalization/Bgs/MarkedReturnGridRigidity.lean)
checks the symmetric Hilbert-space jet identity, both rational shift
recurrences, and the error threshold for every integer \(m\ge23\).
It does not formalize the phase-restored word, native orbit theorem,
analytic estimates, or Lindemann–Weierstrass.
