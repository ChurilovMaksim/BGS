# Every nontrivial plateau test requires persistent actual signed triangular imbalance variation

Fix the original literal \(U_N\), \(N=41^n\), \(\tau=10^{-80}\), zero characteristic, with the exact native W6 monodromy factors and finite triangular self-inversive representation. Let \(w\ge0\) be any nonzero Lipschitz function with compact support in \((1,\infty)\). Write
\[
  V_N(w)=N^{-2}\sum_{m\ge1}w(m/N)|p_m|^2,\quad p_m=\operatorname{Tr}U_N^m,
  \quad W=\int w(t)dt,
\]
and form the complete real signed unmatched calendar masses \(M_{+,N}(w),M_{-,N}(w)\) just as in the canonical signed-variation floor: record every period and signed charge for nonzero primitive multiplicity imbalances, pair shore-exchanged calendars, sum each cell over all the actual weighted output clocks, and only then take positive/negative parts. Every common multiplicity remains allowed. Thus these are not absolute sums of individual orbit terms. In particular TRACE1210 yields the exact signed identity up to its evaluated matched background
\[
       M_{+,N}(w)-M_{-,N}(w)=V_N(w)-W+O_w(N^{-1}).                         \tag{1}
\]

**General variation theorem.** Define
\[
 H_w(t)=\int_0^\infty w(u)\min((u-t)_+,1)du,\qquad
 Q_F(w)=\int_{1}^\infty \min\{F H_w(t)/t,\ tw(t)\}dt\quad(F\ge2).           \tag{2}
\]
For every such fixed \(F\), on the actual literal family
\[
 \liminf_{N\to\infty}[M_{+,N}(w)+(F-1)M_{-,N}(w)]\ge Q_F(w)-W.             \tag{3}
\]
Since \(Q_F(w)\uparrow\int t w(t)dt>W\) as \(F\to\infty\), some finite \(F\) gives a strictly positive lower bound. In particular every nontrivial positive plateau test has
\[
 \liminf (M_++M_-)\ge \sup_{F\ge2}\frac{(Q_F(w)-W)_+}{F-1}>0.               \tag{4}
\]
If the required weighted plateau equality \(V_N(w)\to W\) holds, both signed masses separately have liminf at least \(\sup_{F\ge2}(Q_F(w)-W)_+/F>0\). This uses just that **same** weighted plateau test as a premise for the two-sided conclusion, not auxiliary times or a stronger moment hypothesis.

There is a stronger conditional result from the entire plateau law: if \(N^{-2}\sum_m |p_m|^2\delta_{m/N}\) tends vaguely to Lebesgue measure on \((1,\infty)\), then for every such \(w\),
\[
    \liminf M_{+,N}(w),\ \liminf M_{-,N}(w)\ \ge\
              \int_1^\infty H_w(t)\frac{t-1}{t^2}dt .                    \tag{5}
\]
This last constant is strictly positive and is obtained from a limiting *negative* signed period measure of the exact two-single cells, not by estimating their individual microscopic phases. For the canonical tent-square it is greater than 0.0382 by the exact rational lower-sum replay (and numerically about 0.0382785). None of these claims fixes the unresolved net signed correction or proves the entire plateau law; rather the necessary signed cancellation cannot be replaced by absolute deletion under any positive plateau probe.

## 1. Uniform two-single feedback on an arbitrary fixed high band

Choose fixed \(1<a<b<\infty\) with support of \(w\) contained in \([a,b]\), and fixed \(1<a_0<b\) to serve as a lower period bound when needed. For each integer \(d\) with \(a_0N\le d\le bN\), denote by \(A_{N,d}(w)\) its complete signed cell score with exactly two unequal primitives of period \(d\), one charge \(+1\), one charge \(-1\), no other unequal multiplicities and every common repetition included. These are disjoint real cells of the exact signed calendar partition. The following **discrete total error** compares them simultaneously:
\[
 \sum_{a_0N\le d\le bN}\left|A_{N,d}(w)-H_w(d/N)
                    \left(\frac{|p_d|^2}{d^2}-\frac1d\right)\right|
                          =O_{a_0,b,w}(1/\log N).                       \tag{6}
\]
We give the necessary extension in detail, since a fixed two-single formula recorded for the specific canonical band cannot directly be used for arbitrary \(b\).

