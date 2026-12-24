# An actual distinct-primitive insertion sector with order-one unsigned mass and vanishing signed band

**Claim:** BGS-TRACE-1137.

**Literal scope.** Fixed original \(F=C_\tau L\), \(\tau=10^{-80}\), zero-character odd \(N=41^n\), canonical weight \(w(s)=16(1-4|s-3/2|)_+^2\). This is a genuine subset of pairs of *different exact primitive orbits* in the physical coherent/comb expansion (and separately in the TRACE-765 corrected expansion). Although each target shadows two tours of a shorter source, the inserted step makes each target primitive. For the selected pairs the unsigned canonical mass tends to a strictly positive constant, while the signed canonical mass is \(o(1)\). It does not evaluate the rest of the primitive pairs or \(V_N\).

## 1. Exact selected family and its multiplicities

Fix a physical fixed point \(p\) of \(F\), let \(\lambda_p\) be its true positive unstable multiplier, and use the normalized symplectic product chart \(\Psi_p(u,s)\) of TRACE-599 §2(4), TRACE-772 §2(3), and TRACE-791 §S2. On a sufficiently small fixed overlap, \(F\) is exactly \((u,s)\mapsto(\lambda_p u,\lambda_p^{-1}s)\) in this chart; the chart is \(C^1\), has density \(q_p\), and \(q_p(0,0)=1\). Put \(\delta=N^{-1/4}\) and use the hard last-unstable aperture
\[
 B_N=\{\delta/\lambda_p<|u|\le\delta,\quad |s|\le\delta\}.
\]
It has area \(\kappa_p\delta^2(1+o(1))\), \(\kappa_p=4(1-\lambda_p^{-1})>0\).

Only odd physical clocks \(m=2d+1\in[5N/4,7N/4]\) are used. A source is a rooted \(x\in\operatorname{Fix}(F^d)\cap B_N\) that is *good*: no two distinct cyclic offsets track at the fixed small cone tolerance for \(J=\lceil C_J\log N\rceil\) consecutive dates anywhere on its orbit. Use the actual bad-root bound from TRACE-599 §7 and TRACE-768 §1, with \(C_J\) large so the \(\rho_d=\Lambda_d^{-1}\)-mass of bad roots is \(O(N^{-20})\). Those proofs use only \(d\asymp N\), for the same fixed map and pressure-zero weight. In particular a good source is primitive. Define the length-m cyclic reference
\[
  (x,Fx,\ldots,F^{d-1}x,\;x,Fx,\ldots,F^{d-1}x,\;p).
\tag{1}
\]
Its only two defects are the short insertion seams \(x\to p\) and \(p\to x\) at the cut (write a seam as true previous reference image to new reference start). The small nonlinear cyclic inverse in TRACE-594 §5, TRACE-599 §5 gives a unique actual period-m shadow \(Y(x)\), rooted at commencement of the first long copy. It tracks (1) with \(O(\delta)\) max error and two-ended geometric decay along its true uninterrupted reference pieces. This is a physical orbit, not an independently chosen imprimitive weight.

**Primitivity.** If the shadow had proper period \(e\mid m\), then \(m\) odd implies \(e\le m/3<d\) at large N. Its first d dates would give a one-track equality at shift e for at least \(d-e\gg J\), so the source reference predicts two distinct offsets on that many consecutive dates at distance \(O(\delta)\). This violates source goodness.

**Geometric injectivity, including possible seam slides.** Use clocks \(0,\ldots,2d\) on \(Y(x)\), with the p-reference at \(2d\). At every \(j\in[0,d-1]\), its points at \(j,j+d\) are \(O(\delta)\)-close, since both track the same x-date. On the interval \([d+1,2d-1]\), the two predictions are instead \(F^{j-d}x,F^{j-d-1}x\) (use \(j+d\bmod m\)). Thus no \(J\) consecutive dates in this latter interval can have the same \(O(\delta)\) d-self-tracking, by goodness at source shift 1.

