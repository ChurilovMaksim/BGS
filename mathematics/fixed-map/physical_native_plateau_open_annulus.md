# Coarse critical-root control for the literal fixed map

**BGS-TRACE-721.** A determinant law, fixed annulus bounds, and a coarse empirical limit.

Use [the exact characteristic compression](physical_native_plateau_open_derivative.md), (O3).

Here and only here specialize to the original zero-character
\(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), through **all odd**
N tending to infinity. Write \(R_*=(3+2\sqrt2)^{-1/2}=\sqrt2-1\).
There exists a fixed \(r_*>0\) such that, for all sufficiently large N,
\[
 \begin{split}
 \min_j|\alpha_j|&\ge r_*,
 &\#\{j:|\alpha_j|\le R_*\}&=O(1),\\
 \log N-160\tau&<\sum_j-\log|\alpha_j|<\log N-149\tau.
 \end{split}                                                     \tag{O12}
\]
In particular, writing \(\kappa=(1-R_*)/\log(1/R_*)\),
\[
 \kappa\log N-O(1)\le\sum_j(1-|\alpha_j|)\le\log N,\qquad
 \#\{j:1-|\alpha_j|>(\log N)^2/N\}=O(N/\log N).                    \tag{O13}
\]
These estimates do not localize the roots on the needed \(1/N\) scale.
No effective threshold in N is claimed.

**Proof.** By [TRACE-109](inserted_trace_coboundary.md), formula (1)
and its [finite-grid proof](finite_grid_one_step_trace.md),
\(\mathsf B-|\mathsf A|-O(N^{-1})\le|\operatorname{Tr}U_N|
\le\mathsf B+|\mathsf A|+O(N^{-1})\), where
\(v=\pi\tau/125,\ |\mathsf A|\le1.5v,\ \mathsf B\ge1+6150v\).
Also
\[
 \mathsf B=\tfrac12\sum_{d=48612,49788}(1-dv/4)^{-1/2}
 \le1+0.501\cdot12300v
\]
by the derivative bound on \(0\le dv/4\le10^{-3}\).
Thus eventually \(1+150\tau<|\operatorname{Tr}U_N|<1+160\tau\),
with \(\tau\) fixed. The leading coefficient of D in (O3) gives
\[
 |\det C|=\prod_j|\alpha_j|=|\operatorname{Tr}U_N|/N.
\]
Taking logs proves the last line of (O12).

