# Sharp fixed-width Abel floor, exact Blaschke deficit, and microscopic clock rigidity

**Claim:** BGS-TRACE-1138.

**Scope.** The inequality and rigidity below apply to every deterministic unitary spectrum (with multiplicities), including the exact native \(U_N\). They give a new fixed-radial-width lower bound on the signed distinct-geometric-orbit subtotal after subtracting the native classical diagonal. The finite void bridge uses an independently audited **actual** native void at \(N=41^{33}\). They do not prove that the native spectra approach the floor, are uniformly above it along the tower, satisfy CUE/Sine2, or have a specific canonical tent value.  Searches of the staged fixed-map proofs found no previous sharp Poisson regular-grid bound with this exact defect, or a stability statement at the unfolded scale; no priority claim is made.

## 1. Exact Hardy-space deficit at fixed radial width

Let the physical eigenvalues be \(\lambda_j=e^{i\theta_j}\), \(q_m=N^{-1}\sum_j\lambda_j^m\), \(a>0\), \(r=e^{-a/N}\), \(R=r^N=e^{-a}\), and
\[
 A_N(a)=\sum_{m\ge1} r^{2m}|q_m|^2,\qquad
 f(z)=\frac1N\sum_{j=1}^N(1-r\lambda_j z)^{-1}
      =1+\sum_{m\ge1} r^m q_m z^m .
\]
Take the degree-\(N\) Blaschke product \(B(z)=\prod_j(z-r\overline{\lambda_j})/(1-r\lambda_j z)\), including repetitions, so \(|B(0)|=R\). Each kernel at \(r\overline{\lambda_j}\) belongs to the model space \(K_B=H^2\ominus B H^2\), because \(B\) vanishes there. Thus \(f\in K_B\). The evaluation kernel \(k_0^B=1-\overline{B(0)}B\) has squared \(H^2\) norm \(1-R^2\) and \(\langle f,k_0^B\rangle=f(0)=1\) (use the inner product linear in the first factor). Orthogonal projection onto its span therefore gives exactly
\[
 \Delta_N(a):=A_N(a)-\frac{R^2}{1-R^2}
 =\left\|f-\frac{1-\overline{B(0)}B}{1-R^2}\right\|_{H^2}^2\ge0 .
\tag{1}
\]
Equally spaced spectra, with arbitrary global rotation, give equality since their trace sequence is supported on multiples of \(N\). Conversely, the phase calculation below with zero error yields a Poisson-smoothed lattice exactly, and Fourier coefficients \(q_m\) are uniquely recovered by dividing each nonzero radial multiplier, giving the same equally spaced spectrum. The floor is \(1/(e^{2a}-1)\) for every \(N\); it is strictly below the CUE limiting Abel mean \((1-e^{-2a})/(4a^2)\), since \((1-e^{-2a})^2 e^{2a}=(e^a-e^{-a})^2>4a^2\).

For the native W6 exact full sector, the independently established same-geometric-orbit subtotal at time \(m\) is \(m+O(m\theta^m)+O(m^2N^{-2}e^{Cm/N^2}+N^{-1}m^3b^m)\). Multiplying by \(N^{-2}r^{2m}\) and summing yields \(1/(4a^2)+o(1)\) at each fixed \(a\); all summed errors vanish and the leading geometric derivative is exact. Consequently the **full signed distinct-geometric-orbit Abel subtotal** equals
\[
 \frac1{e^{2a}-1}-\frac1{4a^2}+\Delta_N(a)+o(1),
\tag{2}
\]
and (1) gives a nontrivial improved lower bound over merely \(A_N\ge0\). The completely analogous conclusion holds for the TRACE-765 corrected or primitive-only orbit model using its own diagonal and the established fixed-\(a\) \(L^1\) and relative Poisson comparison: \(|F_B-F_U|\le C_a F_U/N\), \(F_U\ge0\) with mean one, the fixed-\(a\) arc cap gives \(\sup F_U=O_a(N/\log N)\), and the analytic orbit remainder is uniformly \(o(1)\). Thus the Abel square difference is \(o(1)\), even with no square UI. For a finite physical \(N\), retain the exact W6 diagonal rather than the \(o(1)\) approximation in (2). The bound does not imply a positive lower bound for a compact canonical band; a regular \(N\)-gon can have its entire trace power outside such a band.

## 2. Coupled phase clock in unfolded space