Suppose \(Y(x')\) is the same geometric orbit rooted at date r of \(Y(x)\). Its own length-d self-track interval is \([r,r+d-1]\bmod m\). Its difference from \([0,d-1]\) has length at most \(2J+2\), since the intersections with \([d+1,2d-1]\) have at most two components, each of length \(<J\), and the other two dates are d and \(2d\). The two intervals have length less than \(m/2\), hence their start difference has a representative \(|r|\le2J+2\). If \(r>0\), compare the first d consecutive source forecasts of the shifted representation at dates \([r,r+d-1]\): this interval of the original reference lies wholly in its two long copies. The two primitive period-d tracks \(x'\) and \(F^r x\) are \(O(\delta)\)-close throughout a whole period, and therefore equal by expansivity. On dates \(j=d+1,\ldots,d+r-1\) the shifted d-self-track makes \(F^{j-d}x\) and \(F^{j-d-1}x\) \(O(\delta)\)-close. The corresponding consecutive source dates lie \(O(\delta)\) from fixed points, by the nondegenerate fixed-point inverse-function estimate \(\operatorname{dist}(v,\operatorname{Fix}F)\le C\operatorname{dist}(v,Fv)\) used in TRACE-791 §S3. They must all be near the same p, by starting at x near p and the fixed points' separation. The last one or two dates follow by one or two exact F steps; for \(r=1\) both endpoints are already in the same p chart. Hence \(|u(F^r x)|=\lambda_p^r |u(x)|\) by exact chart covariance on these overlaps. Both endpoints in \(B_N\) make this impossible. Exchange the two descriptions for negative r. Thus \(r=0\) and \(x'=x\), using full-period expansivity again. This proves one selected rooted source per geometric target, not merely injectivity at a fixed root.

The selected pairs consist of every ordered pair from two **different** selected geometric targets, with every m-fold root choice on each shore, and no pairs at even m. There are exactly \(m^2\) rotations per ordered geometric pair, with no second insertion description contributing another count.

## 2. Exact local insertion phase and relative multiplier

Use the calibrated native prequantum lift, and write its action in turns as \(A_{d,x}\) on a closed d-orbit and \(A_p\) at p. The exact deck identification to the older physical coherent/comb scalar is as in TRACE-768 §3 and TRACE-599 §2(6); the bare calibration is a common per-step unit phase, not a phase chosen separately for this shadow.

Recenter time 0 at the p-reference. On \([-d,d]\), the reference before insertion is \(F^j x\) for \(j<0\), and after insertion is \(F^{j-1}x\) for \(j\ge1\). The isolated true splice is \(F^j z\), with
\[
 z=\Psi_p(u/\lambda_p,s),\qquad Fz=\Psi_p(u,s/\lambda_p),\quad x=\Psi_p(u,s).
\]
Indeed \(z\) lies on the local unstable leaf of x, while \(Fz\) lies on its local stable leaf. It is the true isolated two-ended shadow with the extra p-date. Both the finite and infinite shadows stay \(O(\delta)\)-close over \([-d,d]\); the two-ended cone estimate of TRACE-599 §5 (16) gives \(O(\delta\,5^{-c d})\) comparison on \([-d/2,d/2]\), with integer endpoints harmless. Outside this comparison window the finite tracking displacement from its uninterrupted reference decays to \(O(\delta\,5^{-c d})\), as do the isolated tails. These estimates are uniform in all selected sources and clocks.

For each reference date join it to its true shadow by a short connector. The one-step comparison of connection lifts yields the ribbon loop \(F\)(connector), reversed next connector, reversed seam, with the appropriate start, as in TRACE-768 §3. Multiplication over the actual period cancels all connector gauges. The reference product is exactly the square of the source holonomy times the p-holonomy: the only two added short straight seam transports \(x\to p\) and \(p\to x\) are inverse. This retains all actual deck and winding signs, regardless of the large copied arcs. On nonseam dates a straight ribbon area is smooth in nearby endpoint data and vanishes at zero tracking displacement. The finite/isolated comparison and the exponential tails therefore replace the entire finite ribbon sum by the isolated sum with \(O(m5^{-c d})\) unscaled error, which also stays exponential after multiplication by N.

To evaluate the isolated sum, choose unstable leaf connectors before time 0, and stable leaf connectors after time 0. Off the two seams \(F\) maps each such connector exactly to the next, so those ribbons disappear. This change from straight connectors is legitimate: the change in each ribbon is the connector comparison at one date minus that at the next, since \(F\) preserves the connection, and the two boundary terms vanish along the decaying tails. At time 0 choose \(p\to z\) via the u-axis followed by the vertical segment. The two seam ribbons combine to the local path \(x\to z\) on the unstable leaf, \(z\to p\) along the reversed chosen connector, \(p\to Fz\) on its \(F\)-image, and \(Fz\to x\) on the stable leaf. The u-axis pieces cancel, leaving the oriented coordinate rectangle \([u/\lambda_p,u]\times[0,s]\), with integration limits signed. Thus
\[
 A_{m,Y(x)}=2A_{d,x}+A_p+\Delta_p(x)+O(m5^{-cd})\pmod1,
 \qquad
 \Delta_p(x)=\pm\int_{u/\lambda_p}^{u}\int_0^s q_p(v,r)\,dr\,dv .
\tag{2}
\]
The sign is the fixed connection orientation (the signed estimate is invariant under choosing the opposite common orientation). This is a genuine unmatched \(2A_{d,x}\) holonomy, not a balanced relinking of all dates of a period-m source. For later estimates \(\Delta_p\) is uniformly Lipschitz on the fixed chart, directly from the integral and bounded continuous \(q_p\); no transverse smoothness of the invariant foliations beyond the available product chart is used.

