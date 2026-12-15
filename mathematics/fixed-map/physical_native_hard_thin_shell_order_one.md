# An order-one signed thin shell of the actual hard three-port class

**BGS-TRACE-777.** Fix the literal pinned map \(\tau=10^{-80}\), odd dimensions and zero boundary character. Use the same free timing, good primitive shores and **descending orientation before transpose** as in the [actual hard three-port section](physical_native_full_hard_quantum_close_three_port_section.md). Do not replace these hard sets by their either-orientation versions: the available absolute bound on that replacement is too large for the present statement. Both the exact original unmarked coherent/comb amplitudes and the explicit corrected amplitudes are covered.

For fixed \(\alpha>0\), \(\theta_0\in\mathbb R\), put
\[
 j=\lfloor(\log N)^{1/4}\rfloor,\quad K=2\pi j^2+\theta_0,\quad
 R=\sqrt{K/(2\pi)},\quad \delta=R/\sqrt N,\quad
 \epsilon=\alpha/(N\log K),\quad \delta_+=\delta(1+\epsilon)
\]
for sufficiently large \(N\). With \(C_*=46117/4200000\) and the canonical squared-tent band,
\[
 W_N(\mathcal H_{\delta_+}\setminus\mathcal H_\delta)
      \ \longrightarrow\ -\frac{6C_*}{\pi^2}\alpha\cos\theta_0 .         \tag{1}
\]
The full different-primitive exterior at \(\delta_+\) **minus** the one at \(\delta\) has the opposite limit, by the exact nesting identity. This is a genuine order-one value for a shell of actual pairs, not for either whole exterior, the whole band \(V_N\), or CUE. For \(\alpha=1,\theta_0=0\) the magnitude is \(0.00667518432\ldots\); \(\theta_0=\pi\) gives the opposite sign.

## 1. Exact shell and the flat measure change

