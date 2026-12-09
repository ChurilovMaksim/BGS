# Stable same-time readout of the central return from low Weyl insertions

9 December 2026. **Exact model, uniformly for odd \(N\) and \(N<m<2N\).**
For the original fixed kick and for each \(A>0\), the complex trace
\(\operatorname{Tr}U_N^m\) is determined to absolute error \(O_A(N^{-A})\)
by \(O_A(\log N)\) specified noncentral, same-time Bloch returns. Each
input is one scalar trace with one insertion of a Weyl operator of
integer charge \(O_A(\log N)\). The readout weights have uniformly
bounded total variation. These are **marked** traces; ordinary scalar
traces on those fibres are not the data used here. The theorem does not
evaluate their coherent combination or prove the pair law.

## 1. Operators, grid, and the known phase

Use the plane Weyl/metaplectic convention of the
[marked Bloch calculation](physical_bloch_cross_interference_20261203.md)
and [physical winding trace](physical_dense_winding_mass_and_sign_20261202.md).
Let \(L=S^{-1}\), \(M W(z) M^*=W(Lz)\), \(V=K M\), and
\(K=\exp(iN\tau\,\mathrm{Op}_N g)\). Write \(e(x)=\exp(2\pi i x)\) and
\[
  W(z)W(z')=e(-N\Omega(z,z')/2)W(z+z'),\quad
  \Omega(z,z')=z_1z'_2-z_2z'_1.
\]
Use the linearized lattice generators
\(R_n=(-1)^{N n_1n_2}W(n)\) and the fibre
\(E_y=\{R_n f=e(n\cdot y)f\}\).
The standard fibre is \(E_0\). The forward boundary map for \(M\)
is \(C=L^{-\mathsf T}\), since \(R_n M=M R_{L^{-1}n}\), with preserved
quadratic parity. The kick commutes with the \(R_n\), so \(C\)
is also the forward boundary map for \(V\). For unwrapped \(y\),
\(W(z_y):E_0\to E_y\) with \(z_y=(y_2,-y_1)/N\); this follows
from the exact Weyl commutation law.

Set \(r=\lfloor m/2\rfloor\). Choose either coordinate axis of
\(\mathrm{Fix}(C^m)\), with grid denominator \(q\), and put
\[
 y_j=j e_i/q,\qquad x_j=C^{r-m}y_j=C^r y_j,\qquad z_j=z_{y_j}.
\]
The two axis denominators follow by coordinate interchange from the
[exact native fixed-point grid](winding_defect_locality.md#6-exact-finite-group-grid-and-the-fourier-quadrature-bound);
both are comparable to \(\lambda^{m/2}\), where \(\lambda=3+2\sqrt2\).
Use the scalar
\[
  Z_j=e(N\Omega(z_j,L^m z_j)/2)\,
       \operatorname{Tr}_{E_{x_j}}\!\left[V^m W(v_j)\right],
  \qquad v_j=(L^{r-m}-L^r)z_j .
\]
Compatibility implies \(Nv_j\) is integral: the symplectic quarter turn
intertwines \(C\) and \(L\), and \((C^m-I)y_j\) is integral.
Thus \(W(v_j)\) preserves \(E_{x_j}\). For \(0<|j|=O(\log N)\)
these fibres are nonzero and distinct. They need not be near zero in
the original boundary variables; it is \(y_j\), the **centered**
coordinate, that is near zero.

More explicitly, write \(\lambda^r=a+b\sqrt2\). For \(m=2r\) the
denominators are \(4b,2b\), and
\(L^{-r}-L^r=\left(\begin{smallmatrix}0&4b\\2b&0\end{smallmatrix}\right)\).
The \((x_j;Nv_j)\) pairs are
\(((aj/(4b),j/2);(-j,0))\) and
\(((j/2,aj/(2b));(0,j))\) on the two axes. For \(m=2r+1\) the common
denominator is \(q=2(a+2b)\) and
\(L^{-r-1}-L^r=q\left(\begin{smallmatrix}1&2\\1&1\end{smallmatrix}\right)\).
The pairs are \(((aj/q,2bj/q);(-2j,-j))\) and
\(((bj/q,aj/q);(j,j))\). In particular the insertion is nonidentity
modulo \(N\) in the stated noncentral sample range. The integer matrix
step is checked in
[Lean](../../formalization/Bgs/PellAntipodalSourceArithmetic.lean), and an
[exact replay](../../computations/verification/physical_same_time_low_weyl_mark_grid_replay_20261209.cjs)
checks both axes and both parities on 3,058 compatible cases. Neither check
samples the physical return values.

## 2. Centering and the small Fourier band

Put \(P_m=M^{-r}V^m M^{r-m}\). This preserves every fibre and
is the ordered product of \(M^{\ell-r}K M^{r-\ell}\),
\(0\le\ell<m\). For real \(t\), with \(y_t=t e_i/q\), write
\[
  F(t)=W(-z_{y_t})P_m W(z_{y_t})\big|_{E_0}.
\]
It is unitary for the entire real line, in the unwrapped frame. At a
compatible integral sample \(j\), the maps \(A_j=M^{r-m}W(z_j)\)
and \(D_j=M^r W(z_j)\) both take \(E_0\) to \(E_{x_j}\).
Consequently
\(\operatorname{Tr}_{E_0}(M_0^m F(j))
=\operatorname{Tr}_{E_{x_j}}(V^m A_jM_0^m D_j^*)\).
On the plane the insertion simplifies to
\[
 M^{r-m}W(z_j)M^m W(-z_j)M^{-r}
 = e(N\Omega(z_j,L^m z_j)/2)W(v_j),
\]
by Weyl multiplication after moving \(W(z_j)\) across \(M^m\).
This gives exactly \(Z_j\), including its phase; \(Z_0=\operatorname{Tr}U_N^m\).

A conservative bound for the original real midpoint symbol is
Fourier support \(\|\ell\|_\infty\le16\) and Weyl coefficient
\(\ell^1\)-norm at most \(10\). The same proof below is uniform
for this whole symbol class and every real \(|\tau|\le10^{-10}\);
in particular it applies at the literal \(\tau=10^{-80}\).
Replace each kick by the Taylor polynomial of degree
\(n_0=\lfloor10^{-6}N\rfloor\). The scalar real Taylor remainder
and self-adjointness give uniform operator error
\[
 \frac{(10N|\tau|)^{n_0+1}}{(n_0+1)!}\le e^{-cN},
\]
for a fixed \(c>0\) and all sufficiently large \(N\). The polynomial
word differs from the original in norm by \(O(m e^{-cN})\),
since each factor has norm at most \(1+e^{-cN}\).

The one-kick polynomial is a sum of \(W(k/N)\) with
\(\|k\|_\infty\le16n_0\). On the plane, before any modular reduction,
the centered word has support
\[
 \|k\|_\infty \le 16 n_0\sum_{\ell=0}^{m-1}\|L^{\ell-r}\|_\infty
 \le 1000 n_0 q.
\]
This follows from the geometric growth bound for the fixed hyperbolic
matrix in either direction and the preceding even/odd values of \(q\).
Conjugation by \(W(-z_{y_t})\) multiplies the \(k\)-term by
\(e(t k_i/(Nq))\). Thus the truncated \(F_b(t)\) has
dimensionless frequency support \(|\omega|\le0.001\) and is
uniformly bounded in operator norm for all real \(t\).
Its distance from \(F(t)\) is \(O(m e^{-cN})\).
This band bound precedes any identification of Weyl labels modulo \(N\).

## 3. Bounded-weight finite stencil

Choose a fixed even nonnegative smooth probability density \(\phi\)
near \(1/2\) on the unit frequency circle, away from the band,
and an even smooth function \(\psi=1\) on the band with support
separated from that of \(\phi\). Let \(J_D(\theta)\) be the
probability density proportional to \(\cos^{2D}(\pi\theta)\) and
put \(H_D=\phi*J_D\). The Fourier coefficients \(a_j=\widehat H_D(j)\)
vanish for \(|j|>D\), have \(a_0=1\), and satisfy
\(\sum |a_j|\le\sum|\widehat\phi(j)|\) independently of \(D\).
In fact all fixed moments \(\sum |j|^p|a_j|\) are bounded.

On the support of \(\psi\), the separation gives an exponential
bound \(O(e^{-c'D})\) for \(H_D\) and its first two derivatives
(absorbing polynomial factors in \(D\)). Two integrations by parts
then give \(\|\widehat{\psi H_D}\|_1\le C e^{-c'D}\).
The multipliers with symbols \(H_D\) and \(\psi H_D\) agree on
every frequency of \(F_b\). Therefore
\[
 \left\|\sum_j a_j F_b(j)\right\|
   \le \|\widehat{\psi H_D}\|_1 \sup_j\|F_b(j)\|.
\]
This uses a uniform real-line norm, not an absolute sum of the
coefficients of the truncated quantum word. Reinsert \(F-F_b\),
apply the scalar functional in §2, and use \(\|M_0^m\|=1\):
\[
 \left|\operatorname{Tr}U_N^m+\sum_{0<|j|\le D}a_j Z_j\right|
 \le CN(e^{-c'D}+m e^{-cN}).
\]
Choose \(D=\lceil C_A\log(2N)\rceil\). All constants are uniform
throughout the original Heisenberg band, and no flux averaging
or shrinking interaction is used.

For a fixed bounded time weight, the squared trace can now be replaced
by the squared modulus of this known linear combination, with
\(o(1)\) error after the usual \(N^{-2}\) time sum. In particular
one must retain the marked **cross terms** at a given time; replacing
their coherent sum by separate absolute values is not an evaluation.
The low-charge traces lie on explicitly prescribed noncentral
compatible fibres, not in an independent random ensemble. Existing
bounds on the unmarked traces and absolute orbit mass do not
supply this missing signed estimate.
