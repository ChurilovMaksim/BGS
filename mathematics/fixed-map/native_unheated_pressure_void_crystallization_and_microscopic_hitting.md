# Sharp original pressure-void rigidity and a two-scale test for the actual unheated microscopic spectrum

Fix the literal zero-character \(U_N\), \(N=41^n\), and its genuine eigenangle probability \(\mu=N^{-1}\sum_j\delta_{\alpha_j}\) (radians, multiplicities counted). Let \(F(z)=\int(1+ze^{-i\beta})/(1-ze^{-i\beta})\,d\mu(\beta)\), \(f=(F-1)/(F+1)\), \(q=\lfloor\log N/P\rfloor\) with the true half-pressure, \(k=q-\lceil2\log q/P\rceil\). All statements are for all sufficiently large native levels, without heat, parameter averages or new random matrices. A uniformly random observation angle is denoted by \(a\). Put \(A=\sum_{j<k}\operatorname{artanh}|\gamma_j|=O(q^{-2})\), the actual first \(k\) Schur parameters of \(f\) as in 20ea1617 §I. This bound and the angular discrepancy \(O(1/q)\) use TRACE632, not conjectural medium clocks.

**Sharp holes and their literal microscopic consequences.** For *every* gap \((a_0,b_0)\) between consecutive distinct original eigenangles, let
\[
 L=b_0-a_0,\qquad \eta=A+(2\pi-kL)_+ .
\]
Then \(kL\le2\pi+C A\). If \(\eta\le c\), uniformly at that specific gap edge the entire pressure-scale spectrum
\(\sigma_{a_0}=(k/N)\sum_{j,l}\delta_{\,k(\alpha_j-a_0+2\pi l)}\)
is close to the wave-number one comb \(\mathcal C_0=\sum_{\ell\in\mathbb Z}\delta_{2\pi\ell}\). For every fixed \(R\),
\[
 d_R(\sigma_{a_0},\mathcal C_0)\le C_R\eta^{1/4}\log(e/\eta)\le C'_R\eta^{1/5}.       \tag{1}
\]
Here \(d_R\) is the supremum of the integration error against tests supported on \([-R,R]\) with both supremum and Lipschitz constants at most one. At \(\eta=0\) interpret the error as zero. In particular any one sequence of true gaps with \(qL\to2\pi\) forces the *entire* neighboring pressure-scale tangent to be this specific comb, not merely a bound on the gap's length. At every such edge \(\gtrsim N/k\) actual eigenvalues lie in a tooth of width \(O(\eta^{1/5}/k)\). For fixed \(H>0\), let \(C_N(H)\) count all ordered distinct eigenvalue labels whose torus separation is \(\le H/N\). For any collection of \(m_0\) different gaps with common upper \(\eta\le\delta\le c\),
\[
 {C_N(H)\over N}\ \ge\ {m_0\over k}
 \bigl(c_H\min(N/k,\delta^{-1/5})-C_H\bigr),                                    \tag{2}
\]
where \(\delta^{-1/5}=+\infty\) at zero. In contrast, if the origin is sampled uniformly in \([a_0-1/k,a_0+1/k]\), its original window of angular radius \(H/N\) hits any particle with probability at most \(C_H(\eta^{1/10}+k/N)\). Thus near-extreme holes force actual microscopic crowding *and* local weak emptiness, with no passage from smoothed to unsmoothed counts by assumption.

