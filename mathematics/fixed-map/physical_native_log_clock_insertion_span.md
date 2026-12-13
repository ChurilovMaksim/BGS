# A uniform logarithmic clock span and three-length covariance recovery

**BGS-TRACE-694.** Work with [the cyclic frame, B1–B15](physical_native_cyclic_insertion_frame.md) for the literal fixed map at zero character, odd N.
This argument uses the exact integer adjoint and finite orthogonality;
it does not require the stationary-phase analysis of a growing family
of one-step sheets. Put
\[
  D=\lfloor(\log N)/100\rfloor,\quad
  \mathcal J=\{-D,\ldots,D\},\quad
  \mathcal J_*=\{j\in\mathbb Z:1\le |j|\le D+3\},\quad
  z_j=\tau_N(U^j),\quad A_j=U^j-z_j I.
\]
Write \(a^{(j)}_v=\tau_N(W_v^* A_j)\) on centered nonzero Weyl
labels, extended by zero to the integer cover. For
\(p\in\mathbb C^{\mathcal J_*}\), put
\(A(p)=\sum p_j A_j,\ a(p)=\sum p_j a^{(j)}\). For any
\(5N/4\le k\le2N\) let
\[
 \alpha_{k,j}(X)=\sum_{v\in\mathcal D_N}a^{(j)}_v\beta^v_{k,X},
 \qquad
 \boldsymbol\alpha_k(X)=(\alpha_{k,j}(X))_{j\in\mathcal J_*}.
\]
Thus \(N^{-1}\sum_X\alpha_{k,j}(X)=z_{k+j}-z_j z_k\), with j
allowed to be **positive or negative**.

## E1. Summability in operator norm on the entire span

Uniformly at those lengths, on either all bare labels or just the
primitive ones,
\[
 \boxed{\quad\sum_{l=0}^{k-1}\left\|
       \sum_X\boldsymbol\alpha_k(L^lX)\boldsymbol\alpha_k(X)^*
                       \right\|_{\rm op}\le C.\quad}                 \tag{E1}
\]
In particular even the supremum over *different* unit clock
polynomials on the two shores, chosen afresh at each lag, is summable.
There is no loss proportional to the dimension. The omission of
\(j=0\) in the definition of the span means the scalar projection is
zero at that exponent, not that a target covariance must omit its
central clock.

**Uniform short-flight localization.** Use the twisted integer Weyl
algebra with its product from B3; write its basis as \(E_v\).
On its absolutely summable sequences, \(\mathcal V\) in B1 is a
star-automorphism: the linear matrix preserves the integral symplectic
form and the kick is conjugation by the exponential of the physical
finite symbol in this algebra, by [TRACE-500 (2)](physical_native_weyl_small_deck_classes.md).
The exponential series converges absolutely for each fixed N.
The map \(E_v\mapsto W_v\) is a star homomorphism, intertwining
\(\mathcal V\) with \({\rm Ad}_U\) at zero character. Left and right
multiplication by \(\mathcal V^t E_b\) on the cover are isometries:
conjugate the corresponding unitary shifts by the unitary
\(\mathcal V^t\).

For every \(0\le t\le2D+6\), \(\|b\|_\infty\le N^{1/4}\),
\(\mathcal V^t E_b\) admits an approximation supported on
\(\|v\|_\infty\le N^{1/3}\) with counting \(\ell^1\) error at most
\(C N^{-16}\). For \(b=0\) this is exact. Otherwise, in (B9)
replace \(J=\lceil\log N\rceil\) by any integer \(K\ge J\), obtaining
\(\Psi_K\). The approximation \(\Psi_K^t E_b\) has \(\ell^2\)
error \(\le C t e^{-18K}\) and support radius at most
\(C6^t(\|b\|_\infty+K)\) by the forward recurrence after (B10).
For \(K=J\) this is smaller than \(N^{1/3}\) for large N, since
\(1/4+.02\log 6<1/3\).
Consecutive approximants at K and \(K+1\) differ in \(\ell^1\) by
at most \(Ct6^t(\|b\|_\infty+K+1)e^{-18K}\) by Cauchy over their
supports. Summation gives the claimed \(\ell^1\) bound, since the
\(\ell^2\) limit identifies the sequence. In particular all later
finite reductions of such columns have the same error bound in
operator norm and there is no uncontrolled sum over aliases.

