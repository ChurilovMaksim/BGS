# The one-impulse interblock balance at fixed coupling

## Scope and dependencies

This note extracts the matching and fixed-winding interface from the
December 3 signed-Heisenberg handoff, §§23–25, and records the balance on
the complementary set of **original cycle pairs**. It does not assert the
full pair law or the Sine₂ limit. The graph statements below are proved
given the explicitly stated orbit inputs; their use for the physical map
has the scope of those inputs, not an independent proof of the underlying
semiclassical trace formula.

Use the original odd-\(N\) family at \(\tau=10^{-80}\), the original open
window \(N<m<2N\) and its fixed nonnegative weight \(w\). Let
\(W=\int_1^2 w(t)\,dt\) and \(\delta_*=\int_1^2(t-1)w(t)\,dt\).
If \(\gamma\) is a primitive geometric cycle of period \(m\), let
\(\beta_\gamma\) be its true per-mark amplitude and
\(p_\gamma=m|\beta_\gamma|^2\). The (geometric) two-orientation edge weight
is \(b_{\gamma\nu}=2m^2\Re(\beta_\gamma\overline{\beta_\nu})\). In
particular, **all** choices of both marks are counted at an edge, not just
the marks giving its displacement.

Write \(G_m=\operatorname{Fix}S^m\) in the linear labels,
\(v_m=(S^m-I)^{-1}(0,1)^{\mathsf T}\), and let \(E_m\) be the simple
undirected graph of pairs of distinct primitive cycles with at least one
pair of marks separated by \(v_m\) or \(-v_m\). We use:

1. The square-weight normalization \(\sum_\gamma p_\gamma=1+o(1)\).
   Cycles lost to any excision here have negligible square weight, and a
   shift by either marked impulse has bounded amplitude ratio in both
   directions. Thus the loss of incident marked degree, divided by \(m\)
   and averaged with the \(p_\gamma\), is \(o(1)\).
2. On the true sectors the ratio \(R_s(x)=\beta(x+s v_m)/\beta(x)\),
   \(s=\pm1\), has form \(c_{s,N,m} M_s(y)e(N B_s(y))+o(1)\)
   uniformly, with \(|c_{s,N,m}|=1\), continuous positive \(M_s\),
   \(\int M_s^2\,dy=1\), and \(y\) the physical label. For every fixed
   positive lag \(j\), every nonzero angular Fourier mode of the phase
   difference \(B_s\circ G^j-B_s\) has vanishing area integral against
   continuous weights as \(N\to\infty\). Use fixed-lag periodic-to-area
   transfer for these oscillatory tests (a polynomial Hölder-norm loss is
   allowed) and area ergodicity for the zero mode. The phase difference
   uses a lift; the exponential is well defined.
3. For the **whole** geometric graph, the one-winding estimate is
   \[
   C_{N,m}:=\sum_{E_m} b_{\gamma\nu}
   =2m^2\Re(c_{N,m}\widehat D(N))+o(m),\qquad |c_{N,m}|=1,
   \]
   with \(D\in C^\alpha\) for each \(\alpha<1\), and uniform \(o(m)\)
   on the window. Here \(\widehat D(N)\) denotes the coefficient using
   \(e(Nt)\). This is handoff (140)–(142) for \(n=(0,1)\); the critical
   precision is \(o(1/N)\) at the marked coefficient before multiplying
   by \(m^2\). A mere \(O(N^{-7/8})\) ratio approximation in input 2 does
   not imply input 3. The latter uses the pointwise imaginary first
   Gaussian coefficient, the square-weight correction \(O(h^2)\) per
   step, separated-lag mixing and the negligible multiplicity/reversal
   exceptions. None of these is replaced by a finite numerical check.

The phase/half-density dictionary is developed in
[physical homoclinic weights](physical_homoclinic_weights.md);
see also [uniform inverse-fibre distortion and the anchored cylinder
comparison](physical_guard_free_compact_packet_20261202.md) and
[stability-weighted periodic equidistribution](weighted_periodic_equidistribution.md).
Input 3 is stated separately so the graph calculation cannot be mistaken
for a proof of the semiclassical input.

## Weighted near-antipodal matching

For fixed \(0<\eta<1/10\), choose a continuous symmetric cutoff
\(h_\eta(r)=h_\eta(1/r)\) valued in \([0,1]\), positive near \(-1\)
and supported where \(|\log|r||<\eta\) and
\(|\arg(-r)|<\eta\).
For a cycle \(\gamma\) sum \(h_\eta(R_s(x))\) over its marks and both
signs \(s\), grouped by the other cycle \(\nu\). The resulting numbers
\(a_{\gamma\nu}=a_{\nu\gamma}\) are symmetric by reversal of marked
pairs; their degrees \(d_\gamma=\sum_\nu a_{\gamma\nu}\) are bounded
by \(2m\). A loop has ratio one and gives zero.

