# Transverse bilinear Gibbs integrals: the log exponent is a common-flat flag length

**BGS-TRACE-635**. Independently reviewed analytic source.

12 December 2026. **Working theorem for independent review.** This is an exact
analytic model for the product of the transverse zoom densities. It does not
assert an approximation uniform in Planck-scale frequency for the physical
signed trace. Its relation to the fixed-map encounter problem is spelled out
at the end.

Let \(0<t<1\), \(s=1-t\), \(f_t(x)=|x|^{-t}e^{-x^2/2}\), and let \(A\)
be any invertible real \(d\times d\) matrix. Set
\[
 {\cal I}_{A,t}(K)=\int_{\mathbb R^d\times\mathbb R^d}
 e^{iK x^T A y}\prod_{i=1}^{d} f_t(x_i)f_t(y_i)\,dx\,dy,\qquad K\ge2.
\]
Let \(r(A)\) be the longest strict flag of nonzero subspaces, ending with
\(\mathbb R^d\), each of which is spanned both by a subset of the coordinate
covectors and a subset of the row covectors of \(A\). Then
\[
 {\cal I}_{A,t}(K)>0,\qquad
 {\cal I}_{A,t}(K)\asymp_{A,t,d} K^{-ds}(\log K)^{r(A)}. \tag{M1}
\]
To read \(r(A)\) combinatorially, choose any nonzero diagonal matching in
the determinant expansion and permute rows or columns to put it on the
diagonal. Draw the arrows \(i\to j\) when the resulting matrix entry
\(A_{ij}\ne0\). Then \(r(A)\) is the number of strongly connected
components. This count does not depend on the matching.

If \(r(A)=1\) (in particular, if all entries are nonzero), define
\[
 W_A(\theta)=\prod_i|\theta_i|^{-t}\prod_i|(A\theta)_i|^{-s},
 \quad c_t=\frac{\sqrt\pi\,2^{1-t}\Gamma((1-t)/2)}{\Gamma(t/2)}.
\]
Then the sharper limit is
\[
 \lim_{K\to\infty}\frac{K^{ds}}{\log K}{\cal I}_{A,t}(K)
  =c_t^d\int_{S^{d-1}}W_A(\theta)\,d\sigma(\theta)\in(0,\infty). \tag{M2}
\]
The usual counting measure is used on \(S^0\).
For \(t=0\) instead, the exact expression is
\[
 {\cal I}_{A,0}(K)=(2\pi)^d\,\det(I+K^2 A^TA)^{-1/2},                 \tag{M3}
\]
with no log enhancement. All constants in M1–M2 are allowed to depend
on the fixed positive \(t\); no controlled onset scale as \(t\downarrow0\)
is asserted.

## 1. Positive scalar Fourier kernel

With \(\widehat f(\xi)=\int e^{i\xi x}f(x)\,dx\), write
\[
 \widehat f_t(\xi)=\frac{\sqrt\pi}{\Gamma(t/2)}
 \int_0^\infty a^{t/2-1}(a+\tfrac12)^{-1/2}
          \exp[-\xi^2/(4(a+\tfrac12))]\,da.
\]
This follows from the positive Gaussian mixture for \(|x|^{-t}\), justified
by absolute integrability before transforming. It is strictly positive.
For \(|\xi|\to\infty\), the portion \(0<a<1\) is exponentially small. In
the remainder use \(b=(a+1/2)/\xi^2\); the ratio \(a/(a+1/2)\) is between
\(2/3\) and 1, so dominated convergence with density
\(b^{(t-3)/2}e^{-1/(4b)}\) gives
\[
 \widehat f_t(\xi)\sim c_t|\xi|^{-s},\qquad
 \widehat f_t(\xi)\asymp_t(1+|\xi|)^{-s}.                            \tag{M4}
\]
The latter follows by positivity and continuity on compact \(\xi\).
Integration first in \(x\) in M1 therefore gives a positive integral and
reduces the order to
\[
 K^{-ds}\int_{\mathbb R^d}e^{-|y|^2/2}
       \prod_i |y_i|^{-t}\prod_i(\epsilon+|(Ay)_i|)^{-s}\,dy,
 \qquad\epsilon=K^{-1}.                                            \tag{M5}
\]

## 2. Dyadic slabs and exact critical chains

First drop the Gaussian and restrict to the unit cube in M5. Normalize all
\(2d\) covectors by fixed constants to have absolute value at most 1 on this
cube, which only changes comparability constants and a bounded number
of levels. Put \(L=\lfloor\log_2(1/\epsilon)\rfloor\). For a coordinate covector
use the positive sum \(\sum_{n\ge0}2^{tn}\mathbf1_{|l(y)|\le2^{-n}}\);
for a row covector use \(\sum_{0\le n\le L}2^{sn}
\mathbf1_{|l(y)|\le2^{-n}}\). These sums are comparable pointwise to their
respective singular factors except on null planes; positivity justifies
termwise integration.

