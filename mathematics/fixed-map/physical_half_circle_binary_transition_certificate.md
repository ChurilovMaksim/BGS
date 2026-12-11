# Direct finite cutoff: over 70% of the binary transitions stay in a half circle

**BGS-TRACE-539 (scoped).**

Use the [actual unmodified Floquet spectrum and optimal four-site binary
operation](physical_unmodified_optimized_marked_gap_witness.md). Let
$P_N=\rho_N([-1/4,1/4])$ be the probability that the *final* Floquet
phase after the operation is within a quarter turn on either side of
the *initial* phase, choosing the initial eigenstate uniformly. With
no assumption on the spectrum and **no long-time Egorov estimate**,
\[
 \begin{array}{ll}
 P_N>0.7016 & \text{every odd }N\ge4\cdot10^{16},\\
 0.74724<P_N<0.76859 & \text{every odd }N\ge10^{73}
 \end{array}                                                       \tag{1}
\]
at the actual fixed $\tau=10^{-80}$. A uniform independent final gap
would give $1/2$. Either convention at exactly a quarter turn satisfies
the same bounds. The estimated phases are those of $U_N$ itself, but
this is a phase-*transition* law weighted by a specified native operation,
not its unweighted two-level law. No finite-dimensional threshold (1)
is being asserted for every individual eigenstate. With the separate
marked eigenstate theorem, the limiting half-circle probability lies
in the second range also for a density-one set in every Floquet eigenbasis.

## Uniform physical lag estimates and centered finite Fourier aliases

Let $r_{h,N}(\tau)=\int e(hx)d\rho_N$ and $\lambda=3+2\sqrt2$.
For every positive integer $h$ and every odd $N\ge3$,
\[
      |r_{h,N}(\tau)-r_{h,N}(0)|<4000|\tau|\lambda^h .              \tag{2}
\]
To see this telescope the two true inverse adjoint propagations on $B$.
In normalized trace norm it costs
$|\tau|\sum_{j=0}^{h-1}\|[M^j A_N M^{-j},B]\|_1$ by unitary Duhamel.
For an ordinary integer Weyl $W_{K,L}$,
$\|[W_{K,L},B]\|_1\le8|L|+8\pi|K|$: translating the cyclic sign
mask costs at most eight times $|L|$, and translating the Weyl position
phase by four sites costs $N|1-e(-4K/N)|\le8\pi|K|$. Exact bare
covariance sends each nonconstant native mode $(k,l)$ to $T^j(k,l)$.
By $|k|\le9,|l|\le1$, both components are below $10\lambda^j$ in
modulus, using $T^j$ with diagonal $D_j=(\lambda^j+\lambda^{-j})/2$
and off-diagonals $2u_j,4u_j$ ($u_0=0,u_1=1,u_{j+1}=6u_j-u_{j-1}$).
The nonconstant native coefficient absolute sum is below 52 by FM-001.
The resulting bound per step is $<18000\lambda^j$, proving (2).

In the bare continuum set $c=4/\pi^2$, $r_0=1,r_{\pm1}=c,r_h=0$ for
$|h|\ge2$ (proved in the binary witness). In finite dimensions the
exact bare lag one differs from $c$ by at most $1/N^2$ using
$\sin x\ge x-x^3/6$, $x=\pi/(2N)$. A sharper alias-square estimate
at higher lags is, for $h\ge2$ and $N\ge2D_h$,
\[
                  |r_{h,N}(0)|\le 53(u_h/N)^2.                     \tag{3}
\]
Indeed only centered incoming frequencies $k$ with
$u_h k+D_h-1=mN$ can contribute to the bare Weyl matrix element.
The integer $m$ cannot vanish since $(D_h-1)/u_h$ is not integral
for $h\ge2$. Each $m$ comes from at most one $k$, and
$|k|\ge |m|N/(2u_h)$. Summation by parts on the cyclic Fourier
coefficient of the binary mask gives $|\widehat s_k|\le
8/(N|1-e(k/N)|)\le2/|k|$. Thus the sum of incoming squared weights
on this set is at most
$16(u_h/N)^2\sum_{m\ne0}m^{-2}<53(u_h/N)^2$. The centered receiving
indices likewise satisfy $u_hK-(D_h-1)=m'N$ by the reverse flight,
with the same square bound. The true bare permutation maps the incoming
indices injectively into the receiving indices, including its finite
midpoint phases of modulus one. Cauchy–Schwarz proves (3), with no
coprimality assumption on $u_h,N$.