For a radius \(r\) let \(B_r\) be the actual last-date section at the leftmost phase port \(a\),
\[
 B_r=\{r/\lambda_a<u\le r,\ 0<v<u,\ S\le r\},
 \qquad S=\max(|s|,|t|,|s-t|).
\]
The physical overlay and identical hard last-exit rules for both apertures give exactly one presentation per oriented physical pair (see [the hard section, §2](physical_native_full_hard_quantum_close_three_port_section.md#2-exact-once-counting-by-the-last-unstable-date)). Common time translation \(T\) on the three local ports has the exact coordinate form
\[
 (a,u,v,s,t)\longmapsto(Fa,\lambda_a u,\lambda_a v,s/\lambda_a,t/\lambda_a).
                                                                         \tag{2}
\]
It preserves the descending order, the flat measure \(da\,du\,dv\,ds\,dt\) by Fubini and area preservation of \(F\), and the flat phase \((u-v)s+vt\). The source/target rooted pair and its timing lengths are unchanged when moving its presentation by this single common step. In particular (2) is not a switch to an unrelated target.

At the last \(\delta_+\)-date there are two cases. If \(u\le\delta\), this is already the last unstable date for \(\delta\), and eligibility for the smaller class is exactly \(S\le\delta\). If \(u>\delta\), its immediate predecessor in the same fixed lens has \(u_-<\delta\), since \(\delta_+/\delta<5\). It is the last unstable date for \(\delta\), so smaller membership is exactly \(\lambda_{F^{-1}a}S\le\delta\). Earlier dates cannot help, since stable span decreases forward. Thus the exact shell is the unweighted section in \(B_{\delta_+}\) with either
\[
 (u\le\delta,\ \delta<S\le\delta_+)
 \quad\text{or}\quad
 (\delta<u\le\delta_+,\ \lambda_{F^{-1}a}S>\delta).                        \tag{3}
\]
The first case is a stable collar, the second is in an unstable collar. Together they have positive product volume \(O(\epsilon\delta^4)\). A site at \(u=\delta\) is in the first case; stable equality at the smaller radius is membership, not shell. The original half-open rule at the lower wall still selects the later date when equality holds.

For the flat integral there is an exact geometric subtraction. A point of \(B_\delta\setminus B_{\delta_+}\) fails only the new lower unstable wall, so \(\delta<\lambda_a u\le\delta_+\). Its next date is in \(B_{\delta_+}\) and is the moved last date of the same pair; one more step would have \(u>\delta_+\). Conversely the part of \(B_{\delta_+}\) with \(u>\delta\) belonging to the smaller radius is exactly this image, by the predecessor test above. The section in (3) is therefore
\[
 B_{\delta_+}\setminus\big[(B_{\delta_+}\cap B_\delta)
                          \ \sqcup\ T(B_\delta\setminus B_{\delta_+})\big].
\]
The two subtracted terms are disjoint by their \(u\)-ranges. By (2), its flat phase integral is exactly the difference of the two flat hard integrals. This is a change of variables for the flat model, not an assertion that the physical errors of two separate full hard amplitudes cancel.

## 2. Transfer on the thin physical shell before subtraction

Perform all physical error estimates **on (3)**, not on two full hard sets. The true isolated phase at the last \(\delta_+\)-date differs from the flat phase by \(O(\delta^{5/2})\); finite-to-isolated shadow errors are exponentially small since all three gaps are macroscopic. The half-density differs from flat leading by \(O(\delta^{1/2})\) relative, and the localized subprincipal difference, source tilt and determinant estimates are those of [the hard physical transfer](physical_native_full_hard_quantum_close_three_port_section.md#4-original-physical-band-and-optimized-scale). With the \(O(\epsilon\delta^4)\) positive volume, their normalized band cost, including the free timing/Riemann error, is at most
\[
 O\!\left(\epsilon N^4\delta^{13/2}
          +\epsilon N^3\delta^{9/2}+\epsilon N^2\delta^4\right)+o(1)
       =o(1).                                                          \tag{4}
\]
In particular the first error is \(O(R^{13/2}/(N^{1/4}\log K))\) for the stated scales. Formula (4) pays for genuine absolute approximation on the true shell and makes no subtraction of two \(O(N^4\delta^{13/2})\) errors.

The hard thresholds \(\lambda_a^{-1}\), \(\lambda_{F^{-1}a}\) are uniformly Hölder on the base, and the stable coordinates use planar hexagon faces. The shell width \(\epsilon\delta\) is polynomially resolvable. By increasing the fixed coefficient of the logarithmic marked-word length, both moving walls and the bounded phase have arbitrary fixed inverse-power precision in the three-clock relative Gibbs comparison. A positive thickened boundary then has \(o(\epsilon\delta^4)\) product volume with arbitrarily stronger absolute accuracy, and the Markov gaps remain macroscopic. In particular total boundary errors after \(O(N^3)\) normalized placements are \(o(1)\). The bad/primitive exclusions and the hard-section tiny span and ratio collars have absolute \(o(1)\) already in the whole hard aperture and remain negligible here. These are orientation-counting exceptions, not the larger error of comparing the descending and either-orientation definitions. The exact counting of lengths, anchors and target roots applies with the same band and mask in both representations. Thus the actual shell is the flat difference from §1 with additive \(o(1)\).

## 3. Wall derivative and the order-one coefficient

Use the [exact hard hexagon calculation](physical_native_full_hard_quantum_close_three_port_section.md#3-exact-whole-hexagon-fourier-integral). Put \(C(x)=\cos x\,A(x)+\sin x\,B(x)\), with \(A(x)=\int_0^x(\cos r-1)\,dr/r\), \(B(x)=\int_0^x\sin r\,dr/r\), and
\[
 f(K)=K^2\int_{\mathbb T^2} I(\lambda_a^{-1},K)\,da
     =4\int_{\mathbb T^2}\int_{K/\lambda_a}^{K} C(x)\frac{dx}{x}\,da .
\]
The flat free-timing total computed with its leading normalization is \(3C_*N f(K)/(2\pi)^2\); \(C_*\) includes the transpose, and the 3 is the disjoint cyclic phase anchors. The exact upper/lower endpoint derivative is
\[
 f'(K)=\frac4K\left[C(K)-\int C(K/\lambda_a)\,da\right],
 \qquad f''(K)=O(\log K/K).                                             \tag{5}
\]
The second bound follows by differentiating once more and \(C,C'=O(\log x)\) uniformly for \(x\asymp K\). It does not differentiate \(\lambda_a\) as a function of its base point. By [the literal plaque and lower-wall estimate](physical_native_hard_last_wall_integer_negative.md#3-uniform-plaque-phase-decay-and-the-averaged-lower-wall), \(\int H(\lambda_a)e^{iK/\lambda_a}\,da=O_{\tau,H}(K^{-1/8})\) for fixed smooth \(H\). As
\[
 C(x)=(c_A-\log x)\cos x+(\pi/2)\sin x+O(x^{-2}),
\]
the lower endpoint in (5) is \(O_\tau(K^{-1/8}\log K)\), using also the fixed \(\log\lambda_a\) weight. At the upper endpoint \(K=2\pi j^2+\theta_0\), \(C(K)=-\log K\cos\theta_0+O(1)\). Consequently
\[
 f'(K)=-(4\log K/K)\cos\theta_0+o(\log K/K).
\]
These estimates use the literal fixed-coupling plaque result; no limit in \(\tau\) is exchanged with \(N\).

The larger radius has \(K_+=K(1+\epsilon)^2\), so \(\Delta K=2K\epsilon+O(K\epsilon^2)\). The Taylor error multiplied by \(N\) is
\[
 O\!\left(N(\Delta K)^2\frac{\log K}{K}\right)
   =O\!\left(\frac{K}{N\log K}\right)=o(1).
\]
Thus the physical shell equals, up to \(o(1)\),
\[
 \frac{3C_*N}{(2\pi)^2}\,[f(K_+)-f(K)]
   =-\frac{6C_*}{\pi^2}\alpha\cos\theta_0+o(1),
\]
proving (1), including zero cosine. At fixed \(N\) the same total different-primitive sum underlies both exteriors, so their difference is exactly minus the shell (including the same transpose and all earlier pair-counting conventions). No estimate of \(V_N\) or of the individual exterior is needed for this difference.

[Finite verification receipts](../../evidence/research/20261215_hard_thin_shell_order_one/README.md) distinguish the analytic statement from exact finite and numerical checks.
