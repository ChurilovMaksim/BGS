# Coherent suppression of a high-order two-row direct-return sector

Registered scope: **BGS-TRACE-859**.

Use the original sharply opened port return of the fixed-strength
\(N=41^n\) map. Take \(k=2q\asymp N\) and a difference of two
tested lags \(2a\bmod 2q\) with \(\gcd(a,q)=1\). There are
two grouped dates and the lag difference has order \(q\).
Consider the chart which is strict straight S at the even
physical port positions and strict shifted C at the odd
positions. In both words retain only the length-one physical
return at every port step. Thus both physical clocks are \(m=k\).
The exact signed sum of this chart is exponentially small,
uniformly in \(a\). This is a result for the literal fixed
kick in a growing-order component, not for the corresponding
chart of the full multi-delay return \(\Phi\).

Write the first word as \(e_j,z_j\) on the even/odd indices,
where \(j\bmod q\). In the second word the even slots remain
\(e_j\) and the odd slots become \(z_{j+a}\), up to a reversal
of the indexing convention for the tested offset.
Strictness requires \(e_j\ne e_{j+a}\) and \(z_j\ne z_{j+a}\).
After reindexing the odd symbols, the paired cyclic product
contains, for each \(j\), the four factors
\[
 U(e_j,z_j)U(z_j,e_{j+1})
       \overline{U(e_{j-a},z_j)U(z_j,e_{j-a+1})},
\]
where each coordinate is in the physical port aperture.
Fix the even coordinates for the moment. The unrestricted
single odd sum has the form
\[
 G(x,y;x',y')=\sum_{z\in{\rm ports}}
              U(x,z)U(z,y)\overline{U(x',z)U(z,y')}.
\]

## Actual phase restriction of a singleton odd sum

Use the exact four-image comb with generating phase
\(F_t(Q,q+\ell)\), \(0\le\ell\le3\), where
\(F_0(Q,q)=-(3Q^2-2Qq+3q^2)/8\).
For a choice of its four branch images \(r,s,u,v\),
the derivative in \(z\) of the bare product phase is
\[
       (D+s-v-3(r-u))/4,\qquad D=x+y-x'-y' .
\]
The two quadratic pieces from the forward product and
the two from the conjugate product cancel. The literal
fixed-strength correction changes this derivative and its
variation by a tiny fixed amount, by the exact phase and
amplitude bounds. In particular choose a fixed tiny
\(\eta>0\) larger than that error. If
\(\operatorname{dist}(D,\mathbf Z)>\eta\), the bare
derivative has distance at least \(\eta/4\) from the
nearest integer for EVERY choice of the four images.
The literal derivative then stays away from integers
on each smooth piece. Abel summation on the finitely
many rounded port intervals gives
\[
 |G|\le C_\eta N^{-2}.
\]
Indeed the product prefactor is \(O(N^{-2})\); on a
phase with increments bounded away from integers the
sum of the smooth amplitude is bounded via its bounded
variation and that of the reciprocal phase increment.
If the exact amplitude is split into leading amplitude
and \(O(N^{-1})\) error, the product-sum error is
also \(O(N^{-2})\). Without this phase condition one
has \(|G|\le C/N\). The flat constant in the latter
bound is controlled by the exact one-step amplitude;
for instance \(\max|U_{xy}|\le3/\sqrt N\) for large \(N\)
gives \(C=81\). One
may take \(\eta\) far smaller than \(C^{-2}\) and still
far larger than the fixed \(10^{-80}\)-strength phase error.

For the \(q\) even coordinates, \(ND_j\) modulo \(N\)
is the output of the cyclic integer operator
\[
        L=(I+S)(I-S^{-a})
\]
on \((\mathbf Z/N)^q\), with \(S\) the cyclic shift.
The kernel of \(I-S^{-a}\) consists only of constant
vectors, and the kernel of \(I+S\) has at most \(N\)
vectors (alternating if the length is even). Consequently
every specified output has at most \(N^2\) preimages;
this uses no field assumption on \(N\).
On any chosen \(s\) singleton channels the number of
even-coordinate assignments with a prescribed set of
near and far \(D_j\)'s is at most \(N^2N^{q-s}\) times
\((2\eta N+O(1))\) for each near output and \(N\) for
each far output. Taking the two pointwise \(G\) bounds
therefore gives a factor \((C(2\eta+O(1/N))+C_\eta/N)^s\)
after the unconstrained \(N\) counts are normalized by
the appropriate singleton \(N^{-1}\) prefactor.

## Exact strict inequalities on the odd rows

The \(z_j\ne z_{j+a}\) constraints are not thrown away
inside \(G\). Use inclusion--exclusion on these tested
edges. They form a single cyclic graph since
\(\gcd(a,q)=1\). If a selected equality subset has \(b<q\)
edges it merges exactly \(b\) variables. A nontrivial
component of size \(s\) is bounded by the flat entry
product summed over its common label:
\(C^s N^{1-2s}\), which gives the extra
\(N^{-(s-1)}\) loss relative to \(s\) singleton
bounds \(C/N\). At most \(2b\) sites lie in nontrivial
components. For \(b\le q/4\) there are therefore at
least \(q/2\) singleton channels where the preceding
phase restriction applies. Summing over the even
labels after the singleton estimates gives, with a
fixed constant \(C_1\),
\[
 N^2 C_1^q N^{-b}
       (2\eta+O_\eta(1/N))^{q/2}
\]
as an upper bound. The \(2^q\) equality subsets are
absorbed by choosing \(\eta\) small. When \(b>q/4\),
use the merger loss \(N^{-b}\) directly against all
exponential factors; for the whole cycle use rank
\(q-1\). The even-row inequalities are only dropped
after the coherent odd sums have been performed.
This proves exponential smallness uniformly in the
large order \(q\) in the stated macroscopic sector.
The root offsets and choice of high-order lag supply
only polynomial factors to this particular estimate.

With complex mark disks of radius \(1/N\), the direct
length-one coefficient changes by \(O(1/N)\) in
operator norm and retains flatness. A local four-factor
product sum then changes by \(O(N^{-3/2})\); using this
instead of \(N^{-2}\) in the far-phase estimate still
has a vanishing normalized factor in the same counting
argument before mixed Cauchy. The physical clock is
still exactly \(m=k\) on this isolated direct-return
coefficient. The proof does not give a rank or phase
estimate for the mixed return lengths after hidden
histories are summed; in particular this is not the
whole growing-order half-defect overlap.
