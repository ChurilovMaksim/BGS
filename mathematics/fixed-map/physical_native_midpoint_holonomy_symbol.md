## J4. A quantitative insertion at the signed band scale

The product J3 admits an approximation strong enough even before
using a spectral-occupancy estimate. Let \(C_s\) be the lifted flow
of \(X=-J\nabla g/(2\pi)\), \(C=C_\tau,\ F=C L\), and let H denote
the structural conjugacy \(FH=HL\), using the identity-homotopic
near-identity lift with this equality on the plane. Equivalently
\(H^{-1}(z)=z+u(z)\) with u the bounded periodic solution of
\[
           Fz+u(Fz)=Lz+Lu(z).
\]
The bounded solution is unique by the stable/unstable splitting.
It is enough below to have the continuous semiconjugacy: solving
the displayed linear recurrence for \(u(F^t z)\) by the decaying
two-sided Green kernel of L gives this directly, since \(Fz-Lz\)
is bounded, continuous and periodic. The usual conjugacy for this
map has that normalization.

For \(f\in L^2(\mathbb T^2)\) use the center-projected quantization
\[
 {\rm Op}_N^\square(f)=
   \sum_{\|v\|_\infty\le(N-1)/2}\widehat f(v)W_v,
 \qquad
 f_b(z)=(-1)^{b_1b_2}e(b\cdot H^{-1}z),\qquad b=-J\ell .
\]
This square includes zero. We claim, for each fixed integer mode,
\[
 \boxed{\quad
   \|B_{N,\ell}-{\rm Op}_N^\square(f_b)\|_\tau
                                  \le C_\ell N^{-3/5}.\quad}        \tag{J4}
\]
In particular at the midpoint, for arbitrary uniformly bounded
nonnegative clock weights w,
\[
 \left|
  \left(\sum_{m\in I_N} w_m P_{m,h}(\ell)\right)^{1/2}
  -
  \left(\sum_{m\in I_N} w_m
    |\tau_N({\rm Op}_N^\square(f_b) U^k A)|^2\right)^{1/2}
 \right|\le C_{\ell,w}N^{-1/10}.                                   \tag{J5}
\]
This follows from J1, \(\|U^k A\|_\tau\le1\), and the reverse
triangle inequality in clock \(\ell^2\). It does not assume either
band is bounded; if one is bounded, the energies themselves differ
by \(O_{\ell,w}(N^{-1/10})\). The formula names a genuine insertion
in the zero-boundary physical map, not an evaluation of its plateau.
The sign in \(f_b\) keeps the raw convention of J1, though it drops
out of J5.

## J5. Elementary quantitative Weyl estimates, including aliases

Use \({\rm Op}_N\) without the square for the full ordinary-half
Fourier series on smooth symbols. Write \(\nu(v)=1+|v|^2/N^2\)
and use the normalized Hilbert--Schmidt norm even on remainders.
For any rapidly decaying coefficient array c,
\[
 \left\|\sum c_v W_v\right\|_\tau\le C\|\nu c\|_2,\qquad
 \|({\rm Op}_N-{\rm Op}_N^\square)a\|_\tau
                                      \le C N^{-2}\|a\|_{H^2}.    \tag{J6}
\]
Indeed each centered residue contributes a sum with unit-modulus
alias factors, and \(\sup_{r\ {\rm centered}}\sum_j \nu(r+Nj)^{-2}
<\infty\) uniformly. On the omitted labels \(\nu(v)\le C|v|^2/N^2\).
Also \({\rm Op}_N^\square\) itself is a contraction from \(L^2\)
to normalized Hilbert--Schmidt space by orthogonality.

For either order in the product, the error from replacing the
operator product by the ordinary symbol product is bounded by
\[
 \|{\rm Op}_N(a){\rm Op}_N(c)-{\rm Op}_N(ac)\|_\tau
 \le C N^{-1}
   \big(\|a\|_{H^{17/8}}+N^{-2}\|a\|_{H^{33/8}}\big)
   \big(\|c\|_{H^1}+N^{-2}\|c\|_{H^3}\big).                        \tag{J7}
\]
Indeed \(|e(-\sigma(v,w)/(2N))-1|\le C |v||w|/N\) and
\(\nu(v+w)\le 2\nu(v)\nu(w)\). Use J6 and Young's inequality
with \(\||v|\nu(v)\widehat a(v)\|_1\) and
\(\||w|\nu(w)\widehat c(w)\|_2\). The first is controlled by the
displayed Sobolev norms by Cauchy--Schwarz in dimension two. Either
factor may take the first, stronger, norm.

