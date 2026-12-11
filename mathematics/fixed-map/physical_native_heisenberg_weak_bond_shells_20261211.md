# Actual weak-bond multiple encounters disappear at every Heisenberg clock

**BGS-TRACE-543 (scoped).**

11 December 2026. **Literal** \(U=e^{i\tau N A}M_N,\ \tau=10^{-80}\);
all sufficiently large odd dimensions. The marked polynomial below is an
exact generating function for histories of the unmodified matrix. The
assertions at clock \(m\) involve no parameter or Bloch average.

## 1. Statement

The native [Jacobi formula and prior seven-cut result](frozen_seven_cut_reduction.md)
give the coordinate diagonal \(D\) and upper bonds
\[
 b_N(x)=e^{-i\alpha}r((x+h)/N)/200,\quad
 r(q)=(1-\cos14\pi q)(1+\cos2\pi q),\quad h=2^{-1}\pmod N.
\]
Let \(\mathcal Z=(\tfrac17\mathbb Z/\mathbb Z)\cup\{\tfrac12\}\)
in this *bond coordinate*, including the extra zero of the second factor.
Write \(C_0=200\) and
\[
        R=\left\lfloor{\log N\over 8\log(2C_0)}\right\rfloor .
\]
For \(1\le L\le\sqrt R\) mark any collection of the native bonds with
\(\operatorname{dist}((x+h)/N,\mathcal Z)\le L/N\), including both
matrix orientations of each chosen bond. Let \(B\) be their sum, \(S\)
their adjacent sites, \(P\) the coordinate projection on \(S\). Set
\[
 V(z)=e^{i\tau N(A+(z-1)B)}M_N,\qquad
 C_{m,k}=[z^k]V(z)^m,\quad a_{m,k}=\operatorname{Tr}C_{m,k}.
\]
Thus \(V(1)=U\), \(V(0)\) deletes just the marked bonds, *retaining*
the full native \(M_N\). At \(z=1\) the count \(k\) is the total number
of marked hopping factors in the exponential series for the \(m\)
physical kicks. This is a count of the internal Jacobi hops, **not**
the number of times a cycle crosses a position cut in a metaplectic
step. At each finite dimension and clock the series of ordered matrix
words is absolutely convergent before grouping; \(C_{m,k}\) sums those
actual complex amplitudes with exactly \(k\) occurrences.

For any fixed \(b>0\), uniformly at every integer \(1\le m\le bN\),
with unnormalized nuclear norm:
\[
 \sum_{k\ge2}\|C_{m,k}\|_1
                 \le C_b\tau^2\,{L^5\over R},                        \tag{1}
\]
\[
 a_{m,1}=m\operatorname{Tr}(E_S U^m)+O_b(\tau^2L^5/R),\quad
 \operatorname{Tr}U^m-\operatorname{Tr}V(0)^m
             =m\operatorname{Tr}(E_S U^m)+O_b(\tau^2L^5/R),          \tag{2}
\]
where the explicit actual single insertion is
\[
 E_S=i\tau N\int_0^1 e^{iu\tau ND}B e^{-iu\tau ND}\,du .
\]
Its individual neighboring entry is \(i\tau N B_{xy}\int_0^1
e^{iu\tau N(D_x-D_y)}\,du\), also when \(D_x=D_y\).
In particular all multiple-hit signed matrix shells vanish in nuclear norm
if \(L=o(R^{1/5})\), e.g. for any fixed \(L\). The left hand side in (1)
takes norms **after** coherent summation within each shell, then sums
these norms. It is not a bound for the sum of absolute microscopic words.

A direct consequence for the actual unnormalized squared trace, for
**each** \(m\asymp N\), is
\[
 \sum_{k+l\ge2} |a_{m,k}\overline{a_{m,l}}|
    \le C_b\{N\tau^2 L^5/R+\tau^2 L^6\}.                            \tag{3}
\]
At fixed \(L\), these joint signed multiple-encounter shells together are
\(o(N)\) on the ramp scale, without clock averaging. This constraint does
not estimate the zero-encounter form factor.