By [TRACE-113](fixed_kick_uniform_trace_bound.md), formula (1),
there are \(C_0<\infty\) and \(1<a<\sqrt{3+2\sqrt2}\)
with \(|\operatorname{Tr}U_N^m|\le C_0 a^m\) for every \(m\ge1\)
at one common sufficiently large odd-N threshold. Consider
\[
 G_N(z)=\operatorname{Tr}(U_N(I-zU_N)^{-1})
       =\sum_{m\ge1}\operatorname{Tr}(U_N^m)z^{m-1}.
\]
Inside the disk, \(G_N(\overline\xi)=-\overline{p'(\xi)/p(\xi)}\)
by unitarity, so its zeros are precisely the conjugates of interior
critical roots with multiplicity. On \(|z|\le r_*\), for
\(r_*=\min\{1/(2a),1/(4C_0a^2)\}\),
the difference from \(G_N(0)\) is at most \(1/2\), while
\(|G_N(0)|>1\). Take any \(R_*<R<1/a\). On the R-disk,
\(|G_N|\le C_0a/(1-aR)\).
For each zero b in \(|b|\le R_*\) divide by the factor
\(R(z-b)/(R^2-\bar b z)\), repeated by multiplicity.
These factors have modulus one on the R-circle; evaluating at zero
and using the maximum principle gives
\[
 (R/R_*)^{\#\{j:|\alpha_j|\le R_*\}}\le C_0a/(1-aR).
\]
This proves (O12). On \([R_*,1]\),
\(\kappa(-\log x)\le1-x\le-\log x\) by convexity of
\(-\log x\); the discarded radii have total log depth \(O(1)\).
This proves (O13).

There is also a coarse angular bound: every arc of length
\(1/\log N\) in turns contains \(O(N/\log N)\) critical directions
\(\alpha_j/|\alpha_j|\), with multiplicity. Indeed put \(P=I-vv^*\)
using the flat spectral vector of O2. Since
\(U-PUP=(I-P)U+PU(I-P)\) has trace norm at most 2, telescoping yields
\[
 \left|\sum_j(\alpha_j/|\alpha_j|)^m\right|
 \le C_0a^m+2m+m\log N,\qquad m\ge1,
\]
by (O13) and \(\operatorname{Tr}(PUP)^m=\operatorname{Tr}C^m\).
Use \(h=\lfloor\log N/4\rfloor\) and the mean-one Fejér kernel
\(F_h\), which is at least \(4h/\pi^2\) at distance \(\le1/(2h)\)
from zero. The sum of its translates over all critical directions
is at most \(N+2\sum_{1\le m<h}(C_0a^m+2m+m\log N)=N+o(N)\).
This proves the assertion. The same moment bounds give weak convergence
of the critical directions to Haar; (O13) transfers this to the roots.
Weak convergence alone does not determine the microscopic budget (O1).

## O8. Matching the actual initial trace range still allows opposite plateaux

Use the same physical family, odd N, and \(C_0,a\) from TRACE-113 in O7.
For **any** \(k=k_N\to\infty\) with \(a^k=o(N)\), there are two simple
comparison spectra, for all sufficiently large N, satisfying:

* Both have the **actual determinant** and **actual closed and open traces**
  through power k. This includes \(k=\lfloor\log N/\log\sqrt{3+2\sqrt2}\rfloor\)
  by the strict pressure inequality, or even
  \(k=\lfloor(\log N-\log\log N)/\log a\rfloor\).
* Between the comparisons the closed and open powers agree through
  \(q-1\), where \(q\sim N/2\) is specified below. Both obey the growth
  bound \(|\operatorname{Tr}U^m|\le C'a^m\) and the annulus, logarithmic
  depth and angular conclusions of O7.
* Nevertheless
\[
          \lim V_N^{(1)}=0,\qquad
          \lim V_N^{(2)}=16\cos^2(3\pi/10)=10-2\sqrt5>8/3.          \tag{O14}
\]
The match to the physical powers is only claimed through k; these
comparison spectra need not come from the physical dynamics.

**Constructing the common atoms.** Choose odd \(s\sim\sqrt{N a^k}\),
so \(a^k=o(s),\ s=o(N)\); put \(q=(N-s)/2\). Write
\(p_m=\operatorname{Tr}U_N^m\) for the actual unnormalized traces and
\(e(u)=\exp(2\pi i u)\). For \(0\le\phi\le1\) use s points
\[
     e\big((j+\phi+h(j/s))/s\big),\qquad 0\le j<s,
\]
where h is a real mean-zero trigonometric polynomial of degree at most k.
Set \(R=\sum_{m=1}^k|p_m|/(2\pi m)\ll a^k/k\) by TRACE-113
(split at \(k/2\)). In particular \(kR/s=o(1)\).
Use the absolute Fourier norm \(\|\cdot\|_A\) and
\(\widehat f^{[s]}(b)=s^{-1}\sum_{j=0}^{s-1}f(j/s)e(-bj/s)\).
Since \(2k<s\), exact matching through power k is equivalent to
\[
 \widehat h(-m)=e(-m\phi/s)\frac{p_m}{2\pi i m}
 -\sum_{d\ge2}\frac{(2\pi i m/s)^{d-1}}{d!}
                         \widehat{h^d}^{[s]}(-m),\qquad 1\le m\le k .
\]
This is just the exponential series, with the linear term unaliased.
Take conjugates for the positive modes and set the constant to zero.
Aliasing sums the Fourier coefficients over residue classes, so
\(\sum_{m=1}^k|\widehat f^{[s]}(-m)|\le\|f\|_A\).
On \(\|h\|_A\le4R\), the displayed map has Lipschitz constant at most
\(2(\exp(8\pi kR/s)-1)=o(1)\), by the algebra norm on the powers.
Its value at zero has norm \(2R\), hence it has a fixed point there
for each \(\phi\). Comparing the inhomogeneous terms gives
\[
    \|h_\phi-h_{\phi'}\|_A\ll (kR/s)|\phi-\phi'|.
\]
Thus every lifted angle is strictly increasing with \(\phi\).
Also \(\|h'_\phi\|_\infty/s\le8\pi kR/s=o(1)\), giving cyclic spacing
at least \(1/(2s)\). The common product is \(e(\phi)\), since s is odd
and the sampled mean of h is zero.

**Completion.** Write \(\det U_N=e(d_0)\),
\(\xi=e((d_0-\phi)/2)\). For each \(b=1/6,1/10\) adjoin all the roots of
\[
                z^q=\xi e(b/2),\qquad z^q=\xi e(-b/2).
\]
Their product is \(\xi^2\); within either comparison the two clocks are
disjoint. Each lifted clock angle is decreasing with \(\phi\), so any
collision with a common atom excludes at most finitely many parameters
(strict monotonicity of the difference and bounded lifts). Choose one
\(\phi\) avoiding all such collisions for both comparisons.

Clock power sums vanish unless \(q\mid m\). This proves both asserted
trace matches for the closed powers, and (O3) transfers each to the
open powers by the logarithmic derivative. For \(k<m<s\), subtracting
the unperturbed s-clock bounds the common power by
\(2\pi m\|h_\phi\|_A\ll(m/k)a^k\ll_a a^m\).
For \(m\ge s\), already \(N\le a^m\) eventually. This proves the claimed
uniform growth for all m, so the proof of O7 applies unchanged.

**Band cost.** For the s common angles \(t_j\) in turns, positivity
and the Fourier weights of the mean-one Fejér kernel give
\[
  \frac1{N^2}\sum_{|m|\le2N}
       \left|\sum_j e(mt_j)\right|^2
  \le \frac2{N^2}\sum_{j,l} F_{4N}(t_j-t_l)
  \ll \frac{s}{N}=o(1).
\]
Indeed each row costs \(4N+O(s^2/N)\) by the spacing bound and
\(F_{4N}(t)\ll 1/(N\|t\|_{\mathbb R/\mathbb Z}^2)\).
Among q-multiples only \(3q\) lies on the strict plateau eventually;
its clock sum is \(2q\,\xi^3\cos(3\pi b)\).
Since \(3q/N\to3/2\), the clock contribution is bounded, the mixed
term is negligible by Cauchy, and (O14) follows.