Put \(G={\rm Op}_N(g)\). The odd Weyl commutator satisfies
\[
  \|iN[G,{\rm Op}_N(c)]-{\rm Op}_N(-X\cdot\nabla c)\|_\tau
     \le C N^{-2}(\|c\|_{H^3}+N^{-2}\|c\|_{H^5}).                  \tag{J8}
\]
For a g-frequency v and c-frequency w the multiplier is
\(2N\sin(\pi\sigma(v,w)/N)\), with linear part
\(2\pi\sigma(v,w)\). The remainder is at most \(C_g |w|^3/N^2\),
and v has fixed finite support; apply J6. The same proof allows
the constant term of c to be removed from the right. The estimate
also holds in operator norm for fixed smooth data with the right
norm replaced by \(C N^{-2}\|c\|_{H^5}\), using the absolute
Fourier sum. The analogous operator estimate for J7 on fixed smooth
data is \(O(N^{-1})\) by the absolute sums of first moments.

## J6. One interaction and its propagated symbol

For \(\xi\) in any fixed ball, one has
\[
 \kappa(\xi)K^{-1}
    ={\rm Op}_N\big(e(\xi\cdot[z-C^{-1}z])\big)
           +O_{\rm op}(|\xi|/N).                                   \tag{J9}
\]
Here the argument in brackets is the real periodic displacement
of the kick. To see the sign, differentiate
\(Z_s=\exp(iNsG_\xi)\exp(-iNsG)\),
\(G_\xi={\rm Op}_N(g(\cdot+J\xi/N))\).
Its equation is
\(\partial_s Z_s=iN[G,Z_s]+iN(G_\xi-G)Z_s\).
On symbols the transport part is \(-X\cdot\nabla\) by J8, and
the multiplication part is \(i(J\xi)\cdot\nabla g=2\pi i\xi\cdot X\).
The solution starting from one is \(e(\xi\cdot[z-C_{-s}z])\).
All fixed derivatives of this solution minus one are \(O(|\xi|)\)
on the time interval. Taylor's formula for the fixed Fourier sum
in \(G_\xi\), together with the fixed-symbol operator estimates
above, gives a residual \(O_{\rm op}(|\xi|/N)\). The exact two-sided
evolution is isometric, proving J9 by variation of constants.

Let \(\delta_t={\bf1}_{t=0}\),
\(\xi_t=\theta^\infty_t-b\delta_t\), so
\(\xi_t=T^tP_u d\) for \(t\le0\), \(-T^tP_s d\) for \(t>0\).
Define
\[
   x_t(z)=(-1)^{b_1 b_2\delta_t}
     e\big(\delta_t b\cdot z+\xi_t\cdot[z-C^{-1}z]\big),\quad
   y_t=x_t\circ F^t,\quad
   Y_t=U^{-t}X_t^\infty U^t .
\]
By \(X_t^\infty=D_{b\delta_t}\kappa(\xi_t)K^{-1}\), J9 and the
smooth product estimate, the initial error for \(x_t\) is
\(O_\ell(\lambda^{-|t|}/N)\) in operator norm. The infinite
ordinary symbol product is **exactly** \(f_b\). Indeed
\(C^{-1}F^t z=LF^{t-1}z\) and thus its phase apart from the sign is
\[
 b\cdot z+\sum_t \xi_t\cdot(F^t z-LF^{t-1}z)
 = b\cdot z+\sum_t (L^\top\xi_{t+1}-\xi_t)\cdot u(F^t z)
 = b\cdot H^{-1}z .                                                 \tag{J10}
\]
Indeed \(L^\top=T^{-1}\), so all coefficients
vanish except at t zero, where the value is \(-d=b\).
The sums of displacements converge absolutely and uniformly.

For quantitative bounds use \(\Lambda=\lambda^{1.001}\).
In a fixed eigenbasis norm of L one has
\(\sup\|DF^{\pm1}\|<\Lambda\): the linear part has norm \(\lambda\)
in both directions and the derivative of the time-\(\pm\tau\) kick
differs from identity by less than \(10^{-70}\), by the finite
Fourier derivative bound and Gronwall. For example the sum of
absolute g-coefficients is less than two, \(|v|_1\le 11\) on their
support, and the coordinate change to a unit eigenbasis has condition
number less than ten. By differentiating the composition recurrence,
\(\|D^r F^{\pm j}\|_\infty\le C_r\Lambda^{rj}\) for \(j\ge0,r\ge1\).
Indeed the order-r linear term has coefficient at most \(\Lambda\);
the inhomogeneous products of lower orders are \(O_r(\Lambda^{rj})\)
and form a geometric sum after iteration for \(r>1\).
The same estimates with a fixed constant allow a partial kick.
In particular
\[
  \|x_t\circ F^{\pm j}-1\|_{C^r}
       \le C_{r,\ell}\lambda^{-|t|}\Lambda^{rj}.                    \tag{J11}
\]

