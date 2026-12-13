# Uniform kick crossover for the signed full-folded degree-zero term

**BGS-TRACE-700.**
Let \(L\in{\rm SL}_2(\mathbb Z)\) be hyperbolic, \(L\equiv I\bmod2\),
with either sign of its trace, \(S=L^{-1}\), \(T=S^t\) (ordinary
transpose). Fix a finite nonempty set \(\mathcal P\) of odd primes.
The set may include primes dividing \((\operatorname{tr}L)^2-4\).
Take \(N\to\infty\) supported on this set, with arbitrary exponents,
allowing zero exponents. Write \(\tau_N=\operatorname{Tr}/N\),
\(e(x)=\exp(2\pi i x)\), \(J(x_1,x_2)=(x_2,-x_1)\) and
\(\sigma(x,y)=x\cdot Jy\). The bare quantization M has ordinary Weyl
covariance \(M W_v M^*=W_{Tv}\) with
\(W_v W_w=e(-\sigma(v,w)/(2N))W_{v+w}\). Its scalar is arbitrary.
Fix a nonconstant real trigonometric polynomial g in this ordinary
convention, and set
\[
  K=\exp(i N\tau\sum_v g_v W_v),\quad U=KM,\quad
  x=N\tau,\qquad b(x)=\int_{\mathbb T^2}\exp(-i x g(z))\,dz .
\]

## J1. The crossover

There exists \(\tau_0>0\) such that uniformly in **all real**
\(|\tau|\le\tau_0\), possibly depending on N, and every interval I
of at most \(C_0 N\) integer clocks with arbitrary starting point,
\[
 \boxed{\quad
 \sum_{m\in I}\left|\tau_N(M^m K^{-1})
                 -b(x)\tau_N(M^m)\right|^2
                      \le C/\log N .\quad}                          \tag{J1}
\]
For \(|x|\le N^{1/10}\) the right side may be replaced by
\(C N^{-1/2}\). The same conclusions hold with
\(\tau_N(M^m K^{-1})\) replaced by
\(\tau_N(M^{m+1}(U^*-\overline{\tau_N(U)}I))\).
The constants may depend on \(L,g,\mathcal P,C_0\).
The small-time threshold need not depend on the exponents of the
primes, or on \(\mathcal P\). For the literal map and symbol of
(L1)–(L5) the estimates in L2 allow the stated fixed \(10^{-80}\).

On each fixed nondegenerate Heisenberg band, also with a bounded
nonnegative weight bounded below on an open subband,
the bare energy is bounded above and bounded away from zero. Thus
the square root of the corresponding physical-insertion energy
differs from \(|b(x)|\) times the square root of the bare energy
by \(O((\log N)^{-1/2})\); this energy vanishes **if and only if**
\(|b(N\tau)|\to0\). For example it vanishes when
\(N|\tau|\to\infty\), and at bounded scaled kicks tending to a real
zero of b. For a fixed sufficiently small nonzero kick the energy is
\(O(1/\log N)\), not just \(o(1)\).

In the adjacent pair expansion the centered square is the signed
degree-zero Lie monomial **folded over every deck class** as in
(L1): the k bare adjoint flights are retained with the actual two
insertions, \(k=m+1\), and the complete folding is the finite bare
supertrace with those insertions, divided by \(N^2\).
This does not estimate a subset of classes, higher Lie orders,
or the full physical form factor.

## J2. Elementary shells, including bad primes

For the arithmetic only, use modular-half Weyls
\(D_v=(-1)^{v_1v_2}W_v\) for integral representatives.
They depend just on \(v\bmod N\); their product uses division by
two modulo N. Since \(T\equiv I\bmod2\), their covariance is exactly
\(M D_v M^*=D_{Tv}\). Switching back to centered ordinary Weyls
does not change any coefficient \(\ell^1\) norm.

