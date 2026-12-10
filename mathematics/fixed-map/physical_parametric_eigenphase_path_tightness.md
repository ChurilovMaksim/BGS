# Critical-window tightness of the actual eigenphase point-process paths

**BGS-TRACE-420 (scoped).**

For the odd-dimensional physical quantizations
\(U_N(t)=\exp(itN A_N) M_N\) at \(\tau=10^{-80}\), let
\(R_N=\lfloor c\log N\rfloor\) with the fixed sufficiently small \(c>0\)
in [the physical Gaussian eigenphase transport theorem](physical_parametric_eigenphase_transport.md).
On any fixed nondegenerate compact interval \(I=[u_-,u_+]\) containing \(0\)
put \(L=|I|\) and \(t_N(u)=\tau+u\sqrt{R_N}/N^2\).
For \(N\) large this whole interval is in the fixed real pressure neighborhood.
Let \(X_N\) be a *single* uniform variable on \([0,N)\), used at every \(u\).
If \(\theta_{j,N}\) are real phase lifts in turns, put
\[
  \Xi_N(u)=\sum_{j=1}^N\sum_{m\in\mathbb Z}
       \delta_{N\theta_{j,N}(t_N(u))-X_N+mN}.
\]
Repeated phases count with multiplicity. There is no independent origin redraw
at different times.

**Theorem.** These laws are tight in
\(C(I,\mathcal M_p(\mathbb R)_{\rm vague})\), the space of continuous paths
of locally finite integer-valued Radon measures (zero and multiplicities
allowed), with the topology of uniform-in-\(u\) vague convergence. In
particular, tightness is for the entire parameter path, not just finitely
many parameters. Every limit is invariant under simultaneous spatial
translations of the entire path. For each fixed compactly supported Lipschitz
\(f\) and \(0<h\le L/2\),
\[
 \mathbb E\,\sup_{|u-v|\le h}
       |\Xi_N(u)(f)-\Xi_N(v)(f)|
 \le C_{I,f}\,h\{1+\sqrt{\log(L/h)}\}.                         \tag{1}
\]
No bin-moment assumption, no assumed local law, and no spectral simplicity
enter. All constants are uniform in sufficiently large odd \(N\).

### Critical signed tracks