On any consecutive interval \(I\subset[1,bN]\) of \(H\) clocks, put
\(\|t\|_{I,2}^2=H^{-1}\sum_{m\in I}|t_m|^2\). Then
\[
 \|\,\operatorname{Tr}U^m-\operatorname{Tr}V(0)^m\,\|_{I,2}
   \le C_b\{\tau L^3(H^{-1/2}+R^{-1/2})+\tau^2L^5/R\}.             \tag{4}
\]
This is an **absolute unnormalized trace difference** tending to zero at
fixed \(L\) on every growing subwindow, however slowly \(H\to\infty\).
For a growing layer, sufficient conditions are \(L^6=o(\min(H,R))\)
and \(L^5=o(R)\). In particular even the full one-or-more-hit part of
the actual squared trace is negligible on the \(N\) scale in absolute
clock mean under these conditions: \(|a_{m,0}|\le N\), use (1)–(4)
also for \(a_{m,1}\).

Finally, label the eigenphases in **turns** along the real interpolation.
A single matching of the two multisets satisfies
\[
 \sup_j N\,\operatorname{dist}_{\mathbb T}
       (\theta_j(U),\theta_j(V(0)))\le C\tau L^2/R .                 \tag{5}
\]
In particular every level, including exceptional levels, moves \(o(1)\)
of a mean spacing if \(L=o(\sqrt R)\). This also ensures transfer of
weak origin-averaged microscopic point-process limits for such layers
(§5). The prior seven-cut theorem gave \(O(\tau)\) unnormalized
trace differences at fixed \(m/N\), and its own distinct pair/factorial
transport estimates; it does not assert (1), (2), (4) or the vanishing
*maximum* in (5).

## 2. A short physical clock frame, not Heisenberg Egorov

The [native plane/comb flatness proof, statement and §3](fixed_power_plane_comb_flatness.md)
has the quantifiers \(\exists C_0,N_0 \ \forall\,r\ge1\,\forall\)
odd \(N\ge N_0:\ \max_{xy}|(U^r)_{xy}|\le C_0^r/\sqrt N\), and
specifically permits \(C_0=200\). It is an entry bound for the *actual*
matrix. We use it only for \(1\le r\le R\), when it is \(\le N^{-3/8}\).
No quantum approximation is propagated to time \(bN\), and no analogous
long-power theorem is assumed for \(V(z)\).

Each zero spans at most \(2L+2\) grid bonds, so \(|S|=O(L)\). For
\(0\le i<j<R\), \(P_i=U^i P U^{-i}\) obeys \(\|P_i P_j\|
=\|P U^{j-i}P\|\le |S|N^{-3/8}=:\kappa\). The synthesis map
\(T:\bigoplus_{j<R}\operatorname{ran}P_j\to\mathbb C^N,\ Tv=\sum_j v_j\)
has block Gram identity on its diagonal and blocks of norm \(\le\kappa\)
elsewhere. The block row-sum bound gives
\[
            \|T\|^2=\Big\|\sum_{j<R}P_j\Big\|
                \le1+(R-1)\kappa\le2 .                              \tag{6}
\]
This holds for any shorter block and any translated starting time.
Consequently if \(X=PXP\), the norm of
\(\sum_{j\in J} U^j X U^{-j}\) for a block of at most \(R\) consecutive
indices is \(\le 2\|X\|\): factor as \(T\,\mathrm{diag}(U^j X U^{-j})\,T^*\).
Positivity of \(X\) is not required.

## 3. Exact kick differentiation and localized error

Write \(g=\tau N\), \(\delta=\tau L^2/N\), \(d=|S|=O(L)\).
For a bond with distance \(v\) to \(\mathcal Z\),
\(|r|\le196\pi^2 v^2\): near a seventh use the first factor and bound
the second by 2, near \(1/2\) use the second factor instead. Every
bond incident to \(S\) has distance at most \((L+1)/N\). The row and
column bounds for the Jacobi matrix give
\(\|B\|+\|(A-D)P\|\le C L^2/N^2\), \(\|B\|_1\le d\|B\|\).
These do not bound \(\|A-D\|\) globally.