For \(\phi\) the Hölder unstable log multiplier, the decaying tracking errors sum after a fixed positive Hölder power to \(O(\delta^\alpha)\) for some \(\alpha>0\). Therefore
\[
 S_m\phi(Y)=2S_d\phi(x)+\phi(p)+O(\delta^\alpha),\qquad
 |\beta_m(Y)|=\lambda_p^{-1/2}\rho_d(x)(1+O(\delta^\alpha+N^{-1}))
\tag{3}
\]
for the literal exact physical root coefficient \(\beta_m\), by TRACE-599 §4(12), including its exponentially small residual. For the corrected coefficient the same modulus holds with the elementary determinant factors; the feedback potential \(b\) restricted to its invariant contracting fibre graph is Hölder, with bounded seminorm as in TRACE-768 §3. Its cyclic sum satisfies \(B_{m,Y}=2B_{d,x}+B_p+O(\delta^\alpha)\) by the same weighted tracking sum (decrease \(\alpha\) if necessary). In the corrected case (2)–(3) thus give, up to a clock-common unit scalar,
\[
 \beta_m^{\rm corr}(Y(x))
 =\lambda_p^{-1/2}\rho_d(x) e(2NA_{d,x})\exp(2B_{d,x}/N)
                    e(N\Delta_p(x))(1+O(\delta^\alpha+N^{-1})).
\tag{4}
\]
Here \(A_p,B_p\) are common. The feedback kept on the source is exactly the auxiliary tensor-square phase in the pressure-zero result, with \(\ell=2N,c=4\).

For the literal exact W6 coefficient instead use TRACE-599 §4(12)–(13): \(\theta_h=h b_1+O(h^2)\) with real Hölder \(b_1\), \(h=(2\pi N)^{-1}\), and \(p_h-p_0=O(h^2)\) in sup. It follows by tracked cyclic sums that its extra angle is
\[
 h(2S_d b_1(x)+b_1(p))+O(h\delta^\alpha+m h^2).
\]
Under the actual positive \(\rho_d\)-weighted periodic law, all but \(O(e^{-cN^{3/4}})\) mass have \(d^{-1}S_d b_1(x)=\overline b_1+O(N^{-1/8})\). Indeed the real Hölder pressure Taylor bound around \(-\phi\), with the normalized centered potential \(-\phi+t(b_1-\bar b_1)\), gives the moment bound \(C e^{Ct^2d}\) for small real t, including the geometric/code-boundary transfer; this is the same positive pressure argument used in TRACE-416 and the maintained weighted-periodic theorem proof. Chernoff with \(t\asymp N^{-1/8}\) proves the stated tail. It is an unconditional absolute mass bound, so it remains negligible inside the aperture. Hence the exact extra angle may be replaced by its known clock-common constant with error \(O(N^{-1/8})\) on these sources. The resulting signed source expression for the literal coefficient is (4) **without** \(\exp(2B_{d,x}/N)\) and with extra relative \(O(N^{-1/8})\). This argument does not identify the original scalar jet with the corrected B.

## 3. Signed pressure-zero sum with a hard aperture and the exact local phase

The necessary actual weighted sum at period d is
\[
 T_{\rm corr}=\sum_{F^d x=x}\rho_d(x)1_{B_N}(x)
            e(2N A_{d,x})\exp(2B_{d,x}/N)e(N\Delta_p(x))
\tag{5}
\]
for the corrected coefficient, or the same sum with feedback exponential omitted for the literal W6 coefficient after the preceding common-phase reduction. Claim \(T_{\rm corr},T_{\rm exact}=O(\delta^2N^{-\eta})\) for some fixed \(\eta>0\).

