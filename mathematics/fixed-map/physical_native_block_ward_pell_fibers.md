# A full signed path Ward identity with exact Pell fibers

**BGS-TRACE-471 (scoped).**

At every odd coordinate dimension \(N\ge3\), keep the actual \(U_N=e^{iN\tau A_N}M_N\),
the literal \(\tau=10^{-80}\), and any integer \(m\ge1\). These identities are
finite and do not require a fixed-time or logarithmic-time propagator.
Write \(e_N(s)=\exp(2\pi i s/N)\); denominators 2, 4 and 8 below mean modular inverses, which exist at odd \(N\).
For a pair of positive and conjugated rooted \(m\)-words put \(d_i=x_i-y_i\)
(indices modulo \(m\)), and define
\[
  (Ld)_i=d_{i-1}-6d_i+d_{i+1},\qquad \nu=Ld,\qquad
  |s|_N=\min_{z\in\mathbb Z}|s+Nz|.
\]
A weighted **coherent subtotal** means the sum of the actual signed amplitudes,
not their absolute values. All tests \(\omega(d)\) below have modulus at most
one; this is exactly invariance under arbitrary independent common translations
of the two labels at each time. The ordering convention for an edge is
\(U_{x_i,x_{i+1}}\); reverse the cyclic indexing if using the opposite
notation.

**High-force pruning.** Let \(R\ge0\), and assume
\(\omega(d)=0\) unless \(\sum_i|\nu_i|_N\ge R\). For any \(s>0\),
\[
 \left|\sum_{\mathbf x,\mathbf y}\omega(\mathbf x-\mathbf y)
      \prod_i U_{x_i x_{i+1}}\overline{U_{y_i y_{i+1}}}\right|
 \le K_{N,m}\exp\left[-sR+
  2mN|\tau|\sum_{k,l}|c_{kl}|
                 e^{s(|4k-3l|+|l|)}\right].                    \tag{1}
\]
Here \(c_{kl}\) are the exact Fourier coefficients of the ordinary symbol
of [the fixed map](fixed_map_path_model.md), and \(K_{N,m}=g_{N,m}^2\le N^2\)
is an exact arithmetic multiplicity specified below. In particular with
\(\delta=10^{-75},R=\delta mN,s=1/36\), the bound is at most
\(N^2e^{-\delta mN/50}\): the native support gives
\(|4k-3l|+|l|\le36\), the symbol has zero constant coefficient and
\(\sum|c_{kl}|\le52\). More generally any fixed \(\delta>72e|\tau|\sum|c_{kl}|\)
suffices with this simple \(s\). Optimizing \(s\) in (1) is optional;
arbitrarily small \(\delta\) is **not** furnished by this absolute argument.
In particular these forces contribute \(o(1)\) in raw unnormalized units
for \(m\asymp N\), uniformly in any additional bounded function of \(d\).
The estimate is on a grouped coherent subtotal, not on the absolute mass
of its individual configurations.

There is also a counting statement, distinct from cancellation. Each surviving
\(\nu\) has at most \(K_{N,m}\) preimages, and at most
\(2^m\binom{\lfloor\delta mN\rfloor+m}{m}\) modular vectors have
\(\sum|\nu_i|_N\le\delta mN\) by choosing signs and a weak composition.
Thus for the low region the fraction of all \(d\), and also the fraction
of all original pairs of histories, is at most
\(K_{N,m}[2e(\delta+1/N)]^m\). It is exponentially sparse for the stated
literal \(\delta\) at Heisenberg times. This count does not bound its
signed weight.

## Exact edge insertion and common-translation average

A time-ordered term of the ordinary matrix exponential on one edge before
\(M_N\) is an ordered word of Weyl operators \(W_N(l,k)\) with coefficient
\((iN\tau)^j\prod c_{kl}/j!\). Their product is a scalar of modulus one
times a single Weyl translation with total \(L_{\rm sh}=\sum l,K_{\rm sh}=\sum k\).
This follows directly from \((W_N(l,k)u)_x=(-1)^{kl}
e_N(k(x+2^{-1}l))u_{x+l}\); choosing other integer representatives only
changes the constant. The bare matrix is
\(M_{xy}=N^{-1/2}e_N(-8^{-1}(3x^2-2xy+3y^2))\). Dividing a word-shifted
edge by \(M_{xy}\) gives a constant phase times
\[
       e_N\!\left(4^{-1}\big[(4K_{\rm sh}-3L_{\rm sh})x+
                                     L_{\rm sh}y\big]\right).
\]
Thus one actual insertion on edge \(i\) contributes \(4k-3l\) to
the integer force \(h_i\) and \(l\) to \(h_{i+1}\) (for \(m=1\) these
sum at one time). Use \(h^+,h^-\) for the two unsigned-color forces;
the latter enters with a minus in the phase. The double path series is
absolutely convergent for each fixed \(N,m\), so finite orbit summation and
expansion can be interchanged. No outer coordinate absolute value is taken
before the orbit orthogonality.

