# Two physical Cartan returns certify the sign of the whole unshifted canonical band

**Claim ID:** `BGS-TRACE-831`.

## Scope and conclusion

Use the original zero-character fixed-strength Floquet matrix \(U_N=e^{iN10^{-80}A_N}M_N\), \(N=41^{33}\), \(T=5N/41\), and \(M_N^T=\omega I\). The same conditional geometric inequality works on the tower wherever precisely these clock ratios and return hypotheses hold. Let
\[
 q_k=\overline\omega^{\,k}\operatorname{tr}_N U_N^{kT},
 \qquad
 V_N=\sum_m w(m/N)|\operatorname{tr}_N U_N^m|^2,\quad
 w(t)=(4-16|t-3/2|)_+^2 .
\]
[TRACE-825](https://github.com/ChurilovMaksim/BGS/blob/d1c9eeb9b4f36bfbd94f2c5aa25c8cf68e642984/mathematics/fixed-map/physical_native_41_n33_full_first_period_two_energy_gauges.md) unconditionally supplies \(\Re q_1>.9249\) at this one dimension. **If a separate calculation certifies \(\Re q_{13}\ge .528\) for the full original trace, then the whole physical \(M=0\) canonical \(V_N\) is at least \(2.6682829047>8/3\).** With a finer exact polynomial below the threshold may be set to .5277. A single-clock criterion would require \(\Re q_{13}>\sqrt{(8/3)/(11664/1681)}=.61993\ldots\). No lower bound on the actual \(q_{13}\) is claimed here, no new physical evaluations have been run, and this result establishes neither the physical finite sign without that input nor any fixed-strength limit.

The transfer is unconditional for all spectra satisfying the two real moment hypotheses, not a sector reconstruction. All non-Cartan clocks are omitted in the *lower bound on a sum of squares*, not set equal to zero or identified with selected sectors in the physical trace. Equal-\(q_1\) and equal-gap abstract clock countermodels do not satisfy the additional \(q_{13}\) lower premise on their below-CUE member, and are not affected.

## Exact trigonometric-polynomial inequality

With \(T_j\) denoting Chebyshev polynomials, form
\[
 P(x)=6622-6324T_1(x)-850T_{11}(x)+4075T_{12}(x)-4268T_{13}(x)+756T_{14}(x).
\]
Its nonnegativity on \([-1,1]\) is certified by exact Bernstein subdivision, described below. Write the eigenvalues of \(\overline\omega U_N^T\) as \(e^{i\theta_a}\). For every integer \(j\), \(\Re q_j=N^{-1}\sum_a T_j(\cos\theta_a)\). Put \(y_j=\Re q_j\), \(a=9249/10000\), \(b=66/125\), and \((u_{11},u_{12},u_{14})=(-.850,4.075,.756)\). Integration gives
\[
 \sum_{j=11,12,14}u_j y_j \ \ge\ 6.324 y_1+4.268 y_{13}-6.622
 \ \ge\ C:=6.324a+4.268b-6.622=3701429/2500000>0 .
\]
The units here use the polynomial divided by 1000; equivalently the undivided integer-coefficient left side is at least \(3701429/2500\).

There are exactly four rare clock multiples \(jT\) in the prescribed band, \(j=11,12,13,14\), with weights \(w_j=(3600,19600,11664,784)/1681\) in that order. Weighted Cauchy–Schwarz yields
\[
 V_N\ge\sum_{j=11}^{14} w_j y_j^2
  \ge w_{13} b^2 + \frac{C^2}{\sum_{j=11,12,14} u_j^2/w_j}
  =\frac{21967777483250481}{8232926667578125}
  =2.66828290476110\ldots .
\]
Even the weaker complete-square inequality \(w_j y_j^2\ge u_jy_j-u_j^2/(4w_j)\) certifies \(632964051190927/237222720000000=2.66822693539188\ldots\). The finite CUE expectation is below \(8/3\) on this odd tower. The same polynomial gives \(V_N>2.6798\) at \(b=.529\) and \(V_N>2.6914\) at \(b=.530\), using just the complete-square lower estimate, hence is robust for reasonable headroom.

A finer independent polynomial
\[
 P_{\rm fine}(x)=607780-578496T_1(x)-87099T_{11}(x)+398796T_{12}(x)-416501T_{13}(x)+75526T_{14}(x)
\]
is likewise nonnegative. At \(b=5277/10000\), using the coefficients divided by \(10^5\), its exact weighted bound is
\[
 V_N\ge\frac{4805547805125545236991}{1801535610560115625000}>8/3.
\]
Use the conservative .528 practical threshold unless the safety margin warrants the finer one. Neither threshold is claimed to be a variational optimum.

## Bernstein exact arithmetic

Put \(x=2s-1\) and generate each coefficient of the degree-14 polynomial in \(s\) by the integer Chebyshev recurrence. If its ordinary coefficients are \(c_i\), the Bernstein coefficients on \([0,1]\) are
\[
 B_k=\sum_{i=0}^k c_i\,\frac{{k\choose i}}{{14\choose i}} .
\]
Multiply them by \(14!\) to give integers. On a dyadic split use de Casteljau: add adjacent integers in each new row, then multiply the left/right entry from its depth-\(j\) row by \(2^{14-j}\) to put the descendants over one positive common denominator. Refine only a node with not-all-nonnegative coefficients. For \(P\), 14 leaves covering \([0,1]\) are certified, maximum depth 7. For \(P_{\rm fine}\), 17 leaves, depth 10. Standard Bernstein basis nonnegativity on each subinterval proves both claims; no sampled floating lower estimate is used in the proof. The exact replay also verifies the weights, the simpler proof below, and both rational lower bounds. Ordinary Python and Python -OO produced identical stdout; polynomial-only replay, not an actual trace computation. See the [repository replay](../../computations/verification/replay_native_41_n33_two_return_canonical_sign_certificate.py), SHA256 c3e7d0367d664b702c179e46e8f3a93cc6e89db8c123b2027f8ab2e090db6ab3.

## Short elementary fallback

Symmetrize the powered phase measure under \(\theta\mapsto-\theta\), preserving every \(y_j=\Re q_j\) and never increasing target energies. For \(y_1\ge a>0\), \(y_{13}\ge b>0\), covariance Cauchy–Schwarz gives
\[
 y_{12}\ge ab-\sqrt{(1-a^2)(1-b^2)},\qquad y_{12}+y_{14}\ge2(a+b-1).
\]
The first follows from \(E[e^{i13\theta}\overline{e^{i\theta}}]\). The second follows from \(\cos12\theta+\cos14\theta=2\cos13\theta\cos\theta\) and the nonnegative product \((1-\cos13\theta)(1-\cos\theta)\). Both lower bounds are monotone in \(a,b>0\). At \(b=.5405\) exact squaring gives \(y_{12}>.18\) and the sum at least .9308. The unconstrained minimum along that sum has \(y_{12}=(w_{14}/(w_{12}+w_{14}))\cdot.9308<.18\); the constrained minimum with \(y_{12}\ge .18\) is at \((.18,.7508)\) (for \(y_{12}\ge .9308\) the minimum in \(y_{14}\) is zero but still larger). Thus even three clocks rigorously give \(V_N>8/3\) at .5405.

## What numerical accuracy is still missing

The maintained inputs were both pinned at main d1c9eeb9. The antecedents for TRACE-825 explicitly say their time-13 budgets are *comparisons* and do not assume or carry a rare trace evaluation. Their corrected **whole** \(J=200\) static model costs <.039672 at \(13T\); thus a separately certified absolute lower real trace of .567672 for that complete surrogate would suffice (before any additional quadrature/window/sampling budget). The long-input halo with only correction outputs \(|\nu|\le5\) costs <.088436 at \(13T\): it would instead require .616436. TRACE-813 full retained-correction \(J=3\cdot10^6\) gives .01668 at \(14T\); its per-time nuclear bound scales to <.015489 at \(13T\), requiring .543489 for its full surrogate. The latter is wider and not evaluated. See [retained stage](https://github.com/ChurilovMaksim/BGS/blob/d1c9eeb9b4f36bfbd94f2c5aa25c8cf68e642984/mathematics/fixed-map/physical_native_41_n33_full_M_orbit_local_trace.md) and [time-13 budgets](https://github.com/ChurilovMaksim/BGS/blob/d1c9eeb9b4f36bfbd94f2c5aa25c8cf68e642984/mathematics/fixed-map/physical_native_41_n33_first_period_hard_band_antecedent.md). No committed complete model lower was found. A point report or lower bound from a restricted window/selected family is not that model lower unless an independent bound controls the missing whole contribution. No local signed production values inspected or reused.

No repository edits. Candidate input is one absolute, fully certified physical trace existing at the same original time, not a late start, boundary average, changed coupling, phase-blind absolute sum, or small-gap assumption.
