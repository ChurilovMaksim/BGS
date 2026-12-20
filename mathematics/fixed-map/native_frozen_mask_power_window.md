# Stability of the native frozen sectors on a power window

Registered scope: **BGS-TRACE-968**.

Keep the original matrices, odd levels \(N=41^n\), zero character,
and literal pin \(\tau=10^{-80}\). Use the same W6 labels and
three anchor masks: the smooth Gaussian union \(W\) of TRACE-897,
the disjoint protected-cube membership mask \(B\) of TRACE-966,
and the rotation-saturated symmetric mask \(M\) of TRACE-967.
Continue labels by their winding classes, and retain every mask value
at its **anchor** value. In particular no Gaussian, grid membership,
or histogram is recomputed at the displaced parameter.

For \(t_s=\tau+s/N^2\), employ the canonical weighted band
\[
\mathcal V_L(s)=N^{-2}\sum_m w(m/N)\sum_{x,y}
         L_m(x,y)\beta_x(t_s)\overline{\beta_y(t_s)}.
\]
There is a fixed \(\kappa<0.01\) from the absolute Gaussian estimate
of TRACE-893 for the anchor mark such that, for fixed
\(0\le\sigma<1-\kappa\),
\[
\sup_{|s|\le N^\sigma}|\mathcal V_W(s)-\mathcal V_W(0)|
  =O(N^{\sigma+\kappa-1}\log N)+o(1).
\tag{1}
\]
On the same window \(\mathcal V_B(s)=o(1)\) and
\(\mathcal V_{M(1-W)}(s)=-4+o(1)\) uniformly. Both
\(\sigma=0\) and \(\sigma=0.9\) are covered. This is a stability
statement about frozen sectors of the exact expansion. It does not
evaluate \(\mathcal V_1(0)\) or control the exterior signs.

## Continued labels and coefficient comparison

For large \(N\) the whole window belongs to a fixed compact
neighborhood \([\tau/2,3\tau/2]\). In the periodic lift write
\(F_t=L+E_t\). Given an orbit at the pin, solve the continuation
equation
\[
u_{i+1}-Lu_i=E_t(x_i+u_i)-E_\tau(x_i)
\]
with cyclic displacements. The stable-past/unstable-future Green
operator is bounded on the sup norm independently of the clock.
The right side is a strict contraction in the resulting fixed-point
problem by the native smallness estimates. Thus
\(\|u\|_\infty\le C|t-\tau|\) and labels, deck classes and rotations
continue equivariantly. The corresponding bi-infinite construction
transports protected words. Uniform strict real cone and product-chart
bounds hold on the same compact interval.

The cyclic unstable-slope recursion is a strict contraction there.
Applying the same comparison to the continued orbit and its derivative
gives a log-unstable-multiplier difference \(O(m|t-\tau|)\). The
pointwise W6 modulus comparison then gives
\[
|\beta_x(t_s)|/|\beta_x(\tau)|
      =1+O((1+|s|)/N)
\tag{2}
\]
uniformly on the window and the clock band. The squared mass at the
pin is bounded by TRACE-614.

For the phase retain the exact coefficient convention
\[
\beta_x(t)=c_{N,m,t} e^{2\pi iN A_{x,t}}
           e^{S_mQ_{h,t}(x(t))}(1+O(e^{-cm})),\quad |c_{N,m,t}|=1,
\qquad h=(2\pi N)^{-1}.
\]
In the Hamilton--Jacobi identity along a stationary continued orbit
the position terms telescope against the seam differential, giving
\(\partial_t A_{x,t}=(2\pi)^{-1}S_mg(x(t))\) up to common calibration.
The derivative of the paired angle
\(2\pi N(A_{x,t}-A_{y,t})\) is therefore \(N\) times the
difference of the kick Birkhoff sums. The scalar log-coefficient
has uniformly bounded \(C^\alpha\) norm and
\(\|\Im Q_{h,t}\|_\infty\le C/N\). These follow from the strict
local Gaussian graph and expansion of TRACE-599 (12), TRACE-625
and the real-time estimates of the exact Gaussian construction
([exact amplitude](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md), §§2 and 6); all strict cone, graph
and transverse margins are uniform on the real compact interval.
A derivative of the scalar error in \(t\) is not used.

## Frozen Gaussian comparison

In one of the oriented anchor products call a pair central when
every observed date lies within the threshold
\(r_N=N^{-1/2+\epsilon}\). At the nearby parameter the displacement
is \(o(r_N)\). On the contiguous visible run two-ended tracking
gives geometric tails and total distance \(O(r_N)\); the omitted
gap has \(O(\log N)\) dates. After cyclic rerooting the action-angle
variation of that pair is \(O(|s|\log N/N)\). For the imaginary
scalar correction at either parameter separately use the minimum
of its \(C/N\) bound and the geometrically decaying Hölder bound
on the visible dates. The first \(O(\log N)\) dates from either
end and the omitted gap cost \(O(\log N/N)\); the rest is a geometric
tail. Thus the complete pair coefficient changes by at most
\[
C|\beta_x(\tau)\beta_y(\tau)|
       ((1+|s|)\log N/N+e^{-cm})
\]
at pairs with a central origin in either orientation.

