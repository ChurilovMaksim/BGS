# The full folded degree-zero contribution has vanishing signed band energy

**BGS-TRACE-699.**
The literal nonzero kick remains
in the inserted coefficients. The dynamics in the selected monomial
have zero Lie shifts. The result is not about an arbitrary subset
of balanced classes or higher-order words.

## L1. The actual folded monomial

Take \(N=7^n\), the bare matrix \(M\), \(K=e^{iN\tau A_N}\), \(U=KM\),
\(\tau=10^{-80}\), and \(z_1=\tau_N(U)\), where \(\tau_N=\operatorname{Tr}/N\).
For \(A=U^*-\overline{z_1}I\) and a fixed bounded Heisenberg band,
\[
   \sum_{m\in I_N}|\tau_N(M^{m+1}A)|^2
                      =O(1/\log N).                       \tag{L1}
\]
The term is exactly the signed degree-zero monomial subtotal of the
**full folded** lag-zero adjacent pair sum, before deleting any deck
class, imprimitive shore or translated family. In (R3) replace the
\(k=m+1\) adjoint flights by bare flights, retain both physical inserted
coefficient arrays, and sum over all deck classes. At zero character
this is the finite bare supertrace with left/right insertion of A,
normalized by \(N^2\), hence \(|\tau_N(M^{m+1}A)|^2\).
This does not bound the absolute word sum or its restriction to (Z1).

## L2. Exact small-time Weyl symbol of K

Use \(e(t)=\exp(2\pi i t)\), \(J(q,p)=(p,-q)\), and ordinary-half
integer product \(E_d E_v=e(-\sigma(d,v)/(2N))E_{d+v}\), with
\(\sigma(d,v)=d\cdot Jv\).
Use the actual ordinary-half symbol \(g\) of
[TRACE-106, (5)](physical_kick_trace_decay.md), including the
half-period translation of the \(l=\pm1\) modes.
Let \(s_N(\tau,z)\) be the Fourier series of \(e^{iN\tau g}\) in
this twisted algebra, before odd finite reduction. Left multiplication
by g gives the exact equation
\[
  \partial_\tau s_N=iN\sum_d g_d e(d\cdot z)\,
                   s_N(\tau,z+Jd/(2N)),\qquad s_N(0,z)=1.           \tag{L2}
\]
There is an exact factorization
\(s_N=e^{iN\varphi}b_N\), on a fixed complex strip, where the phase
is real on real z and independent of N, and the amplitude and each
fixed derivative are uniformly bounded on smaller strips. The eikonal
is
\[
  \partial_\tau\varphi=g\big(z-J\nabla\varphi/(4\pi)\big),\qquad
                   \varphi(0,z)=0.                                 \tag{L3}
\]
To construct it, solve the complex characteristic system for this
analytic Hamiltonian with initial momentum zero. The initial-coordinate
map differs from identity by \(O(|\tau|)\) in value and derivative,
hence is inverted by contraction on a slightly smaller strip.
Integration gives the periodic analytic action, real for real data;
\(\varphi=\tau g+O(\tau^2)\).
For the literal Fourier symbol \(\sum|g_d|<2,\ |d|_1\le10\).
On an initial spatial strip .01 and momentum tube .01 all fixed
first/second derivatives of the Hamiltonian are bounded by \(10^6\).
The characteristic estimate, even with a reserved strip gap \(10^{-4}\),
gives a real Taylor remainder bound \(10^{25}|\tau|^2\).
The horizontal seventh harmonic has modulus \(>1/10\); thus the
action at the literal nonzero time is not constant.

