# Physical signed packet decorrelation at fixed nonzero translations

**BGS-TRACE-681 (actual signed translated-graph law).** Use the zero-character physical map, literal \(\tau=10^{-80}\), odd
\(N\to\infty\), the area-one torus, and the coherent packets and conventions
of [R §R2](physical_native_raw_synchronized_analytic.md). Set
\[
 A_m(z)=\langle\varphi_z,U_N^m\varphi_z\rangle,\qquad
 z_m=\operatorname{tr}_N U_N^m=\int A_m(z)\,dz.
\]
The mean identity uses the exact frame, not approximate packet normalization.
The following is a statement at **individual prescribed displacements and
clocks**, not a phase average or a bound on the scalar trace.

## 1. Statement

Let \(K_0\) be any compact subset of \(\mathbb T^2\setminus\{0\}\).
Take two lists of arbitrarily chosen integer clocks of fixed respective
sizes, allowing repetitions and coincidences between the lists. Let
\(Y_N,Z_N\) be bounded uniformly Lipschitz functions of the corresponding
vectors of fields at a common point, with uniformly bounded suprema on
the fixed packet range. For every fixed continuous test g,
\[
 \sup_{\eta\in K_0}\left|
 \int g(x)Y_N(x+\eta)\overline{Z_N(x)}\,dx
   -\int g\,\int Y_N\,\overline{\int Z_N}\right|=o(1).             \tag{P1}
\]
This is uniform in the clocks and in families with the indicated fixed
bounds; one may also let g range over a compact subset of continuous
tests. In particular
\[
 \int A_m(x+\eta)\overline{A_{m'}(x)}\,dx
             =z_m\overline{z_{m'}}+o(1)                             \tag{P2}
\]
uniformly as above, including both clocks equal to \(3\cdot7^{n-1}\)
at \(N=7^n\). Unlike a zero-displacement formula, the answer involves
the product of the two scalar means, not an unknown local covariance.

Here is the signed periodic-root version. For \(m,m'\asymp N\), choose
the phases of the original rooted weights \(\beta_m\) as in
[physical local fields §F1](physical_native_raw_quantum_local_fields.md)
and let \(K_N(u)=\sum_{a\in\mathbb Z^2} K(\sqrt N(u+a))\).
For every Schwartz K and fixed smooth G on the product torus,
\[
 \begin{split}
 \frac1N\!\sum_{x\in\mathrm{Fix}(F^m),\ y\in\mathrm{Fix}(F^{m'})}
 \beta_m(x)\overline{\beta_{m'}(y)}
 G(x,y)K_N(x-y-\eta)
 ={}&\widehat K(0) z_m\overline{z_{m'}}
       \int G(w+\eta,w)\,dw+o(1).                                  \tag{P3}
 \end{split}
\]
The estimate is uniform on the same compact displacements and clock bands.
In particular a mark with zero integral along the translated graph has
vanishing normalized signed sum there, even at one prescribed turn.
For \(G=1\) and \(\int K=1\), **any one** such displaced sum reads the
macroscopic trace peak at equal clocks. Its magnitude is not evaluated
here. This is not a claim that the full unsmoothed Weyl echo at each
individual label equals that peak. There is no uniform assertion as the
translation approaches zero.

## 2. A geometric fact for the literal nonlinear torus map

Write \(\Psi=F^{-1}=S\circ\Phi_\tau\),
\(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\),
\(\lambda=3+2\sqrt2\), using
[the explicit physical convention, §§2 and 5](../spectral_research/proofs/research_round7_2026_10_21/r7_return_all_fixed_powers_phase_separation.md).
Here \(\Phi\) is the flow of \(X=(a_p,-a_q)/(2\pi)\) with the
ordinary, half-shift-corrected symbol a of (2.1). The map is analytic,
area preserving, and conjugate by a lift-equivariant homeomorphism
homotopic to the identity to S, as in
[the zero-pulse construction, §O2](physical_native_raw_macroscopic_chord.md).
Area is ergodic by
[weighted periodic equidistribution §§2–3](weighted_periodic_equidistribution.md).
For either one of the stable and unstable line fields E of \(\Psi\),
we prove
\[
   |\{x:E(x+\eta)=E(x)\}|=0\quad(\eta\ne0).                       \tag{P4}
\]
The two different fields lie in disjoint fixed cones even at distinct
base points.

**Regularity and density of the two families of leaves.**
Take linear eigen-coordinates, ordered as expanding and contracting.
For example first conjugate S by \(\operatorname{diag}(\sqrt2,1)\)
to a symmetric matrix and use an orthogonal diagonalization. Work on
the resulting linear torus, using lifts when needed. For the forward
map, and also the inverse after exchanging coordinates, write
\(G=\operatorname{diag}(\lambda,\lambda^{-1})+\rho\) to mean the
linear map plus a periodic displacement. Its derivative perturbation
has sup norm below \(10^{-6}\) in a fixed complex neighborhood of
the real plane: on the real plane this follows from
\(\|DX\|_\infty\le2000\), the variational bound
\(\|D\Phi_{\pm\tau}-I\|\le e^{2000\tau}-1\), and the fixed
coordinate changes, then use analyticity and compactness. Take max norms,
shrinking the strip if necessary. In particular \(\mathrm{Lip}(G)<7\).

For \(DG=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\)
the stable graph slope \((h(x),1)\) is the fixed point of the transform
\[
            h(x)\longmapsto
     \frac{d(x)h(Gx)-b(x)}{a(x)-c(x)h(Gx)} .
\]
The range \(|h|\le1/10\) is invariant; the fibre derivative is bounded
by \(1/25\), since the determinant is one. The base derivative with
fibre fixed is bounded. Iterating from zero gives a uniformly Lipschitz
limit, since the recursion for Lipschitz constants has multiplier at most
\(7/25\). The associated tangent vectors contract, because the new
second component is \(ch+d\), of modulus below 1/4. The inverse argument
gives the transverse expanding field in the other cone.

For clarity, analyticity is needed only **along each individual leaf**.
Fix a forward orbit \(x_j=G^j x\) on lifts and put
\(R_j(e)=\rho(x_j+e)-\rho(x_j)\). For a small complex initial stable
coordinate t, solve for corrections \(e_j=(u_j,s_j)\), \(j\ge0\), by
\[
 u_j=-\sum_{l\ge j}\lambda^{j-l-1}R_l^u(e_l),\qquad
 s_j=\lambda^{-j}t+\sum_{l<j}\lambda^{-(j-l-1)}R_l^s(e_l).
\]
In \(\sup_j 2^j|e_j|\) on a small ball inside the strip, these
right sides contract with constant bounded by
\(10^{-6}\max\{(\lambda-1/2)^{-1},2/(1-2/\lambda)\}<10^{-5}\).
They map the ball to itself for small t. Iteration and locally uniform
convergence give holomorphic dependence; real t gives a real graph
\(x+e_0(t)\) with \(s_0=t\). Its forward images are
\(x_j+e_j(t)\) by the equations. The differentiated corrections decay
like \(2^{-j}\) on a smaller disk by Cauchy, so the tangent lies in the
stable field (a nonzero expanding component cannot decay). Consequently
these local analytic graphs agree with the unique integral curves of
the Lipschitz slope field. The global lifted curves are real analytic
graphs over the entire stable coordinate: the equation \(du/ds=h(u,s)\)
has unique global solutions by boundedness and Lipschitz regularity, and
the local graphs just proved cover them.

Every such leaf is dense after projection. In fact an equivariant lift
J of the conjugacy from G to its linear model sends it into a linear
stable line: forward distances between two fixed lifted points of one
leaf decay by contraction of the intervening arc, and J is uniformly
continuous. Any constant lattice discrepancy in the lift equation
cancels in differences. The image is the full line because J differs
from the identity by a bounded amount and the stable coordinate on the
graph ranges over the real line. The linear stable slope in the original
lattice is irrational. All arguments apply also to the other family.

**No positive-area tangencies unless the whole field is periodic.**
Compare the given field and its translate, using the common cone and
graph coordinates above. If they agree on a set of positive area,
then some leaf of the first family has an accumulation of agreement
points on a finite arc. Indeed the flow boxes obtained by varying the
initial horizontal coordinate on a transverse segment and the stable
coordinate on a small interval are bi-Lipschitz by the Lipschitz ODE
and its reverse; apply Fubini there. At an accumulation point use the
graphs f and g of the two leaves through it, writing the parameter
relative to that point. Unless they coincide locally, analyticity
gives \(f(s)-g(s)=c s^d+O(s^{d+1})\) for finite \(d\ge2\), \(c\ne0\).
At agreement points on f, Lipschitz continuity of the second slope
field gives \(|f'(s)-g'(s)|\le C|f(s)-g(s)|\), impossible along the
accumulating sequence by the respective orders \(d-1,d\).
Identical arcs extend to identical global graphs by real analyticity.
The slopes then agree on a dense projected leaf, hence everywhere.

**No nonzero translational period of either field.**
If a translation preserves the stable direction of G globally, it
maps each lifted stable leaf to a stable leaf by uniqueness. For the
unit expanding left eigenvector \(\ell_G\) of the corresponding
linear model \(L_G\), the limit
\[
       \phi_G(x)=\lim_{j\to\infty}\lambda^{-j}\ell_G G^j(x)
               =\ell_G x+v_G(x)
\]
exists uniformly after subtracting the linear part, by summing
discounted bounded periodic displacements. It is constant along each
lifted stable leaf, by forward contraction. Thus
\(\phi_G(x+\eta)-\phi_G(x)\) is a continuous periodic function constant
along a dense projected leaf, hence constant on the torus. Taking its
mean shows \(v_G(x+\eta)=v_G(x)\).

For \(G=\Psi\), \(\ell_+=(1,\sqrt2)/\sqrt3\), the two basic
Fourier coefficients of this periodic displacement have modulus at
least \(\tau/800\) by (5.1)–(5.3) in the cited physical convention,
passing to the uniformly convergent limit. We check the reverse case
explicitly. For \(G=\Psi^{-1}=\Phi_{-\tau}S^{-1}\),
\(\ell_-=(1,-\sqrt2)/\sqrt3\), put
\(d_-=\Phi_{-\tau}-I\). Then
\[
 v_G(x)=\sum_{j\ge0}\lambda^{-j-1}\ell_- d_-(S^{-1}G^j x)
      =-\tau\sum_{j\ge0}\lambda^{-j-1}\ell_- X(S^{-j-1}x)
             +O(10^8\tau^2),
\]
where the displayed constant is an upper bound on the absolute error.
Indeed \(\|d_-\|_\infty\le20\tau\),
\(\|d_-+\tau X\|_\infty\le20000\tau^2\), and from
\(\|S^{-j}\|\le\sqrt2\lambda^j\) the recursion gives
\(\|S^{-1}G^j-S^{-j-1}\|_\infty\le50\tau\lambda^{j+1}\).
Use \(\min(10^5\tau\lambda^{j+1},40)\) for the corresponding X
difference and split at j=200, as in (5.2). At frequencies
\(S^{-\mathsf T}e_i\), only j=0 contributes in the linearized sum:
the required input label for j≥1 is \((S^{\mathsf T})^j e_i\), whose
second coordinate has size at least 3, outside the strip of X.
Since \(|\ell_-\widehat X(e_i)|=|\ell_+\widehat X(e_i)|>1/400\)
by (2.2), the coefficients remain nonzero at the literal coupling.
The two frequencies form an integral basis in either case. A translational
period of \(v_G\) is therefore zero on the torus. This proves (P4).

## 3. An elementary projective-frequency argument

Let \(f_N\) be bounded in \(L^\infty(\mathbb T^2)\), weakly null in
\(L^2\), and satisfy \(\|f_N\circ F^{-1}-f_N\|_2\to0\). We record why
any limiting distribution of its position and frequency direction is
supported on the two invariant projective cotangent lines, with
absolutely continuous base marginal. Only fixed-time operators are
needed; there is no long-time semiclassical approximation.

On \(L^2(\mathbb T^2)\) put \(D_i=(2\pi i)^{-1}\partial_i\) and
\(B_{ij}=D_iD_j(1+|D|^2)^{-1}\). Modulo compact operators these
commute with continuous multipliers: for a single base Fourier mode
this is a shift times a diagonal sequence tending to zero, then use
uniform approximation. The four commuting self-adjoint classes
\(B_{ij}\) form a symmetric projection matrix of trace one modulo
compacts, as seen at each Fourier frequency going to infinity.
By the continuous functional calculus in the commutative quotient
algebra they and the continuous base multipliers therefore define a
unital symbol representation of
\(C(\mathbb T^2\times\mathbb {RP}^1)\) modulo compact operators:
the coordinate symbols are x and the entries of
\(\xi\xi^t/|\xi|^2\), respectively. Indeed every character of the
generated algebra evaluates the base at a point and those four
entries at a real rank-one orthogonal projection. No injectivity of
this representation is required.

Write \(V f=f\circ F^{-1}\). Conjugation by V preserves that algebra
and acts on symbols by pullback under the inverse of
\[
      \mathcal F(x,[\xi])=(Fx,[DF(x)^{-\mathsf T}\xi]).
\]
For the differential generators this follows without a symbolic
calculus assumption. On smooth functions put
\(D'_i=V D_i V^{-1}\), a smooth first-order operator whose vector
of principal forms at x is \(B(x)\xi=DF(F^{-1}x)^t\xi\). Write
\[
 V B_{ij}V^{-1}=
 [D'_iD'_j(1+|D|^2)^{-1}]
 [(1+\textstyle\sum_l (D'_l)^2)(1+|D|^2)^{-1}]^{-1}.
\]
The two brackets belong to the algebra modulo compacts, by expanding
derivatives (terms of order at most one times the resolvent are compact).
The second bracket is invertible: pullback by a smooth diffeomorphism
and its inverse are bounded on \(H^2\), or use its strictly positive
quotient symbol for inversion modulo compacts. The quotient gives
\((B\xi)_i(B\xi)_j/|B\xi|^2\), as asserted. Multiplication operators
transform exactly.

Pass to any subsequence, extracting further so the quadratic forms
\(\langle f_N,\operatorname{Op}(a)f_N\rangle\) converge on a countable
dense family of symbols, where Op denotes any representatives of the
preceding classes. Compact errors disappear by weak convergence; the
resulting positive bounded functional extends by the quotient norm
bound to continuous symbols, hence gives a finite positive measure
\(\mu\). The base marginal is bounded by
\(\sup_N\|f_N\|_\infty^2 dx\). Near-invariance gives
\(\mathcal F_*\mu=\mu\). For projective cotangent directions off
the two invariant lines, the ratio of contracting to expanding
components tends to zero under iteration, by uniform hyperbolicity.
The distance from the union of those lines thus tends to zero for
every point, including points already on the union. Integrate this
bounded continuous distance and use invariance and dominated convergence.
The measure is supported on the two lines, namely the annihilators of
the stable and unstable fields.

Apply this argument jointly to two such sequences \(f_N,g_N\) on any
subsequence, and let \(\eta_N\to\eta\ne0\). Translation of \(f_N\)
to \(f_N(\cdot+\eta_N)\) translates its measure on the base by
\(-\eta\) without changing frequency directions. This follows first
on products of multipliers and the \(B_{ij}\), which commute exactly
with translations in the frequency factors; varying continuous
multipliers converge uniformly. The translated sequence is still
weakly null by strong continuity of translations on fixed test functions.
By (P4), cone separation and absolute continuity of the base marginals,
the translated measure and that of \(g_N\) are mutually singular.
Consequently
\[
       \int a(x) f_N(x+\eta_N)\overline{g_N(x)}\,dx\to0             \tag{P5}
\]
for every continuous a. Indeed choose a continuous symbol between zero
and one near 1 in the first measure's \(L^2\) and near 0 in the
second's, by regularity on this compact space. Insert a representative
of the symbol and its complement in the pairing. Cauchy–Schwarz and
the quadratic limits make the two errors arbitrarily small: the
squared norms are governed by the squared symbols since the quotient
map preserves products and adjoints. The test a simply multiplies the
second symbol. Every initial subsequence admits this argument.

## 4. Physical application and the signed root identity

By [F2](physical_native_raw_quantum_local_fields.md) each \(A_m\) is
approximately invariant in \(L^2\) at one iterate, uniformly in every
integer m. The packets give a uniform sup bound by R2. Composing with
the fixed-size uniformly Lipschitz tests preserves both bounds. Subtract
the respective means. Each resulting sequence is weakly null: any weak
limit is invariant by the fixed-time estimate, hence constant by area
ergodicity, and has zero mean. Apply (P5), restoring the means using
weak convergence, to obtain (P1). Compactness of the displacements
and sequential contradiction give all stated uniformities. Taking the
identity functions proves (P2). The same bounded Lipschitz conclusion
holds for the original signed local fields
\(B_{K,m}(z)=\sum_x\beta_m(x)K_N(x-z)\)
with \(m\asymp N\), by the \(L^2\) replacement
\(B_{K,m}=\widehat K(0)A_m+O_{L^2}(1/\sqrt{\log N})\) of F1
and [its Schwartz extension, §X7](physical_native_raw_displaced_saddle.md).

For (P3) start with a compact Fourier window and choose J with smooth
compactly supported Fourier transform equal to one on the support of
\(\widehat K\) and at zero. Then
\[
 \int K_N(x-w-\eta)\overline{J_N(y-w)}\,dw
                         =N^{-1}K_N(x-y-\eta).
\]
For a single mode \(G(x,y)=e(l\cdot x+r\cdot y)\), extract the
factors \(e(l\cdot(w+\eta))\) and \(e(-r\cdot w)\) in the two
respective fields, the latter before complex conjugation. The windows
are thereby multiplied by \(e(l\cdot u/\sqrt N)\) and
\(e(-r\cdot u/\sqrt N)\). The fixed-mode F1 bounds are uniform on
these windows, whose integrals tend to the original ones. Apply (P1)
with the remaining base mark to obtain (P3). Passage to every smooth
G and Schwartz K uses exactly the dominated Fourier extensions in
[F4](physical_native_raw_quantum_local_fields.md) and
[X6](physical_native_raw_displaced_saddle.md): translation of the
first center preserves each \(L^2\) bound, and the extra Fourier phases
have modulus one, so the polynomial packet and mark majorants there
are unchanged. Equivalently first truncate in Fourier packets and
mark modes, apply the preceding fixed-mode result, and then remove
the truncation with those summable uniform majorants.

For example at \(N=7^n\) put \(r=7^{\lceil n/2\rceil}\) and
\(v=((N-r)/2,1)\). The split multiplier \(1+(N-r)/(2d)\) on the
orbit of \((0,1)\), where \(d^2=2,\ d=3\bmod7\), has inverse
\(1-(N-r)/(2d)\) and belongs to the subgroup generated by \(3+2d\).
In the ordinary packet coordinates the corresponding displacement is
\(\eta=(-v_1,v_2)/N\to(1/2,0)\) on the torus. Thus (P2)–(P3)
include an explicit deterministic macroscopic offset on the requested
orbit. The full Weyl echo also reads the same peak on average over
[the sparse split multiset](physical_native_sparse_split_orbit_echo.md),
but the present argument does not remove its nonzero-chord part at
a single prescribed v.

## 5. What can be removed from the deterministic translated test

At equal literal clocks within the Heisenberg band, remove the
entire long-block modular shadow family of
[TRACE-680](physical_native_relinked_grid_partner_damping.md)
from the sum in (P3). Its absolute contribution remains
\(O(e^{-c m})\), since \(G\) and the spatial window are uniformly
bounded. The resulting signed complement still has right side
\(\widehat K(0)|z_m|^2\int G(w+\eta,w)\,dw+o(1)\).
In particular, at one specified \(\eta\ne0\), an actual persistent
trace peak must come from the complement of all admissible
long relinked nonzero grid tracks. Bounding that complement
is a separate step, not implied by translated decorrelation.

## 6. Fixed integer coverings

The [affine-cover extension](physical_native_affine_packet_independence.md) allows two distinct fixed integer covering maps, including both orientations. It gives the corresponding signed affine-graph law with Haar on the offset fiber and identifies the additional coincident branch for equal covers. This does not evaluate the scalar physical trace.