**An unconditional two-scale inequality.** At any fixed pressure height \(s>0\) put \(r=\exp(-s/k)\), \(b=\tanh(\operatorname{artanh}(e^{-s})+A)\), and let
\[
 D_N(s)=\mathbb E_a\min(\Re F(r e^{ia}),1)-(2/\pi)\arccos b .
\]
Then \(D_N(s)\ge0\) and
\[
 \Pr_a\{\text{any original eigenangle lies in }[a-H/N,a+H/N]\}
   \ \le C_{s,H}\big(D_N(s)+A\big)^{1/10}+C_H k/N.                         \tag{3}
\]
A near-extremal *single original pressure statistic* therefore forces the complete unheated microscopic weak law to be vacuum. Conversely every nonvacuum unheated local weak limit forces a strict excess at each fixed \(s>0\) along that subsequence (take a nonzero compact hit probability, by an open bounded hit event). This is an averaged quantitative inverse bound, not a claim that the actual clamp saturates or is separated. A vacuum limit need not force saturation. At any positive angular height \(y\), even far below \(1/q\), the original density obeys the simultaneous all-test bound: its complex Herglotz law is subharmonically dominated by
\[
 {1+b_y e^{iX}\over1-b_y e^{iX}},\qquad
 b_y=\tanh(\operatorname{artanh}(e^{-ky})+A),\quad X\ \text{uniform}.
                                                                            \tag{4}
\]
In particular its real density dominates the Poisson clock in *concave* integrals, giving the explicit lower \(\mathbb E\min(\Re F(e^{-y+ia}),1)\ge(2/\pi)\arccos b_y\gtrsim\min(1,\sqrt{ky})\). The clock attains equality with exact vanishing prefix and \(A=0\); this is not an assertion that the native tower attains it.

## Native factorization through the boundary, and a single maximal gap

A finite positive atomic measure makes \(f\) a rational inner function: \(\Re F=0\) on the circle away from its genuine atomic poles, which become removable points of \(f\) with value one. It is a finite Blaschke product (divide its disk zeros and apply the maximum principle to the remaining function and inverse). All boundary preimages of 1 are precisely the distinct atoms, even with repeated eigenvalues. The finite Schur steps of 20ea1617 §I peel \(k\) times without reaching a unimodular constant too early, and \(h=f_k\) is still a finite Blaschke product or a unimodular constant. Each inverse step sends \(w=z f_{j+1}\) to \((\gamma_j+w)/(1+\bar\gamma_j w)\), differing from \(w\) by at most \(2|\gamma_j|/(1-|\gamma_j|)\) on the *closed* disk. Telescoping using \(|z|\le1\) yields
\[
 \|f-z^k h\|_{\overline{\mathbb D}}\le C A .                               \tag{5}
\]
This boundary assertion is stronger than an upper bound on the modulus inside. On the boundary both factors are unimodular, so their phase difference has a single continuous principal branch uniformly of absolute size \(C A\). A finite Blaschke product winds positively, its angular speed being the sum of the positive Poisson kernels of its zeros (differentiate each elementary factor). Across an actual successive-eigenangle gap the phase of \(f\) increases exactly \(2\pi\), not once for each repeated atom. Thus \(kL+\Delta\arg h=2\pi+O(A)\), proving the maximum-gap bound and \(0\le\Delta\arg h\le C\eta\).