**The finite momentum law.** Put
\(u^{(j)}_v=\tau_N(W_v^* U^j)\) for centered v **including** zero.
For \(1\le|j|\le2D+6\) and \(0<\|b\|_\infty\le N^{1/4}\),
\[
 \left|\sum_v|u^{(j)}_v|^2 e_N(-\sigma(b,v))\right|
   =\left|\tau_N(U^{-j}W_b U^j W_b^*)\right|
   \le e^{-22|j|-\|b\|_\infty/10}+C N^{-16}.                        \tag{E2}
\]
Indeed the trace is the diagonal matrix element of the j-step
finite adjoint at label \(-b\), by cyclicity. For negative j take
the conjugate of the corresponding positive diagonal element.
For positive j the short-flight approximation just proved makes
this the integer diagonal up to \(O(N^{-16})\): the kept support
is inside the centered square. [TRACE-501 (2)](physical_native_weyl_deck_eighty_percent.md)
gives the bound on that diagonal, with cancelling endpoint weights.
At b zero the sum is exactly one.

It follows that, uniformly over all square centers in the torus
of \(v/N\), the \(|u^{(j)}|^2\) mass of any box of radius
\(\rho\ge N^{-1/4}\) is \(O(\rho^2)\); a coordinate strip has
mass \(O(\rho)\). To see this take a product of the one-dimensional
kernels
\[
   q^{-2}\left|\sum_{a=0}^{q-1}e(a x)\right|^2,\qquad
   q=\max(1,\lfloor(4\rho)^{-1}\rfloor),
\]
translated to the desired center. Each is bounded below by a
positive constant on its interval, has Fourier coefficients of
absolute sum one and maximum \(1/q\). For (E2) use the signed
coordinate permutation corresponding to \(\sigma\), and sum the
exponential in b. One factor suffices for a strip. In particular
\[
        \max_{1\le|j|\le2D+6}|z_j|\le C N^{-1/4}.                   \tag{E3}
\]
No optimal short trace bound is needed.

For \(j,h\in\mathcal J_*,\ j\ne h\), also uniformly at
\(\|b\|_\infty\le N^{1/4}\),
\[
       |\tau_N(U^{-j}W_b U^h W_b^*)|\le C N^{-1/4}.                  \tag{E4}
\]
For \(h>0\) move factors cyclically to pair \(U^{h-j}\) with
\(W_b({\rm Ad}_{U^h}W_b^*)\). For \(j<0\) one can instead pair it
with \(W_b^*({\rm Ad}_{U^{-j}}W_b)\). In the remaining case take
the conjugate, interchanging j and h and replacing b by \(-b\).
The paired unitary in each case has a Weyl approximation with
support radius at most \(2N^{1/3}\) and negligible error by the
short-flight bound. Its normalized Hilbert–Schmidt norm is one.
Apply Cauchy and the box estimate for \(U^{h-j}\) at
\(\rho=N^{-1/4}\), which contains all the needed frequencies.

For \(\|p\|_2\le1\) these estimates give \(\|a(p)\|_2\le C\) and
\[
 \left|\sum_v|a(p)_v|^2e_N(-\sigma(b,v))\right|
 \le {\bf1}_{b=0}+{\bf1}_{b\ne0}e^{-22-\|b\|_\infty/10}
                                      +C D N^{-1/4}                 \tag{E5}
\]
in the same range: the off-diagonal sum uses \(\|p\|_1^2\le C D\),
and removing the zero coefficient costs
\(|\sum p_j z_j|^2\le C D N^{-1/2}\).
The mass of this vector within distance \(3N^{1/3}\) of the
centered-square boundary in integer units is \(O(D N^{-1/4})\),
using the two coordinate strip tests of width \(N^{-1/4}\) in
the scaled torus.

**Transport without a seam loss of order one.** For \(0\le t\le D\)
and the same b, the Fourier moment of the full integer vector
\(\mathcal V^{-t}a(p)\) is
\[
 \begin{split}
 \sum_{v\in\mathbb Z^2}|(\mathcal V^{-t}a(p))_v|^2e_N(-\sigma(b,v))
    &=\left\langle a(p),{\rm Ad}_{\mathcal V^t E_b} a(p)\right\rangle\\
    &=\tau_N(A(p)^*\,{\rm Ad}_{U^t W_b U^{-t}} A(p))
                               +O(\sqrt D\,N^{-1/8})\\
    &=\tau_N(A(p)^*\,{\rm Ad}_{W_b} A(p))
                               +O(\sqrt D\,N^{-1/8}).              \tag{E6}
 \end{split}
\]
Indeed the first identity is the integer automorphism and the
Weyl character identity. For the second, trim the boundary of
\(a(p)\) just estimated on both sides of the comparison. Unitarity
bounds the combined cost by \(C\sqrt D\,N^{-1/8}\). Replace the
conjugator in both calculations by the supported approximation;
the \(\ell^1\) error controls multiplication in both Hilbert spaces,
and all exact factors have operator norm one. Products on the
trimmed input then stay in the centered square, so the two scalar
products agree exactly. Finally \(A(p)\) commutes with U. This
comparison only controls integer momentum **modulo N**, which is
enough for an upper bound on the actual central box.

