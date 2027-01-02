# Path regularity and a microscopic continuity equation on the critical window

**BGS-TRACE-421 (scoped).**

Use \(I,L,\Xi_N,x_j,d_j,E_j,a,C\) as in
[critical path tightness](physical_parametric_eigenphase_path_tightness.md).
Let \(P\) be *any* subsequential critical-window path law for the physical
odd-\(N\) family. There is no assertion that \(P\) is unique or nonconstant.

**Local absolute continuity.** For \(P\)-almost every path \(\Xi\), and every
compactly supported Lipschitz \(f\), \(u\mapsto\Xi(u)(f)\) is absolutely
continuous, has finite variation, and has zero quadratic variation along
every sequence of partitions of mesh tending to zero. This statement
does not require a one-time intensity-retention or bin-moment assumption.

Take the compact containment sets from the preceding proof at error
\(\epsilon\). Inside them each compact interval \(K\) in the exhaustion has
at most \(B=B_K\) visiting lifts, each of energy at most \(A=A_K\).
For a finite family of disjoint time intervals \([u_i,v_i]\) of total
length \(s>0\), Jensen on their union, not one interval at a time, gives
\[
  \sum_i|\Xi_N(v_i)(f)-\Xi_N(u_i)(f)|
  \le {\rm Lip}(f)\, B s\sqrt{\log(A/s)/a},\qquad \operatorname{supp}f\subset K .
\]
This passes pointwise to every path in the compact closure, for *every*
such \(f\) and finite family, since each displayed finite sum is continuous
on path space. The defining disjoint-interval criterion for absolute
continuity follows. Each compact closure has \(P\)-probability at least
\(1-\epsilon\) by Portmanteau; take the union for \(\epsilon=2^{-n}\).
The quadratic-variation claim follows from variation times the maximum
increment, which tends to zero by continuity.

**Gaussian kinetic compactness.** One can couple any such limiting path to
a nonnegative Radon measure \(Q(du,dx,dv)\) on \(I\times\mathbb R^2\)
whose \((u,x)\)-marginal is \(\Lambda(du,dx)=du\,\Xi(u)(dx)\). For every
nonnegative continuous compact spacetime weight \(w\),
\[
 \mathbb E\int w(u,x)e^{av^2}\,dQ \le C\int_I\int_{\mathbb R} w(u,x)\,dx\,du .
                                                                  \tag{1}
\]
Writing \(V(u,x)=\int v\,Q_{u,x}(dv)\) by disintegration over \(\Lambda\),
the same estimate bounds \(\mathbb E\int w\exp(a|V|^2)\,d\Lambda\).
Almost surely, for every smooth test \(\varphi\) with compact spatial
support (including tests nonzero at time endpoints),
\[
 \Xi(u_+)(\varphi(u_+,\cdot))-\Xi(u_-)(\varphi(u_-,\cdot))
   =\int [\partial_u\varphi+V\partial_x\varphi]\,d\Lambda .       \tag{2}
\]
This is a distributional continuity equation, not an evolution equation
specifying \(V\) as a functional of the instantaneous spectrum.

To prove this, define \(Q_N\) by putting Lebesgue mass \(du\) at
\((u,x_j-X_N+mN+d_j(u),d'_j(u))\) for every \(j,m\), defining velocities
arbitrarily at the finitely many partition endpoints. Averaging over the
common uniform origin tiles the real line. The expected weighted integral
on the left of (1) at finite \(N\) is exactly
\[
 \int_I\left(\int_{\mathbb R} w(u,x)\,dx\right)
                    \left(N^{-1}\sum_j e^{a|d_j'(u)|^2}\right)du
 \le C\iint w .
\]
Uniform local first-mass bounds and a compact exhaustion imply tightness of
the positive Radon measures \(Q_N\) for the vague topology; take a joint
subsequence with the already tight \(\Xi_N\), preserving its given marginal
limit \(P\). Truncating \(e^{av^2}\) with increasing compact velocity cutoffs
and applying Fatou/Portmanteau gives (1). For projection and for the
passage of (2) to the limit, use a compact cutoff equal to one for
\(|v|\le M\). In expectation the absolute discarded contribution of any
spatially compact integrand bounded by \(w(u,x)(1+|v|)\) is at most
\[
 C\|w\|_1\sup_{r>M}(1+r)e^{-ar^2}=o(1)
\]
both before and after the limit. The \((u,x)\)-projection of \(Q_N\) is
exactly \(du\,\Xi_N(u)\), which converges jointly when tested against
compact continuous spacetime tests (approximate by finite sums of separated
tests, using uniform compact mass bounds for each convergent sequence).
This proves the claimed projection. At finite \(N\) the chain rule on
each lift proves (2) with \(v\,dQ_N\) in the current. Fixed velocity
cutoffs are vague-continuous; removing them by the preceding estimate
proves (2) in the limit. Countable dense smooth tests and local finite
mass/first velocity moment give simultaneous validity for all such
\(\varphi\). Disintegrating the locally finite measure \(Q\) over its
sigma-finite marginal gives the stated barycentric current; convex Jensen
gives its bound. Tests supported on arbitrary time subintervals also follow
from (2) by time cutoffs and continuity.

Any Eulerian velocity satisfying (2) with locally integrable first moment
is unique \(\Lambda\)-almost everywhere for a given path, *within currents
absolutely continuous with respect to \(\Lambda\)*. Indeed, subtracting two
solutions gives a locally finite current \(D_u(dx)\,du\) with
\(\partial_x D_u=0\) for almost every \(u\) (test against a countable dense
family of spatial and temporal tests). Thus \(D_u=c(u)\,dx\), whereas
\(D_u\ll \Xi(u)\), which is concentrated on a locally finite set. Hence
\(c(u)=0\). This does not imply that the full phase-space measure \(Q\) has
no residual velocity dispersion.

**Scope.** Any candidate law with a positive-quadratic-variation compact
Lipschitz linear statistic is excluded on this deterministic parameter
scale. This is stronger than path tightness alone. It does not rule out
any given one-time marginal (including Sine₂), nor identify a stochastic
or deterministic equation, a velocity law, motion of individual simple
particles at collisions, or any two-time correlation function.