For every fixed cutoff, \(d_\gamma/m\to d_\eta>0\) in \(L^2(p)\), uniformly
in the window. Here is the precise use of input 2. Approximate a continuous
test of radius and angle by finite Fourier sums in the angle with
continuous radial coefficients. On the periodic-orbit probability
space the full-period average is an orthogonal projection, and its
\(L^2\) norm is no larger than that of the average of any fixed \(H\)
consecutive times. For a nonzero angular mode the off-diagonal terms in
that \(H\)-term square tend to zero by the fixed-lag phase input; the
diagonal terms cost \(O(1/H)\). The scalar rotation cancels from the
square norm. For the zero mode the same fixed-\(H\) comparison and area
ergodicity give the area mean. The uniform ratio error can be taken
to zero at fixed cutoff. Loss of incident degree in input 1 tends to
zero also in \(L^2\), because the normalized degree is bounded.
The limiting integrated cutoff is strictly positive: continuous positive
\(M_s\) of square mean one takes the value one on the connected torus,
and the test is positive on an open product neighborhood of radius one
and angle \(\pi\).

Fix \(0<\xi<1/2\) and call a vertex regular if
\(|d_\gamma/(md_\eta)-1|\le\xi\); irregular weight is \(o(1)\).
Between regular vertices use fractional weights
\(a_{\gamma\nu}/((1+\xi)md_\eta)\). Their incidence sums are at most
one, and they cover weighted mass at least
\((1-\xi)/(1+\xi)-o(1)\): before deleting irregular neighbors use the
lower degree of regular vertices; the deletion costs \(o(1)\) since
\(p_\gamma/p_\nu\le e^{2\eta}\) on eligible edges and each irregular
vertex has degree at most \(2m\).
A uniformly chosen diameter of the phase circle separates the endpoints
of each such edge with probability at least \(1-\eta/\pi\). Some
diameter therefore retains that fraction of the weighted coverage and
makes the graph bipartite. The fractional weights in the remaining
bipartite graph are a convex combination of matchings. Indeed, the
rectangular matrix \(A\) of weights has row and column sums at most one;
padding it by row and column deficit diagonal blocks and \(A^{\mathsf T}\)
produces a square doubly stochastic matrix. Its permutation
decomposition gives the assertion, including the zero edges.
So some matching attains at least the retained weighted coverage.

Minimize, over all matchings of \(E_m\), the nonnegative energy
\[
 \mathscr E_{N,m}=
  m^2\left(\sum_{\{\gamma,\nu\}\ {\rm matched}}
                  |\beta_\gamma+\beta_\nu|^2+
             \sum_{\gamma\ {\rm unmatched}}|\beta_\gamma|^2\right).
\]
On each eligible edge the pair energy is at most \(C\eta^2 m\)
times the sum of its endpoint weights. Taking \(N\to\infty\) before
\(\xi,\eta\downarrow0\) proves \(\mathscr E_{N,m}=o(m)\).
Expansion of the squares and subtraction of
\(m\sum p_\gamma=m+o(m)\) yields for the matched edges
\[
 M_{N,m}:=\sum_{\rm matched}b_{\gamma\nu}=-m+o(m).
\]
This argument does not require the stronger local central limit theorem.

## Which interblock contribution is still missing?

Parseval with a translation by \(1/(4X)\) gives
\(\sum_{X\le j<2X}|\widehat D(j)|^2=O_\alpha(X^{-2\alpha})\).
The number of exceptional \(j\) in that interval with
\(j|\widehat D(j)|>1/\log(2+j)\) is
\(O_\alpha(X^{2-2\alpha}\log^2(2+X))\). Since \(\alpha<1\) can be taken
arbitrarily close to one, the cumulative exceptional set has
\(O_\epsilon(X^\epsilon)\) elements up to \(X\) for every \(\epsilon>0\).
It need not avoid a Pell subsequence.

The **unmatched original edges of the same one-impulse graph** give
exactly \(C_{N,m}-M_{N,m}\). These edges join different matching blocks,
but do not include other edges merely because their blocks touch the
one-impulse graph. Thus on nonexceptional odd \(N\) their sum is
\[
 C_{N,m}-M_{N,m}=m+o(m),\qquad
 N^{-2}\sum_{N<m<2N} w(m/N)(C_{N,m}-M_{N,m})
 \longrightarrow W+\delta_* .
\]
On exceptional sizes the coefficient formula in input 3 still gives
the leading correction. The full interblock target from the original
spectral test is \(W\), not \(W+\delta_*\); hence it still requires
\(-\delta_*\) from original cycle pairs outside this graph, on the
nonexceptional sequence. Neither the small sum of energies of individual
blocks nor the cancellation on a single complete displacement graph
provides that residual. Summing a growing number of winding graphs with
controlled overlaps and genuine signs, and accounting for exceptional
dimensions, remain unresolved.