At a noncentral orientation/origin, split the frozen Gaussian into
its half-strength product and the pointwise suppression
\(e^{-cN^{2\epsilon}}\). TRACE-893 applies to both Gaussian strengths
at the anchor, with absolute mass \(O(N^\kappa)\) per origin and
\(O(mN^\kappa)\) after summing origins. Here
\(\kappa=(h_0+2\eta)(1/h_0-1/h_+)\) may be enlarged slightly,
\(h_0=\log\lambda\), and the native slope margin makes
\(\kappa<0.01\). Equation (2) permits the same absolute majorant
after continuation. Thus the unnormalized per-clock variation is
\(O(mN^{\sigma+\kappa-1}\log N)+\operatorname{poly}(N)e^{-cN^{2\epsilon}}\).
The canonical normalization and \(O(N)\) clocks give (1).
The comparison was absolute over pairs, so it remains valid after
placing a frozen multiplier \(P_m\) with uniform \(\|P_m\|_\infty\)
on the Gaussian product, in particular \(B\) or \(M\). The estimate is not an unnormalized per-clock \(o(1)\) assertion.

## Frozen cubes and rotation-saturated part

For a single protected bit, the same continued donor words still
match off their seam neighborhoods. If \(D=5^{-K}\) denotes the
original protection scale, their paired kick-sum difference is
\(O(D)\) by two-ended tracking, and the paired action-angle drift
is \(O(N^{\sigma-1}D)\). The paired scalar phase at either time is
\(O(D^\alpha)\), with the paired modulus ratio
\(1+O(D^\alpha+N^{-1})\), using the uniformly Hölder scalar and
unstable weight. The exact anchor single-bit ratio close to \(-1\)
therefore retains a fixed positive-power margin on the same cubes.

It is necessary to use the exact interaction product, rather than
assuming independent bit flips from the last observation. In the
protected construction of TRACE-917/921 all single-time ribbon,
connector and truncation estimates use the same continued words
at the same real parameter. Their strict cone, Green and graph
bounds are uniform throughout the compact interval. Thus the
anchored interaction at scale \(u\) retains bound
\(CN e^{-cu L_0}\) on support \(O(u+1)\), where
\(L_0=C_0\log N\) is the original truncation distance. The fully
supported transverse remainder stays \(e^{-cm}\). Relative to
the actual anchor label in each continued cube,
the interaction factors containing a single bit change its exact
base ratio by \(O(mN e^{-cL_0})\), using the scale sum and the
relative transverse error. Thus the singleton multiplier \(K_j^0\)
still satisfies \(|1+K_j^0|\le1/8\). The logarithmic prefactor
in the protected-product bound is
\[
O\Big(mN\sum_{u\ge1}e^{-cuL_0}24^{O(u+1)}
        +e^{-cm}24^{k_C}\Big)=o(1).
\]
The protection spacing gives \(k_C=o(m)\). The fully supported error here is relative to the actual base,
not an absolute additive error per cube. The resulting bound is
\[
\left|\sum_{x\in C}\beta_x(t_s)\right|
      \le 4^{-k_C}|\beta_{b_C}(t_s)|.
\]
Cube bases are distinct, and (2) bounds their total squared mass.
For the original TRACE-966 cube family let
\(Q_m^B(s)=\sum_C|\sum_{x\in C}\beta_x(t_s)|^2\). For the
different TRACE-967 family use \(Q_m^M\), summing only the refined,
untouched, sparse cubes that actually generate \(M\). Both are
\(o(1)\) uniformly per clock by the same estimate, and
\(\mathcal V_B(s)=o(1)\).

TRACE-967 gives the exact unmarked saturated sum \(mQ_m^M(s)\)
by rotation covariance. Its Gaussian-marked part is
\(m\sum_{x\,\mathrm{selected}}|\beta_x(t_s)|^2+o(1)\).
Same-orbit weights are rotations of the same coefficient.
For distinct retained orbits the frozen pointwise Gaussian
tail under every rotation remains the anchor bound; (2)
transfers the absolute pair estimate without assuming anything
about signs. The selected squared mass is \(1+o(1)\) uniformly.
The complement therefore has per-clock value \(-m+o(m)\),
whose canonical band limit is \(-4\). It is not additive with
the separate invariant-replica contribution.


## The exterior of the unrotated sparse cubes

Let \(B^M\) be membership in precisely the refined and untouched
**unrotated** cubes that generate \(M\). This is neither \(B\)
nor \(M\). At distinct roots of any one such cube the frozen
\(W\) is bounded by \(Cm e^{-cN^{.4}}\); summed absolute weights
cost at most \(2^{k_C}\) times squared mass. On the diagonal
\(W=1\) and the selected squared mass is \(1+o(1)\). Uniformly
on the power window,
\[
\mathcal V_{WB^M}(s)=\frac{8}{3N}+o(N^{-1}),
\qquad \mathcal V_{B^M}(s)=o(N^{-1}).
\]
The constants here use the unrotated per-clock mass and
\(\int w=8/3\), not the rotation-multiplied \(\int u w=4\).
Exact inclusion--exclusion with (1) gives
\[
\boxed{\mathcal V_{(1-W)(1-B^M)}(s)=\mathcal V_1(s)-4+o(1)}
\]
uniformly on the same window. Thus the literal native closing
estimate for this exterior is \(\mathcal V_{(1-W)(1-B^M)}(0)\to-4/3\).
This is an equivalent open target, not an evaluation. The
different saturated exterior \((1-W)(1-M)\) has instead the
same limit as the full trace if that limit exists.