Use \(x=N\theta/(2\pi)\), so the random origin is uniform modulo \(N\), and define the positive unfolded Poisson density \(p_N(x)=2\Re f(e^{2\pi ix/N})-1\). With the above convention, its centers are the **reflected** unfolded eigenphases \(-N\theta_j/(2\pi)\). Reflection does not change the random-origin void law or the conclusion of convergence to a uniformly shifted lattice. One may equivalently use \(f(\overline z)\) and reflect all spatial variables.

Let \(e^{i\psi(x)}=\overline{B(0)}B(e^{2\pi ix/N})/R\) with a real smooth lift; its winding over the circle of circumference \(N\) is \(N\). The derivative of the individual Blaschke phase is the ordinary radius-\(r\) Poisson kernel, so
\[
 \psi'(x)=2\pi p_N(x).
\]
Put \(E(x)=(1-R^2)f(e^{2\pi ix/N})-1+R e^{i\psi(x)}\) and \(\epsilon(x)=\Re E(x)\). Parseval and (1) give \(\|\epsilon\|_{L^2(dx/N)}\le (1-R^2)s\), where \(s=\sqrt{\Delta_N(a)}\). Taking real parts,
\[
 p_N(x)=\frac{1+R^2-2R\cos\psi(x)+2\epsilon(x)}{1-R^2}.
\tag{3}
\]
Use the Möbius map \(z\mapsto(z-R)/(1-Rz)\) and write its phase on \(e^{i\psi(x)}\) as \(\phi(x)\) with a real smooth lift. Its derivative in \(\psi\) is \((1-R^2)/(1+R^2-2R\cos\psi)\), hence
\[
 \phi'(x)=2\pi+\frac{4\pi\epsilon(x)}{1+R^2-2R\cos\psi(x)} .
\tag{4}
\]
The inverse Möbius map has angle derivative
\(g(t)=(1-R^2)/(1+R^2+2R\cos t)\), the radius-\((-R)\) Poisson kernel. Put \(p_*=(1+R)/(1-R)\), \(L_a=2R/(1-R)^2\). It follows from (3) that \(p_N=g(\phi)+2\epsilon/(1-R^2)\); \(0<g\le p_*\). A bound on its phase derivative is \(\|g'\|_\infty\le L_a\): equivalently differentiate \(g(\phi)=(1+R^2-2R\cos\psi)/(1-R^2)\) using \(|d\psi/d\phi|\le p_*\).

At each common random origin \(x\), couple to the shifted clock whose smoothed density at relative position \(u\) is
\[
 p_x^{\rm clk}(u)=g(\phi(x)+2\pi u).
\]
It is the exact Cauchy-smoothed unit lattice, phase \(\phi(x)/(2\pi)\) plus a half-period. By periodic stationarity, (4) gives
\(\mathbb E_x|\phi(x+u)-\phi(x)-2\pi u|\le 4\pi p_*|u|s\).
Combining this with \(\|g'\|\) and the trivial \(2p_*\) cap on its difference proves
\[
 \mathbb E_x|p_N(x+u)-p_x^{\rm clk}(u)|
 \le2s+\min\{4\pi p_*L_a |u|s,\,2p_*\}
 \le2s+C_a |u|^{1/2}s^{1/2},
 \qquad C_a=\sqrt{8\pi p_*^2 L_a}.
\tag{5}
\]
These estimates use real lifts even across the circular seam; (4) is periodic and lift increments are well defined.

The clock phase mod 1 is close to uniform even in total variation. The lift \(\phi\) is strictly increasing with winding \(N\) on the unfolded circle; for any bounded \(2\pi\)-periodic test \(h\) with \(|h|\le1\), the exact change of variable gives \((2\pi N)^{-1}\int_0^N h(\phi(x))\phi'(x)\,dx=(2\pi)^{-1}\int_0^{2\pi}h(u)\,du\). The difference from the average against \(dx/N\) is at most \(\mathbb E_x|\phi'(x)/(2\pi)-1|\le2p_*s\) by (4). No eigenphase spacing input is used.

## 3. From near-minimum Abel energy to the true microscopic clock law

The measure \(\Xi_{N,x}\) obtained from the reflected spectrum at origin \(x\) and periodized with period \(N\) has exact stationary intensity one. Let
\[
 K_a(v)=\frac{a/(2\pi)}{\pi((a/(2\pi))^2+v^2)} .
\]
Using Fourier convention \(\widehat K_a(\xi)=e^{-a|\xi|}\), its periodization over \(N\mathbb Z\) is \(N^{-1}\) times the radius-\(r\) Poisson kernel in angle \(2\pi v/N\), by exact Fourier coefficients. Thus \(p_N(x+u)=(K_a*\Xi_{N,x})(u)\), exactly. The same relation for the unit lattice \(\Xi^{\rm clk}_x\) with the coupled phase gives \(p_x^{\rm clk}\).

Here is a direct deconvolution proof not requiring microscopic moments. For \(h\) continuous and compactly supported, choose a nonnegative Schwartz approximate identity \(\eta_\varepsilon\) with Fourier support in \([-C/\varepsilon,C/\varepsilon]\) and integral one (take the square of a real Schwartz function with compact smooth Fourier transform and scale). Let \(h_\varepsilon=h*\eta_\varepsilon\). Then \(h_\varepsilon=K_a*g_{\varepsilon,a}\), where the Fourier transform of \(g_{\varepsilon,a}\) is \(e^{a|\xi|}\widehat h(\xi)\widehat\eta_\varepsilon(\xi)\). This compactly supported function is continuous, piecewise smooth at zero, and smooth away from it. Its derivative jump at zero and integrable piecewise second derivative show \(g_{\varepsilon,a}(v)=O_{\varepsilon,a,h}((1+|v|)^{-2})\) by integration by parts; in particular \(g_{\varepsilon,a}\in L^1\). Fubini against either locally finite measure is legitimate with probability one: for the actual process this follows by intensity one and \(\int |g_{\varepsilon,a}|<\infty\); a shifted lattice has Poisson density bounded by \(p_*\). If \(\Delta_N(a)\to0\), (5) with its *truncated* first bound and dominated convergence prove
\[
 \mathbb E_x\left|\int h_\varepsilon\,d\Xi_{N,x}
                          -\int h_\varepsilon\,d\Xi^{\rm clk}_x\right|\to0
 \quad\text{for each fixed }\varepsilon>0.
\]
Letting \(\varepsilon\downarrow0\) after \(N\to\infty\) recovers \(h\). On the native side the error is bounded exactly by \(\|h-h_\varepsilon\|_{L^1(\mathbb R)}\). On the clock side \(\sup_\vartheta \sum_{k\in\mathbb Z}|h(k+\vartheta)-h_\varepsilon(k+\vartheta)|\to0\), by uniform approximation on a fixed enlarged compact support and uniform summable Schwartz tails outside. Finally the phase coupling following (5) tends to a uniform translate. Bounded expected masses on compact sets give tightness of the point processes by Markov and the standard vague compactness criterion for positive measures. The test-function argument identifies every subsequential limit. Thus at any fixed \(a>0\), \(\Delta_N(a)\to0\) forces the **true unfolded weak point-process law** to converge to the uniform random translate of the unit lattice. In particular its interval counts converge in law, since this limiting lattice has no atom at any fixed endpoint almost surely. This does not claim high moments or a converse based solely on weak local convergence.

Equivalently, one can see injectivity without the above approximation: any limiting stationary process has intensity at most one by Fatou, and has \(\int(1+v^2)^{-1}d\Xi(v)<\infty\) almost surely by its finite expected mass, and this weighted-tail expectation is uniformly \(O(1/M)\) outside \([-M,M]\) before the limit (Fatou gives the analogous upper integrability in the limit). For a possible signed difference from the coupled clock, integrate its zero Cauchy convolution against Schwartz functions whose Fourier transforms are smooth, compactly supported and away from zero, dividing by the smooth nonzero \(e^{-a|\xi|}\) on their supports. Fubini follows because \(K_a*|g|(v)=O((1+v^2)^{-1})\) for such Schwartz \(g\). Then the tempered distribution of the difference has Fourier support at zero, hence is a polynomial density; the weighted integrability confines it to a constant and convolution with the probability kernel forces this constant to be zero. There is no deconvolution discontinuity hidden behind moving far tails.

## 4. A quantitative void bound, including one actual native finite excess

For an interval \([0,L]\), let \(H_N(L)\) denote the void probability of the true unfolded process at uniform origin. This is the original unreflected void as well. The two-radius kernel is the positive probability kernel
\[
 J_a(v)=2K_a(v)-K_{2a}(v)
 =\frac{6b^3}{\pi(v^2+b^2)(v^2+4b^2)},\qquad b=a/(2\pi).
\]
It has first absolute moment \(a\log4/\pi^2\) by a single partial-fraction integral. Replacing the exact interval count \(C_L\) by its \(J_a\)-smoothed count costs at most \(2a\log4/\pi^2\) in \(L^1(dx/N)\): a translation by \(v\) has indicator symmetric-difference length at most \(2|v|\), and stationarity intensity is one. The semigroup identity \(K_{2a}=K_a*K_a\) shows that the \(J_a\)-smoothed density is \(2p_N-K_a*p_N\), and analogously for a clock with its shift held fixed at the comparison origin \(x\).

From (5), using \(\int |v|^{1/2}K_a(v)dv=\sqrt{a/\pi}\) (the real Cauchy half moment) and \(\sqrt{|u-v|}\le\sqrt{|u|}+\sqrt{|v|}\), integrating over \([0,L]\) yields
\[
 \mathbb E_x |C_{L,J}^{\rm true}(x)- C_{L,J}^{\rm clk}(x)|
 \le6L\sqrt{\Delta_N(a)}
     +C_a(2L^{3/2}+L\sqrt{a/\pi})\,\Delta_N(a)^{1/4}.
\tag{6}
\]
For each phase, the clock's \(J_a\)-smoothed density is nonnegative, period 1 and mean 1, so its count on length \(L\) is at least \(\lfloor L\rfloor\) pointwise. On the true void event \(C_L=0\). Therefore the two errors just bounded give the finite exact bridge
\[
 \boxed{
 \lfloor L\rfloor H_N(L)\le \frac{2a\log4}{\pi^2}
       +6L\sqrt{\Delta_N(a)}
       + C_a(2L^{3/2}+L\sqrt{a/\pi})\,\Delta_N(a)^{1/4}.
 }
\tag{7}
\]
This bridge is deterministic, finite \(N\), independent of multiplicities and minimum spacing.

In the actual checked case \(N=41^{33}\), the separately audited native \(H_N(6.5)>0.030028\) yields \(\Delta_N(0.01)>10^{-30}\). Indeed \(p_*<202\), \(L_a<20203\), \(C_a<150000\) by \(1-e^{-.01}>.00995\); \(2(6.5)^{3/2}+6.5\sqrt{.01/\pi}<34\); \(2(.01)\log4/\pi^2<.003\). If \(\Delta\le10^{-30}\), the right side is at most \(.003+39\cdot10^{-15}+(5.1\cdot10^6)10^{-7.5}<.165\), whereas the left is larger than \(6\cdot.030028>.18\). This only states strict excess over the lattice floor, not over the CUE value, and is a single finite pin. If any future asymptotic native estimate gives \(\limsup_N H_N(L)>0\) for any \(L>1\), one can fix a small enough \(a>0\) and deduce a strict Abel excess along that subsequence with the same explicit polynomial inequality. Such an asymptotic void input is not currently established.

## 5. Precision of the remaining obstruction

Pressure-zero action dephasing removes classical equal-orbit mismatches but does not estimate the Hardy deficit \(E\) of the physical zeros. Analytic primitive determinants encode the same nearby zeros and preserve the fixed-\(a\) Abel energy up to \(o(1)\); their zero-free factors cannot force a nonvanishing defect. Existing short traces and entropy constraints concern coarse angular frequencies or eigenvectors and don't supply a nonclock microscopic event at diverging dimensions. The regular lattice itself reaches (1), has all short scalar traces zero and exactly uniform macroscopic angular distribution. This demonstrates the concrete weakness of the short scalar information, not a counterexample to the native map. The estimate (2) is a genuine fixed-width lower bound and (7) isolates a testable actual improvement; neither determines the \(O(1)\) distinct subtotal or the compact canonical \(V_N\).

## 6. Direct finite canonical upper bound by the Abel deficit

This step does not use a count limit or uniform integrability. From (4), now in \(L^2(dx/N)\), Minkowski and stationarity give
\[
 \|\phi(x+1)-\phi(x)-2\pi\|_2
 \le \frac{4\pi}{(1-R)^2}\|\epsilon\|_2
 \le4\pi p_*\sqrt{\Delta_N(a)}.
\]
Use \(p_N=g(\phi)+2\epsilon/(1-R^2)\), \(2\pi\)-periodicity of \(g\), and its Lipschitz bound in §2 to get
\[
 \|p_N(x+1)-p_N(x)\|_2
 \le (4+4\pi p_* L_a)\sqrt{\Delta_N(a)}.
\]
Exact unfolded Parseval gives the general finite off-integer estimate
\[
 \sum_{m\in\mathbb Z\setminus\{0\}}e^{-2a|m|/N}
   |q_{|m|}|^2|e^{2\pi i m/N}-1|^2
 \le (4+4\pi p_* L_a)^2 \Delta_N(a).
\tag{8}
\]
For the actual canonical weight \(w\) supported in \([5/4,7/4]\), \(0\le w\le16\), write \(V_N=\sum_{m\ge1}w(m/N)|q_m|^2\) in its usual \(N^{-2}\) normalization for unnormalized traces. On this interval \(|e^{2\pi it}-1|^2\ge2\) and \(e^{-2at}\ge e^{-7a/2}\). Counting both signs in (8), its left side is at least \(4e^{-7a/2}\sum_{m:m/N\in[5/4,7/4]}|q_m|^2\ge\tfrac14 e^{-7a/2}V_N\). Therefore
\[
 \boxed{V_N\le 4e^{7a/2}(4+4\pi p_* L_a)^2\Delta_N(a).}
\tag{9}
\]
Thus any actual lower bound on the full \(V_N\) transfers to a quantitative strict Abel excess; conversely a sequence saturating the Abel floor at a single fixed width has \(V_N\to0\), not the CUE benchmark. This is a finite direct bridge, not an actual upper or lower numerical estimate on \(\Delta_N(a)\) along the full tower. A selected positive orbit subtotal cannot be plugged in as a lower bound for \(V_N\).


## 7. A sharper integrated phase-increment void bound

### 1. Interval integration before taking estimates

Write \(\Psi(t)\) for the real inverse Möbius phase lift, with \(\Psi(\phi(x))=\psi(x)\) after aligning lifts. Then \(\Psi(t)=t+h(t)\), with \(h\) periodic, \(\|h\|_\infty\le\pi\) (use \(h(t)=-2\arg(1+Re^{it})\)), and \(\|h'\|_\infty\le p_*-1\), since \(\Psi'=g\) lies in \([1/p_*,p_*]\). Fourier coefficients of the periodic Poisson density \(g\) give its exact mean-square derivative correction:
\[
 (2\pi)^{-1}\int_0^{2\pi}|h'(t)|^2\,dt=2R^2/(1-R^2).
\]
The two phase ODEs give \(p_N(x+u)= (2\pi)^{-1}\psi'(x+u)\) and \(p_x^{\rm clk}(u)=(2\pi)^{-1}\partial_u\Psi(\phi(x)+2\pi u)\). Also \(\|\phi'-2\pi\|_{L^2(dx/N)}\le4\pi p_*s\) by (4) and \(\|\epsilon\|_2\le(1-R^2)s\), so any lift increment of length \(u\) has centered \(L^2\) error at most \(4\pi p_*|u|s\).

For \(0\le t\le1\) consider the strictly increasing lift \(w_t(x)=(1-t)(\phi(x)+2\pi u)+t\phi(x+u)\). It has winding N and \(\mathbb E|w_t'/(2\pi)-1|\le2p_*s\). The exact associated change of variables, as for \(\phi\), shows
\[
 \mathbb E|h'(w_t)|^2
 \le 2R^2/(1-R^2)+2p_*s(p_*-1)^2 .
\]
Integrate \(h'\) between the two phases, apply Cauchy in the root for each t, and divide by \(2\pi\). This gives a bound of \(\min(Bs|u|,1)\) for the normalized expected absolute \(h\)-difference, where
\[
 B=2p_*\sqrt{2R^2/(1-R^2)+2p_*s(p_*-1)^2}.
\]
The cap 1 follows separately from \(\|h\|_\infty\le\pi\). Set
\[
 I_v(x)=\int_v^{v+L}\bigl[p_N(x+u)-p_x^{\rm clk}(u)\bigr]\,du .
\]
For \(I_v\), the difference of the linear components of \(\Psi\) is a single centered lift increment of length \(L\), not two errors proportional to \(|v|\). The nonlinear components use the two endpoint estimates just proved. Thus
\[
 \mathbb E|I_v|\le2p_*Ls+\min(Bs|v|,1)+\min(Bs|v+L|,1).
\tag{A}
\]

### 2. Integrate the Cauchy tail exactly

For each root \(x\), keep its comparison clock phase fixed during the convolution. The difference of the \(J_a=2K_a-K_{2a}\) interval counts is \(2 I_0-\int K_a(v)I_v\,dv\), by the semigroup and symmetry of \(K_a\). Equation (A), plus subadditivity of \(t\mapsto\min(t,1)\), gives
\[
 \mathbb E |C^{\rm true}_{L,J_a}-C^{\rm clk}_{L,J_a}|
 \le(6p_*+3B)Ls+2\mathcal I(bBs),
 \qquad
 \mathcal I(t)=\frac{t}{\pi}\log(1+t^{-2})+\frac{2}{\pi}\arctan t.
\tag{B}
\]
Indeed \(\mathcal I(bBs)=\int K_a(v)\min(Bs|v|,1)dv\); split at \(1/(Bs)\) and integrate each elementary Cauchy term. Set \(\mathcal I(0)=0\). Its derivative is \(\pi^{-1}\log(1+t^{-2})>0\). Multiplying the void probability by the exact pointwise lower \(\lfloor L\rfloor\) for the smoothed clock count gives
\[
 \boxed{\lfloor L\rfloor H_N(L)
 \le 2a\log4/\pi^2 +(6p_*+3B)Ls+2\mathcal I(bBs).}
\tag{C}
\]
The first term is the same exact \(L^1\) sharp-to-\(J_a\) error as in the main Blaschke note. For fixed \(a,L\), the new residual is \(O_{a,L}(s\log(2/s))\); it is an improvement of the previous \(O_{a,L}(s^{1/2})\), not control of unsmoothed collision moments.

### 3. Literal n33 finite evaluation

At \(a=1/100,L=13/2\), assume \(s\le(18/10)10^{-6}\). Since \(e^{-.01}<1-.01+.01^2/2\), \(p_*<202\). The exact uniform-circle term \(2/(e^{.02}-1)\) is <100. Hence \(B<4610\), \(b<1/600\), and \(bBs<1/70000\). By monotonicity of \(\mathcal I\), \(\pi>3,\arctan t\le t\), and \(\log(1+70000^2)<23\) because \(e>8/3\), \(2\mathcal I(bBs)<(2/3)(23+2)/70000\). The first term in (C) is <.003: use \(\pi>3.14,\log4<1.4\), the latter from the degree-five positive series lower bound for \(e^{1.4}\). The finite native void from the separately audited [TRACE-1131 finite actual void proof](actual_n33_long_void_and_strong_green.md) satisfies \(H_{41^{33}}(6.5)>.030028\). The following short fully rational verification checks the explicit margins (all failure conditions also active under Python -OO).

The exact constants are checked by [the rational replay](../../computations/verification/verify_blaschke_sharp_void.py).

This proves \(\Delta_{41^{33}}(.01)>3.24\cdot10^{-12}\), a strict excess over the lattice floor, not over CUE, and not an infinite sequence. Interpretation and analytic classical diagonal subtraction remain as in the main Blaschke note.


## 8. A strict lower-order native excess along the tower

The first Hardy defect coefficient gives a small unconditional native-specific excess. Indeed,
\[
 [z^1]B(z)/B(0)=N(r-r^{-1})q_1,\qquad
 [z^1]E=r[1-R^2-R^2N(r^{-2}-1)]q_1.
\]
Use the exact squared Hardy defect (1), and the maintained [protected fixed-point one-step trace bound](../spectral_research/proofs/research_round13_2026_10_21/orbit_correlations/protected_actions_and_one_step_trace.md), section 6.1, which proves \(\liminf_{N\to\infty,\ N\ {\rm odd}}|\operatorname{Tr}U_N|\ge 1+(12297\pi/250)\tau>1\) at the literal pin. For every fixed \(a>0\), \(N(r^{-2}-1)\to2a\), so
\[
 \liminf_n N^2\Delta_{41^n}(a)\ \ge\
 \left(\frac{1-(1+2a)e^{-2a}}{1-e^{-2a}}\right)^2>0 .
\]
This excludes exact saturation for sufficiently large native dimensions but is only a lower bound of order \(N^{-2}\); it provides no order-one gap or full spectral-law exclusion.