In particular, for \(0\le t\le D\), (E5)–(E6) and the same two
Fejér kernels imply
\[
 \left\|{\bf1}_{\|v\|_\infty\le8N2^{-t}}\,Q^{-t}a(p)\right\|_2
                              \le C 2^{-t}.                         \tag{E7}
\]
Here \(Q^{-t}a(p)=\mathcal V^{-t}a(p)\); the squared-mass error
\(O(\sqrt D\,N^{-1/8}+D N^{-1/4})\) is \(o(4^{-D})\).
Large boxes are harmless by the uniform norm bound.

**Summation.** For \(1\le l\le6J\) let \(t=\min(\lfloor l/2\rfloor,D)\).
By (B10), every retained path of \(\Psi_J^l\) between two centered
labels is in the box of (E7) at date \(l-t\), as \(2^D J=o(N)\).
Insert that projection exactly there. Replace the last t flights
by \(Q^t\) at cost \(O(N^{-17})\) by (B9), and use (E7) on the
left test vector. The first \(l-t\) flights have bounded norm.
This proves
\[
   \sup_{\|p\|_2,\|q\|_2\le1}
   |\langle a(p),Q^l a(q)\rangle|
               \le C(2^{-\min(\lfloor l/2\rfloor,D)}+N^{-17}).
\]
The right sides sum to \(O(1)\), since \(J2^{-D}=o(1)\).
Use adjoints for negative l, (B8) for longer flights and (B7)
with its transposed indices for the lag Gram. Testing against any
two clock polynomials gives exactly the corresponding bilinear
contraction (with the conjugate coefficient vector if the test is
written as a row adjoint). The exponential errors from (B7) remain
negligible since the centered coefficient vectors have \(\ell^1\)
norm \(O(N)\). Removing imprimitive labels costs exponentially
little in operator norm by the squared-mass argument of B6.
This proves (E1).

## E2. Three root lengths, with no missing scalar direction

At \(m\in I_N\) let \(\mathbf y_m=(z_{m+j})_{j\in\mathcal J}\).
For \(s=1,2,3\) and \(j,h\in\mathcal J\setminus\{s\}\), form
\[
 D^s_{jh}=\frac1{N^2}
       \sum_{\substack{X,Y\in G_{m+s}\ {\rm of\ least\ period}\ m+s\\
                    X,Y\ {\rm on\ distinct\ bare\ orbits}}}
      \alpha_{m+s,j-s}(X)\overline{\alpha_{m+s,h-s}(Y)} .
\]
One may additionally delete the families (B12), even separately
for each pair of insertion labels, by the same absolute estimate.
All three lengths are in \([5N/4,2N]\) for large N.
Let \(s=s(j,h)\) be the first member of \(\{1,2,3\}\) different
from both j and h, and define the assembled matrix and linear map
\[
 \begin{split}
     D^\circ_{jh}&=D^{s(j,h)}_{jh},\\
   (\mathcal T C)_{jh}
       &=z_{j-s} C_{sh}+\overline{z_{h-s}}C_{js}
                          -z_{j-s}\overline{z_{h-s}}C_{ss}.
 \end{split}
\]
Then \(\|\mathcal T\|_{{\rm op}\to{\rm op}}=o(1)\), and
\[
 \boxed{\qquad
   \sup_{m\in I_N}
     \left\|\mathbf y_m\mathbf y_m^*
                 -(I-\mathcal T)^{-1}D^\circ\right\|_{\rm op}
                  \le C N^{-2}.\qquad}                              \tag{E8}
\]
In particular the sum of these operator errors over the entire
band is \(O(1/N)\). This holds simultaneously for any adaptive
pair of unit vectors at each m, including the central coordinate
and all distinct neighboring-clock covariances.