The local two-single signed aggregation of TRACE1218 §1 (based on exact long-period W6 norm/gap estimates, doubled-clock W17 and least-period Möbius inversion) is uniform for \(d\in[a_0N,bN]\): set \(S_d=\sum_{\gamma:d}\beta_\gamma\), \(W_d=\sum_{\gamma:d}|\beta_\gamma|^2\). The exact two-distinct-primitive balanced ratio germ, with all common multiplicities, is
\[
 x^d Z_{\mathrm{match}}\left[\left(\sum_{\gamma:d}J_{\gamma,+}/G_\gamma\right)
 \left(\sum_{\eta:d}J_{\eta,-}/G_\eta\right)
 -\sum_{\gamma:d}J_{\gamma,+}J_{\gamma,-}/G_\gamma^2\right],
\]
where the local polynomials are those of TRACE1218. On a fixed slightly enlarged tridisk the two sums have first terms \((1-T^d)S_d\) and \((1-T'^d)\bar S_d\); the remaining terms have summed absolute cubic bounds \(O(e^{-c_{a_0}N})\) after multiplication by \(x^d\) and restriction to a slightly smaller fixed radius. The diagonal is \((1-T^d)(1-T'^d)W_d\) up to the summed fourth-power bound. The signed repeat bound uses clocks only through \(2bN\), so all polynomial factors and the enlargement radii can be absorbed into the exponential with constants depending on \(a_0,b\). Since \(S_d=p_d/d+O(e^{-cN})\), \(W_d=1/d+O_b(N^{-2})\), and \(|p_d|\le N\), the resulting approximation by
\[
   \left(\frac{|p_d|^2}{d^2}-\frac1d+O(N^{-2})\right)
             x^d(1-T^d)(1-T'^d)Z_{\mathrm{match}}
\]
has exponentially small error from the local replacement; the displayed separate \(O(N^{-2})\) is the explicit weight substitution, not an analytic multiplier estimate on an enlarged disk. The coefficient norm of \(Z_{\mathrm{match}}\) through input clock \(bN\) is \(O_b(N^2)\) by the TRACE1210 light/heavy factorization, so the exponential error remains exponential after center and triangular extraction. All estimates involve the actual signed primitive sums, not their unsigned pressure masses.

Use the exact shifted monomial response (D) of TRACE1210 §6: for a monomial \(x^pT^rT'^s R_{\rm ref}\), with \(r,s\le p\), it is the ordinary min term \(\min((m-p)_+,(N-r-s)_+)\), plus \(rs\,\mathbf1_{p=m,r+s<N}\) and \(rs\,\mathbf1_{p\le m,r+s=N}\). For the four shifts \(x^d T^{\epsilon d}T'^{\epsilon'd}\), \(\epsilon,\epsilon'\in\{0,1\}\), the unperturbed min response reduces to \(\min((m-d)_+,N)\), since \(d>N\) and any positive numerator shift immediately makes \(N-r-s<0\). The exact matched multiplier light/heavy error changes this by \(O_{a_0,b}(1)\), uniformly for all output \(m\le bN\). Here are all error cases:

* Ordinary min response: the light shifts \(x^pT^rT'^s\) change each min by at most \(p+r+s\), by global Lipschitzness of truncated nonnegative min. The light coefficients have bounded first moments and total sum one. The heavy error truncated through \(bN\) has norm \(O_b(1/N)\), costing at most \(N\) times this norm.
* The isolated input-degree term \(p+d=m\) and numerator sum \(<N\) can arise only for zero numerator shift, since \(d>N\). For the light-only term its weighted sum is bounded by the second coefficient moment because \(rs\le p^2\). For the light times heavy error its coefficient norm on each positive residual \(x\)-degree shell is \(O_b(N^{-2})\), and the residual degree zero has no heavy error; multiply by \(N^2\).
* The exceptional numerator seam \(r+s+(\epsilon+\epsilon')d=N\) is again possible only for zero numerator shift. Residual numerator shell \(r+s=N\) has exponentially small light norm and \(O_b(N^{-2})\) light-times-heavy norm (positive heavy-shell norm \(O_b(N^{-2})\); the zero heavy shell is multiplied by the exponentially small light tail). Multiplication by \(N^2\) gives \(O_b(1)\). These estimates are valid with the full reflection, including its seam, and do not assume numerator coefficients are uncorrelated.

Thus the exact per-period coefficient at any considered \(m\) is
\[
 \left(\frac{|p_d|^2}{d^2}-\frac1d\right)\min((m-d)_+,N)
 +O_{a_0,b}\left(\frac{|p_d|^2}{d^2}+\frac1d+\frac1N\right).
                                                                            \tag{7}
\]
For the weight substitution \(O(N^{-2})\) use the ordinary multiplier bounded by \(N+O(1)\), not a seam bound of \(N^2\); the latter has already been excluded or bounded as above. Exponential errors are absorbed. This extends the high-band response without relying on the special choice \(w\).

The actual short trace pressure supplies the cap \(O(N/\log N)\) eigenangle labels in every arc of length \(c/\log N\), by the same uniform Fejér argument of TRACE1215 §5. For the squared trace cap through \(bN\), use the exact finite Fejér identity with kernel order \(\lceil2bN\rceil\); its weights are at least 1/2 on all these clocks. For each fixed anchor eigenangle, angular shells of width \(1/\lceil2bN\rceil\) each contain at most \(C N/\log N\) labels by the coarse cap, and kernel height is bounded by \(C_b N/(1+j^2)\) on shell \(j\). Sum the convergent shell majorant and then the \(N\) anchors, obtaining \(\sum_{m\le bN}|p_m|^2\le C_b N^3/\log N\). Dividing by \(d^2\ge a_0^2N^2\) yields \(\sum_{a_0N\le d\le bN}|p_d|^2/d^2\le C_{a_0,b} N/\log N\). Consequently the sum of absolute errors in (7) over periods is \(O(N/\log N)\) for each output clock; normalized summation over \(O_b(N)\) weighted clocks costs \(O(1/\log N)\). Finally the normalized Riemann sum of the min response is \(H_w(d/N)+O_w(N^{-1})\) uniformly in \(d/N\), since the min-hinge is globally Lipschitz in the scaled variables and the weight is compact Lipschitz. Multiplication of this error by the sum of absolute scalar coefficients costs \(O(1/\log N)\). This proves (6) including the claimed discrete total error, allowing arbitrary bounded period multipliers.

## 2. Positive dual for every single plateau test

On support of \(w\), set \(f_F(t)=\min(F,t^2w(t)/H_w(t))\) when \(H_w(t)>0\), and set zero otherwise. Extend by zero off the support (values on its boundary are immaterial). The two products \(f_F H_w/t^2\) and \(f_F H_w/t\) are globally equal there to \(\min(FH_w/t^2,w)\) and \(\min(FH_w/t,tw)\), respectively; they are Lipschitz on the fixed compact interval, even if \(f_F\) itself has a discontinuity at its endpoint. The former is a nonnegative function bounded by \(w\). In (6) choose \(a_0\) below the support and multiply each cell by \(f_F(d/N)\). The sum of weighted real scores is at least \(-F M_-(w)\), and on the comparison side the positive energy term is at most \(V_N(w)\). The diagonal Riemann sum yields \(Q_F(w)\) by the second Lipschitz product. Thus
\[
             F M_-(w)\ge Q_F(w)-V_N(w)-O_{F,w}(1/\log N).                \tag{8}
\]
The error is uniform for this fixed cap. Use (1) to obtain the weighted two-sided lower bound (3), and \(F-1\ge1\) to obtain (4). Since \(w\) is continuous and nonnegative, whenever \(w(t)>0\) there is positive mass of \(w\) to its immediate right and therefore \(H_w(t)>0\). Monotone convergence in (2) gives \(Q_F(w)\uparrow\int t w(t)dt\), which strictly exceeds \(W\) for every nonzero positive weight supported wholly in \((1,\infty)\). If the single weighted plateau conclusion holds, (8) bounds \(\liminf M_-\) by \((Q_F-W)/F\), and (1) gives the same positive-mass bound. Suprema over fixed caps are justified by the inequalities for each fixed \(F\); no \(N\)-dependent growing cap is used.

## 3. Entire plateau law forces an explicit negative period measure

On any compact interval \(I\subset(1,\infty)\), (6) and vague convergence of the actual positive energy measure \(N^{-2}\sum_d|p_d|^2\delta_{d/N}\) to Lebesgue imply
\[
    \sum_{d/N\in I} A_{N,d}(w)\delta_{d/N}
             \ \longrightarrow\ -H_w(t)\frac{t-1}{t^2}dt\big|_I          \tag{9}
\]
weakly on that interval for continuous tests (use Lebesgue-zero endpoints to restrict the positive energy measure). Periods above the upper edge of the output weight have zero response by the degree cutoff. The deterministic comparison in (6) accounts for \(\sum_d H_w(d/N)/d\) by Riemann sums; the true energy term's limit is precisely \(H_w(t)/t^2\) times Lebesgue. This is a genuine signed measure over the specified complete two-single cells, with known strictly negative density where \(H_w>0\) and \(t>1\). Hence \(M_-(w)\) has liminf at least the integral of the opposite density on every such interval, by testing the entire set of these disjoint cells. Let the lower endpoint decrease to 1 and the upper increase past the weight's upper support, using monotone convergence of the nonnegative density. The weak plateau premise also gives \(V_N(w)\to W\), so (1) transfers the same lower bound to the positive mass. This proves (5). For the canonical tent-square, the explicit lower-sum replay verifies \(\int_1^{7/4}(t-1)H_w(t)/t^2\,dt>191/5000\). Here \(H_w(t)=\int_{5/4}^{7/4}w(u)(u-t)_+du\) on this whole interval (the cap 1 is inactive). For \(1\le t\le5/4\), it equals \(4-8t/3\); for \(3/2\le t\le7/4\), it equals \((64/3)(7/4-t)^4\). In the middle put \(x=t-5/4\), \(y=1/4\); direct integration of the two squared-tent pieces gives
\[
 H_w(t)=256\left[\frac{y^4-x^4}{4}-\frac{x(y^3-x^3)}{3}
                  +\frac{(7/4-t)y^3}{3}-\frac{y^4}{4}\right].
\]
Since \(H_w\) is nonincreasing and \((t-1)/t^2\) nonnegative increasing on \([1,7/4]\) (derivative \((2-t)/t^3\)), on each subinterval \([l,r]\) the integral is at least \((r-l)H_w(r)(l-1)/l^2\). The sum over 4096 equal rational subintervals exceeds \(191/5000\) by exact fraction accumulation. Thus the numerical margin is a fixed rational certification, not a floating-point premise.

**Boundary.** The argument concerns the original literal physical trace and full represented ratio on the tower; it does not extend the underlying native W6 inputs to arbitrary matrices or prove the plateau limit itself. What is universal here is the test function within the entire open post-Heisenberg range, and the complete signed calendar requirement, not a new randomization or a sign theorem for the net original trace discrepancy.