For fixed thresholds \(n_j\) on the \(2d\) covectors, let \(B\) be a basis
chosen greedily in nonincreasing order of \(n_j\). The intersection of all
slabs in the cube has volume bounded above and below by fixed positive
multiples of \(2^{-\sum_{j\in B}n_j}\). For the upper bound use the basis
determinant. For the lower bound choose the inscribed parallelepiped
\(|l_j(y)|\le c_A 2^{-n_j}\), \(j\in B\). Each skipped covector is a linear
combination of earlier independent covectors at thresholds no smaller
than its own. A uniform small \(c_A\) works because there are only finitely
many bases and linear combinations; include the coordinate strips to
ensure the parallelepiped lies in the cube.

Write \(S_\ell=\{j:n_j\ge\ell\}\). The greedy basis truncation has the
rank of every threshold set. Thus the positive term in the dyadic sum
is comparable to
\[
 2^{-\sum_{\ell\ge1}\Delta(S_\ell)},\quad
 \Delta(S)=\operatorname{rk} S-t|S\cap{\cal C}|-s|S\cap{\cal R}|.     \tag{M6}
\]
Each of \({\cal C},{\cal R}\) is an independent family. The defect is
nonnegative, is at least \(\min(t,s)\) when nonzero, and vanishes on a
nonempty set exactly when both portions are full bases of the same
nonzero subspace. At most one such critical set realizes each common
subspace, because the two full families are bases. Every critical level
contains a row covector, so is among the first \(L\) levels.

A sequence \(S_\ell\) is a nested chain with multiplicities. There are
only finitely many distinct strict chains. For each, the total over
multiplicities of the noncritical sets is bounded by geometric series.
Each of its at most \(r(A)\) critical sets has at most \(L+1\) choices
of multiplicity, giving the upper \(O((1+L)^{r(A)})\). For the lower bound,
fix a maximal strict critical chain and take its \(r(A)\) positive
multiplicities with sum at most \(L\). This gives \(\binom{L}{r(A)}\)
distinct threshold vectors and a constant contribution per vector;
all row cutoffs hold. This proves the claimed cube order.

For the Gaussian tail in M5, rescale \(|y|_\infty\le R\) to the unit cube.
The degree \(-d\) of the product including both families cancels the
Jacobian, leaving the same estimate with \(\epsilon/R\). On dyadic
annuli \(R=2^j\) the Gaussian weights decay doubly exponentially; their
sum times \((1+L+j)^{r(A)}\) is \(O((1+L)^{r(A)})\). The unit cube
lower bound retains the Gaussian bounded below. This proves M1.

For the graph statement, take the indicated diagonal matching. A set of
rows indexed by \(J\) spans a coordinate subspace indexed by \(I\) only
if the rows have support in \(I\). By the nonzero diagonal \(J\subset I\),
and equal dimensions force \(I=J\). Conversely, every forward-closed
set of vertices has exactly this common span, since the restrictions
of those rows remain independent. Such sets are the forward-closed
unions of strongly connected components; the longest flag adds one
component at a time in reverse topological order. Its length is the
number of components, as claimed.

## 3. Leading coefficient when the flag has length one

If \(r(A)=1\), the singular factors \(W_A\) are integrable on the sphere.
At a given point, the vanishing covectors have rank at most \(d-1\).
In affine tangent coordinates centered at that point, every vanishing
covector is exactly linear times a common bounded positive chart
factor, and retains its rank. The other factors are bounded. Apply the
dyadic slab argument to the vanishing subfamily (extend a greedy basis
by bounded coordinates) without cutoff. Because no nonempty proper
common subspace is critical, all strict-chain durations are summable
geometrically. Finitely many small charts cover the sphere. The case
\(d=1\) has no vanishing directional factor.

Define \(\psi(x)=|x|^s\widehat f_t(x)\), bounded, tending to \(c_t\) as
\(|x|\to\infty\) and bounded by \(C|x|^s\) at zero. In polar coordinates
the exact identity from integration in \(x\) is
\[
 K^{ds}{\cal I}_{A,t}(K)=\int_0^\infty e^{-r^2/2}\frac{dr}{r}
 \int_{S^{d-1}}W_A(\theta)\prod_i\psi(Kr(A\theta)_i)\,d\sigma(\theta).
\]
The part \(Kr\le1\) is bounded by using the small-argument estimate
and integrating \((Kr)^{ds}\,dr/r\). The part \(r\ge1\) is uniformly
bounded by the Gaussian. In the middle use \(u=Kr\) and bounded
convergence in \(\theta\); the directional integral tends to
\(c_t^d\int W_A\) as \(u\to\infty\). Its logarithmic Cesaro average on
\(1\le u\le K\) tends to the same constant. The Gaussian factor changes
this middle integral by \(O(1)\), since \(|1-e^{-r^2/2}|=O(r^2)\).
This proves M2. At \(t=0\), direct two Gaussian integrations give M3.