Duhamel with unitary diagonal and actual kicks gives, for \(0\le u\le1\),
\[
 \|(e^{iugA}-e^{iugD})P\|
 \le |g|\int_0^u\|(A-D)P\|\,dv\le C\delta ,
\]
using \(e^{ivgD}P=P e^{ivgD}\). This controls the endpoints of both
unitaries in a conjugation of \(B\) (for the adjoint, take the adjoint
of the restricted estimate). In particular replacing
\(ig\int e^{iugA} B e^{-iugA}\,du\) by \(E_S\) costs \(C\delta^2\)
in op norm and \(Cd\delta^2\) in trace norm. The same estimates hold
when the base cut parameter moves through real \(s\in[0,1]\), because
\(\|(A+(s-1)B-D)P\|\le CL^2/N^2\).

Let \(K(z)=V(z)U^{-1}\). In the interaction picture around the *actual*
Hermitian \(A\), the ordered series for the mark \(z-1\) has kth-order
norm \(\le(|z-1|\,|g|\|B\|)^k/k!\), or the same bound times \(d\) in the
nuclear norm, since one factor supplies its trace norm. Uniformly for
complex \(|z|\le3\), this proves
\[
 K(z)=I+(z-1) E_S + D(z),\qquad
 \|E_S\|\le C\delta,\quad \|E_S\|_1\le Cd\delta,\quad
 \|D(z)\|\le C\delta^2,\quad \|D(z)\|_1\le Cd\delta^2 .              \tag{7}
\]
No bound like \(\tau N\ll1\) appears: only the weak insertion
\(|g|\|B\|\le C\delta\) is expanded.

## 4. Prefix cancellation and a trace-class remainder for every clock

Multiplying (7) gives the ordered interaction product
\(J_m(z)=V(z)^mU^{-m}=\prod_{j=0}^{m-1}(I+T_j)\), with factors in
increasing order from left to right and
\(T_j=U^j(K(z)-I)U^{-j}\). For each block of length at most \(R\), its
linear sum has norm \(O(\delta+R\delta^2)\) by (6) and (7).
Quadratic-and-higher terms in this short product cost
\(O((R\delta)^2 e^{CR\delta})\) in op norm, without self-adjointness.
Since \(R^2\delta\to0\) under \(L\le\sqrt R\), each block differs from
identity by \(O(\delta)\). Product-of-norms telescoping over blocks
consequently gives for **all** prefixes \(0\le j\le bN\)
\[
 \|J_j(z)-I\|\le e^{C(1+bN/R)\delta}-1
                         \le C_b\tau L^2/R .                         \tag{8}
\]
The last exponent is bounded under the stated range; the constant may
depend on \(b\), not on \(m,H,N,L\) or an inverse power of \(\tau\).
This is an op-norm near-identity estimate even at an individually
designated Heisenberg time; it does not use a time average.

Use \(J_{j+1}-J_j=J_jT_j\) and \(\sum_{j<m}\|T_j\|_1\le C m d\delta\).
By (7)–(8),
\[
 \left\|J_m-I-(z-1)\sum_{j<m} U^j E_S U^{-j}\right\|_1
 \le C m d\delta^2 + \sup_{j<m}\|J_j-I\|\sum_{j<m}\|T_j\|_1
 \le C_b\tau^2L^5/R .                                               \tag{9}
\]
This is valid on \(|z|\le3\) for the nonnormal marked product.
Right-multiply by the unitary \(U^m\) and apply Banach-valued Cauchy
on \(|z|=2\): all degree \(k\) coefficients of the remainder have
nuclear norm at most \(2^{-k}C_b\tau^2L^5/R\). The displayed linear
term contributes only degrees zero and one. Cyclicity makes its trace
\(m\operatorname{Tr}(E_SU^m)\). This proves (1)–(2).

