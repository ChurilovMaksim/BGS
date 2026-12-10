# A fixed physical binary score forbids a universal operator-norm erasure splitting

Use the actual tent preparations, \(T_N\), \(\Phi(t)\)-window clocks and
\(\Delta_N(s)=T_N(s^2)-T_N(s)^2\) of
[the tracial erased-sector theorem](physical_edge_predictive_erased_sector.md).
Fix any finite \(t\), and any fixed nonconstant **continuous** real pilot
\(s\), with \(V_s>0\). There exists a *single* bounded real Borel score
\(f:\mathbb T^2\to\{-1,1\}\) of zero area mean, having discontinuity set of
area zero, with the following property. For any orthogonal projections
\(D_N\) for which
\[
 \|\Delta_N(s)-V_s D_N\|_{\rm op}\longrightarrow0,
\]
there is a subsequence of odd \(N\) along which
\[
 \|\Delta_N(f)-D_N\|_{\rm op}\ge1-o(1).
\]
The same conclusion holds for the actual canonical tracial flag
\(E_N={\bf1}_{[V_s/2,\infty)}(\Delta_N(s))\), regardless of whether it
satisfies the preceding operator-norm premise. Consequently no choice of
projections makes the tracial covariance formula an operator-norm formula
for *every fixed bounded Borel score*, even on this genuine physical family
and even permitting just binary tests of area-null boundary in addition
to one continuous pilot. The argument does **not** settle a norm statement
restricted solely to fixed continuous or smooth scores.

### A slow physical periodic packet

The nondegenerate area Gibbs CLT supplies some physical periodic orbit
with positive mean instability \(h_-<h=\int\phi\,dx\). Here is an explicit
existence argument without identifying a numerical orbit. For arbitrarily
large \(n\) the CLT and \(\sigma>0\) give a word from an orbit with
\(S_n\phi\le nh-c\sqrt n\) for some \(c>0\). In the primitive fixed code,
close its length-\(n\) word to a periodic word with a bridge of uniformly
bounded length (primitive finite adjacency). For two points of the
two-sided shift agreeing on positions \(0,\ldots,n-1\), the difference
of their \(S_n(\phi\circ\pi)\) values is \(O(1)\): the Hölder variations
at clock \(i\) are bounded by \(C\theta^{\min(i,n-1-i)}\). The bridge
adds \(O(1)\). For large \(n\), therefore, the projected periodic orbit
has mean \(<h\). Its mean is positive by uniform unstable expansion.
Fix a point \(p_-\) on it and a period \(d\). Along an infinite subsequence
of dimensions the integer \(j=j(N)\) has fixed residue modulo \(d\);
write \(p_0=F^j p_-\) along it.

For the actual prepared unit vector \(v_N=v_{q_N(p_-)}\), let
\(\nu_N(B)=\langle v_N,T_N({\bf1}_B)v_N\rangle\), a probability measure
on possible future locations. It is the push-forward by \(F^j\) of the
absolutely continuous probability measure
\(N|\langle v_N,v_{q_N(x)}\rangle|^2\,dx\), hence is nonatomic at
each \(N\). Moreover \(\nu_N\Rightarrow\delta_{p_0}\) on this subsequence.
Indeed the initial cell weights coincide with the covariant tent measurement
probabilities \(N^{-1}|\langle v_N,v_z\rangle|^2\); within a cell the
point is uniform. The already proved initial mean-square bound (3) and
the \(O(1/N)\) cell diameter give
\(\mathbb E d(x,p_-)^2\le C/N\). Since the reference orbit is periodic,
\(\max_{i\le j}S_i\phi(p_-)\le h_- j+C\). Put \(b_N=(\log N)/2\);
\(h_-j=(h_-/h)b_N+O_t(\sqrt{b_N})\). Choose a fixed
\(0<\eta<(1-h_-/h)/3\). Except on an event of probability \(O(e^{-2\eta b_N})\),
the initial separation is at most \(e^{-b_N+\eta b_N}\). The transverse
local product plus bounded-distortion tracking proof of §4 of the linked
[cutoff theorem](physical_edge_predictive_gaussian_cutoff.md), now with
known reference orbit \(p_-\), bounds the maximum terminal separation by
\(C e^{-b_N+\eta b_N+h_- j+C}=o(1)\). More explicitly, on the unstable leg
a first exceedance of a fixed small length would still have uniformly bounded
terminal length, so inverse contraction gives bounded summed distortion
and contradicts this same small upper bound. The stable leg only contracts.
This proves the asserted concentration.