Integrate J8 over one kick by Duhamel and use the exact bare
covariance; \(U^{-1}{\rm Op}_N(c)U\) has classical pullback
\(c\circ F\). The inverse step uses the opposite kick and reversed
bare order. In either direction the one-step error is bounded by
the right of J8 with the \(C^3,C^5\) norms of \(c-1\) times a fixed
constant, since the partial compositions have bounded derivatives.
Telescoping, conjugating the remainders by unitaries and applying
J11 at all intermediate dates gives
\[
  E_t:=\|Y_t-{\rm Op}_N(y_t)\|_\tau
  \le C_\ell\lambda^{-|t|}
       (N^{-1}+N^{-2}\Lambda^{3|t|}+N^{-4}\Lambda^{5|t|}).           \tag{J12}
\]
This is a norm estimate for each rapidly shrinking interaction, not
an operator Egorov assertion for arbitrary high frequencies.

## J7. Joining the two tails without a high--high symbol estimate

Take \(R_0=\lfloor .33\log_\lambda N\rfloor\) and
\(R=\lfloor .66\log_\lambda N\rfloor\). For \(|t|\le R\) the
**sum** of J12 is \(O_\ell(N^{-.67})\), since
\(-2+.66(3\cdot1.001-1)=-.67802\) and the analogous order-five
exponent is smaller. Consequently all products of these approximate
operators have uniformly bounded norm, when each date is used at
most once:
\[
    \prod_{|t|\le R}(1+\sqrt N E_t)=O_\ell(1).
\]
Here \(\|D\|_{\rm op}\le\sqrt N\|D\|_\tau\) and each \(Y_t\) is unitary.
Thus the low product \(Y_{\rm lo}=\prod_{|t|\le R_0}^{\leftarrow}Y_t\)
can first be replaced in normalized Hilbert--Schmidt norm by its
operator-symbol factors at cost \(O_\ell(N^{-.67})\).

For any subset of the dates \(|t|\le r\) with \(r\le R\), the
ordinary product a of their \(y_t\) satisfies
\[
    \|a\|_{H^s}\le C_{s,\ell}\lambda^{-r}\Lambda^{sr}
               \qquad(s\ge1).                                      \tag{J13}
\]
For integer derivatives of order i use the product rule and the
geometric sums of \(\lambda^{-|t|}\Lambda^{j|t|}\) for each positive
order j in J11. Undifferentiated factors have modulus one. For each
term the sum of the positive orders is i and at least one factor
\(\lambda^{-r}\) remains; for i zero use \(|a|=1\).
Interpolate consecutive integer Sobolev norms for the stated s.
These estimates apply also to a single \(y_t-1\).

At low radius \(R_0\) the first parenthesis in J7 is
\(O_\ell(N^{.373})\) by J13, since
\(.33((17/8)1.001-1)<.373\), and the higher derivative there
has the additional \(N^{-2}\). At the larger radius R the second
parenthesis is \(O_\ell(N^{.001})\). Accordingly each J7 product
error with one low factor and the other at most radius R is
\(O_\ell(N^{-.626})\). Apply this inductively to the low product,
multiplying each previous error on the outside by the next
\({\rm Op}_N(y_t)\), whose accumulated norm cost is bounded above.
For \(a_{\rm lo}=\prod_{|t|\le R_0} y_t\) this gives
\[
    \|Y_{\rm lo}-{\rm Op}_N(a_{\rm lo})\|_\tau
                        =O_\ell(N^{-.626}\log N+N^{-.67}).
\]
In particular \(\|{\rm Op}_N(a_{\rm lo})\|_{\rm op}=O_\ell(1)\).

In J3 drop \(|t|>R\) with operator error
\(O_\ell(\lambda^{-R})=O_\ell(N^{-.66})\). On the two outer
segments \(R_0<|t|\le R\), expand \(Y_t=I+(Y_t-I)\). The sum of
norms of these increments is \(O_\ell(\lambda^{-R_0})\), so all
terms with at least two increments have total **operator** norm
\(O_\ell(N^{-.66})\), even across opposite sides of the low block.
The identical expansion on ordinary symbols has the same sup-norm
error. The remaining operator terms are \(Y_{\rm lo}\),
\((Y_t-I)Y_{\rm lo}\) for positive outer dates and
\(Y_{\rm lo}(Y_t-I)\) for negative outer dates. Replace the low
block first and each single high increment second; the preceding
operator bound on \({\rm Op}_N(a_{\rm lo})\), J12 and bounded true
increment norms justify these replacements in normalized
Hilbert--Schmidt norm. Apply J7 once per such term. This never
applies a product estimate to two rough outer factors.

Each ordinary product retained has \(H^2\)-norm
\(O_\ell(N^{.662})\) by J13 with \(r=R\) and subtraction if needed.
Thus J6 lets us pass to its center projection at cost
\(O_\ell(N^{-1.338})\) per term. On the projected symbols only,
restore the discarded ordinary products and tails using the
\(L^2\)-contraction and the \(O_\ell(N^{-.66})\) sup-norm error.
Their full symbol is J10. All errors, including the
\(O(\log N)\) terms and the low product logarithm, are
\(O_\ell(N^{-3/5})\). This proves J4 and J5 with no regularity
hypothesis on \(H^{-1}\) beyond the bounded continuous displacement
already used, and no energy or cancellation hypothesis on the
physical clocks.
