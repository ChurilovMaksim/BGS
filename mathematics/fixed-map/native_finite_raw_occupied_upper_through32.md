# An improved complete finite raw upper using the occupied bare comb

At the unchanged literal \(\tau=10^{-80}\) and \(N=41^n\), \(n=30,31,32\), the [complete finite two-sided raw result](native_finite_raw_two_sided_through32.md) can be sharpened on its upper side. In the original notation
\[
 V_N=\sum_{m\ge1}w(m/N)|\operatorname{tr}_N U_N^m|^2,
 \qquad w(t)=(4-16|t-3/2|)_+^2,
\]
with \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\), the following strict enclosures retain the previous all-layer native lower and improve the upper:
\[
\begin{array}{c|cc}
n&V_N\ \mathrm{lower}&V_N\ \mathrm{upper}\\\hline
30&21.740141044801&21.740141044845\\
31&21.740140428751&21.740143456586\\
32&21.714780514765&21.950785225255
\end{array}
\]
The upper applies to the complete unmarked raw observable. It uses the established actual finite conjugation and same-seam matching, not new large-dimensional eigenvalue computation, selected clocks, or a substituted comparator. All balanced nonlinear and selected-contact lower bounds deduced from the earlier raw lower remain unchanged. This does not give an asymptotic limit, an infinite tower, level 33, or a primitive physical position inverse.

## Exact finite dependencies and one-sided treatment of equal bare centers

Keep the notation of the [complete finite comparison](native_finite_raw_two_sided_through32.md): \(T=5N/41\), \(\lambda=2\pi N/T=82\pi/5\), signed radian displacements multiplied by \(N\) equal \(x_a=u_a+v_a\), where the mean absolute first-leg displacement is at most \(u=\lambda E/4\), and second-leg mean square at most \(v_2=(N\gamma/T)^2\). Their gauge budgets are identical to the earlier finite comparison. We also use the bare clock decomposition of TRACE1458 and TRACE807, which was independently used for the occupied-comb estimate of the finite harmonic prefix. A half-open arc of length \(d\) contains at most \(d/(2\pi)+B\) labels, \(B=8n+1\); the same bound holds for closed arcs by the elementary count of each regularly spaced clock. Each bare tooth has multiplicity at least 8 because the eight longest clocks cover all teeth. In particular, for any charged row, the sum of multiplicities at relative signed indices \(\pm1,\ldots,\pm k\) is at most \(2\rho k+B-8\), with \(\rho=N/T=41/5\). For any two ray suffixes of length \(k\), the bound \(2\rho k+2B\) suffices (use each arc separately). These count statements are for the bare reference only; the true spectrum has no assumed maximum local occupancy.

