# A fixed five-Fourier-score obstruction at every large dimension

**BGS-TRACE-430 (scoped).**

This strengthens the [fixed Borel score obstruction](physical_edge_predictive_operator_norm_obstruction.md):
no irregular detector, shrinking target, added direct-sum block, or special
dimension subsequence is needed. It concerns the original one-copy tent
preparation map
\[
  T=T_{N,j}:\ f\longmapsto N\int f(F^j x)P_{q_N(x)}\,dx,\qquad
  \Delta(f)=T(f^2)-T(f)^2\quad(f\ {\rm real}).
\]
Write \(V_f=\int f^2-(\int f)^2\). Use ordinary physical torus coordinates
\((q,p)\), normalized area, and the flat distance; equivalent smooth
hyperbolic metrics only change constants. There exist fixed periodic-orbit
exponents \(0<h_-<h<h_+\), one fixed finite integer \(k\ge2\), and \(c_*>0\)
for which the five fixed real Fourier scores
\[
 {\cal F}=\{\cos(2\pi q),\
       \cos(2\pi kq),\sin(2\pi kq),
       \cos(2\pi kp),\sin(2\pi kp)\}
\]
satisfy
\[
 \boxed{\quad \inf_{D=D^*=D^2}\ \max_{f\in{\cal F}}
     \|\Delta(f)-V_f D\|_{\rm op}\ \ge c_* .\quad}                       \tag{1}
\]
This holds for every sufficiently large odd \(N\) when
\(b_N/j=(\log N)/(2j)\) lies in a fixed compact subinterval of
\((h_-,h_+)\); how large \(N\) must be can depend on that subinterval.
The same five functions and constant therefore work throughout every
fixed critical window parameter \(t\), and do not depend on \(t\).
All five variances are \(1/2\).
At the [physical Gaussian cutoff](physical_edge_predictive_gaussian_cutoff.md)
their covariance defects nevertheless *do* share a common projection in
normalized Hilbert–Schmidt norm as proved in
[the tracial erased-sector theorem](physical_edge_predictive_erased_sector.md).
The discrepancy in (1) is a worst-case physical-packet phenomenon; no
formula for the typical critical microscopic dynamics is being inferred.

### 1. Intermediate-expansion packets and the local hyperbolic estimates

Let \(\phi=\log J^u_F\), and \(r_N=N^{-1/2}=e^{-b_N}\).
The nondegenerate area Gibbs CLT and bounded-bridge closing in the fixed
primitive Markov code yield periodic physical orbits with exponents both
below and above \(h\) (close a word with \(S_n\phi-nh\) of either sign and
magnitude at least \(c\sqrt n\); its same-word Hölder Bowen variation and
bridge error are \(O(1)\)). At points on those two orbits
\(S_j\phi=h_\pm j+O(1)\). For every fixed \(\delta>0\), continuity on the
connected physical torus gives, for every large \(N\) as in (1), a point
\(y=y_N\) with
\[
            S_j\phi(y)=b_N+\log\delta .                                 \tag{2}
\]
No continuous selection of \(y_N\) is needed. Uniform hyperbolicity gives
\(S_j\phi(y)-S_i\phi(y)\ge\kappa(j-i)-C\), so
\(\max_{i\le j} e^{S_i\phi(y)}\le C\delta/r_N\).
We shall choose several constants independent of \(N\) in the order
specified below; \(\delta\) is then fixed once and for all.

Here are the local estimates with their required uniformity. There exist
fixed positive \(c_1,C_1,C_2,C_3,r_*\) independent of all the small scales
below, for all sufficiently large \(N\):

* For \(R\ge1\) fixed, \(R\delta<r_*\), the image
  \(F^j B(y,Rr_N)\) lies in \(B(F^j y,C_3 R\delta)\).