## 4. Where this can and cannot be used in BGS

The transverse zoom law has local density proportional to
\(|xy|^{-t_\sharp}\) in the physical invariant frame, with fixed
\(0<t_\sharp\ll1\). Whenever an encounter model legitimately has a
product of these transverse densities and its leading relinking phase
is the bilinear form \(x^T A y\), the calculation above applies to its
Gaussian-window model. It shows a strict positive counterpart, not
random-sign cancellation. For example, the two-interleaved correction
\(Q=-us+vs-vt\) has triangular matrix
\(\begin{pmatrix}-1&1\\0&-1\end{pmatrix}\), hence a squared logarithm,
whereas an invertible fully mixed \(2\times2\) matrix has one logarithm.
This is a qualitative difference between action geometries at
positive pressure deformation, even for arbitrarily small fixed
\(t_\sharp\). If a physical limit is first justified with a fixed
scaled frequency and exact product test, M1–M2 govern the subsequent
model-frequency limit. They do not justify interchanging those limits,
gaussianizing actual signed amplitudes, computing the unmasked trace, or
asserting failure of quantum spectral universality.

## 5. A physical orbit observable with this model limit

There is a direct realization in the **positive** actual orbit law, without
identifying the test phase with the signed coefficient of a relink. Take
two independent rooted period-\(m\) trajectories with the original absolute
weights. In each list choose \(d\) labelled dates, separated within that
list by a minimum cyclic gap \(g_m\) with \(g_m/\log m\to\infty\). Pair the
dates by their labels. At each pair form \(V_i=(S_i,U_i)\), the displacement
in the physical invariant frame of the first point, divided by
\(\delta=m^{-\alpha}\) with fixed \(\alpha>0\). Multiply by fixed smooth
cutoffs equal to 1 in a neighborhood of equal points, so that the local
lift is unambiguous. For each fixed \(K\), test by
\[
 e^{iK S^T A U}\exp\left(-\tfrac12\sum_i(S_i^2+U_i^2)\right).
\]
Its expectation multiplied by \(\delta^{-d d_2}\) tends to
\(C_*^d {\cal I}_{A,t_\sharp}(K)\) in the original problem, with \(C_*,d_2\)
from the transverse pair theorem.

Here is the joint localization argument. First take a compact displacement
test. Approximate each point and its invariant frame using its symmetric
Markov word of radius \(L=C\log m\) with \(C\) fixed sufficiently large.
On a bounded scaled support the test error is \(o(1)\) in uniform norm:
the base-point error is \(o(\delta)\), and the frame is continuous.
The error is confined to a slightly enlarged compact scaled support.
Under the stationary product law its mass is \(O(\delta^{d d_2})\)
by the one-pair transverse theorem and independence of the \(d\) copies.
The true periodic law of the specified \(L\)-words has a relative
\(1+o(1)\) comparison to the product of their stationary laws: use the
finite separated-block Gibbs bound on each list around its cycle, since
\(g_m-2L\to\infty\), and the relative absolute coefficient comparison
for the physical roots. The exponentially small coding corrections are
\(o(\delta^{d d_2})\). The same comparison controls the enlarged support,
so the test errors are harmless after rescaling. Product vague convergence
now follows from the one-pair theorem, followed by bounded continuous
tests on compact displacement support. For the Gaussian extension use
dyadic displacement shells: a one-pair ball of scaled radius \(R\)
with \(R\delta\) below a fixed small radius has mass \(O((R\delta)^{d_2})\);
the same relative word argument on the enlarged balls gives a uniform
product bound. The Gaussian factors dominate the resulting powers of
\(R\), while at physical displacements bounded away from zero the
Gaussian suppression exceeds any power of \(\delta\). This removes
the compact cutoff uniformly.

In particular the normalized positive average at a fixed scaled
frequency is a bona fide observable of the original orbit dynamics.
Taking \(K\to\infty\) **after** this limit gives M1 with sharp log
power and, when \(r(A)=1\), M2. A prescribed sign-definite weight,
rather than the physical phase of a second orbit, was used in this
statement. For true shadow-relink pairs, one often has
\(|\beta_y|/|\beta_x|=1+o(1)\); the signed pair weight's modulus then
looks like \(|\beta_x|^2\), i.e. the **area** Gibbs tilt, not the
independent half-tilt pair measure used here. That route can yield the
Gaussian \(t=0\) scaling instead, and cannot acquire the pressure cusp
by this argument.