For (3), \(\sum_{k\ge2}|a_{m,k}|\le C_b\tau^2L^5/R=:\epsilon\),
\(|a_{m,1}|\le C_b\tau L^3+\epsilon\), and \(|a_{m,0}|\le N\).
Take the two ordered possibilities in which one index is at least two,
and the remaining pair \((1,1)\). Since \(\tau L^2/R\le1\),
the total is \(O_b(N\epsilon+\tau^2 L^6)\).

For (4), if \(f,h\) are unit vectors supported on \(S\), each block of
at most \(R\) clocks (at any starting clock \(n_0\)) satisfies
\(\sum_{j}|\langle h,U^{n_0+j}f\rangle|^2\le2\). Indeed the testing
vectors \(U^{-j}h\) have Gram norm \(\le2\) by the same estimate (6),
and they test the single unit vector \(U^{n_0}f\). Divide the \(H\)
clocks into \(\lceil H/R\rceil\) blocks. Apply the result to the
supported singular vectors of \(E_S\), sum with their singular values
via Minkowski, and use \(m\le bN\). Equation (4) follows from (2).

## 5. All eigenphases, not only average displacements

For the real interpolation \(V(s)\), \(0\le s\le1\), it suffices to
use the elementary short-clock estimate
\(\|V(s)^j-U^j\|\le C j\delta\), by unitary telescoping of (7).
Thus the short Gram off-diagonals for \(V(s)\) are
\(\le\kappa+CR\delta\); their block row sums are \(o(1)\) since
\(R^2\delta=o(1)\). For *every* normalized eigenvector \(\psi\) of
\(V(s)\), including vectors in any degenerate eigenspace,
\[
            R\|P\psi\|^2
       =\sum_{j<R}\|P V(s)^j\psi\|^2\le 2 .
\]
The tangent \(\partial_s V(s)V(s)^{-1}\) equals \(E_S+O(\delta^2)\)
in op norm by §3 with real \(s\). Along an eigenphase branch in turns,
its angular speed is bounded by
\((2\pi)^{-1}(2\|E_S\|/R+C\delta^2)\).
Locally use the selfadjoint analytic logarithm in a neighborhood of each
spectral cluster and Rellich eigenbranches; at a crossing the compressed
tangent satisfies the same bound on the entire eigenspace. These local
labels can be continued along the interval, choosing consistent real
angle lifts; no fixed absolute origin or globally sorted indexing
through angle \(0\) is assumed. Integration gives (5) since
\(N\delta^2=O(\tau L^2/R)\). Equivalently it gives a bottleneck matching
on the circle, rather than a claim about eigenstate identities.

For a common uniform angular origin, matched unfolded points move by at
most \(\eta=C\tau L^2/R\). For any compactly supported Lipschitz \(f\),
the expected difference of its two linear statistics is bounded in
absolute \(L^1\) by
\(\mathrm{Lip}(f)\eta\,|\operatorname{supp}(f)+[-\eta,\eta]|\)
(using an enclosing interval if desired). Indeed the expected number
in every fixed unfolded window is exactly its length by the uniform
origin, even with arbitrary multiplicities. Apply to nonnegative \(f\)
and use the Lipschitz bound for \(e^{-x}\) on \(x\ge0\). Thus both
point processes have the same possible weak limits when \(\eta=o(1)\);
this statement about bounded local tests does not transfer unbounded
factorial moments without additional uniform integrability.

**Boundary.** This is a true multiple-encounter exclusion in the original
microscopic hopping expansion, and a reduction of the residual single
encounter to original amplitudes. Repeated metaplectic crossings and the
coherent no-marked-hop sector are untouched. At all clocks studied the
metaplectic map still couples the retained Jacobi blocks. Nothing here
establishes any spectral limit for the cut or uncut family on its own.