For the exact amplitude, subtract the limiting term
\(e^{i(Jd/2)\cdot\nabla\varphi}b_N(z)\) in each term after substituting
in (L2). The two remaining differences are the amplitude shift and
the difference of the exact shifted action from its linear jet.
The amplitude shift costs \(O((N\Delta)^{-1})\) across analytic strips
at distance \(\Delta\), since the shift is real. The phase difference
costs \(O(N^{-1})\) uniformly on the fixed strip. Multiplication by iN
gives \(C/\Delta\). On the reserved strip gap the ordered Dyson terms
are bounded by \((C'|\tau|)^r\), using gap \(\Delta=D/r\) and the simplex
volume; the above finite symbol and strip bounds allow \(C'\ll10^{70}\).
This gives a uniformly bounded analytic solution. At fixed N the
original equation is bounded on continuous periodic functions, where
uniqueness identifies this with the exact twisted series.
Cauchy gives every fixed small-strip derivative bound.
Use the negative-time symbol \(s=s_N(-\tau,\cdot)\) for \(K^{-1}\)
below and write \(\phi=\varphi(-\tau,\cdot)\).

## L3. Ordinary aliases on the 2N grid

Write \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(T=S^{\mathsf T}\), and \(W_d=E_d\) on the finite space.
The exact integer symbol of \(\operatorname{Ad}_M^j K^{-1}\) is
\(\widetilde s_j=s\circ S^j\). First fold both coefficient arrays
modulo \(2N\) without signs. They are the sampled DFTs on the \(2N\)
grid. The second folding has
\(\epsilon(v,\delta)=(-1)^{v_1\delta_2+v_2\delta_1+N\delta_1\delta_2}\),
where \(\delta\in\{0,1\}^2\) is the relative alias.
The product of two ordinary alias signs equals this sign on their
difference, evaluated at the full first representative:
\(\epsilon(v_0,a)\epsilon(v_0,b)=\epsilon(v_0+Na,b-a)\).
Finite Parseval therefore gives
\[
 \tau_N((K^{-1})^*\operatorname{Ad}_{M}^{j}K^{-1})
    =\sum_{\delta\in\{0,1\}^2}(-1)^{N\delta_1\delta_2}
      \frac1{(2N)^2}\sum_{z\in((2N)^{-1}\mathbb Z/\mathbb Z)^2}
        \overline{s(z-J\delta/2)}\,\widetilde s_j(z)\,
                                  e(-N\delta\cdot z).              \tag{L4}
\]
Indeed multiplication by \(e(-N\delta\cdot z)\) shifts the
second array from w to \(w+N\delta\), and the shift of the
first symbol supplies \(e(w\cdot J\delta/2)\) after conjugation.
No truncation of the aliases is used.

## L4. Short correlation sum at literal fixed kick

Let \(v_s\) be a unit irrational contracting direction of S.
The nonconstant real analytic periodic function \(\phi\) has finite
type along \(v_s\) using derivatives of order at least two.
Otherwise, at a point every derivative of order ≥2 would vanish;
its restriction to the straight irrational line would be affine by
analytic continuation, hence constant by boundedness, and constant
on the torus by density. Compactness gives a finite order d and a
positive lower bound for the maximum of orders 2 through d.
Use a finite smooth cover by small stable-coordinate boxes on which
one such derivative of \(\phi(z-J\delta/2)\) is bounded away from
zero. For \(j\ge J_0\) the same partition works for
\(\phi(S^jz)-\phi(z-J\delta/2)\), since the rth stable derivative
of the first term is \(O(\lambda^{-rj})\). Along this direction
the amplitudes and their first derivatives are uniformly bounded.
The one-dimensional van der Corput estimate of order \(2\le r\le d\)
therefore gives \(O(N^{-1/d})\) on each localized integral, uniformly
under **all** additional linear phases.

In the Poisson formula for (L4), the phases in radians are
\[
 \phi(S^jz)-\phi(z-J\delta/2)-2\pi\delta\cdot z-4\pi l\cdot z,
                        \qquad l\in\mathbb Z^2.
\]
There are \(O(C_0^{2j})\) aliases with \(|l|\le C C_0^j\).
For all other aliases a coordinate derivative is uniformly
\(\gtrsim|l|\), by the first derivative bound for \(S^j\).
Repeated periodic integration by parts in that coordinate, using
bounded amplitude derivatives before composition and \(C_r C_0^{rj}\)
after composition, gives total tail \(O_A(N^{-A}C_A^j)\) for
fixed \(A>2\). Choose \(c>0\) small. The bound
\(C_0^{2j}N^{-1/d}+N^{-A}C_A^j=O(N^{-\epsilon})\) then holds
through \(J_0\le j\le c\log N\). For \(j<J_0\) use the unitary
bound one. Consequently
\[
 \sum_{j=0}^{\lfloor c\log N\rfloor}
   |\tau_N((K^{-1})^*\operatorname{Ad}_{M}^{j}K^{-1})|=O(1).          \tag{L5}
\]

## L5. Marked short correlations and finite spectral grouping

The bound from L4 for \(j\ge J_0\) holds uniformly with a final
\(W_d\) in the normalized trace, for any centered label d. Indeed
right multiplication replaces \(\widetilde s_j(z)\) by
\(e(d\cdot z)\widetilde s_j(z-Jd/(2N))\) in (L4), by the same
integer Weyl product before finite reduction. This changes only
the linear term and the real center of the translated action in
the Poisson integral. Along the stable direction all positive
derivatives of that action still contract by \(\lambda^{-j}\)
per order. The first action and its finite type are unchanged,
and \(|d/N|\) is bounded in the Poisson tail estimate. In particular
the marked correlation is \(O(N^{-\epsilon})\) uniformly in d.

The bare matrix M is, up to scalar and unitary conjugacy, the
permutation multiplying x by a split expanding root u on
\(\mathbb Z/7^n\). Indeed the split eigenvectors are a basis over
this ring (sqrt2 is a unit), can be scaled to determinant one,
and the exact raw Weyl covariance realizes the associated
symplectic basis change by a unitary in dimension N. On the
multiplicative diagonal the implementer is the coordinate
permutation. The ordinary-half signs differ from the raw ones
by \((-1)^{v_1v_2}\), preserved because the original T is
identity modulo two. At valuation level with \(7^l\) denominator,
l≥1, the permutation has two cycles of length \(T_l=3\cdot7^{l-1}\);
zero is fixed. Indeed u has order 3 modulo 7 and
\(v_7(u^3-1)=1\) from the root lift modulo 49, and binomial
lifting gives precisely the displayed orders. Thus all relative
eigenvalues belong to the \(T_n\)-clock.

In this basis let \(C_r\) project onto the position valuation shell
\(r<n\), and \(C_n\) onto zero; conjugate these projectors back to
the original basis. Each commutes with M, has rank at most
\(N7^{-r}\), and has Weyl coefficient \(\ell^1\) norm at most two,
as a difference of subgroup indicators in the diagonal basis.
Modular covariance preserves the coefficient norm. For every
bare eigenspace projector \(P_\lambda\), the rank of
\(P_\lambda C_r\) is at most two.

Let P be the normalized Hilbert--Schmidt orthogonal projection
onto the commutant of M. Average \(K^{-1} C_r\) over
\(J=\lfloor c\log N\rfloor\) consecutive adjoint flights. Each
correlation depends on the lag j and equals
\[
  \tau_N((K^{-1})^*\operatorname{Ad}_M^j(K^{-1}) C_r),
\]
since \(C_r\) commutes with M and is an orthogonal projector.
For the finitely many short lags its modulus is at most \(7^{-r}\)
by Cauchy. At the other lags the marked bound and the Weyl
\(\ell^1\) norm give \(O(N^{-\epsilon})\).
Since P fixes the result of projecting any of these adjoints,
\[
           \|P(K^{-1}C_r)\|_\tau^2
               \le C7^{-r}/\log N + C N^{-\epsilon}.
\]
It follows from block Cauchy and the rank bound that
\(\sum_\lambda |\operatorname{Tr}(P_\lambda K^{-1}C_r)|^2
  \le 2N\|P(K^{-1}C_r)\|_\tau^2\).
Use the triangle inequality in the \(\lambda\)-indexed Euclidean
space and \(\sum_r 7^{-r/2}=O(1)\). This yields
\(\sum_\lambda |\operatorname{Tr}(P_\lambda K^{-1})|^2
  =O(N/\log N)\), because the \(O(\log N)\) polynomial error
terms are negligible.

Exact Parseval over the relative \(T_n\)-clock gives
\(\sum_{m\in I_N}|\tau_N(M^m K^{-1})|^2=O(1/\log N)\),
since the band length is \(O(T_n)\) and squared magnitudes are
periodic up to the global phase. Finally \(U^*=M^{-1}K^{-1}\);
the scalar center subtraction has squared band cost \(O(1/N)\),
as \(|z_1|=O(1/N)\) by TRACE-113. This proves (L1).

The small nonzero kick is indispensable for the nonconstant
phase step. At zero coupling the degree-zero contribution is
instead the whole bare one, with a nonzero canonical plateau.
No order-of-limits interchange and no cancellation claim for
separate balanced masks or higher orders follows.
