# The full once-counted overbooked signed contact law below half a clock

Continue e10b5027 and 64a61c97 with the unchanged native W6 coefficients at every integer band clock, the original zero pins, and the same centered maximal zero-carry records at all relative offsets. Here the per-run detection threshold is \(\ell=\lceil rm\rceil\) with \(r\) a fixed fraction. Write \(T(\mathcal R)\) for the sum of the durations of **all reported intervals at all relative offsets**. For this one statistic dates at different offsets are counted with their multiplicity; each reported run remains a once-counted maximal run. The signed pair sum below still counts each rooted pair only once. This statistic is not the earlier one-offset fragmented coverage \(D_u\).

For every fixed \(r>p/(p-b+.38)\), every \(\gamma>0\), and every bounded complex function of the **entire** all-offset record which vanishes unless \(T(\mathcal R)\ge(1+\gamma)m\), the actual distinct-primitive, all-reroot-nonradical signed sum is \(O_{r,\gamma}(e^{-c_{r,\gamma}m})\). Here \(p=P_F(f)\), \(b=\max_\mu\int f\), \(f=-\tfrac12\log J^u F\), as in d739a676. The original-root radical restriction or its absence is also permitted. In particular every \(r\ge103/250=0.412\) is admissible, by the true cone calibration below. This includes the once-counted full hard event of **at least three distinct successful lags** for every such \(r\), including exactly one half and a genuine interval below it. A qualifying offset can now have several maximal runs, and the test need not be additive. This does not evaluate arbitrary pairs of disjoint matches which fit within a single clock and does not settle the no-common residual.

## 1. A complete-cell, full-length moving filter and improved explicit conditional rate

At a fixed target the original planar arrangement in 25b89762 records labels on tiles of size \(\lfloor\ell/16\rfloor\) up to one merged remainder. There are \(O_r(1)\) tiles. On each, every cell has polynomial finite Wiener norm and polynomially many possibilities. Enumerate *all* complete vectors of the cells, still at polynomial total Fourier cost, including the choices for empty tiles. Every realizable vector determines the complete global list exactly via the union of the local certified labels. Thus if its test is nonzero and the list is nonempty, we may choose one deterministic **whole** listed \(\ell\)-long interval, not merely its active tile. On the full cell vector its offset and start are known. With fixed collars removed its source stays near the entire known moving target segment. Insert one genuine moving small-box physical symbol exactly on its plateau there, as in e10b5027 §3. Reserve at most a fixed number of dates if needed for a free nuclear end step.

A sharper block constant follows from that manuscript's (4), which in its proof bounds every guiding subword of length \(u\le13\log N\), useful or not, by
\[
            C\sqrt N\,5.5^{-u/2}+C(1+u)/\sqrt N .
\]
For \(u=0\) the identity is also bounded by its right side. The one-body coefficient-zero first/last crossing bound includes inner tails \(.4^{i+j}\) around the central word of length \(u=n-i-j-O(1)\), plus pure inner paths. Hence its full \(n\)-date norm in this range is bounded by
\[
 C\sqrt N\,5.5^{-n/2}\sum_{i,j\ge0}(.4\sqrt{5.5})^{i+j}
                   +C(1+n)/\sqrt N+C(.4)^n .
\]
The series converges because \(.4\sqrt{5.5}<1\); no independent double logarithmic waiting interval is necessary. For all shorter words one separately has \(O(1)\) by the true guiding \((1+C/N)^u\) and summation of the geometric tails. At \(n_N=\lceil1.2\log N\rceil\), \(.5-.6\log(5.5)<-.52\). Adding the actual fixed-gap step defects as in e10b5027, \(O((1+n_N)/\sqrt N)\), the full graded product is \(\le N^{-.48}\) for all sufficiently large \(N\). Nontrivial grades only improve it. Incomplete words have bounded norm. Since \(n_N\le1.21\log N\) eventually and \(.38<.48/1.21\), exact block multiplication bounds the supported length-\(\ell-O(1)\) word by \(CN^{.48}e^{-.38\ell}\). The original W17 proper error is \(e^{-(h_0/2-.001)m/2}\) times a polynomial, with rate \(>.38\), and vertical determinant errors also have rate \(>.38\) when needed. The true all-target conditional primitive column thus obeys
\[
            \sup_{y,\ \|H\|_\infty\le1}
               \left|\sum_{x\ {\rm least}\ m}\beta_x H(\mathcal R(x,y))\right|
                 \ \le C_r N^{C_r}e^{-.38\ell}                      \tag{1}
\]
when \(H\) is zero on the empty record. The constant .38 concerns a **single known physical moving local word** in a polynomial all-cell description. No estimate for a general porous mask of rate .38 is asserted.