* For a small \(0<\alpha\le1\), let \(y'\) be an arclength
  \(\alpha r_N\) along the local unstable curve from \(y\). With
  \(z=F^j y,\ z'=F^j y'\), and \(\alpha\delta<r_*\),
  \[
               c_1\delta\alpha\le d(z,z')\le C_1\delta\alpha .
  \]
* For \(0<\beta\le\alpha\), the images of the two input disks of radius
  \(\beta r_N\) about \(y,y'\) lie in disks of radius \(C_2\beta\delta\)
  about \(z,z'\), respectively.

For completeness, use the local product of stable/unstable curves, whose
two initial leg lengths are \(O(d)\) by uniform transverse cones. The
stable leg contracts at every positive time up to a fixed prefactor.
For an initial unstable arc of length \(\ell_0\), until and including the
first exceedance of a fixed small terminal length, its step-\(i\) terminal
arc has bounded length (the overshoot costs at most \(\sup\|DF\|\)).
Backward contraction of unstable arclength gives a geometric series for
the intermediate Hölder variations of \(\phi\), so
\[
     e^{-C}\ell_0 e^{S_i\phi(y)}
        \le \ell_i \le e^C\ell_0 e^{S_i\phi(y)}
\]
for arcs starting at \(y\), with a fixed constant. When the initial
length is \(O(Rr_N)\), (2) and \(R\delta<r_*\) contradict any first
exceedance, after reducing \(r_*\). At time \(j\) the stable contribution
is \(O(Rr_N)\le O(R\delta)\) for \(N\) large. For the special unstable
arc take \(\ell_0=\alpha r_N\) and use both sides at time \(j\);
a sufficiently short unstable arc has chord comparable to arclength by
the uniform tangent cones. Along this same arc variation of each
\(S_i\phi\), \(i\le j\), is bounded by the same distortion argument,
so the upper tracking estimate also applies with center \(y'\) to the
smaller disks. This proves all three assertions. Constants can be enlarged
before choosing \(\alpha,\beta,R,\delta\).

### 2. A local lower bound for the true Kadison defect

Put \(v=v_{q_N(y)}\). Every tent \(v_{q_N(x)}\) within distance \(2\alpha r_N\)
of \(y\) is at vector norm distance \(\le C_4\alpha+o(1)\) from \(v\)
after an irrelevant phase choice. Indeed each adjacent grid shift
or modulation costs \(O(N^{-1/2})\) in vector norm after phase centering,
and changing a coordinate by \(2\alpha r_N\) takes \(O(\alpha\sqrt N+1)\)
grid steps. The small spatial disks about \(y,y'\) above lie in this range.

The dilation isometry \(W\psi(x)=\sqrt N\langle v_{q_N(x)},\psi\rangle\)
makes \(T(f)=W^*M_{f\circ F^j}W\). For any real \(f\) there is the *exact*
identity
\[
 \langle v,\Delta(f)v\rangle =
 N\int\left|\langle v_{q_N(x)},T(f)v\rangle-
                 f(F^jx)\langle v_{q_N(x)},v\rangle\right|^2\,dx .       \tag{3}
\]
It follows from \(\|(I-WW^*)M_{f\circ F^j}Wv\|_2^2\); it is not an
inequality asserting that posterior classical variance automatically gives
a quantum defect.

Take \(\delta\alpha C_1\) small and choose the fixed integer
\(k=\lceil(16 C_1\delta\alpha)^{-1}\rceil\), so that
\(1/16\le k C_1\delta\alpha\le1/8\). For the shortest flat displacement
from \(z\) to \(z'\), one coordinate \(d_\ell\) has absolute value at least
\(c_1\delta\alpha/\sqrt2\). Since \(|kd_\ell|\le1/8\),
\(|\exp(2\pi i k d_\ell)-1|\ge4k|d_\ell|\). One of the four high-frequency
real scores thus has absolute difference between its two center values
at least
\[
                   d_0=c_1/(8 C_1)>0 .
\]
This center score may depend on \(N\), but the four allowed scores do not.
Inside each image disk of radius \(C_2\beta\delta\), its value varies by
at most \(2\pi k C_2\beta\delta\le C_5\beta/\alpha\).
Fix \(\alpha>0\) so small that \(2C_4\alpha<d_0/16\) and choose
\(\beta=\eta\alpha\), \(0<\eta<1/8\), so that \(C_5\eta<d_0/8\).
These choices are independent of \(R,\delta,N\) and of whichever of the
four scores separates the centers.

Write \(a_N=\langle v,T(f)v\rangle\in[-1,1]\). On at least one of the
two disks, \(|a_N-f(F^j x)|\ge d_0/2-d_0/8\). After aligning the nearby
tent's phase, the modulus of the integrand before squaring in (3) differs
from \(|a_N-f(F^j x)|\) by at most
\(2(C_4\alpha+o(1))\), since \(\|T(f)-f(F^j x)I\|\le2\). Thus it is
\(\ge d_0/4\) there for large \(N\). Each input disk has area
\(\pi\beta^2/N\) in the flat normalized coordinates. It follows that
\[
       \langle v,\Delta(f)v\rangle\ge g_0
                       :=\pi\beta^2 d_0^2/16>0                          \tag{4}
\]
for one member of the four, independently of \(N,R,\delta\).
The estimate is on a particular genuine prepared vector, not a dimension
count or a trace estimate.

### 3. A pilot with small defect on the same packet

Use the fixed low Fourier score \(s=\cos(2\pi q)\), \(V_s=1/2\).
The posterior input measure for this \(v\), before \(F^j\), is
\(N|\langle v,v_{q_N(x)}\rangle|^2dx\). Its cell probabilities are the
covariant measurement probabilities in the Gaussian cutoff proof, and its
conditional distribution in each cell is uniform. Thus its mean squared
distance from \(y\) is \(\le C_6/N\), including rounding, uniformly in
\(y,N\). By Chebyshev and the first tracking estimate, its future law gives
mass \(\ge1-C_6/R^2\) to \(B(z,C_3R\delta)\). By positivity and dilation,
for every real scalar \(a\),
\[
  0\le \Delta(s)=T((s-a)^2)-(T(s)-aI)^2\le T((s-a)^2).
\]
Use \(a=s(z)\) to obtain
\[
 \langle v,\Delta(s)v\rangle
   \le (2\pi C_3R\delta)^2+4C_6/R^2.                                  \tag{5}
\]
First take a fixed \(R\) so large that the last term is
\(<V_s g_0/32\); then fix \(\delta>0\) small enough for all the tracking
conditions, \(k\ge2\), \(k C_1\delta\alpha\le1/8\), and the other term
\(<V_s g_0/32\). There is no circular choice: \(g_0\) is independent
of both \(R,\delta\), and \(k\) is then determined. This order makes (5)
at most \(V_s g_0/16\).

For any proposed projection \(D\), either its pilot norm error is at least
\(V_s g_0/8\), or
\(\langle v,Dv\rangle\le g_0/16+g_0/8\). In the latter case the high score
in (4), with \(V_f=1/2\), has norm error at least
\(g_0-V_f(3g_0/16)>g_0/2\). This proves (1), for example with
\(c_*=\min(V_sg_0/8,g_0/2)\). For the canonical projection from this pilot,
\(E={\bf1}_{[V_s/2,\infty)}(\Delta(s))\le2\Delta(s)/V_s\), (5) directly
shows a high score with order-one norm discrepancy. In fact the lower
bound proof needs only \(0\le D\le I\); allowing a positive effect cannot
rescue a common operator-norm formula. This does not claim that every one
of the five individual scores violates a norm approximation or that
the constants or frequencies are numerically practical at the literal
coupling.