At each \(N\) choose a single continuous piecewise analytic labeling through
crossings over all \(I\) by the local Hermitian logarithm/analytic
diagonalization construction of the linked theorem. Set
\[
 x_j=N\theta_{j,N}(\tau),\qquad
 d_j(u)=N[\theta_{j,N}(t_N(u))-\theta_{j,N}(\tau)] .
\]
Then \(d_j(0)=0\), these are absolutely continuous, and off the finitely many
partition endpoints
\[
  d_j'(u)=\frac{\sqrt{R_N}}{2\pi}
          \langle\psi_j(t_N(u)),A_N\psi_j(t_N(u))\rangle .
\]
The *instantaneous* sub-Gaussian eigenstate bound following (6) in the linked
theorem, not just its pairwise endpoint matching, gives fixed \(a>0,C\) with
\[
 E_j=\int_I \exp(a|d_j'(u)|^2)\,du\ge L,\qquad
 \frac1N\sum_j E_j\le CL.                                     \tag{2}
\]
In fact the integrand's particle average is bounded by \(C\) at each
differentiability parameter. Junctions have zero measure.
For \(0<s=|u-v|\le L\), convex Jensen on the intervening segment yields
\[
 |d_j(u)-d_j(v)|\le s\sqrt{\log(E_j/s)/a},\qquad
 D_j:=\operatorname{osc}_I d_j
 \le \int_I |d'_j|\le L\sqrt{\log(E_j/L)/a}.                  \tag{3}
\]
The second inequality uses Jensen on the *whole* interval. In particular
the empirical distribution \(N^{-1}\sum_j\delta_{d_j}\) is tight in \(C(I)\):
the \(E_j\le A\) tracks are bounded and equicontinuous, and the remaining
fraction is at most \(CL/A\).

### Periodic image bookkeeping; compact containment and equicontinuity

For a compact interval \(K\) of positive length, call \((j,m)\) a visitor
when \(x_j-X_N+mN+d_j(u)\in K\) for at least one \(u\in I\). Since the
image of each continuous \(d_j\) is an interval of length \(D_j\), averaging
the sum of indicators over \(X_N\) gives the *exact identity*, for any
nonnegative deterministic weights \(w_j\),
\[
 \mathbb E \sum_{(j,m)\,{\rm visiting}\ K}w_j
   = \frac1N\sum_{j=1}^N w_j(|K|+D_j).                        \tag{4}
\]
Indeed the disjoint translates of the origin integration interval tile the
real line and the preimage condition is a single translated interval
\(K-d_j(I)\). No restriction such as \(D_j<N\) is needed; (4) includes
several distinct visiting images of the same original label if they occur.
For fixed \(N\) only finitely many image tracks ever meet a fixed compact
\(K\), so the point-process path is vaguely continuous.

By (2)–(4) the expected total number of visitors is bounded by \(C_{K,I}\).
The expected number of visitors with \(E_j>A\) tends uniformly to zero:
it is at most
\[
 CL\sup_{e>A}\frac{|K|+L\sqrt{\log(e/L)/a}}e\longrightarrow0. \tag{5}
\]
Thus with arbitrarily high probability the full path sees no high-energy
visitor in \(K\) and at most a fixed finite number of visitors. This controls
local point counts through the whole continuum of parameters, not just on a
time mesh.

To see (1), choose \(K\) containing the support of \(f\); nonvisiting
tracks make zero contribution at both endpoints. For \(E_j\ge L\), the map
\(s\mapsto s\sqrt{\log(E_j/s)}\) is increasing on \(0<s\le L/2\), so the
contribution of each visitor to the modulus is at most
\({\rm Lip}(f)h\sqrt{\log(E_j/h)/a}\). Use (4) with these weights and (3).
Writing \(y_j=\log(E_j/L)\), and \(z=\log(L/h)\), the resulting mean
after removing \(h\) is bounded by a constant times
\[
 N^{-1}\sum_j (1+\sqrt{y_j})(\sqrt{y_j}+\sqrt z)
       \le C(1+\sqrt z),
\]
since \(N^{-1}\sum_j e^{y_j}\le C\). This proves the claimed uniform
expected modulus.

For precision about topology, the topology on paths here is generated by the
seminorms \(\sup_{u\in I}|\mu_u(f)-\nu_u(f)|\), \(f\in C_c(\mathbb R)\),
on sets of locally bounded mass. Equivalently use the uniform path metric
from a bounded compatible vague metric formed with a countable dense family
of compact Lipschitz tests that includes nonnegative cutoffs equal to one
on each integer compact interval. Exhaust \(\mathbb R\) by \(K_n=[-n,n]\).
For a given \(\epsilon>0\), (4) and Markov bound the visitor count on each
\(K_n\) by a deterministic \(B_n\) and (5) bounds all its energies by a
deterministic \(A_n\), simultaneously except on probability
\(\sum_n\epsilon2^{-n}\), choosing the thresholds successively. On this event
the range is relatively compact for the vague topology by the count bounds;
vague limits of locally finite counting measures are counting measures
with multiplicities allowed. For every compact Lipschitz \(f\) in \(K_n\)
the common path modulus is bounded by
\({\rm Lip}(f)B_n h\sqrt{\log(A_n/h)/a}\) for small \(h\). The metric's
bounded tail and the first finitely many test moduli prove equicontinuity in
that metric. Arzelà–Ascoli with compact range closure now gives relative
compactness in \(C(I,\mathcal M_p)\); its compact closure certifies tightness.
Spatial stationarity of every limit follows from the common uniform origin
and continuity of simultaneous translation in this topology.

### Intensity and what does not follow

Every finite-\(N\) marginal has intensity exactly one. Tightness by itself
does not ensure that intensity is retained in a weak limit (rare mass can
escape uniform integrability). There is a useful sufficient condition with
no logarithmic bin moment: if for a single \(u_0\in I\) and every bounded
interval \(K'\) the counts \(\Xi_N(u_0)(K')\) are uniformly integrable,
then so is the total number of tracks ever visiting each bounded \(K\).
Indeed the visitors with \(E_j\le A\) must, at time \(u_0\), lie in \(K\)
enlarged on each side by \(L\sqrt{\log(A/L)/a}\). Their count is bounded
by the count there at \(u_0\); (5) bounds the high-energy remainder in
\(L^1\) uniformly as \(A\to\infty\). Apply \((X+Y-T)_+\le(X-T)_++Y\).
In particular all marginals of every path limit then retain intensity one.
This hypothesis holds along a reference subsequence when the reference
marginals converge vaguely in law to a process of intensity one: dominate
the fixed interval count by its smooth compact envelope and use convergence
of its expectations to upgrade to uniform integrability.

The theorem is an unconditional compactness statement for the physical
parametric spectrum, **not** identification of any subsequential critical
path law, proof of its uniqueness, Gaussianity, simplicity, dynamical
stationarity in parameter, or Sine₂/Gauss–Dyson evolution. Gaussian control
is an upper bound on labeled velocities, not a velocity distribution. No
factorial-moment conclusion without its own integrability hypothesis is
asserted.
