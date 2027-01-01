# An explicit positive unmarked pair energy at one physical height distinguishes the arithmetic phases from Sine

Let O be the true same-height profile from 90e158a2. Here its single endpoint O(1) obtains an actual rigorous, strictly separated numerical calibration: on the nonzero shrinking 41-adic corridor the limiting mean is **at least** 0.1979674, whereas for unit Sine_2 in radian coordinates the mean is **at most** 0.1952319. The separation is >0.002735. For the unmodified literal coupling at every individual level 1<=n<=31 the same true finite statistic exceeds this infinite Sine-reference mean by **more than 0.00233**. We do not extrapolate the finite literal range, compare it to a finite Haar sample path, or claim that equality of this one scalar is sufficient for Sine.

## 1. Exact positive pair calculation and arithmetic upper bound for the deficit

At the midpoint between the two anchored offsets use u=x-1/2 for each original radian label (periodic extension in finite dimension). Put
\[
 k(u)=\frac1{(u^2+3/4)^2+1}
  =\frac1{[1+(u-1/2)^2][1+(u+1/2)^2]},\qquad
 b(u)=(u^2+3/4-i)^{-1}.
\]
This b is a local scalar kernel, not the normalized chart b_m of the companion paper. Let \(p(du)=k(u)X(du+1/2)/\int kX\) at every nonempty array. Then
\[
 \delta:=\frac15-O(1)=\frac45\frac{\operatorname{Var}_{p}(u)}
                            {(\mathbb E_p u^2+3/4)^2+1}
  =\frac45\frac{A}{|\sum_x b(x-1/2)|^2},\quad
 A=\sum_{i<j}(u_i-u_j)^2 k(u_i)k(u_j).                                           \tag{1}
\]
All sums count labels, including repetitions, and converge at finite intensity; the vacuum chart has delta zero. For the proof set U_x=1/(x-1-i), V_x=1/(x-i). Subtracted Cauchy differences give \(m(1+i)-\overline{m(i)}=2(1+2i)\sum U_x\bar V_x\), and the two positive imaginary parts equal the two squared norms multiplied by 2. Hence \(1-|b_m(1+i)|^2=4\|U\|^2\|V\|^2/[5|\langle U,V\rangle|^2]\). The squared two-vector wedge is \(A\) by the exact two-site determinant; \(U_x\bar V_x=b(u)\). Factoring one \(\sum k\) in the denominator yields the variance expression. This applies also to the literal periodic finite cotangent sums: there the real affine anchor cancels and all lifted real labels are retained.

Let a uniformly rooted lattice of site spacing L=2 pi D, D=41/5, have its true variable arithmetic multiplicities m_j>=8, with mean D at each cell (including the extra label at the exceptional finite tooth). The offset v of its nearest site relative to the midpoint is uniform in [-1/2,1/2] in lattice units and independent of the uniformly selected site index. This holds in every finite period and for the 41-adic limiting base. Write u_j=L(j+v). Since |u_j|>=|u_0|, the denominator in the first form of (1) is at least 1/k(u_0). Also \(\operatorname{Var}_p(u)\le\sum_j p_j(Lj)^2\) and \(\sum m_j k(u_j)\ge m_0 k(u_0)\). Therefore
\[
   \delta\le\frac4{5L^2}\sum_{j\ne0}\frac{m_j}{m_0}\frac{j^2}{(j+v)^4}.
\]
Expectations need no independence of different multiplicities: \(E(m_j/m_0)\le D/8=41/40\). Direct integration telescopes,
\[
 \sum_{j\ne0}\int_{-1/2}^{1/2}\frac{j^2\,dv}{(j+v)^4}
  =\tfrac23\sum_{j\ge1}j^2[(j-1/2)^{-3}-(j+1/2)^{-3}]
  =\tfrac43\sum_{j\ge1}(j-1/2)^{-2}=2\pi^2/3 .
\]
Thus on the actual bare finite array for all n, or its infinite weak arithmetic limit,
\[
                 E\delta\le (4/5)(41/40)/(6D^2)=0.0020325203252\ldots .          \tag{2}
\]
By weak bounded profile continuity this also bounds the limiting mean for the genuine nonzero varying-coupling arithmetic corridor, e.g. \(|\tau_N|N^{3/2}\sqrt{\log N}\to0\) by TRACE2278. For this conclusion the microscopic total ordering of distinct nearby perturbed levels is never deleted from the true prelimit trace.

## 2. Sine lower bound: exact numerator, controlled true denominator