Indeed for fixed s put \(d^s_j=z_{m+j}-z_{j-s}z_{m+s}\).
The matrix \(d^s(d^s)^*\) is the corresponding **full** root sum.
By (E1), its primitive same-orbit portion has operator norm \(O(N^{-2})\).
For the imprimitive mixed shores use (W17) exactly as in B6 for each
Weyl entry, and absorb the polynomial factors from summing and
taking the clock operator norm. Thus
\(\|D^s-d^s(d^s)^*\|_{\rm op}\le C N^{-2}\) on the coordinates
other than s. The three pivot masks have bounded Schur multiplier
norm: they are respectively the square avoiding 1, the square
avoiding 2 minus the square avoiding both 1 and 2, and the two
entries \((1,2),(2,1)\). Each rectangle acts by orthogonal
projections on the left and right. Patching the three error bounds
therefore loses only a fixed factor. For a fixed s the map in the
second line is a sum of rank-one terms, with total operator bound
\((2\|b^s\|_2+\|b^s\|_2^2)\|C\|_{\rm op}\), where
\(b^s_j=z_{j-s}\) off s and \(b^s_s=0\).
By (E3), \(\|b^s\|_2\le C\sqrt D\,N^{-1/4}\), so after patching
\(\|\mathcal T\|_{{\rm op}\to{\rm op}}=o(1)\).
For \(C=\mathbf y_m\mathbf y_m^*\), the exact expansion of
\(d^s_j\overline{d^s_h}\) is \(((I-\mathcal T)C)_{jh}\) on the
assigned entries. Inverting proves (E8).

The inverse correction need not be discarded and uses only known
short clock traces; in particular this reasoning assumes no bound
on the energy of the original plateau. The result gives no
evaluation of a weighted off-diagonal covariance, nor of the
positive-scale contribution of the remaining distinct orbits.

## E3. The actual surviving diagonal on a growing clock span

Use the notation of (E1)–(E8), (D8)–(D12). For every nonzero
integer j set, on real lifts,
\[
 \begin{split}
 P_j(z)&=-J(F^{-j}z-z),\\
 I_{j,r}&=\int_{[0,1)^2}\sum_{w\in\mathbb Z^2}
       {\bf1}_{C_*}(P_j(z)+w)\,
       {\bf1}_{C_*}(P_j(F^r z)+T^r w)\,dz,\\
 \mathfrak c_j&=1+2\sum_{r=1}^\infty I_{j,r},
 \qquad C_*=[-1/2,1/2]^2,\qquad J(x,y)=(y,-x).
 \end{split}
\]
The integrand is periodic by deck equivariance; \(\mathfrak c_{-1}\)
is (D8)'s constant and \(\mathfrak c_j=\mathfrak c_{-j}\) by
interchanging the two endpoints and reversing w. Write
\(c_*=1.60057764229914422383586211494\). Then
\[
  \sup_{j\in\mathbb Z\setminus\{0\}}|\mathfrak c_j-c_*|<10^{-29},
 \qquad
 \sup_{5N/4\le k\le2N}
 \left\|\sum_{\substack{X,Y\in G_k^{\rm prim}\\Y\in\{L^lX:0\le l<k\}}}
   \boldsymbol\alpha_k(Y)\boldsymbol\alpha_k(X)^*
       -\operatorname{diag}_{j\in\mathcal J_*}(\mathfrak c_j)
                                              \right\|_{\rm op}=o(1).
                                                                    \tag{E9}
\]
In particular the off-diagonal same-orbit matrix tends to zero
in operator norm, not just at each fixed pair of exponents.

Let \(D_k^{\rm dist}\) denote
\(N^{-2}\sum\boldsymbol\alpha_k(X)\boldsymbol\alpha_k(Y)^*\)
on all ordered primitive pairs on **distinct** bare orbits, with no
other mask, and put \(\mathbf d_k=(z_{k+j}-z_j z_k)_{j\in\mathcal J_*}\).
Then
\[
 N^2D_k^{\rm dist}=N^2\mathbf d_k\mathbf d_k^*
               -\operatorname{diag}(\mathfrak c_j)+o_{\rm op}(1).
                                                                    \tag{E10}
\]
In decreasing eigenvalue order, every index
\(2\le a\le|\mathcal J_*|\) satisfies, for all sufficiently large N,
\[
       \boxed{\quad |N^2\lambda_a(D_k^{\rm dist})+c_*|<10^{-28}\quad}
                                                                    \tag{E11}
\]
uniformly at **every** such clock. Thus an entire growing subspace of
the remaining signed distinct-orbit form is strictly negative. Only
one eigenvalue is left uncontrolled by this argument. The precision
is asymptotic with no effective onset assertion for (E11); only the
constants in (E9) have a finite numerical enclosure. In particular
this does not give a band limit for the top eigenvalue or the
original form factor.

### Uniform lifted graph moments