To show it, smooth the aperture within its chart in a collar of width \(\delta N^{-1/8}\), using a \(C^1\) cutoff \(\chi\) bounded by 1. The collar has area \(O(\delta^2N^{-1/8})\), and its \(\rho_d\) mass obeys the same bound up to exponential error by a \(C^1\) majorant of polynomial norm and the actual weighted periodic equidistribution theorem §1(T); replacing the inverse determinant by \(\rho_d\) costs \(O(5^{-d})\) in total. Outside the enlarged aperture put \(\chi e(N\Delta_p)=0\), making a periodic \(C^1\) test \(f\) with \(\|f\|_\infty\le1\), Lipschitz norm \(O(N+\delta^{-1}N^{1/8})=O(N)\), and
\[
 \int_{\mathbb T^2}|\nabla f|\le C(N\delta^2+\delta).
\]
Here the first term uses the uniform phase Lipschitz bound and \(O(\delta^2)\) support; the second integrates the thinner boundary collar's derivative. Convolve with a positive two-dimensional Jackson kernel of coordinate frequencies \(\le C K\), \(K=\lfloor N^{5/4}\rfloor\), formed from products of squares of Fejér kernels normalized to mean one. Its mean absolute translation is \(O(1/K)\) by its one-dimensional \(O(K(1+K|t|)^{-4})\) tail. The approximate test \(f_K\) thus satisfies
\[
 \|f_K\|_\infty\le1,\qquad
 \|f_K-f\|_{L^1(dx)}\le C K^{-1}(N\delta^2+\delta)=O(\delta^2N^{-1/4}).
\]
The function \(|f_K-f|\) has polynomial Lipschitz norm (convolution does not increase the input Lipschitz constant). Weighted periodic equidistribution once more gives the same positive \(\rho_d\)-weighted error up to an exponential term; no absolute summation over the many half-density target roots is made here.

Finally insert \(f_K\) as a single marked multiplication in the actual damped inverse unstable transfer, at auxiliary level \(2N\) with \(c=4\) for (5), \(c=0\) for the W6 variant. This is valid for its growing Fourier degree: each coefficient has modulus at most 1, there are \(O(K^2)\) modes, and the exact torus multiplication split of TRACE-765 §B is the guiding unitary \(W_n\) times a transverse real displacement of size \(O(|n|/\sqrt{2N})\). On the exponential packet radii its operator norm is \(\le C\exp(C|n|/\sqrt{2N})\) by shifting Gaussian centers and taking the fixed weighted ratio; the vertical factor is identity. Thus the marked multiplication costs at most \(C K^2 \exp(C K/\sqrt N)=\exp(O(N^{3/4}))\), subexponential in d. The signed marked trace bound is at most that times \(C N .6^d\), still \(O(e^{-cd})\). Removing its exact graph vertical denominator costs \(O(.2^d)\) using \(\|f_K\|_\infty\le1\) and W6, and converting the inverse determinant back to \(\rho_d\) costs \(O(5^{-d})\). This proves the claimed bound on (5), e.g. with any \(\eta<1/8\). The absolute excluded bad-source and scalar-tilt tails are \(O(N^{-20})+O(e^{-cN^{3/4}})\), so (3)–(5) give
\[
 \left|\sum_{\substack{x\in B_N\cap\operatorname{Fix}F^d\\x\ {\rm good}}}
      \beta_m(Y(x))\right|\le C\delta^2 N^{-\eta_0}
\tag{6}
\]
for some fixed \(\eta_0>0\), separately for corrected and literal W6 coefficients.

## 4. Canonical signed and unsigned totals of the actual pair family

Let \(S_m\) denote the sum in (6). The signed contribution over the selected ordered different-geometric targets, with all root choices, is exactly
\[
 m^2\left(|S_m|^2-\sum_x |\beta_m(Y(x))|^2\right).
\]
The diagonal subtraction is exponentially small before that polynomial factor: (3), \(\rho_d(x)\le 5^{-d}\) and W6 give \(\sum_x|\beta_m(Y(x))|^2\le C5^{-d}\). In canonical normalization \(N^{-2}\sum_{m\ {\rm odd}}w(m/N)\), (6) thus gives \(O(N\delta^4 N^{-2\eta_0})+O(e^{-cN})=o(1)\).

In contrast, positive area in the hard aperture gives
\[
 \sum_x|\beta_m(Y(x))|
       =\lambda_p^{-1/2}\kappa_p\delta^2(1+o(1))
\]
uniformly on the clocks, by (3), the same collar/positive period comparison, and the negligible bad roots. Thus replacing signed weights by absolute values on the **same recorded pair set** gives the strictly positive canonical limit
\[
 \frac{\kappa_p^2}{2\lambda_p}\int s^2w(s)\,ds
       =\frac{361\,\kappa_p^2}{120\lambda_p}.
\]
The factor \(1/2\) is odd-clock Riemann density; \(N\delta^4=1\). There is no auxiliary dimension change in the target trace; auxiliary \(2N\) is used only to estimate the exact surviving action harmonic on the variable *shorter primitive source*. This construction does not say the selected targets are typical, and it does not estimate balanced long relinking, where the original long actions cancel and the phase is entirely a seam phase. No repository edits.