For \(p\in\mathcal P\), let
\(l_p=\operatorname{ord}(T\bmod p)\) and
\(c_p=v_p(\det(T^{l_p}-I))<\infty\), by hyperbolicity.
For every positive m,
\[
       (T^m-I)\mathbb Z_p^2\supset
                       p^{v_p(m)+c_p}\mathbb Z_p^2.                 \tag{J2}
\]
Indeed \(A=T^{l_p}-I\) has entries in \(p\mathbb Z_p\).
The binomial expansion gives \(T^{l_p m}-I=m A B\) with
\[
 B=I+\sum_{j=2}^m \binom{m-1}{j-1} A^{j-1}/j\in I+pM_2(\mathbb Z_p)
\]
because \(j-1-v_p(j)\ge1\) at odd p. Thus B is invertible.
Use the adjugate for A and
\({\rm im}(T^{l_p m}-I)\subset{\rm im}(T^m-I)\).
Also \(T^{l_p p^e}=I\bmod p^e\).
Consequently \(Q_N=N\prod_{p\in\mathcal P} l_p\) is a common
clock: \(M^{Q_N}\) is scalar by Weyl covariance and irreducibility.
Conversely \(\operatorname{ord}(T\bmod R)\ge cR\) for every
\(R\mid N\), since \(T^m=I\bmod R\) forces
\(v_p(m)\ge v_p(R)-c_p\) by (J2).

For \(d^2\mid N\), let \(H_d=(N/d)(\mathbb Z/d)^2\) in the finite
label group and let \(F_d=d^{-2}\sum_{v\in H_d}D_v\).
Each \(H_d\) is isotropic, so \(F_d\) is an orthogonal projection,
of rank \(N/d^2\) by the trace. It commutes with M, and
\(F_d F_{d'}=F_{\operatorname{lcm}(d,d')}\): the two subgroups
generate the indicated isotropic group. Define the shell
\[
 C_d=\sum_{\substack{l\ {\rm squarefree}\\(dl)^2\mid N}}
                                    \mu(l)F_{dl}.
\]
These are orthogonal projections partitioning the identity, by
multiplying the nested differences at individual primes; each
commutes with M. Their ranks are \(\le N/d^2\), their Weyl
coefficient \(\ell^1\) norms at most \(2^{|\mathcal P|}\).

Here is a phase-sensitive rank bound avoiding any choice of
metaplectic scalars at lower levels. Write
\(e_p=v_p(N), r_p=v_p(d)\).
If \(e_p-2r_p\ge2+c_p+v_p(m)\), then
\[
               \operatorname{Tr}(F_d M^m)
                         =\operatorname{Tr}(F_{dp} M^m).             \tag{J3}
\]
Indeed take representatives v of \(H_{dp}/H_d\) supported just
on the p-primary component by CRT. There v is divisible by
\(p^{e_p-r_p-1}\), so (J2) gives \(v=(T^m-I)w\) with w supported
on that component and divisible there by \(p^{r_p+1}\).
Consequently \(D_w\) commutes with \(F_d\) and
\(\sigma(w,v)=0\bmod N\). Hence
\(D_w^* M^m D_w=D_v M^m\) with **no** scalar factor.
Take the trace against \(F_d\) and average the representatives;
\(F_d\) times that average of \(D_v\)'s is \(F_{dp}\).
The same argument for d multiplied by any eligible squarefree
product of other primes pairs the two terms in each p-difference.
Therefore the character \(\operatorname{Tr}(C_d M^m)\) vanishes
unless
\[
           q_d=\prod_{p\in\mathcal P}
                   p^{(e_p-2r_p-1-c_p)_+}\quad\text{divides }m .
\]
This holds trivially as a support assertion also at m zero.
Since \(q_d\mid Q_N\) and \(q_d\gtrsim N/d^2\), projecting onto
a bare eigenvalue \(\xi\) by the finite average of
\(\xi^{-m}M^m\) for \(0\le m<Q_N\) gives
\[
 \operatorname{rank}(P_\xi C_d)\le
      \operatorname{rank}(C_d)/q_d\le C,\qquad
 \max_\xi\operatorname{rank}P_\xi\le C(1+\log N)^{|\mathcal P|}.    \tag{J4}
\]
Here and below \(P_\xi\) denotes the entire eigenspace projector.
No hypothesis about the reduction being split or regular was used.