For a fixed smooth symbol \(b(p,x)\) compactly supported in p use the
quantization of (D4) and write \(B(p,z)=b(p,z+Jp/2)\). Define
\(a_j^\infty(v)=\tau_N(W_v^* U^j)\) on all integer lifts. With the
same Fourier periodization as in (D10), the matrix of moments is
\[
 \left(\langle a_j^\infty,\operatorname{Op}_N(b)a_h^\infty\rangle
                                                    \right)_{j,h}
    =\sum_{\ell,d}\widehat B(\ell,d)
        \left(\tau_N(U^{-j}W_{-J\ell}W_d U^h W_{J\ell})\right)_{j,h}.
                                                                    \tag{E12}
\]
Indeed the proof of (D10) applies to a different power on each
shore: the ordinary alias signs are unchanged. Each matrix on the
right has operator norm bounded by an absolute constant, since
\(p\mapsto\sum_{j\in\mathcal J_*}p_j U^j\) has bounded synthesis
norm into normalized Hilbert–Schmidt space by (E3), and left and
right Weyl multiplication are unitary. Consequently a fixed finite
Fourier truncation gives arbitrarily small operator error **uniformly
in the dimension of this span**.

For fixed \(\ell,d\), all off-diagonal entries are \(O(N^{-1/4})\)
by the proof of (E4): the two exterior fixed Weyls there may be
unrelated, since it is only their support after one short forward
transport and multiplication that was used. This is \(o(1)\) in
operator norm as \(|\mathcal J_*|=O(\log N)\).
At a fixed \(h=j\), finite-time Egorov as in (D10) gives the limit
\[
          \int_{\mathbb T^2}e(d\cdot z+\ell\cdot P_j(z))\,dz.         \tag{E13}
\]
In fact the diagonal error tends to zero **uniformly** over
\(j\in\mathcal J_*\). For the proof set \(a=d-J\ell,\ b'=J\ell\).
If just one of these is zero, the diagonal trace and integral vanish
for all sufficiently large N and every j, by orthogonality and area
preservation. If both are zero they are one. Otherwise, up to a
unit scalar the trace is the matrix element of the j-step finite
adjoint between nonzero fixed Weyl labels \(b'\) and \(-a\).
For \(j>0\), the short-flight localization before (E2) and the
endpoint weight ratio in TRACE-501 (2) give an upper bound
\(C_{a,b'} e^{-22j}+O(N^{-16})\); for \(j<0\) interchange the
endpoints by adjointness. Taking first the fixed-j limit gives
that same exponential bound without error on (E13).
This proves uniformity by splitting at a large fixed \(|j|\).
For fixed negative times the Egorov statement follows also by
adjointness on the two fixed test modes and the change of variable
by the area-preserving map. In particular the sign in (E13) agrees
with the positive \(Fz\) endpoint at \(j=-1\).

By the absolute Fourier tails, (E12) therefore equals the diagonal
matrix with entries
\[
        \int_{[0,1)^2}\sum_w
          b(P_j(z)+w,z+J(P_j(z)+w)/2)\,dz
\]
up to \(o_{\rm op}(1)\). Here the number of w at any one z is
bounded by the size of the fixed support, not by the size of
\(P_j(z)\) on the real cover.

### A uniform density estimate

We record a stronger version of (E2) for the limiting density.
For \(b\ne0\) and every \(j\ne0\),
\[
 \left|\int e(b\cdot P_j(z))\,dz\right|
             \le 10^{-67} e^{-2|j|-\|b\|_\infty/10}.                 \tag{E14}
\]
Indeed use (E13) at \(d=0,\ \ell=b\). This is a fixed-label
diagonal of the finite adjoint, up to taking its conjugate, so its
limit is controlled by the integer diagonal with vanishing alias
error as before. In the proof of TRACE-501 (2) now use weight
\(H(v)=\exp(|s(v)|-|u(v)|)\) and the auxiliary absolute series at
amplitude \(t_0=10^{-13}\). The bare logarithmic drop is
\(\Delta(v)\ge2\sqrt2\) and
\(\Delta(v)\ge (4/5)\|v\|_\infty\). Each generator shift costs
at most \(e^{18}\) in weight. Exactly as in that proof, the
kick logarithmic cost is at most
\(2W e^{18} t_0\|Tv\|_\infty<.005\|v\|_\infty\), since
\(W<50,\ \|T\|_\infty=7,\ 9W e^{18}t_0<1/2\).
Thus the absolute weighted column for a nonzero input is bounded by
\(e^{-2-\|v\|_\infty/10}\) (allocate three quarters of the drop
to the constant and one quarter to the norm).
No nonzero integer label returns to itself under a positive bare
power, so each actual returning path contains at least one generator
shift. Returning to the literal amplitude pays the additional factor
\(10^{-80}/t_0=10^{-67}\), and the diagonal endpoint weights cancel.
This proves (E14); the auxiliary amplitude is only a positive
majorant, not a change of physical map.

It follows by Fourier inversion that the image of normalized
area under \(P_j\bmod\mathbb Z^2\) has density differing from one
in sup norm by less than \(10^{-63}\), uniformly in j. Indeed
\(\sum_{b\ne0}e^{-\|b\|_\infty/10}
  =8e^{-1/10}/(1-e^{-1/10})^2<1000\).
In particular both centered-square boundaries in \(I_{j,r}\)
have area zero.

### Passing to the two sharp cutoffs

Let \(\chi\) be the compact smooth approximation of the centered
square in (D12), and fix \(r>0\). The identity (D12) holds in
operator norm for the full matrix with left vector \(a_j^\infty\)
and right vector \(a_h^\infty\), with the same symbol
\(\chi(p)(\chi\circ\Phi^r)(p,x)\). Here are the details that
avoid needing a pointwise cap uniform in j. For any unit coefficient
vector, \(a^\infty=\sum p_j a_j^\infty\) is invariant under
\(\mathcal V^{\pm1}\) coefficientwise, by the same calculation as
for \(U^*\) since all powers commute with U. On any translate of
a fixed compact box in \(v/N\), its \(\ell^2\) norm is uniformly
bounded: cover the box by boundedly many fundamental squares and
use aliases, Parseval and the synthesis bound following (E12).
Its global sup norm is bounded as well. Thus in (D12) the absolute
row tail \(e^{-rN}\) preceding the large cutoff \(\chi_R\) gives
an \(\ell^2\) error \(O(N e^{-rN})\) on the first compact support.
The Egorov comparison (D4) acts on two bounded-norm vectors. After
that comparison remove \(\chi_R\) on the right by summing
\(\sup_p|b_d(p)|\) over \(|d|\gtrsim N\): for each shift the
inner sum of absolute vector products on the compact output is
bounded by a constant by Cauchy and the translated-box bound.
All errors are uniform in the two unit vectors.

On the surface in (E12) the initial endpoints are
\(z,\ F^{-j}z+Jw\), so the output momentum of \(\Phi^r\) is exactly
\(P_j(F^r z)+T^r w\). Thus the smooth diagonal limit is \(I_{j,r}\)
with the two cutoffs replaced by \(\chi\). Sending the boundary
width \(\epsilon\) to zero is uniform: on the matrix side (E5)
gives squared boundary mass \(O(\epsilon+D N^{-1/4})\) for any unit
polynomial, in the iterated limit (take N large first for fixed
\(\epsilon\)); the zero term removed in forming \(a(p)\) costs
\(O(\sqrt D\,N^{-1/4})\) in norm by (E3). On the integral side
use (E14) at \(P_j(z)\) and \(P_j(F^r z)\) modulo one and the bounded
number of contributing w from the first compact support. This
proves that the matrix
\((\langle a^{(j)}, Q^{-r} a^{(h)}\rangle)_{j,h}\) equals
\(\operatorname{diag}(I_{j,r})+o_{\rm op}(1)\) for fixed r, and so
does its adjoint. At zero lag the corresponding limit is the identity
by (E3) and Parseval. The tails of the matrix series are uniformly
negligible in the iterated limit by the summation proof of (E1)
and the classical bound below. Applying (B7), counting each sign
of each lag once as in (D9), and removing imprimitive labels as in
B6 proves the matrix statement of (E9). Equation (E10) follows
from the full product and (W17).

### Uniform classical tail and enclosure

For \(p_0=P_j(z)+w\) put \(p_i=P_j(F^i z)+T^i w\). Equivalently
\[
       p_i=-J\left(F^i(z+Jp_0)-F^i z\right).
\]
Since \(F-L\) has derivative \(<10^{-70}\), writing
\(r_i=|(p_i)_1|+|(p_i)_2|/\sqrt2\) gives
\(p_{i+1}=Tp_i+f_i,\ r(f_i)\le10^{-60}r_i\) in B4's radius.
If \(p_0,p_r\in C_*\), the same stable/unstable maximum argument as
in (B10) therefore gives
\[
 r_i\le .19\max(r_{i-1},r_{i+1}),\qquad
 r_i\le5^{-\min(i,r-i)}
\]
at interior dates, since both endpoint radii are at most one
and the second right side is a supersolution. At \(i=\lfloor r/2\rfloor\)
we have \(\|p_i\|_\infty\le\sqrt2\,5^{-i}\).
The first cutoff selects a unique w almost everywhere. Modulo one
the midpoint is \(P_j(F^i z)\); by (E14) and area preservation the
measure of the tested square is at most \(16\cdot5^{-2i}\).
Consequently \(I_{j,r}\le80\cdot5^{-r}\), with **no** growth in j.

For \(1\le r\le50\),
\[
 \|p_r-T^r p_0\|_\infty\le2\cdot8^r\,10^{-78}=\delta_r
\]
uniformly in j because \(F^r-L^r\) has sup norm at most
\(8^r10^{-78}\) on the whole real plane. Apply (E14) and the
same unit-square boundary-layer comparison as (D9), using
\(\det T=1\). With \(b_r\) the upper-right entry of \(T^r\),
\[
 \left|\mathfrak c_j-\left(1+\sum_{r=1}^{50}1/b_r\right)\right|
       \le 2\sum_{r=1}^{50}(10^{-63}+9\delta_r)+40/5^{50}.
\]
The bare area and the Pell calculation in (D9) imply the numerical
statement of (E9), with room to spare. Finally (E11) follows by
the Hermitian eigenvalue perturbation bound applied to (E10)
and \(N^2\mathbf d_k\mathbf d_k^*-c_*I\). The rank-one direction
can carry the entire unknown band effect; no estimate on that
direction is being inferred from the other eigenvalues.

## E4. Whole translated strips and exponential Toeplitz subtraction

This application of (R1)–(R8) and the three-pivot algebra needs
neither the numerical constants (E9) nor any bounded-energy assumption.
A direct version on one common root length is given first.
Use a fixed \(0<\gamma\le 1/2-10^{-50}\); for \(m\in I_N\) put
\(H_m=\lfloor\gamma m\rfloor\) and \(q_m=2H_m+1\).
At each of the lengths \(k=m+s,\ s=1,2,3\), take the family
\(\mathcal R_k\) of (R1), using this **same** \(H_m\) at all three
lengths instead of \(\lfloor\gamma k\rfloor\).
It differs by at most two dates per orientation from the stated
range there, and the proof applies verbatim since \(H_m\le\gamma k\)
and \(H_m\asymp k\). All three clocks lie strictly between N and
\(2N\) for N large, even at the edges of the original band.

Define on \(\mathcal J_*\) the **unscaled** residual matrix
\[
  \mathcal B_{k,m}
    =\sum_{\substack{X,Y\in G_k^{\rm prim}\ {\rm on\ distinct\ orbits}\\
                        (X,Y)\notin\mathcal R_k}}
                       \boldsymbol\alpha_k(X)\boldsymbol\alpha_k(Y)^* ,
 \qquad G_{j h}=z_{j-h}-z_j\overline{z_h}.
\]
The two orientations in \(\mathcal R_k\) make this matrix Hermitian.
Then
\[
    \boxed{\quad
       \mathcal B_{k,m}
         = N^2\mathbf d_k\mathbf d_k^* -q_m G
                                      +O_{\rm op}(e^{-cN}).\quad}     \tag{E15}
\]
Here \((\mathbf d_k)_j=z_{k+j}-z_j z_k\). This is an identity to
exponential accuracy for a **once-counted** set of remaining pairs.
It does not evaluate the direction \(\mathbf d_k\).

**Proof.** Write
\(K_l^\alpha=\sum_X\boldsymbol\alpha_k(L^lX)\boldsymbol\alpha_k(X)^*\)
on all roots. For fixed j,h the entire strip in (R6), including
zero offset and all roots, folds to
\(\langle A_h,{\rm Ad}(U)^{-l}A_j\rangle_{\tau_N}=G_{jh}\)
up to \(O(e^{-cN})\), since both powers commute with U. This is
the sesquilinear form of (R5)–(R6); the two coefficient arrays are
\(a^{(j)},a^{(h)}\), respectively. Their \(\ell^2\) norms are at
most one and their \(\ell^1\) norms at most N. The transposed
orientation gives \(G^*=G\). Removing zero offsets from this sum
therefore gives
\[
  2H_m G-\sum_{l=1}^{H_m}(K_l^\alpha+K_{k-l}^\alpha)
                                               +O_{\rm op}(e^{-cN}).
\]
Here \(K_{k-l}^\alpha=(K_l^\alpha)^*\) by relabeling X.
The absolute collision and exclusion proof (R7)–(R8) applies to
each pair j,h without change, by the same \(\ell^1\) bounds, so
this is the actual matrix of the once-counted \(\mathcal R_k\).
All entry-to-operator losses are logarithmic and absorbed by a
decrease of the exponential rate.

Now add the entire same-primitive-orbit matrix,
\(\sum_{l=0}^{k-1}K_l^\alpha+O_{\rm op}(e^{-cN})\), by the
imprimitive squared-mass bound of B6. The previously subtracted
short lags cancel **exactly**. At \(l=0\),
\(K_0^\alpha=G+O_{\rm op}(e^{-cN})\) by (B7), the exponential
bound there on the k-step term and finite Weyl Parseval.
The middle lags \(H_m<l<k-H_m\) also cost \(O_{\rm op}(e^{-cN})\)
in total. For clarity, one can strengthen (B8) to
\[
 \sup_{H_m\le t\le2N}
           \|P_N Q^{\pm t}P_N\|_{\rm op}\le C e^{-c_\gamma N}.
                                                                    \tag{E16}
\]
Repeat (B9)–(B10) with \(J'=\lceil \gamma N/100\rceil\).
The global truncation error for these powers is
\(O(N e^{-18J'})\). After
\(l_0=\lceil\log_2(1+N)\rceil\) flights from either end the
forced projection has radius \(2J'+1\). The weighted middle bound
is \(C\exp[-22(t-2l_0)+16(2J'+1)]\), exponentially small, and the
two outer norms stay bounded. Apply this to both terms of (B7).
Thus the **sum** of the whole same-orbit and translated families is
\(q_m G+O_{\rm op}(e^{-cN})\), with no separate constant to insert.
The full product equals \(N^2\mathbf d_k\mathbf d_k^*\); mixed
imprimitive shores are exponentially small by (W17) as in B6.
This proves (E15). In particular (E9) would separately identify the
translated family alone as \(q_m G-\operatorname{diag}(\mathfrak c_j)
+o_{\rm op}(1)\), but that refinement is not required in (E15).

### Exact covariance correction including the central clock

On \(\mathcal J\) put \(R_{jh}=z_{j-h}\) and use the same
\(s(j,h)\), \(\mathcal T\) and \(\mathbf y_m\) as in (E8). Form
\[
  B^\circ_{m;jh}=(\mathcal B_{m+s,m})_{j-s,h-s},\qquad
  \widehat B_m=(I-\mathcal T)^{-1}B^\circ_m,\qquad s=s(j,h).
\]
No unknown long-clock entry is used to define \(\mathcal T\).
In particular, this is a linear combination of three explicitly
specified residual arrays, not an assertion that the corrected
array itself is a subset of a single root-pair space. One obtains
\[
 \boxed{\quad\widehat B_m=N^2\mathbf y_m\mathbf y_m^*
                                  -q_m R+O_{\rm op}(e^{-cN}).\quad}  \tag{E17}
\]
Indeed \(G_{j-s,h-s}=z_{j-h}-z_{j-s}\overline{z_{h-s}}
=((I-\mathcal T)R)_{jh}\) at the assigned entries, because
\(R_{ss}=1\). Patch (E15) as in (E8), and use the bounded inverse.
The common cutoff \(H_m\) is important for this exact simplification.
The pivot masks and \(\mathcal T\) preserve Hermitian matrices,
hence so does the inverse. By (E3), \(\|R-I\|_{\rm op}
=O(D N^{-1/4})=o(1)\), and also \(\|G-I\|_{\rm op}=o(1)\).

In particular after conjugating on both sides by \(R^{-1/2}\),
**every eigenvalue except possibly the largest** in (E17) lies
within \(Ce^{-cN}\) of \(-q_m\), at every clock. The analogous
claim in (E15) uses \(G^{-1/2}\). These follow by Hermitian
perturbation of a scalar matrix plus one positive rank-one term.
For \(w_*(t)=16(1-4|t-3/2|)_+^2\), the sum of any such nonleading
eigenvalue of \(R^{-1/2}\widehat B_m R^{-1/2}\), multiplied by
\(N^{-2}w_*(m/N)\), tends to \(-8\gamma\) since
\(\int t w_*(t)\,dt=4\). This is a sum of per-clock eigenvalues,
not the eigenvalue of a common-direction band sum.

At the central matrix entry, without whitening, the exact reference
is \(-q_m\) since \(R_{00}=1\). Thus the signed residual for that
entry would have to tend to \(8/3-8\gamma\) for the CUE band.
For distinct j,h the explicit reference in (E17) is
\(-q_m z_{j-h}\), whose normalized weighted sum is \(o(1)\)
uniformly by (E3). This does **not** show the original off-diagonal
clock covariance is \(o(1)\): the rank-one term remains. The
calculation separates the finite short-clock Toeplitz correction
from the unknown long-clock effect.
