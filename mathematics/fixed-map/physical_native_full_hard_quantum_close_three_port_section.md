# The complete hard local three-port class is subextensive

**BGS-TRACE-774.** This concerns the original pinned map \(F=\Phi_\tau L\), \(\tau=10^{-80}\), odd dimensions and zero boundary character. Both the exact physical coherent/comb amplitudes and the [explicit corrected unmarked amplitudes](physical_native_corrected_prequantum_bridge.md) are covered. In contrast with the [smooth all-ratio umbrella](physical_native_canonical_three_port_all_quantum_close_ratios.md), the selection here is an actual hard pair set with weight one at eligible pairs. The estimate is **subextensive**, \(o(N)\) in the canonical band, not \(o(1)\). This result does not evaluate the full primitive complement, the form factor, or the CUE value.

## 1. Statement

Use the [free timing box and relinking rule](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md): two independent lengths \(d_1,d_2\in[7m/25,3m/10]\), \(d_3=m-d_1-d_2\), source and target orders \(A,B,C\) and \(A,C,B\), true periodic shadow, good primitive shores, and \(m\in[5N/4,7N/4]\). Sum over the band with \(N^{-2}w(m/N)\), \(w(x)=16(1-4|x-3/2|)_+^2\). The good-shore and primitivity exclusions have the negligible absolute costs of the free-timing argument. The timing anchor follows \(d_3\). The independent phase-chart anchor is the leftmost unstable port; select the cyclic order (leftmost, rightmost, middle) and include the transposes of those selected pairs.

In that chart write the two other ports as \(b=(u,s),\ c=(v,t)\), \(0<v<u\). The unstable span is \(U=u\), and the stable span is \(S=\max(|s|,|t|,|s-t|)\). For fixed \(\gamma\in(6/13,1/2)\), set \(\delta=N^{-\gamma}\). Let \(\mathcal H_\delta\) be the entire symmetric hard pair set for which the selected orientation admits \(U,S\le\delta\) at some lens date. There is no ratio cutoff or phase mask in this definition. The conclusions also hold if one includes either orientation's \(U,S\le\delta\) presentations before orienting the pair, as shown by a separate absolute collar estimate in §2. These are product-chart windows, not a result about arbitrary metric apertures.

With \(C_*=46117/4200000\), \(\lambda_a\) the exact instantaneous unstable expansion in the normalized chart, \(5<\lambda_a<6\), and \(W_N^{\rm abs}\) the weighted sum of complex moduli,
\[
\begin{split}
 \big|W_N(\mathcal H_\delta)\big|
   &=O\!\left(\delta^{-2}\log(2+N\delta^2)+N^4\delta^{13/2}\right)=o(N),\\
 W_N^{\rm abs}(\mathcal H_\delta)
   &\sim \tfrac92\,C_*\left[\int_{\mathbb T^2}(1-\lambda_a^{-2})\,da\right] N^3\delta^4 .
\end{split}                                                            \tag{1}
\]
The bounds also hold at fixed constant multiples of such scales, using the actual \(\delta\) in (1). At \(\delta=N^{-8/17}\) the leading powers in the signed upper bound balance, up to the logarithm: the bound is \(O(N^{16/17}\log N)\) and the absolute mass grows as \(N^{19/17}\). At the earlier scale of order \(N^{-.49}\) the same result is subextensive. The \(O(N/\log N)\) bound on the whole band does not improve the present selected class to an \(O(1)\) bound.

## 2. Exact once-counting by the last unstable date

