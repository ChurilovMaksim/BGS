# BGS-TRACE-2008: optimal rank-one eigenphase doublets

## Scope and observable

Let \(U\) be any \(N\ge3\) dimensional unitary with **simple** eigenvalues
\(e^{2\pi i\theta_1},\ldots,e^{2\pi i\theta_N}\) in circular order, and set
\(\theta_{N+1}=\theta_1+1\), \(h_j=N(\theta_{j+1}-\theta_j)>0\).
For a unit vector \(e\), \(P_e=ee^*\), and \(0\le s\le\sigma<1\), let
\(V_{e,s}=(I+(e^{2\pi i s}-1)P_e)U\). Define \(D_N(\sigma)\) as the
maximum number of **distinct eigenvalues of multiplicity exactly two** of
\(V_{e,s}\), divided by \(N\); it is not the fraction of labels in doublets
(which is twice this number). The vector may depend on the complete native
spectrum and eigenspaces. Budget is in turns, not radians or trace norm.

### 1. Exact spectral variational principle and sharp minimax

On the gap cycle, a matching \(M\subset\{1,\ldots,N\}\) is a set of indices
with no two cyclically consecutive. Then
\[
 D_N(\sigma)=\frac1N\max_M\{|M|:\sum_{j\in M}h_j\le N\sigma\}.
 \tag{1}
\]
Every prescribed matching is attainable at cost precisely
\(s=N^{-1}\sum_{j\in M}h_j\), without moving any eigenvalue except its lower
endpoints, each of which is moved to its prescribed upper endpoint.
Consequently
\[
 \inf_{\mathrm{simple}\ U}D_N(\sigma)
 =\frac{\min(\lfloor N\sigma\rfloor,\lfloor N/2\rfloor)}{N}.
 \tag{2}
\]
For \(0\le\sigma\le1/2\) the same maximum holds when either phase
orientation is allowed, equivalently when
\(\|V-U\|_{\rm op}\le2\sin(\pi\sigma)\) within the unitary rank-one class:
reverse circle ordering for the negative rotation. The list of cyclic gap
lengths is reversed but the matching optimum is unchanged.

**Proof.** Write \(u_j=e^{2\pi i\theta_j}\), \(a=e^{2\pi is}\), and
\(b_j=|\langle\psi_j,e\rangle|^2\) in the eigenbasis. The rank-one
determinant identity gives
\[
 \frac{\det(zI-V)}{\det(zI-U)}
 =1+(1-a)\sum_j\frac{b_j u_j}{z-u_j}.                         \tag{3}
\]
When \(0<s<1\) and every \(b_j>0\), on the unit circle its zeros solve
\(\sum b_j\cot(\pi(\eta-\theta_j))=\cot(\pi s)\).
The left side is strictly decreasing from \(+\infty\) to \(-\infty\) on
each open gap. Thus the \(N\) roots admit unique ordered lifts
\(\theta_j<\eta_j<\theta_{j+1}\). For zero weights, approximate the vector
by vectors with all weights positive; compactness of the product of closed
gap intervals and continuity of characteristic polynomials give, counting
multiplicity, one lift \(\eta_j\in[\theta_j,\theta_{j+1}]\) per original
gap. The determinant gives \(\sum_j(\eta_j-\theta_j)\equiv s\bmod 1\);
the sum lies in \([0,1]\), hence equals \(s\) for \(0<s<1\).
At \(s=0\) the matrix is unchanged. Only two neighboring intervals can
supply any repeated point; there are no triples. A doublet at
\(\theta_{j+1}\) consumes all of gap \(j\) in the displacement sum, while
the next lift stays put. Two such consumed gap indices cannot be neighbors.
These statements include the wrap endpoint after lifting. This proves the
upper bound in (1). Notice that the rational function (3) alone, without
the native determinant factor, must not be used to count zero-weight poles.