For every matrix B, finite Parseval over this scalar clock gives
\[
 \sum_{m\in I}|\tau_N(M^m B)|^2
       \le \frac C N\sum_\xi|\operatorname{Tr}(P_\xi B)|^2.          \tag{J5}
\]
The right side for \(B=I_N\) is \(O(1)\): by Minkowski and (J4)
the square root of the spectral sum is at most
\(C\sqrt N\sum_{d^2\mid N}d^{-1}\le C'\sqrt N\), since the primes
are fixed. For the lower bound on a band choose a divisor
\(f\mid N\) larger than a fixed threshold so the clock
\(Q_{N/f}=(N/f)\prod l_p\) is shorter than the chosen subband.
The divisor can be bounded independently of N: multiply factors of N
one at a time until the threshold is crossed. Some m in the subband
is divisible by \(Q_{N/f}\). The finite adjoint is a permutation
of modular Weyls, hence
\[
       |\tau_N(M^m)|^2
           =N^{-2}|\ker(T^m-I\bmod N)|\ge f^{-2},
\]
since every label divisible by f is fixed. This proves both
assertions on the bare energy.

## J3. Small scaled kicks: remove the scalar first

Suppose \(|x|\le N^{1/10}\).
The Taylor polynomial of \(K^{-1}\) through degree
\(R=\lceil C_g N^{1/10}\rceil\), with \(C_g\) large, has
\(O(e^{-c N^{1/10}})\) error in coefficient \(\ell^1\) on the
integer cover, and hence in operator norm after reduction. This
follows from the exponential series with argument
\(|x|\sum|g_v|\). Its Fourier support lies in
\(\|v\|_\infty\le C'_g N^{1/10}\); these are distinct centered labels
eventually. The finite normalized Hilbert–Schmidt norm of the
polynomial is \(1+O(e^{-c N^{1/10}})\), so its coefficient
\(\ell^1\) norm is \(O(N^{1/10})\) by Cauchy.

Write \(\mathsf P\) for Hilbert–Schmidt orthogonal projection onto
the commutant of M. For nonzero v in that support,
\(\|\mathsf P W_v\|_{\tau}\) equals the inverse square root of the
modular orbit length of v, by averaging the permuted \(D_v\)'s.
If \(T^m v=v\bmod N\), then \(T^m\) also fixes Tv, so multiplying
the matrix \([v,Tv]\) by its adjugate shows
\(T^m=I\bmod N/\gcd(N,\det(v,Tv))\).
The determinant is nonzero, since T has no rational eigenline, and
has absolute value \(O_L(N^{1/5})\).
The order lower bound from (J2) gives orbit length \(\gtrsim N^{4/5}\).
It follows that
\[
  \|\mathsf P(K^{-1}-\tau_N(K^{-1})I_N)\|_\tau\le C N^{-3/10}.
                                                                    \tag{J6}
\]
For any B, \(\sum_\xi|\operatorname{Tr}(P_\xi B)|^2\le
 N\max_\xi\operatorname{rank}(P_\xi)\|\mathsf P B\|_\tau^2\)
by block Cauchy. Thus (J4)–(J6) bound the squared band cost by
\(O(N^{-3/5}(1+\log N)^{|\mathcal P|})=O(N^{-1/2})\).

To replace the scalar by \(b(x)\), the zero coefficient on the
integer cover differs from \(\tau_N(K^{-1})\) only by
\(O(e^{-cN^{1/10}})\): the retained support has **no** other
multiple of N, and both tails are bounded in \(\ell^1\).
The symbol calculation below gives
\[
 \left|\tau_N(K^{-1})-b(x)\right|
    \le C\big((|x|+x^2)/N+e^{-cN^{1/10}}\big)                      \tag{J7}
\]
by integrating the exact symbol, since
\(N|\varphi(-\tau,z)+\tau g(z)|\le C x^2/N\) and the amplitude
is \(1+O(|\tau|)\). The bare energy bound finishes this range.

## J4. Uniform analytic phase and ordinary aliases

For completeness the exact twisted symbol \(s_N(t,z)\) of the
exponential \(\exp(iNt g)\) in the integer Weyl algebra satisfies
\[
 \partial_t s_N=iN\sum_v g_v e(v\cdot z)\,
                    s_N(t,z+Jv/(2N)),\qquad s_N(0,z)=1 .
\]
For some fixed strip and \(|t|\le\tau_0\) there is a factorization
\[
 s_N(t,z)=e^{iN\varphi(t,z)}a_N(t,z),\qquad
 \|\varphi-tg\|\le C t^2,\quad\|a_N-1\|\le C|t|,                    \tag{J8}
\]
where \(\varphi\) is independent of N, real for real arguments.
The norms are sup norms on a smaller fixed spatial strip and
the estimates hold for each fixed derivative on yet smaller
strips. The phase solves
\(\partial_t\varphi=g(z-J\nabla\varphi/(4\pi))\), \(\varphi(0)=0\).
Indeed the Hamiltonian for the characteristic system is
\(-g(z-Jp/(4\pi))\); on a fixed complex tube at momentum zero
it and its first two derivatives are bounded. For sufficiently
small real time the characteristic base map differs from identity
in value and derivative by \(O(|t|)\), and is inverted by contraction
on a smaller strip. The action integral is periodic by equivariance,
real on the real slice, and the equation with Cauchy estimates gives
the stated first-order expansion. In the exact shifted equation
the linear-jet exponential is \(e^{i(Jv/2)\cdot\nabla\varphi}\).
After subtracting it, the shifted-minus-unshifted amplitude costs
\(C/(N\Delta)\) across a strip gap \(\Delta\), and the exponent
difference costs \(C/N\) by the reserved Hessian bound. Real
horizontal shifts preserve the strips. The transformed amplitude
generator therefore costs \(C/\Delta\). Across a fixed total gap D
the ordered term of degree r is bounded by
\((Ce|t|/D)^r\), using \(r\) equal gaps and simplex volume.
The convergent series gives the claimed amplitude and uniqueness
of the original bounded-generator equation at fixed N identifies
the result with the exact twisted exponential.

Write \(s=s_N(-\tau,\cdot)\) and \(\phi=\varphi(-\tau,\cdot)\).
For a centered marker d, let
\[
     f_{j,d}(z)=e(d\cdot z)\,s(S^j(z-Jd/(2N))).
\]
This is the exact integer symbol of
\({\rm Ad}_{M}^j(K^{-1}) W_d\), since the transpose action on
frequencies gives composition by S and right multiplication shifts
by \(-Jd/(2N)\). The marked correlation is exactly
\[
 \begin{split}
 \tau_N((K^{-1})^*{\rm Ad}_{M}^j(K^{-1})W_d)
   =\sum_{\delta\in\{0,1\}^2}(-1)^{N\delta_1\delta_2}
      (2N)^{-2}\sum_{z\in(2N)^{-1}\mathbb Z^2/\mathbb Z^2}
       \overline{s(z-J\delta/2)}\,f_{j,d}(z)e(-N\delta\cdot z).
 \end{split}                                                       \tag{J9}
\]
In fact first fold modulo \(2N\) with no signs. For lifts differing
by \(N\delta\) in the ordinary pair, the relative sign is
\((-1)^{v_1\delta_2+v_2\delta_1+N\delta_1\delta_2}\) with v the
first full representative modulo \(2N\). The shift on the conjugate
symbol supplies \(e(v\cdot J\delta/2)\); the linear grid character
selects the second frequency \(v+N\delta\). This proves (J9)
by finite Fourier orthogonality with no frequency truncation.

## J5. Large scaled kicks and summation over shells

Let \(|x|\ge N^{1/10}\), and take a unit stable vector v of S with
\(|S^j v|=\lambda^{-j}\), where \(\lambda>1\) is the absolute
expanding eigenvalue. The slope is irrational. If g has D nonzero
frequencies other than zero, the directional derivatives of orders
\(2,\ldots,D+1\) cannot simultaneously vanish at any z. Indeed the
matrix \(((2\pi i\,n\cdot v)^r)_{r,n}\) for these D orders and
frequencies is an invertible Vandermonde times a nonsingular diagonal.
By compactness their maximum has a positive uniform lower bound.
Use fixed small boxes on which one specified derivative is bounded
away from zero, and a smooth partition. By (J8) these same bounds
with a fixed smaller constant hold for \(\phi/\tau\) when the kick
threshold is sufficiently small.

For the literal symbol one need not compare an unspecified
Vandermonde constant against \(10^{-80}\). On
\(|\tau|\le10^{-80}\), (L2)'s explicit action remainder and nonzero
seventh harmonic show that \(\phi/\tau\), extended by \(-g\) at zero,
is never constant. If all derivatives of orders at least two along v
vanished at some point, that function would be affine on the entire
irrational line by real analyticity, constant there by boundedness,
and constant on the torus by density. Compactness in the point and
parameter therefore gives the same finite-box argument with some
possibly larger fixed maximal order in place of \(D+1\). Use that
order for the decay exponents below in this literal case.

In the Poisson formula for (J9) the oscillatory phase in radians is
\[
 N\{\phi(S^j(z-Jd/(2N)))-\phi(z-J\delta/2)
                 +2\pi(d/N-\delta-2l)\cdot z\},\quad l\in\mathbb Z^2 .
\]
Translate the boxes to the second argument. At every \(j\ge j_0\)
for a fixed large \(j_0\), the designated derivative of order
\(r\ge2\) in the stable direction of the phase is bounded below
in absolute value by \(c|x|\): the other nonlinear term has
derivative bounded by \(C_r|x|\lambda^{-rj}\), and the linear terms
do not contribute. The amplitudes and their first stable derivatives
are uniformly bounded. One-dimensional van der Corput along v on
these boxes and integration over the transverse variable give a
bound \(C|x|^{-1/(D+1)}\) per alias. There are \(O(C_L^{2j})\)
aliases with \(|l|\le C C_L^j\), with \(C_L>1\) bounding the
linear growth. For the others a coordinate derivative of the phase
divided by N is bounded below by \(c|l|\), uniformly including d.
Repeated periodic integration by parts in that coordinate gives
total tail \(O_A(N^{-A} C_A^j)\) for any fixed \(A>2\): derivatives
of each fixed order after composition grow at most exponentially in j,
and the exponential is periodic even for the displayed linear part.
Thus for some \(c_1,\epsilon>0\),
\[
 \sup_{j_0\le j\le c_1\log N,\ d}
 |\tau_N((K^{-1})^*{\rm Ad}_{M}^j(K^{-1})W_d)|
                              \le C N^{-\epsilon}.                 \tag{J10}
\]
The same finite-type argument without a second phase gives
\(|b(x)|\le C(1+|x|)^{-1/(D+1)}\).

For each shell set \(B_d=K^{-1} C_d\) (d here is a divisor).
The normalized Hilbert–Schmidt inner product of \(B_d\) with
\({\rm Ad}_M^j B_d\) is
\(\tau_N((K^{-1})^*{\rm Ad}_{M}^j(K^{-1}) C_d)\) by cyclicity and
idempotence. At lags below \(j_0\) use the bound \(d^{-2}\) by
Cauchy; for later lags apply (J10) and the shell Weyl \(\ell^1\)
bound. Projection of the average of
\(\lfloor c_1\log N\rfloor\) consecutive iterates is \(\mathsf P B_d\),
so expanding its squared norm yields
\[
    \|\mathsf P B_d\|_\tau^2\le
                   C/(d^2\log N)+C N^{-\epsilon}.
\]
Since \(C_d\) commutes with every \(P_\xi\), in the corresponding
block the right support of \(B_d\) has rank at most C by (J4).
Block Cauchy gives
\(\sum_\xi|\operatorname{Tr}(P_\xi B_d)|^2
       \le C N\|\mathsf P B_d\|_\tau^2\).
Minkowski in the spectral index, \(\sum_{d^2\mid N}d^{-1}\le C\)
and the polylogarithmic shell count give an \(O(N/\log N)\)
bound on the spectral sum for \(K^{-1}\). Apply (J5) and the
bare energy bound with the decay of b to prove (J1).

Finally \(U^*=M^{-1}K^{-1}\) and \(|\tau_N(U)|\le C/N\). For the
latter one-step estimate the plane proof of (U2) needs only its
one-variable version. The winding action has bare second derivative
\((\operatorname{tr}L-2)/L_{12}\ne0\); the analytic edge differs
by \(O(|\tau|)\) in second derivative. At its unique critical point
the small-time centered contour with imaginary sign
\(\operatorname{sgn}((\operatorname{tr}L-2)/L_{12})\) gives a bounded
sector integral, uniformly for either sign of the trace. There are
\(|\det(L-I)|\) sectors. Thus the scalar correction has squared band
cost \(O(N^{-2})\) by the same bare-energy bound, completing the
centered assertion.

## J6. Explicit canonical seven-power specialization

For the literal symbol g in TRACE-106 (5) let
\(b(x)=\int e^{-ixg(z)}\,dz\). With the canonical weight
\(w(t)=16(1-4|t-3/2|)_+^2\), the actual centered full-folded degree-zero
term differs by \(O((\log N)^{-1/2})\) from
\[
            \frac{187432}{114095}|b(N\tau)|^2
\]
along \(N=7^n\), uniformly in the stated kick range. The complementary higher-order and separately masked terms are not part of this statement.

For clarity, the exact bare constant is independent of every
metaplectic scalar. The adjoint trace on Weyls gives
\[
 |\operatorname{Tr}M_N^m|^2
 =\begin{cases}
  7^{2\min(n,1+v_7(m/3))},&3\mid m,\\
  1,&3\nmid m.
 \end{cases}
\]
The expanding root modulo powers of seven has order \(3\cdot
7^{e-1}\), from \(u^3\not\equiv1\bmod49\) and binomial lifting;
the two reciprocal roots give the displayed fixed-label count.
For odd u put \(S(u)=\sum_{s\in\mathbb Z}w(3s/u)\). With the odd
distance \(|2s-u|\), summing the squares in pairs gives
\[
 S(u)=32\left[M-\frac{12M^2}{u}
             +\frac{12M(4M^2-1)}{u^2}\right],
 \qquad M=\left\lfloor\frac{u+6}{12}\right\rfloor .
\]
The saturated class contributes \(S(7)\), and a class r below
saturation contributes \(7^{-2r}(S(7^{r+1})-S(7^r))\) for
\(1\le r<n\), because the inner clock is not divisible by seven.
The nonmultiples of three contribute \(O(N^{-1})\).
The limit is consequently
\[
 (1-7^{-2})\sum_{r\ge0}7^{-2r}S(7^{r+1})
 =(1-1/49)\left[
 \frac{56/9}{1-1/7}-\frac{32/7}{1-1/343}
 +\frac{-440+280/7^4}{441(1-1/7^8)}\right]
 =\frac{187432}{114095}.
\]
The truncated geometric tail is \(O(N^{-1})\) since \(S(u)=O(u)\).
Weighted Parseval in (J1) and the uniform bounded bare norm
then give the asserted uniform error. Exact Gaussian-integer
moments and real exponential Taylor remainders give limits
in \([1.479809878,1.479809879]\), \([1.063338940,1.063338941]\),
and \([0.186017352,0.186017353]\) at scaled kicks \(1/2,1,2\),
respectively. These numbers characterize the degree-zero crossover,
not the full kicked form factor.
