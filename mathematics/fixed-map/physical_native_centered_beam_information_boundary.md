# Geometric beam support and dual Hilbert--Schmidt unitarity do not determine the pinned trace

**BGS-TRACE-512 (scoped).**

This is an abstract sharpness statement for the [centered-endpoint Dirichlet beam description](physical_native_all_weyl_dirichlet_scattering.md), not a counterexample to the finite native quantum map. Even exact two-ended label localization, exact Hilbert--Schmidt unitarity and preservation of Hermitian matrices in every dual fiber, and the singular-value consequences of interval filters, do not fix the pinned trace. Without quantitative information about the coherent amplitudes inside the allowed beams, the pinned finite unitary can have any spectrum.

## A finite two-coordinate rotation grid

Let \(u_0=0,u_1=1,u_{j+1}=6u_j-u_{j-1}\), \(q=u_\ell\),
\(p=u_{\ell-1}\), \(\lambda=3+2\sqrt2\). The beam group is
\(G=\mathbb Z/q\) with additive coordinates
\[
  x(t)=t/q,\qquad y(t)=pt/q \pmod 1.
\]
Every product of intervals \(I\times J\) has
\(q|I||J|+O(\ell)\) elements of \(G\), uniformly in their locations.
For each \(j\le\ell\), the quotients \(u_{j-1}/u_j\) and \(p/q\)
are within \(O(u_j^{-2})\); this follows from
\(u_{j-1}/u_j=\lambda^{-1}-\lambda^{-j}/u_j\).
On any \(u_j\) consecutive first-coordinate integers, the
second coordinates are therefore within \(O(u_j^{-1})\) of
a shifted evenly spaced \(u_j\)-grid, as consecutive \(u\)'s
are coprime. A rotation-grid interval has count discrepancy \(O(1)\)
on each such block. Since \(u_{j+1}<6u_j\), greedily decompose
the first interval's integer run into at most five blocks per
scale. This proves the claimed \(O(\ell)\) bound, including
a wrapped interval by splitting it in two.

Thus when \(q\delta^2\gg\ell\), every prescribed pair of carriers
\((x_0,y_0)\) has labels with \(|x(t)-x_0|_{\mathbb T}\le\delta/4\)
and \(|y(t)-y_0|_{\mathbb T}\le\delta/4\).

## Construct the countermodel with exact unitarity

Use the periodic modular Weyl basis \(W_i\), \(i=(k,z)\in(\mathbb Z/N)^2\),
for odd \(N\). Choose its centered representatives so adjoint sends
\(i\) to \(-i\). Let \(x_i,y_i\in\mathbb T\) be any odd input and
output carrier maps (in particular the centered native carriers),
with \(x_0=y_0=0\). By the rectangle count choose \(f_i,g_i\in G\)
with
\[
 x(f_i)=x_i+O(\delta/4),\quad y(f_i)=O(\delta/4),\qquad
 x(g_i)=O(\delta/4),\quad y(g_i)=y_i+O(\delta/4).
\]
Choose them simultaneously on the pairs \(i,-i\), with
\(f_{-i}=-f_i,\ g_{-i}=-g_i,\ f_0=g_0=0\). This is consistent
because \(N\) is odd. Signs in these displays use circle distance.

Take any ordinary \(N\)-dimensional unitary \(V\), and let
\(A=\operatorname{Ad}(V)\) in the Weyl basis. Define exact
sector matrices by
\[
     Z_t(j,i)=A_{ji}\,\mathbf1_{\{t=f_i+g_j\}} .
\]
Then \(\sum_t Z_t=A\), and every entry is supported inside the
two-ended rectangle
\[
   |x(t)-x_i|_{\mathbb T}\le \delta/2,\qquad
   |y(t)-y_j|_{\mathbb T}\le \delta/2 .
\]
The tiny \(O(1/q)\) hybrid-endpoint correction in the physical
centered beam theorem can be absorbed in the unused half of
the \(\delta\) bandwidth. For every dual \(s\in G\) define
\[
     \widehat Z(s)=\sum_t e^{2\pi i st/q} Z_t
                  =D_g(s)\,A\,D_f(s),
\]
where the two diagonals consist of \(e^{2\pi i s g_j/q}\)
and \(e^{2\pi i s f_i/q}\). This is exactly unitary on
Hilbert--Schmidt space. Oddness of \(f,g\) makes it
Hermiticity preserving, and their zero values on the identity
give unitality and trace preservation. Positivity on the
physical matrix cone is not claimed in other dual fibers.
For a first interval, the sector sum agrees exactly with
\(A\) on carriers deeper than \(\delta\) inside, and is
exactly zero on carriers farther than \(\delta\) outside.
This gives the same one-sided singular-value filter statements;
the two-ended equality on strict interior input and output
subspaces holds as well.

At \(s=0\) the dual is exactly \(\operatorname{Ad}(V)\), and its
trace is \(|\operatorname{Tr}V|^2\). The choice of \(V\), and
even of a fixed \(V\) used consistently at \(s=0\) over an
entire clock band through \(A_\ell=\operatorname{Ad}(V^\ell)\),
was arbitrary. This comparator does not satisfy the explicit
native kick amplitudes or assert that all its duals are
adjoints of physical unitaries; the centered physical theorem
itself only needs Hilbert--Schmidt unitarity. A comparison that
uses the actual coherent amplitudes, stronger mixed
constraints, or an exact relation across dual characters
is not ruled out.

## The full positive transport data can be identical

Unitary Fourier fibers imply by finite Parseval the exact relations
\(\sum_t Z_t^*Z_{t+r}=\delta_{r0}I\) and their output counterparts.
Hence the positive square weights \(|Z_t(j,i)|^2/N^2\) give uniform
input and output Weyl marginals and the same two-window concentration.
More strongly, take \(V_1=I\) and
\(V_2=\operatorname{diag}(1,e_N(1),\ldots,e_N(N-1))\).
Both adjoints are diagonal in the same Weyl basis:
the second multiplies \(W_{k,z}\) by \(e_N(-z)\). With the same
\(f,g\) their squared weights are identical pointwise in \(i,j,t\)
(and their unitary dual fibers have the same entrywise magnitudes).
Yet their pinned returns are \(N^2\) and \(0\), respectively.
Thus even the *entire* positive squared-beam transport measure
and its exact unitarity relations do not determine the coherent
pinned return within this abstract class.