## 2. Low-order intervals: more than one clock of matched dates forces an imbalance

Take the Boolean variables to be exact individual (offset,start,length) maximal-run flags. Extend the bounded test by zero off feasible global lists. Each exact flag has the usual \(m^{O(1)}\) joint bare Wiener norm, even though absence of any further run at the same lag is not asserted by that one flag. The categorical truncation of degree \(K\) of 64a61c97 works equally for individual binary flags. For a nonzero coefficient some subset has nonzero test, so the sum of all assigned lengths in that monomial is \(\ge(1+\gamma)m\). If its flag product is impossible discard it. Otherwise its at most \(K\) source arcs have total pairwise intersection mass \(\ge\gamma m\): at a date of multiplicity \(j\), \(\binom j2\ge j-1\) for \(j\ge1\). Two distinct maximal runs at the same offset are disjoint, so some two **different offsets** share a consecutive source portion of length
\[
                    \ge {\gamma m\over 2\binom K2}-O(1).
\]
Here the factor two accounts for cyclic intersections with two components. This positive fraction depends only on the fixed truncation order, not on \(m\).

The small-lag periodic-template and distant-lag three-leg Richardson proof e10b5027 §2 applies to these two selected flags without the original hypothesis \(r>1/2\): that hypothesis was used only to ensure a positive fractional source overlap, just established directly. On a centered subportion of that overlap all physical pair distances are exponentially small; for a small lag use the affine periodic target, for a distant lag shorten to disjoint \(Y\) strips and sew the same target. Other prescribed flags are merely polynomial-cost joint bare multipliers. This proves exponentially small original sums for every low-order monomial, with constants allowed to depend on \(K,\gamma\).

## 3. High-order lists

The truncation remainder has magnitude \(m^{O(K)}\), vanishes on lists with at most \(K\) individual runs, and is still a function of the complete fixed-target record. A single offset has at most \(\lfloor1/r\rfloor\) nontrivial reported maximal runs (the zero-displacement full cycle is left out). Choose \(K\) a fixed factor \(\lfloor1/r\rfloor\) larger than the two-coordinate pigeonhole budget in 64a61c97 §2. Then \(>K\) runs guarantee two **different offsets** with both lags and chosen source starts within \(\delta m\). The previous actual-periodic-template positive envelope for all possible targets remains
\[
        \mathrm{poly}(m)\exp\{m[(1-r)p+rb+O(\delta+\epsilon)]\},
\]
using a cohomologous potential bounded by \(b+\epsilon\), even when there were other long runs on either selected shift. Multiplying it by the conditional signed bound (1) is exponentially small precisely on the indicated sufficient open range \((1-r)p+rb<.38r\), after choosing \(\delta,\epsilon\) and then \(K\). Signed W17 applies to each low-order original monomial. Primitive same-geometry positive deletion uses the squared self-track estimate with length \(\ell\). For all-reroot radical correction below half one retains one full affine matching plus one running matching as in d739a676; for \(r\le1/2\) no intact cycle survives trimming because the remaining arc has length at least \(m/2\ge\gcd(a-b,m)\). The component rank is \(m-\ell+O(\log m)\); the actual positive exponent is at most \((1-r)p+(1+r)b+O(\epsilon)\), strictly negative on the stated range by the original near-cat bounds. At \(r>1/2\) the previously proved half-clock radical bound applies. All corrections absorb the fixed polynomial factor for the high test.

Finally near-cat periodic density gives
\[
  (1-r)p+rb\le h_0(1/2-r)+\varepsilon_*/2,\qquad
  h_0=\log(3+2\sqrt2)<1.763,\quad \varepsilon_*<3\cdot10^{-8}.
\]
At \(r=.412\) the upper is \(<.155145\) while \(.38r=.15656\); the gap increases with \(r\). For three successful lags use any \(\gamma<3r-1\). Neither .38 nor .412 is asserted optimal. At small multiplicity the theorem deletes exactly those hard records forced into macroscopic overlapping comparisons, not balanced sewings of independent pieces.
