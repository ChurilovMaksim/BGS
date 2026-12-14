# Short-gap matching and the pair mass of characteristic roots (BGS-TRACE-726)

## Related short-gap localization

[Ge and Gonek, *Critical Points of Polynomials With Roots on the Unit Circle*,
Proposition 1.4 and Theorem 1.5](https://doi.org/10.1093/imrn/rnad152)
credit the short-gap existence and uniqueness in the associated disk to
Dueñez and establish a quadratic radial-depth bound. Thus the general
short-gap quadratic phenomenon predates the calculation here. T1 uses a
direct Blaschke-phase proof with explicit finite constants and angular
gap matching; the subsequent claims here concern two-sided cell counts,
smooth weighted spectral transport, and its application to the original
fixed-strength map. The cited results are background, not proof inputs.

## T1. A local rule using the actual equal pole residues

Use [TRACE-723, (S2)](physical_native_plateau_shallow_critical.md).
For a unitary of dimension \(N\ge128\), write its eigenvalues \(e(x/N)\)
in unfolded coordinates on \(\mathbb R/N\mathbb Z\), with multiplicity.
Write the roots of \(p'\) as \(\alpha=r e(y/N)\), with
\(\ell=N(1-r)\); the angle of a zero root is arbitrary.
The positive Blaschke phase speed d in (S2) is \(1/N\) plus the
kernels of the interior roots:
\[
 K_\alpha(u)=\frac{\ell(2-\ell/N)}
  {\ell^2+4N^2r\sin^2(\pi(u-y)/N)} .
\]
It integrates to one on each gap between consecutive **distinct**
nodes and equals \(1/m_x\) at a node of multiplicity \(m_x\).
The \(m_x-1\) boundary roots at x are paired exactly with its zero
gaps. Argue in cyclic lifts, repeating the node list every N units.

**Each positive gap contains at most one center of depth
\(0<\ell\le1/2\), and every positive gap of length \(\delta\le1/4\)
contains exactly one, necessarily with \(\ell<7\delta^2\).**

Indeed for \(0<\ell\le1/2\) take \(R=\sqrt\ell/(2\pi)\).
On \(|u-y|\le R\) we have
\(K_\alpha\ge (2-\ell/N)/(1+\ell)>1\), so there are no nodes there.
Its integral on that interval is
\[
  \frac2\pi\arctan\left(\frac{1+r}{1-r}\tan\frac{\pi R}N\right)
   >\frac12
\]
by tangent substitution and \(1+r\ge3/2>2\sqrt\ell\).
Two such roots in a gap would use more than the unit phase advance.
This also excludes a multiple interior root in this depth range.

Conversely, for a center in a gap \((a,b)\) of length
\(\delta\le1/4\), compare K at the nearer endpoint, distance at most
\(\delta/2\). Its value is at most one, so
\[
             \ell(2-\ell-\ell/N)\le\pi^2\delta^2 .
\]
The left side exceeds \(0.74\) on \([1/2,1]\) by concavity, while
the right side is below \(10/16\). For \(0<\ell\le1/2\) this gives
\(\ell<7\delta^2\). If there were no such tiny center, all in-gap
centers would have \(\ell>1\), and each corresponding kernel on the
gap would be at most \(1+\pi^2\delta^2\) times its value at the
nearer endpoint. All other kernels attain their gap maximum at
an endpoint (a zero root is constant). Hence
\(d\le(1+\pi^2\delta^2)(d(a)+d(b))\), impossible since
\(2\delta(1+\pi^2\delta^2)<1\).

## T2. Two-sided unit-bin and pair bounds

For any half-open unit interval J let X count nodes with multiplicity,
and \(C_h\) count critical directions there with \(\ell<h\).
For \(0<h\le64\), set \(a_h=\min(1/4,\sqrt{h/7})\),
\(k_h=\lceil 1/a_h\rceil\). Then
\[
 X-k_h\le C_h\le
 \begin{cases} X+1,& h\le1/2,\\ X+54,&1/2<h\le64. \end{cases}      \tag{T1}
\]
For \(X>0\) the \(X-1\) internal gaps have total length strictly
below one, so at most \(k_h-1\) of them are at least \(a_h\).
Each shorter gap supplies its own root inside J, also for zero gaps.
Conversely each tiny or boundary root in J can be assigned injectively
to its gap's initial node (with copies for zero gaps); at most one such
positive gap enters J from the left. For \(1/2\le\ell<64\) and
\(y,u\in J\),
\[
 K_\alpha(u)\ge\frac{3/2}{\ell+40/\ell}>\frac1{54}
\]
by the endpoint maximum of the convex denominator. If J contains
a node, evaluate there; otherwise integrate over J, which lies in one
node-free gap up to endpoints. Either way at most 53 additional
roots occur. This proves (T1) independently of the placement of J,
including cuts through clusters.

For any common partition into N such bins set
\(Q=N^{-1}\sum_b X_b^2\) and \(\chi_h=N^{-1}\sum_b C_{h,b}^2\).
Since each total is at most N,
\[
 Q-2k_h\le\chi_h\le Q+108,\qquad
 0\le \chi_{64}-\chi_h\le 2(54+k_h).                               \tag{T2}
\]
In particular \(\chi_{64}=Q+O(1)\) even if Q diverges. Averaging Q
over the bin origin gives \(1+D_N\) of TRACE-723; the estimate does
not identify a *fixed* partition with that average. No small
order-one bound for the actual \(\chi_{64}\) follows.

## T3. Smooth band: additive error, not merely a norm comparison

Use \(w(t)=16(1-4|t-3/2|)_+^2\) and the original normalization
\(V_N=\sum_m w(m/N)|N^{-1}\operatorname{Tr}U^m|^2\).
Let \(V_N^{\rm ang}(h)\) replace \(\operatorname{Tr}U^m\) by
\(\sum_{\ell<h}e(my/N)\), and let \(V_N(C)\) replace it by
\(\sum_\alpha\alpha^m\) over **all** critical roots as in
[TRACE-719, (O3)](physical_native_plateau_open_derivative.md).
Then with absolute constants
\[
       |V_N-V_N^{\rm ang}(h)|\ll k_h,\qquad
       |V_N-V_N(C)|\ll1.                                         \tag{T3}
\]
The latter is for the smooth strictly positive-time band, not the
whole Abel weight.

Give a point the coordinates \((x,b)\), where \(b=0\) for angular
points and \(b=-N\log r\ge\ell\) for radial ones; omit zero roots
from the radial sum. The double sum for the band has prefactor
\(1/N\) and kernel
\[
 F_N(s,B)=N^{-1}\sum_m w(m/N)e^{-Bm/N}e(ms/N),\qquad
             s=x-x',\quad B=b+b'.
\]
For \(B\ge0\), F and its first derivatives in s and B are bounded by
\(C e^{-B}/(1+\|s\|_N^2)\), with distance to \(N\mathbb Z\).
Indeed each sampled function is, up to constants, \(w(t)e^{-Bt}\)
or \(tw(t)e^{-Bt}\); both its supremum and total variation norm
of its distributional second derivative are
\(O((1+B)^2e^{-5B/4})=O(e^{-B})\). The sum of absolute second
differences is at most this latter norm divided by N, by the
triangular interpolation kernel of width \(1/N\) on each side.
Two discrete summations by parts and the trivial bound give the claim.

For the angular comparison match all gaps of length \(<a_h\)
to their roots in T1, and for the radial comparison use \(a=1/4\).
The same argument below uses \(a=a_h\) or \(1/4\), respectively.
A matched starting point changes angle by at most \(\delta<a\)
and b by at most \(2\ell<14\delta^2\) for a positive gap (zero
for a zero gap). Against any fixed opposing point \((x',b')\),
its kernel difference is \(\ll\delta/(1+\|x-x'\|_N^2)\).
The sum of such \(\delta\) from initial points in a single bin is
at most \(1+a\), by disjointness. Each bin contains at most
\(\lceil1/a\rceil\) unmatched starting nodes since the corresponding
long gaps are disjoint and their starts separated by at least a.
Unmatched tiny centers belong to those long gaps with at most one
additional gap entering the bin from the left. Extra angular centers
up to depth 64 cost at most 53 per bin as before.

For the radial comparison the remaining roots have bounded
\(\sum e^{-b}\) per bin: for \(1/2\le\ell\le N/2\) with integer
\(j=\lfloor\ell\rfloor\), each kernel on its bin is
\(\ge(3/2)/(j+1+80)\), so at most \(O(j+1)\) such roots occur by
the same node-or-integral argument. Depths \(>N/2\) cost at most
\(N e^{-N/2}\) in total. Thus the kernel change summed on one
side against **any** fixed opposing point is \(O(1/a)\), by summing
the inverse-square envelope over bins. Telescope the two sides,
each containing at most N points, and use the prefactor \(1/N\).
This gives (T3), including all self-pairs.

## T4. Literal consequence and the remaining estimate

For the unmodified odd family at fixed \(\tau=10^{-80}\), use
\(L=\log N\), \(A=\log a\) from TRACE-113, and the notation
\(b_N=LV_N/W\), \(W=\sum_m w(m/N+3/2)\) of the logarithmic
inverse theorem [TRACE-725, I1](physical_native_plateau_log_inverse.md). That estimate gives \(\max_b X_b\le(A+o(1))N/L\), so
\((L/N)\chi_{64}\le A+o(1)\). Also its kernel majorant gives
\[
       V_N/W\le 17Q/N .
\]
Indeed pairs from bins at cyclic index distance j cost at most one
for \(j\le1\) and at most \(\min(1,12/(j-1)^2)\) otherwise.
The cyclic kernel has sum at most \(3+2(3+12/3)=17\) by the integral
tail bound, and each shifted bin product sum is at most \(\sum X_b^2\).

Consequently for any fixed \(R>0\), taking \(h=R^2(L/N)^2\),
\[
 \frac{b_N}{17}-\frac{2\sqrt7}{R}-o(1)
 \ \le\ \frac{L}{N}\chi_h\ \le\ \frac{L}{N}\chi_{64}\ \le\ A+o(1).
                                                                    \tag{T4}
\]
Moreover (T2) bounds the difference of the middle quantities by
\(2\sqrt7/R+O(L/N)\), and (T3) gives
\((L/N)|V_N-V_N^{\rm ang}(h)|\ll1/R+L/N\).
Thus any positive logarithmic-scale band along a subsequence
requires positive normalized pair mass already in the **actual**
shell \(1-|\alpha|<R^2(\log N)^2/N^3\) for sufficiently large
fixed R. By \(C_h\le X+1\) this even requires a positive fraction
of the N roots there. Conversely, proving \(o(N/\log N)\) such
pair mass (in the normalization of \(\chi_h\)) for every fixed R
would imply \(V_N=o(N/\log N)\). No such physical estimate is
assumed or established. The constant error in (T3) does not give
the order-one plateau or determine a deficit against \(8/3\).

There is a sharper mass statement. For \(h\le1/2\) let
\(\nu_h=N^{-1}\sum_{\ell<h}\delta_{y/N}\) and \(s_h=\nu_h(\mathbb T)\).
The proof of the upper bound in (T1) works for any proper arc:
there is at most one incoming positive gap. Thus
\(\nu_h(B(x,L^{-2}))\le(A+o(1))/L\) uniformly, using the corresponding
eigenangle bound from TRACE-725 and allowing an extra \(1/N\).
Apply the homogeneous positive kernel majorant of its (I1) to
\(\nu_h\), whose mass is at most one. At distance \(\le L^{-2}\) it
gives \(L V_N^{\rm ang}(h)/W\le(A+o(1))s_h\) up to the distant
kernel error \(O(L^5/N^2)\). Therefore
\[
 b_N\le(A+o(1))s_h+O(k_hL/N).
\]
On a subsequence with \(b_N\to b\), this gives
\(\lim_{R\to\infty}\liminf_N s_{R^2(L/N)^2}\ge b/A\), with the
inner limit along that subsequence. At saturation for the chosen
admissible \(A\), the iterated limiting fraction must be one.
The statement neither asserts saturation nor determines the bounded
part of the band.