The [exact axis normalization and lens slide rule](physical_native_canonical_comparable_relinking.md#3-exact-slide-multiplicity-on-physical-pairs) apply before any ratio restriction: on a synchronized local slide \(U_{j+1}=\lambda_j U_j,\ S_{j+1}=\lambda_j^{-1}S_j\). The good-source overlay recovers translations \(c_0,c_0+d_2,c_0+d_1+d_2\); the unique largest time gap pins the timing start and both lengths. Any two presentations of the rooted pair differ only by a common short slide. Both sets of forecasts follow the true target throughout that slide, so all three port comparisons remain small in local charts, including the seam endpoints. The physical descriptions form one fixed-radius lens interval, with the same true shadow by expansivity; the forward exit is through unstable span, the backward exit through stable span. The leftmost phase anchor and unstable order are invariant under these verified slides.

On this interval, \(U\) grows and \(S\) decreases. A hard pair has exactly one **last** \(U\le\delta\) presentation, which still has \(S\le\delta\) if any earlier presentation did. Conversely such a presentation witnesses the hard pair. Its exact section is
\[
   \frac{\delta}{\lambda_a}<u\le\delta,\qquad
   0<v<u,\qquad \max(|s|,|t|,|s-t|)\le\delta .                           \tag{2}
\]
The next step lies in the enlarged fixed lens, so the unstable-expansion test is exact. Equality \(u=\delta/\lambda_a\) goes to the next date, while \(u=\delta\) is included in the section. No pulse or averaging weight is used, and no multiplicity remains in this hard class.

The isolated true target brackets have the outgoing unstable labels and the incoming stable labels of their assigned source ports. Thus the target cyclic unstable order is reversed. To identify orientations with a polynomial margin, remove at first the raw total-span collar \(u\le\delta N^{-3}\) and the raw ratio collar \(\min(v,u-v)/u\le4N^{-3}\) among close presentations. At fixed center their unstable volumes are \(O(\delta^2N^{-6})\) and \(O(\delta^2N^{-3})\), respectively, with stable volume \(O(\delta^2)\). The positive relative Gibbs comparison on the three macroscopic marks, at polynomial precision finer than \(\delta N^{-6}\), carries these estimates to the actual sum: after the \(O(N^3)\) normalized outer count and the bounded comparison of paired absolute weight with the source weight, the discarded mass is \(O(N^3\delta^4(N^{-3}+N^{-6}))=o(1)\). This uses an upper bound over all presentations, not exact counting in either collar. The finite-to-isolated shadow errors are exponentially small, hence cannot flip the remaining unstable gaps. Distinct periodic ports on one local stable leaf would contradict eventual contraction on the period-\(m\) orbit. The leftmost anchor is therefore unique, and the opposite ordered pair cannot enter the selected orientation at a different cut: comparison with the obvious inverse forces a synchronized local slide, which preserves order. There are exactly three possible timing labels for the phase anchor, with the same spatial integral by cyclic permutation of the three independent marks. The transpose is a disjoint pair swap and conjugates the product.

For the alternative definition allowing either orientation before sorting, an ascending \(U,S\le\delta\) presentation has a descending inverse with \(U,S\le\delta'=\delta(1+C\delta^{1/2})\) after the same thin collars are removed. Indeed the old chart sees precisely the same spans on the isolated target brackets, which permute the two sets of labels; true target ports are exponentially close to them. Re-centering to the reversed leftmost port changes each axis label by a separated monotone map with derivative \(1+O(\delta^{1/2})\) on this \(O(\delta)\)-local patch. This follows from the uniform chart \(C^{1,1/2}\) bounds with axis-normalized frames and their \(1/2\)-Hölder dependence on the center. The descending hard classes at \(\delta\) and \(\delta'\) therefore sandwich the either-orientation set modulo the stated exceptions. At its own last \(U\le\delta'\) date a pair in the difference must have either \(\delta<U\le\delta'\) or \(\delta<S\le\delta'\); otherwise that date already witnesses membership at \(\delta\). A direct unstable/simplex or stable/hexagon collar has volume \(O(\delta^{9/2})\) in four port coordinates, and the same Gibbs and amplitude estimates give absolute difference \(O(N^3\delta^{9/2})\). This is an absolute estimate, not an ordering of signed sums.

## 3. Exact whole-hexagon Fourier integral

Use the [intrinsic three-seam identity](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md#3-exact-isolated-three-seam-phase-and-half-density). In (2) all coordinates are at most \(\delta\); the normalized density is \(1+O(\delta^{1/2})\) by its axes and Hölder regularity. Hence the exact isolated action and paired half-density have
\[
 J_1+J_2=(u-v)s+vt+O(\delta^{5/2}),\qquad A_1B_1=1+O(\delta^{1/2}).
\]
The physical phase is \(e[-N(J_1+J_2)]\), with \(e(x)=e^{2\pi ix}\); no alteration of the prequantum deck factors is made. Flat phase replacement is paid for in **absolute** band weight: at most \(O(N\delta^{5/2})\) pointwise on the port volume \(O(\delta^4)\), yielding \(O(N^4\delta^{13/2})\). This cost is adequate for (1) but not for a spectral \(O(1)\) conclusion.

Rescale the four port coordinates by \(\delta\), retain symbols \(u,v,s,t\) for the scaled coordinates, and put \(K=2\pi N\delta^2\), \(p=u-v,\ q=v,\ L=1/\lambda_a\in(1/6,1/5)\). The scaled integral is
\[
 I(L,K)=\int_L^1\int_0^u F_K(u-q,q)\,dq\,du,\qquad
 F_K(p,q)=\int_H e^{-iK(ps+qt)}\,ds\,dt,\quad
 H=\{|s|,|t|,|s-t|\le1\}.                                                \tag{3}
\]
For \(s\ge0\), \(0\le s\le1,\ s-1\le t\le1\). Integrate in \(t\), then \(s\), and add the conjugate by central symmetry. For \(p,q>0\), \(u=p+q\) this gives
\[
 F_K(p,q)=\frac{2}{K^2u}
     \left[\frac{\cos(Kp)-\cos(Ku)}q+
           \frac{\cos(Kq)-\cos(Ku)}p\right].                             \tag{4}
\]
At either axis take the continuous limit; for example
\[
 F_K(p,0)=2\left[\frac{\sin(Kp)}{Kp}+\frac{1-\cos(Kp)}{(Kp)^2}\right].
\]
Both formulas tend to area \(3\) as the frequency tends to zero. In (3) the two terms in (4) have the same \(q\)-integral by \(q\mapsto u-q\), with no edge truncation. Define \(A(x)=\int_0^x(\cos r-1)\,dr/r\), \(B(x)=\int_0^x\sin r\,dr/r\). Subtracting \(\cos(Ku)\) in the numerator first gives the exact nonsingular expression
\[
 \int_0^u F_K(u-q,q)\,dq
      =\frac{4}{K^2u}\big[\cos(Ku)A(Ku)+\sin(Ku)B(Ku)\big].               \tag{5}
\]
For \(x\ge1\), \(A(x)=-\log x+O(1)\), \(B(x)=O(1)\), and \(|A'(x)|+|B'(x)|=O(x^{-1})\) by elementary integration and the defining integrands. On \(u\in[1/6,1]\) the amplitudes \(A(Ku)/u,\ B(Ku)/u\) and their first \(u\)-derivatives are \(O(\log(2+K))\). One integration by parts in \(u\) bounds (3) uniformly by \(O(K^{-3}\log(2+K))\). No derivative of the center-dependent lower endpoint is needed. The unoscillating result is exactly \(3\int_L^1 u\,du=\tfrac32(1-\lambda_a^{-2})\).

## 4. Original physical band and optimized scale

At fixed timing/root proposal, the finite-to-isolated holonomy and half-density errors are exponentially small in \(m\), including the factor \(N\) multiplying the action error. The exact corrected feedback and the exact implicit first physical scalar jet give localized matched corrections \(O(\delta^{1/2}/N+N^{-2}\log N)\), as in [the intrinsic free-time transfer](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md#5-quantum-correction-uniform-gibbs-transfer-and-the-full-canonical-window). Since the target here is only subextensive, the old positive \(h\)-dependent source weight can be pointwise replaced by \(\Lambda_m^{-1}\) with \(O(1/N)\) relative error from [the exact primitive expansion, §1(3)–(4)](physical_primitive_diagonal_phase_modulus_joint_20261208.md). For explicit corrected amplitudes use the exact leading determinant with exponentially small ratio error. The potentially macroscopic scalar phase of one whole orbit is never replaced separately.

The relative cyclic Gibbs comparison for the three marked positions uses \(O(\log N)\)-length words. Here the geometric constraints are just piecewise linear stable/unstable faces, plus the moving lower threshold \(\lambda_a^{-1}\) uniformly Hölder in the center. Refining the words attains arbitrary fixed polynomial mark precision. The hard test can be sandwiched by a positive boundary halo of proportional product area, and the bounded phase test can be approximated uniformly on the same words. Thus hard boundaries do not incur unknown mass. The normalized mark measure after this comparison is physical area at each port. The thin collars estimated in §2 can be added back to (3) in absolute value, so the flat calculation indeed covers the entire stable hexagon and unstable simplex.

At each \(m\), the two anchor/root clocks and \((m/50+O(1))^2\) length choices give the free timing count \(m^2(m/50+O(1))^2\); the source sum is already over periodic roots. Summing \(m\) with \(N^{-2}w(m/N)\) gives \(O(N^3)\) times each spatial multiplier. The signed bound is consequently
\[
 O\!\left(N^3\delta^4K^{-3}\log(2+K)+N^4\delta^{13/2}
                      +N^3\delta^{9/2}\right)+o(1).
\]
Here the third term bounds the chart amplitude and alternative-orientation collars. It is smaller than the second because \(N\delta^2\to\infty\), as are the source tilt and localized coefficient errors. The first term equals \(O(\delta^{-2}\log(2+N\delta^2))\). Both leading powers are \(o(N)\) precisely in the indicated open range for this estimate, since \(2\gamma<1\) and \(4-13\gamma/2<1\). Equating the powers gives \(\gamma=8/17\), with upper power \(16/17\) up to the logarithm. This is optimization of the proved upper bound, not a claim that the signed quantity has that order.

For absolute mass, multiply the unoscillating volume of §3 by the three phase anchors and the same \(C_*\) as in the other free-time results, including the disjoint transpose and the moment \(\int x^4 w(x)\,dx=46117/3360\). This gives the \(\tfrac92 C_*\) coefficient in (1). Absolute error terms, including the either-orientation collar, are lower order than \(N^3\delta^4\). By the existing \(V_N=O(N/\log N)\) bound, the exterior of this class in the same unmarked canonical band is also subextensive. Subextensivity on either side still permits unknown bounded or divergent sublinear interference, so it does not resolve the fixed-map spectral law.

[Finite verification receipts](../../evidence/research/20261215_full_hard_quantum_close_three_port/README.md) distinguish the analytic statement from exact finite and numerical checks.