Consequently for any real trigonometric polynomial of degree $H\ge2$
whose *nonconstant* coefficients all have modulus at most one, the
difference of its transitions at literal finite $N$ and the continuum
bare density $p_0(x)=1+2c\cos(2\pi x)$ is at most
\[
 \Delta_H=112(u_H/N)^2+10000|\tau|\lambda^H,\qquad N\ge2D_H.     \tag{4}
\]
Sum (2) geometrically in both signs, and (3) using $u_{h+1}>5u_h$
and the separate lag-one bound. The constant term cancels exactly.

## A one-sided polynomial certificate, without interval quadrature error

For each $m\ge1$ let $n=2m+1$, $H=4m$, and let $a_1,\ldots,a_m$
be the positive roots of $T_n(y)$, the Chebyshev polynomial. Set
$P(y)=\prod(1-y^2/a_i^2)$ and let $H_m(x)$ be the degree at most
$2m-1$ Hermite interpolant of $x^{-1/2}$ at all $a_i^2$, matching
values and first derivatives. Then the degree-$4m$ polynomial
\[
  L(y)=[1+yH_m(y^2)-P(y)^2]/2
\]
is a **pointwise lower bound** on $1_{y>0}$ on $[-1,1]$; the upper
bound $1-L(-y)$ covers $1_{y\ge0}$. Its absolute value is at most one.
For completeness use $x^{-1/2}=\pi^{-1}\int_0^\infty
t^{-1/2}(x+t)^{-1}dt$. For the integrand the exact Hermite error is
$\prod_i(x-a_i^2)^2/[(x+t)\prod_i(t+a_i^2)^2]$: subtracting this
from $(x+t)^{-1}$ gives the interpolating polynomial since its numerator
vanishes at $x=-t$. Integration of the finite interpolation data, or
linearity of the unique interpolation map, shows
$0\le1-yH_m(y^2)\le P(y)^2$ for $y>0$. Also
$|P(y)|=|T_n(y)/(n y)|\le1$ by $|\sin(nv)|\le n|\sin v|$, with the
value at zero by continuity. The claimed two one-sided bounds follow
by the oddness of $yH_m(y^2)$; $L(0)=0$. In particular nonconstant
Fourier coefficients of both composed tests at $y=\cos(2\pi x)$ have
modulus at most one.

The $n$ equal-weight Chebyshev nodes $\cos((2j-1)\pi/(2n))$, $1\le j\le n$,
integrate all polynomials of degree $\le2n-1=4m+1$ against the angular
cosine law exactly, by the finite cosine sums at modes $1,\ldots,2n-1$.
Thus they integrate $L(y)(1+2cy)$ exactly. Our lower polynomial is
one at every positive node, zero at every other node; the upper differs
only at zero (where it is one). Summing the $m$ positive cosines gives
$\frac12\cot(\pi/(4m+2))$. For every $m$ admissible in (4),
\[
 \frac{m+c\cot(\pi/(4m+2))}{2m+1}-\Delta_{4m}\ \le P_N\le\
 \frac{m+1+c\cot(\pi/(4m+2))}{2m+1}+\Delta_{4m}.                  \tag{5}
\]
For $m=5$, $u_{20}=361786555939836$, $D_{20}=1023286908188737$.
The lower ideal polynomial has mean $0.71080156\ldots$ and
$\Delta_{20}<0.009163$ for $N\ge4\cdot10^{16}$.
For $m=23$ the ideal bounds are $0.74727790\ldots,0.76855450\ldots$
and $\Delta_{92}<0.00002822$ for $N\ge10^{73}$. The accompanying
rational replay brackets $\pi,\cos,\sin$ using alternating series,
uses $\lambda^H=D_H+2\sqrt2u_H<D_H+3u_H$, and checks both threshold
inequalities outward without binary floating point. This proves (1).