## 6. Rectangular matrices, rank defects, and unequal pressure exponents

In fact the dyadic argument is not limited to two bases. Let
\(A\in\mathbb R^{p\times d}\) be any rectangular matrix, with zero and
dependent rows allowed. Take arbitrary \(a_i,b_j\in(0,1)\) with
\(s_i=1-a_i\), and use \(f_{a_i}(x_i)\) and \(f_{b_j}(y_j)\) in the two
lists of the defining integral. Let \(\mathcal C,\mathcal R\) be the
labelled coordinate and row families of length \(d,p\); in particular
an identically zero form is a loop. For subsets of their disjoint
union put
\[
  \Delta(S)=\operatorname{rk}(S)
       -\sum_{j\in S\cap\mathcal C}b_j
       -\sum_{i\in S\cap\mathcal R}s_i,\qquad
  \Delta_*=\min_S\Delta(S).
\]
Let \(q\) be the largest number of distinct members of a nested flag
on which \(\Delta=\Delta_*\); the empty set counts as a member exactly
when it is minimizing. Then
\[
 {\cal I}_{A,\boldsymbol a,\boldsymbol b}(K)
 \asymp K^{-\rho}(\log K)^{q-1},\qquad
  \rho=\sum_i s_i+\Delta_*\ge0.                                   \tag{M7}
\]
The exponents in this statement are sharp for every fixed matrix and
weights. In particular \(\rho\) is piecewise affine in the weights.
The special square invertible, common-\(t\) theorem is \(\Delta_*=0\)
and \(q=r(A)+1\). If \(A\) is entirely zero, the minimum is uniquely
at the row set, \(\rho=0\) and there is no log.

For a proof, the scalar Fourier comparison now gives the factor
\(K^{-\sum_i s_i}\). The dyadic row cutoffs use their individual
exponents and are still \(L=\lfloor\log_2 K\rfloor\) up to a bounded
shift in levels; a zero linear form just always satisfies its slab.
The determinant and greedy parallelepiped argument is unchanged
because the coordinate covectors still span the ambient space.
Above level \(L\) only coordinate covectors occur, and their defect
equals \(\sum_{j\in S}(1-b_j)>0\) for each nonempty set. Those
noncritical tail durations are geometrically summable.

On levels \(1,\ldots,L\), pad the chain by empties, and subtract
\(\Delta_* L\) from its total defect. For a fixed strict nested chain
with \(u\) minimizing members, each other member has a strictly
positive defect gap, uniformly within the finite collection of
subsets. If \(u\ge1\), after choosing all nonminimal durations, there
are \(O((1+L)^{u-1})\) ways to distribute the remaining duration
among the minimizing blocks, by the stars-and-bars count. The sum
over nonminimal durations costs a constant. If \(u=0\), the penalty
is at least \(cL\), which dominates the polynomial choices. This
proves an upper \(O(2^{-L\Delta_*}(1+L)^{q-1})\).
For a longest flag of \(q\) minimizing subsets, choose only those
sets on the first \(L\) levels, each for a positive duration, and
stop after \(L\). The \(\binom{L-1}{q-1}\) choices of durations give
distinct admissible threshold vectors all with defect \(L\Delta_*\).
This gives the matching lower bound. On Gaussian dyadic annuli
the rescaling factor \(R^{d-\sum_j b_j-\sum_i s_i}\), combined with
the estimate at \(L+\log_2 R\), is at most a fixed power of \(R\)
times the log factor; Gaussian decay absorbs it. Finally
\(\operatorname{rk}(S)\ge |S\cap\mathcal C|\), so
\(\Delta(S)\ge-\sum_i s_i\), proving \(\rho\ge0\).

For example take \(A_{ij}=1\) in dimension \(2\times2\) and a common
exponent \(t\). If \(0<t<1/2\), the unique minimizing set consists
of both rows; the answer has order \(K^{-1}\).
At \(t=1/2\), that set, the empty set, and the full set are all
minimizing and form a longest flag. The order is
\(K^{-1}(\log K)^2\).
For \(1/2<t<1\), only the empty and full sets minimize and the
order is \(K^{-2(1-t)}\log K\).
Thus rank degeneracy can change both the power and the log exponent,
with a genuine endpoint jump.

The defect construction is related to the rank and critical-subspace
organization of [Bennett--Carbery--Christ--Tao, *The Brascamp--Lieb
inequalities: finiteness, structure and extremals*](https://arxiv.org/abs/math/0505065).
Here the regularization scale acts only on row forms, and the dyadic
argument, positivity and maximum flag give the explicit oscillatory
model order without using a theorem from that reference. This comparison
is not a claim of priority for the general critical-subspace method.