For small \(\eta\), \(kL>\pi\). Some boundary point \(\xi\) of this gap has angular derivative \(|h'(\xi)|\le C k\eta\). Furthermore \(|h(\xi)-e^{-ika_0}|\le C\eta\) because the whole change of argument on the gap is small and (5) holds at \(a_0\). For a nonconstant inner product the boundary Schwarz inequality gives
\[
 |h(z)-h(\xi)|^2/(1-|h(z)|^2)\le |h'(\xi)|\,|z-\xi|^2/(1-|z|^2).
\]
Indeed apply the disk Schwarz inequality in the equivalent form comparing \(|1-\overline{h(w)}h(z)|^2/[(1-|h(w)|^2)(1-|h(z)|^2)]\) with its disk-argument counterpart, and send \(w\) radially to \(\xi\). The derivative ratio at a regular unimodular boundary point is \(|h'(\xi)|\). Since \(1-|h(z)|^2\le2|h(z)-h(\xi)|\), at \(z=\exp(ia_0+(ix-y)/k)\), \(|x|\le R,\ 0<y\le1\), it follows that \(|h(z)-h(\xi)|\le C_R\eta/y\). A constant \(h\) satisfies the conclusion directly. Combining with (5) shows
\[
 |f(z)-e^{ix-y}|\le C_R\eta/y .                                           \tag{6}
\]

## One pressure-height sample, harmonic comparison, and rigidity in mean

By 20ea1617 §I, \(|f(e^{-y+ia})|\le b_y\) for all \(a,y>0\), while \(f(0)=0\). For any continuous subharmonic test on the right half-plane apply its disk harmonic majorant to its composition with \(T_b(w)=(1+b w)/(1-b w)\) at \(g(z)=f(rz)/b\). The composed majorant is harmonic and has the same disk mean as at zero; this proves (4), reversing inequalities for superharmonic tests. The argument works with \(r=e^{-y}\), \(b=b_y<1\). For \(\Re T_b(e^{ix})=(1-b^2)/|1-be^{ix}|^2\), the excess above 1 is on \(|x|<\arccos b\). Its Poisson integral on that arc is \(1-(\arccos b)/\pi\), by the tangent half-angle primitive. Its clamped mean is consequently \(2\arccos b/\pi\). The hyperbolic addition formula gives \(1-b_y\asymp1-e^{-ky}\) uniformly at large \(N\), hence the square-root lower.

The clamp also sees quantitative interior loss. For \(w\) inside the disk its superharmonic excess over the harmonic extension of its boundary values equals the minimum of the two harmonic extensions of \((\Re T_b-1)_+\) and \((1-\Re T_b)_+\). Both have the same strictly positive mean \(m_b=1-2\arccos b/\pi\), and each is \(\ge m_b(1-|w|)/(1+|w|)\) by the minimum of the Poisson kernel. The formula extends continuously to the boundary. Since \(g(0)=0\), averaging at \(w=g(e^{ia})\) gives \(\mathbb E[1-|f(re^{ia})|/b]\le 2D_N(s)/m_b\). At the fixed \(s>0\), \(b=e^{-s}+O_s(A)\); (5) consequently gives
\[
  \mathbb E_a d_a\le C_s(D_N(s)+A),\qquad d_a=1-|h(r e^{ia})| .             \tag{7}
\]
For \(z_0=r e^{ia}\) define the phase \(e^{i\lambda}=e^{ika}h(z_0)/|h(z_0)|\), arbitrary if \(h(z_0)=0\). For \(z=\exp(ia+(ix-y)/k)\), \(|x|\le R,\ 0<y\le1\), its pseudohyperbolic distance \(p\) to \(z_0\) obeys \(1-p\ge c_{s,R}y\) by the exact disk identity \(1-p^2=(1-|z|^2)(1-|z_0|^2)/|1-\bar z_0z|^2\). Schwarz comparison after disk automorphisms therefore yields
\[
 |h(z)-h(z_0)|\le(1-|h(z_0)|^2)p/(1-p|h(z_0)|)\le C_{s,R}d_a/y .
\]
Now (6) holds with \(e^{i\lambda+ix-y}\) as reference and \(\eta\) replaced by \(A+d_a\). It is important not to assume this randomly fitted phase is independent of the origin.

## Removing the smoothing; exact unheated hitting and pairs

Denote \(\mathcal C_\lambda=\sum_\ell\delta_{2\pi\ell-\lambda}\). In either version of (6), the Cayley denominator for the comparison is at least \(1-e^{-y}\ge c y\); the true denominator is at least \(1-|f(z)|\ge e^{-2A}(1-e^{-y})\) by the all-height hyperbolic bound, even for tiny \(y\). The difference of the Herglotz transforms at this height is at most \(C_R\eta/y^3\) (or \(C_{s,R}(A+d_a)/y^3\)). This is an estimate on the actual Poisson smoothings of the two *line* measures: at all \(x\),
\[
 \Re F(\exp(ia+(ix-y)/k))=\int {2y\over y^2+(x-u)^2}\,\sigma_a(du);
\]
periodize the Cauchy kernel or compare its Fourier series, and similarly for the comb. In particular no approximate normalization or window-count continuity is presumed. Both measures have uniformly bounded mass on every line interval of length one; for the native measure this is the original arc discrepancy \(O(1/q)\), with \(k\asymp q\).

To remove smoothing in a compact Lipschitz test, normalize the line kernel to \(P_y(x)=y/[\pi(x^2+y^2)]\), so the real transforms above are \(2\pi P_y*\sigma\). Within \([-R-1,R+1]\) the smoothing test error is bounded by \(\int\min(2,|x|)P_y(x)dx\le C y\log(e/y)\). Outside, the convolution of the supported test is bounded by \(C_R y/[1+(|u|-R)^2]\), whose integral against either measure is \(O_R(y)\) by the unit-cell bound. On the compact observation square the error between the smoothed tests is \(O_R(\eta/y^3)\). Choosing \(y=\eta^{1/4}\) for small nonzero deficits proves (1), and the same assertion about \(\sigma_a,\mathcal C_\lambda\) with deficit \(A+d_a\); for deficits bounded below the unit-cell bound is enough. For zero deficit take \(y\downarrow0\).

Here are explicit count consequences of such a bounded-Lipschitz distance \(\zeta=d_3(\sigma_a,\mathcal C_\lambda)\). Choose \(0<w\le1\). The mass of \(\sigma_a\) in \([-2,2]\) at distance \(\ge w\) from all comb teeth is \(\le C\zeta/w\): test the minimum of 1 and distance divided by \(w\), times a compact Lipschitz cutoff equal to one on \([-2,2]\). A uniform additional offset \(X\) on \([-1,1]\) meets a tooth neighborhood of radius \(w+Hk/N\) with probability \(O(w+Hk/N)\). Each actual point off those tooth neighborhoods can prohibit at most length \(2Hk/N\) of offsets; there are at most \((N/k)C\zeta/w\) such labels in \([-2,2]\). Thus the true physical window at \(a+X/k\) is occupied with probability at most \(C_H(\sqrt\zeta+k/N)\), using \(w=\sqrt\zeta\) or taking its limit (trivial for \(\zeta>1\)). Take \(a=a_0\) for the asserted local emptiness. For an independent uniform \(a\), \(a+X/k\) is exactly uniform; (7), concavity of the tenth root and the relaxed fifth-root bound in (1) prove (3). No pointwise inference about a randomly chosen fitted phase or about individual particles was used.

Finally with an anchored comb tooth at zero, test \((1-|x|/w)_+\) to get \(\sigma_{a_0}([-w,w])\ge1-C\zeta/w\). Choosing \(w=C'\eta^{1/5}\) provides \(\ge N/(2k)\) true labels in that tooth. Partition it into at most \(1+2wN/(kH)\) cells of diameter \(H/N\); Cauchy--Schwarz gives at least the squared number of labels divided by the number of cells, minus the number of labels, as ordered distinct close pairs. That last number is \(\le C N/k\) by the unit-cell bound. For zero deficit take \(w\downarrow0\). Be sure to use the physical, not pressure-rescaled, diameter in this counting step. Distinct near-extreme gaps have their starting edges at torus distance \(\ge\pi/k\) for small common upper deficit, since each such gap itself has this length. Their small teeth are disjoint, so summing proves (2). All these are statements about the unchanged initial eigenvalues.

**Context and boundary.** The disk and finite-inner/Clark identities are classical; for the relation between the boundary preimages of a finite Blaschke product and its Clark measures see Chalendar, Gorkin, Partington and Ross, *Clark measures and a theorem of Ritt*, https://eprints.whiterose.ac.uk/id/eprint/116652/ . The needed elementary identities are proved above. The native pressure prefix and existence of sharp prefix comparators are from TRACE632; the small Schur-parameter sum and the precise height bound are from 20ea1617. New are the quantitative deterministic neighboring-tooth and true overlapping-count inverse estimates from one actual gap, and the original single-height clamp-to-microscopic-vacuum bound. These results neither prove an extremal actual gap nor identify the invariant microscopic density \(I\) or the literal fixed-coupling BGS limit.