## Two independently checkable small actual dimensions

This effect is not confined to unattainably large dimensions. At the
literal pin $N=5$ the half-circle probability differs by $<2\cdot10^{-77}$
from $0.779256958799988\ldots$ (the exact center is displayed below).
At $N=41$ it is within $3\cdot10^{-75}$ of $0.861936432623420\ldots$.
These dimension-specific conclusions do not claim a monotone onset:
for instance the scalar-kick $N=7$ has a different three-point law.

For $N=5,41$, the bare frequency matrix returns to identity mod $N$
after $P=6,5$ flights, respectively, as a direct integer power shows.
Since $T\equiv I\pmod2$, these are identity modulo $2N$ too. Exact
ordinary-midpoint covariance and the Weyl commutant imply $M^P$ is
scalar: bare gaps lie in $P^{-1}\mathbb Z/\mathbb Z$. The quarter-turn
cut boundaries lie strictly between these grid points. For $N=5$,
$T^{-3}$ has the opposite vertical frequency on $-4$, so $r_{3,5}(0)=0$.
The interpolation polynomial $F(x)=1/2+(2/3)\cos(2\pi x)-(1/6)\cos(6\pi x)$
is one at $0,\pm1/6$, zero at the other sixths. Thus exactly
\[
 P_5(0)=1/2+\tfrac23[5\sin(\pi/10)]^{-2}.
\]
All perturbed eigenvalues are within chordal $\epsilon=52N|\tau|$ of
some bare eigenvalue: $\|U-M\|\le\epsilon$ by the native Fourier norm
(the constant mode is zero) and the normal resolvent bound. Each actual
gap is then within $\epsilon/2$ in angular units of the bare gap grid
since $2|\sin\pi x|\ge4|x|_c$. This does not require resolving
eigenvectors inside nearly degenerate clusters. The indicator agrees
there with $F$ to within $8\epsilon/2$ by $\|F'\|_\infty<8$ and the
grid margin. Also $|r_{h,N}(\tau)-r_{h,N}(0)|\le2h\epsilon$ by elementary
unitary telescoping. With the two printed coefficients the total error
is less than $2000|\tau|$.

At $N=41$ the interior nodes are $0,\pm1/5$. Let $\phi=(1+\sqrt5)/2$,
$c_{41}=[41\sin(\pi/82)]^{-2}$. The second bare lag has just the
input $k=11$ and output $-11$: the actual integer image of $(11,-4)$ is
$(235,-332)$, differing from $(-11,-4)$ by *even* multiples of $41$ in
both entries. Thus there is no hidden half-phase and
\[
 r_{2,41}(0)=|\widehat s_{11}|^2=
 \left[\frac2{41}\frac{\sin(13\pi/41)}{\sin(15\pi/41)}\right]^2,
 \qquad P_{41}(0)=\frac35+\frac{2\phi}5 c_{41}
                              -\frac{2}{5\phi} r_{2,41}(0).
\]
The DFT evaluation permutes by $2x$, for which $11/2=-15\bmod41$;
the formula for $P_{41}(0)$ sums the five-point inverse Fourier expansion
on the three interior nodes. To control the literal pin take the sum of
$P^{-2}|\sum_{j=0}^{P-1}e(j(x-k/P))|^2$ over these interior nodes $k/P$.
It is between zero and one and equals the indicator at every node. Its
nonconstant Fourier coefficients have modulus at most one, so its
Lipschitz constant is $\le2\pi(P-1)P$. The preceding gap displacement
and lag telescoping, with these coefficient bounds, cost at most
$(\pi+2)P(P-1)52N|\tau|<3\cdot10^5|\tau|$. The supplied rational
replay brackets both exact bare centers without diagonalizing an
ill-conditioned nearly degenerate Floquet matrix.