Kadison–Schwarz and continuity now give
\(\|(T_N(s)-s(p_0)I)v_N\|^2\le\int|s-s(p_0)|^2\,d\nu_N=o(1)\);
the same holds for \(s^2\). As \(\|T_N(s)\|\) is bounded it follows that
\(\|\Delta_N(s)v_N\|\to0\). Thus every proposed \(D_N\) as in the
theorem satisfies \(\|D_N v_N\|\to0\). This is also true of \(E_N\)
directly by spectral calculus at its positive threshold.

### One fixed score, not a dimension-dependent adversary

Inside a small coordinate disk around \(p_0\) choose a ball \(B_1\).
Inductively choose dimensions \(N_k\) from the above subsequence and
nested open concentric balls \(B_{k+1}\) of radius less than half that
of \(B_k\), so that
\[
 \nu_{N_k}(B_k)>1-\epsilon_k,\qquad
 \nu_{N_k}(B_{k+1})<\epsilon_k,\qquad \epsilon_k\downarrow0.
\]
The first choice is possible by weak concentration at \(p_0\), the second
by nonatomicity at \(p_0\). Take \(\epsilon_k<1/4\). Put
\(H_k=B_k\setminus B_{k+1}\); these annuli are disjoint. Partition each
\(H_k\) into its finitely many fragments
\(H_k\cap F^{j(N_k)}(C_{z,N_k})\), where \(C_{z,N}\) are the nearest-grid
cells, using any fixed null-boundary convention. In each positive-area
fragment assign \(f=+1\) and \(-1\) to two equal-area halves. This can
be done by cutting at a coordinate level in the disk; a level line has
zero area and cumulative area is continuous. Assign values on null
pieces arbitrarily consistently, e.g. \(-1\); outside \(B_1\) similarly
bisect its area using a fixed torus coordinate threshold (a seam is null).
Give the single remaining point \(p_0\) any of the two values. These
choices define one fixed Borel score globally, with \(f^2=1\) and
\(\int f\,dx=0\). Its discontinuities lie in the countable union of circle
arcs, images of finite cell boundaries, cutting level sets, and \(p_0\)
(the family of annuli is locally finite away from \(p_0\)); this set has
area zero. Thus one may equivalently use the binary detector \((1+f)/2\).

Since \(P_x\) is *exactly constant on every input cell*, the zero area
mean on every corresponding future cell fragment, and area preservation
of \(F^j\), give the exact operator identity
\[
                   T_{N_k}(f{\bf1}_{H_k})=0 .
\]
This need not hold at other dimensions, which is not required.
Consequently by Kadison–Schwarz
\[
 \|T_{N_k}(f)v_{N_k}\|^2
  =\|T_{N_k}(f{\bf1}_{H_k^c})v_{N_k}\|^2
  \le \nu_{N_k}(H_k^c)< 2\epsilon_k .
\]
Yet \(T_{N_k}(f^2)=I\) exactly and \(\|T_{N_k}(f)\|\le1\), so
\(\|\Delta_{N_k}(f)v_{N_k}-v_{N_k}\|=o(1)\). Combining with the vanishing
flag on the slow physical packet proves the norm obstruction. It is not
an extra direct-sum block, a different quantization, a varying score along
the displayed subsequence, or a contradiction to any normalized trace
conclusion: a rare prepared vector can witness operator norm.