Write the real paired raw kernel
\[
 K_N(y)=N^{-1}\sum_m w(m/N)\cos(my/N),
 \qquad V_N=N^{-1}\sum_{a,b}K_N(N(\theta_a-\theta_b)).
\]
Exactly \(K_N'(0)=0\) and \(K_N(y)\le K_N(0)\) for every real lift \(y\), since all the sampled weights are nonnegative. Therefore every equal-bare-center pair contributes a **nonpositive** Taylor remainder; it can be omitted in an upper bound for the signed difference, not in an absolute estimate or a lower bound. This is independent of the size of the actual displacement. For all other pairs, keep both the difference and the signed initial derivative. No ordered pair is dropped from the observable itself.

## A stronger discrete derivative envelope

For \(r=0,1,2\) let \(g_r(t)=t^rw(t)\). Its distributional second derivative is \(f_r(t)\,dt-J_r\delta_{3/2}\), with \(f_r=g_r''\) on each open half of the support and zero off the support, and \(J_r=256(3/2)^r\). The outer derivatives vanish, and the only derivative jump is the negative jump at the center. On each half \(f_r\) is a nonnegative increasing polynomial (constant if \(r=0\)). Its exact total variation, including its two outer jumps and the center jump, is respectively
\[
 \operatorname{Var}(f_0)=1024,\quad
 \operatorname{Var}(f_1)=2816,\quad
 \operatorname{Var}(f_2)=6208.
\]
Indeed the smooth one-sided endpoint and center values from left to right are \((512,512,512,512)\), \((640,1024,512,896)\), and \((800,1952,416,1568)\), with outside value zero. These follow directly by differentiating \(256t^r(t-a)^2\) on each half, \(a=5/4\) or \(7/4\).

For \(h_0=1/N\), the exact second sample difference of \(g_r\) is convolution of its distributional second derivative with \((h_0-|t|)_+\) at the sample points. The atom's sequence has absolute sum exactly \(J_r h_0\), since translates of the triangular kernel sum to \(h_0\). Let \(c_m\) be the sequence of smooth convolutions. Then
\[
 \sum_m|c_{m+1}-c_m|\le h_0^2\operatorname{Var}(f_r).
\]
To see this, write \(c_m=h_0^2\int_{-1}^1(1-|s|) f_r((m+s)h_0)\,ds\). For each fixed \(s\) the sum of consecutive absolute differences is bounded by the full variation, and the tent integral is 1. Thus two summations by parts on the original finite sample Fourier sum, followed by one further summation by parts on the *smooth* part only, give
\[
 |K_N^{(r)}(y)|\le\frac{J_r}{N^2|1-e^{iy/N}|^2}
      +\frac{\operatorname{Var}(f_r)}{N^3|1-e^{iy/N}|^3}
\]
for nonzero principal scaled circular distance \(|y|\). This is an exact finite discrete inequality, not a continuum substitution. The factor \(i^r\) in the differentiated complex Fourier sum does not change its modulus.

At all three dimensions, for \(|y|\le 10^4\) the chord bound \(N|1-e^{iy/N}|\ge.999|y|\) holds, and globally up to the diameter one has \(N|1-e^{iy/N}|\ge2|y|/\pi\). On the range \(|y|\ge38.625=3(51.5)/4\), directed constants for the inverse-square envelope may therefore be taken as
\[
 \widetilde B^{\mathrm{loc}}=(285,460,740),\qquad
 \widetilde B^{\mathrm{glob}}=(740,1240,2050).
\]
For example the local coefficient exceeds \(J_r/(.999)^2+\operatorname{Var}(f_r)/[(.999)^3\cdot38.625]\), and the global one exceeds \(J_r\pi^2/4+\operatorname{Var}(f_r)\pi^3/[8\cdot38.625]\). Exact guards verify every inequality. The height of \(K_N\) is still bounded in absolute value by \(A_0=2.667\) from its positive sample sum. The derivative refinement is used only off the equal bare center, at distances where its lower cutoff is explicitly met.

## Occupied off-center rays and a complete signed upper remainder

Let \(\lambda_0=51.5<\lambda<52\), and write \(0\le c\le1/4\). Define the following finite ray Abel-summation majorant including actual multiplicities:
\[
 R_r(c)=\frac{1}{\lambda_0^2}\left\{
 \widetilde B_r^{\mathrm{loc}}
 \left[2\rho\sum_{j=1}^{100}(j-c)^{-2}+
             \frac{B-8}{(1-c)^2}\right]
 +\widetilde B_r^{\mathrm{glob}}
 \left[\frac{2\rho}{100-c}+\frac{2B}{(101-c)^2}\right]\right\}.
\]
For the first 100 relative teeth use the symmetric partial count \(2\rho k+B-8\). Abel summation against the decreasing positive sequence gives the density term plus \((B-8)\) times its first value. For the remaining signed tails apply the separate arbitrary-ray-suffix bounds and use the decreasing integral tail \(\sum_{j>100}(j-c)^{-2}<1/(100-c)\). Shortest circular distance is 1-Lipschitz, so if every difference along a charged row path has magnitude at most \(h\le\lambda/4\), the principal distance at the off-center tooth \(j\) is at least \(\lambda j-h\). Its first 100 arguments stay below \(100\lambda+h<10^4\). These constants thus bound the corresponding whole off-center derivative/magnitude row whenever \(c\ge h/\lambda\). At the center itself the one-sided remainder has already been omitted.

Charge an unordered pair to its endpoint of larger absolute displacement (deterministically at ties), so its gap increment is at most \(h=2|x_a|\). If \(h\le3\), upper bound the row's Taylor remainder by \(R_2(3/\lambda_0)h^2/2<45h^2\). The same small regime admits the linear bound \([R_1(3/\lambda_0)+R_1(0)]h<120h\), by integrating the first derivative and adding the initial derivative row. For \(3\le h\le\lambda/4\) use endpoint magnitudes and the initial derivative, giving \([(R_0(1/4)+R_0(0))/3+R_1(0)]h<120h\). All these bounds apply to sums of upper bounds for individual charged pairs, which may follow different displacements; they do not assume a common row shift.

It remains to control arbitrary large \(h\ge\lambda/4\). Off-center nearby bare distances at most \(h+\lambda\) have total mass at most \(2\rho h/\lambda+2\rho+B-8\). At each such endpoint the new kernel value is at most \(A_0\). For the distant new arguments, the very first recipient on either remaining ray is at principal distance greater than \(\lambda\) even after displacement. The subsequent distance is at least \(k\lambda\) for relative index \(k\). Hence their *total* positive contribution is at most \(F=\widetilde B_0^{\mathrm{glob}}(4\rho+2B)/\lambda_0^2\), by the two arbitrary-ray-suffix discrepancy bounds and \(\sum k^{-2}<2\). Subtracting the old kernel on all off-center teeth costs no more than \(R_0(0)\), while adding the initial derivative costs at most \(hR_1(0)\). This gives the large linear coefficient
\[
 \frac{A_0}{\lambda_0}[2\rho+4(2\rho+B-8)]
       +\frac4{\lambda_0}(F+R_0(0))+R_1(0)<120.
\]
If the near interval covers the circle, use the whole mass less the center; its affine upper bound still holds and the far sum is empty. Thus the signed upper row remainder is bounded in all displacement regimes by \(\phi(h)=\min(45h^2,120h)\), because the crossover \(120/45<3\). This already includes all bare multiplicities. The common function is 240-Lipschitz on \([0,\infty)\) and bounded by \(45h^2\). Consequently
\[
 \phi(2|u_a+v_a|)\le480|u_a|+180v_a^2.
\]
Restoring both ordered orientations and the exact \(N^{-1}\) raw normalization yields the complete one-sided Taylor remainder upper
\[
 \mathcal R\le8(120u+45v_2).
\]
In particular no extra multiplicity factor should be added. This is only an upper, not a bound for \(|\mathcal R|\); the equal-center sign was essential.

## Separate the dynamic and static linear transport costs

The real derivative identity gives the dynamic linear contribution exactly as \(2N^{-1}\sum_a u_a\sum_b K_N'(N(\bar\theta_a-\bar\theta_b))\). Its absolute bound is \(2R_1(0)u\), because the equal-center derivative vanishes. (Both signs of the matched u's are allowed.) This is much smaller than paying the maximum dynamic shift separately at every Fourier clock. For the static term use exactly the earlier primitive-Weyl cancellation, which controls the normalized weighted phase coefficient of \(v_a\) by \(Y+1.151N\tau\mathbf1_{5\nmid m}\), with \(Y=(N/T)Y_s\) as in the raw proof. Therefore the total linear upper is
\[
 |\mathcal L|\le2[R_1(0)u+S Y+1.151N\tau S_{\not5}],
\quad S=\sum_m(m/N)w(m/N)|B_m|,
\quad S_{\not5}=\sum_{5\nmid m}(m/N)w(m/N)|B_m|.
\]
The exact all-layer bare sums \(S,S_{\not5},V_B\) use the same disjoint valuation arithmetic as the earlier complete raw comparison. Adding the new upper linear and remainder to \(V_B\) proves the displayed finite upper bounds. The rational Faulhaber implementation and independent Arb-gauge/Newton implementation agree byte-for-byte on every displayed endpoint and every row guard; normal and optimized runs also agree. The [sealed verification package](../../record/audits/editorial_review_cycle39_20261229/native_raw_upper/README.md) rehashes the antecedent seals, checks exact atom-smooth convolution and variation on finite sample controls, checks inclusive symmetric occupancy and arbitrary suffixes, and checks strict altered-pin/altered-gauge negatives. No new Lean formalization is claimed. The earlier TRACE1013 and TRACE1017 lower bounds require no change.