Set \(\rho=(2\pi)^{-1}\). For the unit Sine process its true ordered two-point density in these coordinates is \(\rho^2[1-\mathrm{sinc}((u-v)/2)^2]\), sinc(s)=sin(s)/s. Since \((u-v)^2\mathrm{sinc}((u-v)/2)^2=2(1-\cos(u-v))\), the numerator in (1) has exact mean
\[
 EA=\rho^2\left[(\int k)(\int u^2 k)-(\int k)^2+|\hat k(1)|^2\right]
  =\frac1{100}+\frac{e^{-2}}{25}(\cos(1/2)+2\sin(1/2))^2
  =0.0282566675\ldots .
\]
Indeed \(\int k=2\pi/5\), \(\int u^2k=\pi/2\) by the two translated Cauchy denominators, and at s>=0 residues at the two upper poles give \(\hat k(s)=\frac{2\pi}{5}e^{-s}(\cos(s/2)+2\sin(s/2))\) with Fourier phase exp(isu). All first and second kernels are integrable.

Put \(M=\sum_x |b(x-1/2)|\). Its single-site supremum is 4/5 and \(\int |b|\le\int du/(u^2+3/4)=2\pi/\sqrt3\). In the sum for E[AM] the two previously selected sites cost at most 8/5 times EA. The other sites cost at most \(\rho\int |b|\) times EA, because the determinantal sine three-point density obeys \(\rho_3(x,y,z)\le\rho_2(x,y)\rho\): extend its positive-semidefinite two-site kernel Gram by one row/column and use the Schur-complement bound (by continuity also at degeneracies). Consequently \(E[AM]\le(8/5+1/\sqrt3)EA\). Weighted Jensen for the convex positive function 1/M² under density A/EA and \(|\sum b|\le M\) now give
\[
        E_{\rm Sine}\delta\ge \frac{4EA}{5(8/5+1/\sqrt3)^2}
                 =0.0047681985\ldots .                                           \tag{3}
\]
These are bounds in opposite directions, not an assignment of the lower bound as the sine expectation. The constants above can for example be rounded outwards by alternating Taylor series for sin and cos at 1/2, the positive series for exp(2) with a geometric remainder, and rational square-root bracketing.

## 3. Direct transfer to finite unmodified physical spectra, with honest ceiling

Suppose the mean circular matched displacement on the true radian-unfolded period is d. In the periodic Cauchy formula for the Herglotz trace, a label contributes \(N^{-1}\cot[(x-z)/(2N)]\). Its derivative at height one has integral over a full radian-unfolded period
\[
   \int_0^{2\pi N}\frac{du}{2N^2|\sin[(u+i)/(2N)]|^2}
                   =\frac{2\pi}{N\sinh(1/N)}\le2\pi.
\]
After averaging the common origin, matching the labels and integrating along their individual shorter arcs, the mean absolute difference of the physical and bare m(t+i) is thus <=d, at either t=0 or t=1. The positive imaginary part of the bare trace at every root is at least \(c_D=(8/D)\tanh(1/(2D))\): the eight regular base layers already give this periodic Poisson minimum, and every remaining term is positive. Write each b_m at the offset as numerator divided by denominator; the bare denominator has modulus >=2c_D. Subtract the ratios using the actual ratio times the *difference* of the denominators and use \(|b_m(1+i)|\le1/\sqrt5\) for both actual and bare. It follows
\[
  |E_{\rm phys}O(1)-E_{\rm bare}O(1)|
   \le \frac{(2/\sqrt5)(1+1/\sqrt5)}{c_D}\,d
         <21.787\,d.                                                              \tag{4}
\]
No uniform estimate on individual physical gaps or on the physical denominator from below is needed. The kept bare-to-true matching in native_missing_literal_complete_raw_prefix_and_true_diffusive_pressure.md §1 has \(T W_1<10^{-20}\) through n=24 and <6 times 10^-12 through n=29; native_multicut_fixed_angular_transport_through32.md gives <1.345 times 10^-9 at n=30 and <3.53 times 10^-7 at n=31. Here W_1 is on the physical circle in turns, T=N/D, so precisely d=2 pi D times the supplied T W_1 bound. Equations (2)--(4) give \(E_{\rm phys}O(1)-E_{\rm Sine}O(1)>0.00233\) on all those actual 31 levels. The published n=32 transport constant alone does not establish this bound by (4). These finite results and the true shrinking-coupling separation identify the positive excess that convergence to Sine at fixed strength would have to erase in this bounded observable; they are not an asymptotic fixed-coupling failure result.