For the converse, ignore all unselected eigenspaces. For \(M\ne\varnothing\)
list the \(k=|M|\) lower and upper endpoints in compatible radians
\(t_1<r_1<t_2<r_2<\cdots<t_k<r_k<t_1+2\pi\); a selected wrap gap is
lifted across \(2\pi\). Put \(u_i=e^{it_i},v_i=e^{ir_i}\),
\(p(z)=\prod_i(z-u_i),q(z)=\prod_i(z-v_i)\), and let
\(a=\prod_i v_i/u_i=e^{2\pi is}\). Positivity of every gap and the
presence of unselected gaps give \(0<s<1\). Put
\[
 b_i=\frac{q(u_i)}{(1-a)u_i p'(u_i)}.
\]
Using \(e^{it}-e^{ir}=2i e^{i(t+r)/2}\sin((t-r)/2)\), one obtains
\[
 b_i=-\frac{\prod_l\sin((t_i-r_l)/2)}
              {\sin(\pi s)\prod_{l\ne i}\sin((t_i-t_l)/2)} >0.
\]
There are \(k-i+1\) negative factors in the numerator and \(k-i\) in the
product of the denominator, since all differences are in \((-2\pi,2\pi)\).
Matching principal parts gives
\(q/p=1+(1-a)\sum_i b_i u_i/(z-u_i)\). At \(z=0\), the left side equals
\(a\), so \(\sum b_i=1\). Supported on the **lower** eigenspaces, the vector
\(e=\sum_i\sqrt{b_i}\psi_{j_i}\) now realizes (3) with characteristic
quotient exactly \(q/p\). Every upper endpoint lies in the untouched
complement, creating exactly the selected doublets. The empty matching
uses the identity. This proves (1).

For a fixed \(k\le\lfloor N/2\rfloor\) take cyclic translates of any one
\(k\)-edge matching. Their mean cost in turns is \(k/N\), as every edge
occurs \(k\) times and \(\sum h_j=N\). One translate costs at most the
mean. The equispaced spectrum \(h_j=1\) attains equality in (2). Finally,
any unitary \(VU^*\) with rank at most one away from the identity is
\(I+(a-1)P_e\) by the unitary spectral theorem, and
\(|a-1|=2|\sin(\pi s)|\). This proves the norm formulation.

### 2. Convex matching cost and full limiting response curve

Put \(K=\lfloor N/2\rfloor\) and let \(m_N(k)\) be the smallest total
unfolded length among matchings with \(k\) edges, \(0\le k\le K\).
Then \(m_N(0)=0\), the sequence is strictly increasing, and
\[
 2m_N(k)\le m_N(k-1)+m_N(k+1),\qquad 0<k<K.
\]
Indeed deletion of an edge from a minimizing nonempty matching strictly
decreases its length. Superimpose minimizers of sizes \(k-1\) and \(k+1\).
After dropping overlaps from their symmetric difference, the components
are alternating paths or even cycles; the larger matching has excess
\(2\) in total. Some path has excess \(1\), and swapping its colors
produces two matchings of size \(k\) with combined cost unchanged.

Interpolate the points \((k/N,m_N(k)/N)\) linearly to form \(c_N\) and
let \(d_N(\sigma)=\max\{x:c_N(x)\le\sigma\}\). Define the pressure
\[
 P_N(t)=\frac1N\max_M\sum_{j\in M}(1-t h_j)_+
       =\max_{0\le k\le K}\frac{k-tm_N(k)}{N}\quad(t\ge0).
\]
Dropping negative-benefit edges gives the equality. The exact dual is
\[
 d_N(\sigma)=\inf_{t\ge0}\{t\sigma+P_N(t)\},\qquad
 D_N(\sigma)=\lfloor N d_N(\sigma)\rfloor/N.                    \tag{4}
\]
Indeed each affine bound majorizes the interpolated feasible cardinality.
Below the saturation threshold choose the segment with
\(m_N(k)/N\le\sigma<m_N(k+1)/N\). The choice
\(t=1/(m_N(k+1)-m_N(k))\) supports it by the discrete convexity; at
saturation or above, choose \(t=0\). No integrality assumption is hidden
in the real-valued first equality.

Consider any deterministic sequence of these unitary spectra. Periodize
their unfolded points with period \(N\) and shift by a uniformly random
common origin. Suppose the laws converge vaguely in distribution to a
stationary **simple** point process \(\nu\) of intensity exactly one.
For a locally finite configuration \(\xi\), let \(B_{L,t}(\xi)\) be the
maximum matching bonus \(\sum(1-t h)_+\) on the path through consecutive
points wholly inside \([0,L)\), where edge length \(h\) is their distance.
Then for each \(t\ge0\), and each fixed \(0<\sigma<1\),
\[
 \begin{split}
 P_N(t)&\longrightarrow P_\nu(t)
   =\lim_{L\to\infty} L^{-1}\mathbb E_\nu B_{L,t},\\
 D_N(\sigma)&\longrightarrow D_\nu(\sigma)
   =\inf_{t\ge0}\{t\sigma+P_\nu(t)\}.                            \tag{5}
 \end{split}
\]
No ergodicity, second-moment convergence, or uniform small-budget rate
is required. This is a functional of the entire local law, not just its
two-point intensity.

**Proof.** Partition the length-\(N\) circle into \(\lfloor N/L\rfloor\)
blocks of length \(L\) and at most one shorter residual block. The separated
path matchings are feasible on the original cycle. Removing cross-block
edges from an optimal circular matching loses at most one bonus per cut:
each crossing edge traverses a cut, and interiors of distinct original
gaps are disjoint. Average over the common origin; a cut hitting an
eigenvalue is null. The residual block has expected count less than \(L\),
hence contributes less than \(L\). Writing \(\mu_N\) for the shifted
law and using \(\mathbb E_{\mu_N} B_{L,t}\le L\), this gives, for fixed
\(L\) and large \(N\),
\[
 |P_N(t)-L^{-1}\mathbb E_{\mu_N}B_{L,t}|
 \le L^{-1}+(2L+1)/N .
\]
On a simple configuration with no boundary atom, \(B_{L,t}\) is continuous
under vague point-measure convergence; it is bounded by the local count.
Interval counts converge in law and have mean \(L\) both before and after
the limit. Thus they are uniformly integrable (compare expectations of
the truncations), sufficient for convergence of the local bonus means.
Every accumulation point of \(P_N(t)\in[0,1/2]\) is consequently within
\(1/L\) of \(\mathbb E_\nu B_{L,t}/L\) for each fixed \(L\). Sending \(L\)
to infinity gives uniqueness and the asserted block formula.
All \(P_N\) are 1-Lipschitz in \(t\), because selected edges have total
length at most \(N\). Thus convergence is uniform on compact \(t\)-sets.
In (4), it suffices to minimize over \(0\le t\le1/(2\sigma)\) since
\(P_N\ge0\) and \(P_N(0)\le1/2\). The rounding costs less than \(N^{-1}\).
This proves (5).

### 3. Sine-kernel susceptibility through two orders

For the intensity-one unitary sine process, write
\[
 a=\pi^2/9,\quad b=-2\pi^4/225,\quad
 y=(4\sigma/(3a))^{1/4}.
\]
The sharp small-budget law for **distinct doubled sites per label** is
\[
 D_{\mathrm{Sine}_2}(\sigma)=a y^3+\frac b6 y^5+O(y^6)
 =\frac{\pi^2}{9}y^3-\frac{\pi^4}{675}y^5+O(y^6).            \tag{6}
\]
The order of limits is first \(N\to\infty\) at fixed \(\sigma\), then
\(\sigma\downarrow0\). This is not a statement for arbitrary diagonal
sequences \(\sigma_N\to0\).

**Proof.** For a finite configuration let \(F_N(x)=N^{-1}\#\{j:h_j\le x\}\),
\(C_N(x)=N^{-1}\sum_{h_j\le x}h_j\), and
\(H_N(x)=N^{-1}\#\{j:h_{j-1}\le x,\ h_j\le x\}\).
Taking each short edge whose predecessor is long gives a matching, with
cardinality \(N(F_N-H_N)\) and cost at most \(NC_N\). Conversely count
any affordable matching by bounding the edge bonus by all positive bonuses.
For \(x>0\), these elementary estimates give
\[
 C_N(x)\le\sigma\ \Longrightarrow\ D_N(\sigma)\ge F_N(x)-H_N(x),
 \qquad D_N(\sigma)\le \sigma/x+F_N(x)-C_N(x)/x.                \tag{7}
\]
At fixed \(x\), these scores are expectations of local rooted sums over the
roots in \([0,1)\) after common translation; the short-edge and adjacent
short-edge tests inspect only \([-x,1+2x]\). The same adjacent count is
obtained by testing two consecutive future gaps. Scores are bounded by
\(\max(1,x)\) times the unit-interval point count. Boundary coincidences
and a pair at exact separation \(x\) have zero sine probability (diffuse
one- and two-point measures). The first-moment uniform integrability used
in (5) therefore proves convergence to the corresponding unit-intensity
Palm scores \(F,C,H\). Here \(F(x)\) is the probability that the forward
nearest neighbor is at most \(x\) from a typical point,
\(C=xF-\int_0^xF(u)\,du\), and \(H\) is the probability of two successive
forward gaps each at most \(x\). The argument uses no uniform integrability
of pair statistics of the input spectra.

Write \(K(t)=\sin(\pi t)/(\pi t)\). The sine determinantal correlations
give, under the reduced Palm distribution at zero, for
\(Z_z=\#(0,z]\),
\[
 \mathbb E^0 Z_x=\int_0^x(1-K(t)^2)\,dt
   =a x^3+b x^5+O(x^7),\qquad
 \mathbb E^0 {Z_{2x}\choose 2}=O(x^6).
\]
Indeed \(\rho_3(0,t,u)\) is the Gram determinant of the three unit
Fourier vectors at \(0,t,u\) on \([-1/2,1/2]\). Removing their components
along the vector at zero and using the \(2\)-vector determinant bound gives
\(\rho_3(0,t,u)\le(1-K(t)^2)(1-K(u)^2)=O(t^2u^2)\).
Integrating gives the indicated second factorial moment bound.
The Palm factorial intensities here are \(\rho_2(0,t)\) and
\(\rho_3(0,t,u)\), directly from the defining Campbell averages at
intensity one. Since
\(0\le\mathbb E^0 Z_x-\mathbb P^0(Z_x\ge1)
 \le\mathbb E^0\binom{Z_x}{2}\) and
\(H(x)\le\mathbb P^0(Z_{2x}\ge2)\), we obtain
\[
 F(x)=a x^3+b x^5+O(x^6),\quad H(x)=O(x^6),\quad
 C(x)=A x^4+E x^6+O(x^7),\quad A=3a/4,\ E=5b/6.             \tag{8}
\]
In the upper bound of (7) take \(x=y\), so \(\sigma=Ay^4\).
The result is \(a y^3+(b-E)y^5+O(y^6)\).
For the lower bound choose \(x=y+v y^3-Jy^4\), where
\(v=-E/(4A)\) and \(J>0\) is a sufficiently large fixed constant.
Expansion of (8) gives \(C(x)<\sigma\) for small positive \(y\)
(the remainder is bounded by a fixed constant times \(y^7\), and the
new term is \(-4AJy^7\)). Thus \(C_N(x)\le\sigma\) eventually at
each fixed \(y\). The lower bound is
\(a y^3+(3av+b)y^5+O(y^6)\); both coefficients equal \(b/6\).
This proves (6).

For a simple intensity-one Poisson limit the same proof at leading order
gives \(D_{\rm Poi}(\sigma)\sim\sqrt{2\sigma}\), because under its Palm
law consecutive gaps are independent mean-one exponentials, so
\(F(x)\sim x,\ H(x)=O(x^2),\ C(x)\sim x^2/2\).
A rigid equally spaced array instead has
\(D_{\rm clock}(\sigma)=\min(\sigma,1/2)\) in the limit. Neither comparison
is a replacement model for the native spectrum.

### 4. Consequence and boundary of the obstruction

For **every** simple input spectrum and every fixed \(\sigma>0\), (2)
produces perturbed sequences with positive density of exact doublets, in
a single, spectrally chosen rank-one step per dimension, independently of
whether the unperturbed spectrum has a local limit. Such perturbed
common-origin laws cannot converge to any simple intensity-one process:
if they did, local counts would be uniformly integrable as above, and
the number of double sites in a unit window would tend to zero in mean.
Indeed on approaching a simple point configuration with atom-free window
boundary there are eventually no double sites in the window, while the
count of such sites is bounded by the total count. Its actual expectation
is the double-site density, bounded below by (2). For \(\sigma=1/2\) one
can pair every label except for a single spectator at odd \(N\). The
spectator visits any fixed bounded window of length \(L\) with probability
at most \(L/N\) when \(N>L\); local subsequential limits, when they exist,
have even atom multiplicities. This stronger parity assertion does not
require first-moment uniform integrability.

Fixed normalized trace words nevertheless cannot in general exclude the
perturbation. With arbitrary contraction insertions, changing all \(U\)
and \(U^*\) letters to \(V\) and \(V^*\) in a word with \(m\) such letters
changes its normalized trace by at most
\(m\|V-U\|_1/N\le2m/N\), by telescoping. This gives invariance at
\(m=o(N)\), not at the required Heisenberg scale \(m\asymp N\).
An everywhere-supported perturbing vector produces strict interlacing
instead: exact doublets rely on zero coordinates on the upper eigenvectors.

Applying (1)–(2) at the native pinned matrices requires only the registered
simplicity hypothesis (on \(N=41^n\), the project cites BGS-FM-008 for
nonzero algebraic coupling when \(7\nmid N\)). Equations (5)–(6) diagnose
their susceptibility **if** their common-origin spectra converge to the
unitary sine process. The perturbing operator is not the prescribed native
kick; the theorem neither proves nor refutes microscopic universality for
that literal map, the scalar limit \(V_N\to8/3\), or coherent all-order
cancellation. It does not keep the finite-time words exactly equal and it
does not control unnormalized traces or the full native principal symbol.

### Classical input and scope of verification

The determinant/interlacing/residue identities are classical, not a
priority claim: P. J. Forrester and E. M. Rains, *Jacobians and rank 1
perturbations relating to unitary Hessenberg matrices*, IMRN 2006,
article 48306, [publisher](https://doi.org/10.1155/IMRN/2006/48306),
[arXiv:math/0505552v1](https://arxiv.org/pdf/math/0505552), §4.1,
Proposition 6 (4.1)–(4.2) and Lemma 1 (4.5)–(4.8), PDF pp. 11–12.
All endpoint, optimization, limit and coefficient arguments used here are
proved above. No assertion is made that the optimized matching functional
or its asymptotics is first in the broader literature. Finite tests cannot
establish the analytic or asymptotic parts; the Lean kernel covers only the
finite bonus inequality and executable small matching controls.