The phase of a single bare closed word is \(Q(x)=8^{-1}x^TLx\) modulo
\(N\), with prefactor \(N^{-m/2}\). Reindex each orbit as \(x=y+d\).
For a fixed history pair and difference \(d\), summing all \(y\) cancels
the full \(N^{-m}\) prefactor and gives, up to the two word constants,
\[
 {\bf1}_{Ld=-(h^+-h^-)}
         e_N(Q(d)+4^{-1}h^+\cdot d).                             \tag{2}
\]
Equivalently the shift \(x_i,y_i\mapsto x_i+4u_i,y_i+4u_i\) adds
\(\sum_i(\nu_i+h_i^+-h_i^-)u_i\). The bare quadratic terms in \(u\)
cancel, including the coinciding neighbors at \(m=1,2\). For each fixed
history (2) permits at most \(K_{N,m}\) differences. The triangle inequality
for modular distance gives \(\sum|\nu_i|_N\le
\sum_{\rm insertions}(|4k-3l|+|l|)\). Bound its threshold indicator by
the exponential Markov majorant and then sum the ordered exponential
series on each of the \(2m\) edges. This proves (1).

## The two Pell congruences, including composite odd dimensions

Put \(B=\begin{pmatrix}6&-1\\1&0\end{pmatrix}\),
\(u_0=0,u_1=1,u_{j+1}=6u_j-u_{j-1}\), \(v_j=\operatorname{tr} B^j\).
Define
\[
 t_{2k}=u_k\ (k\ge1),\qquad
 t_{2k+1}=1+\sum_{j=1}^k v_j\ (k\ge0),\qquad
 g_{N,m}=\gcd(N,t_m).
\]
For \(Ld=-h\), set \(z_i=(d_i,d_{i-1})^T\). Then
\(z_{i+1}=Bz_i-(h_i,0)^T\). Cyclic consistency is exactly
\[
  (B^m-I)z_0=r(h):=\sum_{i=0}^{m-1}B^{m-1-i}(h_i,0)^T.          \tag{3}
\]
This is a bijection between periodic solutions and solutions in \(z_0\);
periodicity itself enforces the repeated entries also for \(m=1\).
Over the integers,
\[
\begin{split}
 B^{2k}-I &= u_k B^k(B-B^{-1}),\\
 B^{2k+1}-I &= t_{2k+1}B^k(B-I).
\end{split}
\]
For the first identity \(B^k-B^{-k}=u_k(B-B^{-1})\) follows by the
degree-two recurrence; for the second
\(\sum_{j=-k}^kB^j=(1+\sum_{j=1}^k v_j)I\) since
\(B^j+B^{-j}=v_j I\). The residual factors have determinants \(-32\)
and \(-4\), respectively, hence are invertible at every odd modulus.
It follows that \({\rm im}(B^m-I)=t_m(\mathbb Z/N)^2\).
Consequently (3) is soluble iff both entries of \(r(h)\) are divisible
by \(g_{N,m}\); every nonempty fiber has precisely \(g_{N,m}^2=K_{N,m}\)
elements. The general integral Smith version gives the same answer:
if \(a=\gcd\) of the four entries of \(B^m-I\) and
\(b=|\det(B^m-I)|/a\), then \(K=\gcd(N,a)\gcd(N,b)\).
In particular, at zero insertion and no restriction each allowed \(d\)
has \(Q(d)=0\) modulo \(N\); thus \(|\operatorname{Tr}M_N^m|^2=K_{N,m}\)
with no residual complex phase in this identity.

## A second exact selection for force-only tests

If the selector is \(\Omega(Ld)\), it is constant on the surviving fiber.
Writing \(d=d_0+\kappa\) with \(L\kappa=0\) leaves \(Q(d)\) unchanged
because \(L\) is symmetric. The character in (2) hence sums to zero
unless \(h^+\) annihilates \(\ker L\). On the finite group \((\mathbb Z/N)^m\)
this annihilator is exactly \({\rm im}\,L\): inclusion is symmetry,
and equality follows from the equal orders under the nondegenerate
standard character pairing. Thus a surviving pair requires **each** of
\(h^+,h^-\) independently to obey both congruences (3). When both pass,
the orbit coefficient equals \(K_{N,m}\Omega(-(h^+-h^-))\)
times the unit phase in (2) at any one solution. This additional
selection need not hold for arbitrary functions of \(d\) at fixed force.
For \(N=7,m=3,h^+=h^-=(1,0,0)\), the whole force-zero fiber cancels
but its singleton \(d=0\) contributes one.

Equivalently, write \(G(h)=N^{-m/2}\sum_x e_N(Q(x)+4^{-1}h\cdot x)\).
Then \(G(0)=\operatorname{Tr}M_N^m\);
\(G(h)=0\) off \({\rm im}\,L\). If \(Ls=h\), completing the square gives
\(G(h)=e_N(-Q(s))G(0)\), independent of the chosen preimage. This expresses
full fixed-word factors through explicit two-dimensional congruences;
no assertion is made that the surviving phases cancel each other.

The common-translation action is transitive on all histories having
the same difference \(d\). Usual pure-unit histograms, simultaneous
distinctness of the entire \(2m\) labels, and individual rotation-pair
classes are generally *not* invariant. Neither (1) nor the second
selection individually bounds such signed sectors without a separate
compatible decomposition. The low-force complement, and therefore the
literal deterministic BGS law, remain open.
