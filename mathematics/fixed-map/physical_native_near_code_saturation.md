# Saturated exclusion of almost equal native position codes

**Claim:** BGS-TRACE-800. **Date:** 16 December 2026.

## Result

Use the original zero-character model at fixed \(\tau=10^{-80}\), with odd \(N\) and \(N<m<2N\). Write \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), \(\lambda=3+2\sqrt2\), and \(G_m=\operatorname{Fix}(L^m)\). The near-identity conjugacy \(FH=HL\) and the true classical map are as in [FM-001](fixed_model_symmetry_theorem.md). Each \(x\in G_m\) carries the sharp position word of the physical orbit \(Hx\) for the seven cells centered at \(b/7\), \(b\in\mathbb Z/7\). The argument allows either the exact cuts or the native chain cuts displaced by \(O(N^{-1})\), with any fixed tie convention. Write \(\beta_x=\beta_{N,m}(x)\) for the exact rooted geometric coefficients of the unmodified trace.

There is an absolute \(\kappa>0\) such that, setting \(K=\lfloor\kappa m/\log(2N)\rfloor\), the following explicit family of nonzero relative shifts can be discarded. For \(v\in G_m\), let \(d_t\in[-1/2,1/2)\) be the centered position of \(L^t v\), and put \(j_t=6d_t-d_{t-1}-d_{t+1}\). The family \(D_K^0\) consists of the nonzero \(v\) for which, after excising the circular radius-six neighborhoods of at most \(K\) sites, each remaining component of \(j\) is a restriction of one of nine profiles: zero, either alternating sign, or a permutation of the three-cycle \((0,1,-1)\). Define \(D_K=D_K^0\cup(-D_K^0)\); symmetrization also covers centered half-grid ties.

Every relative shift \(v\ne0\) realizing an alignment with at most \(K\) different letters lies in \(D_K\). Nevertheless, the signed sum over the *saturated* Boolean class
\[
  \mathcal U_K=\{(x,y)\in G_m^2:\ L^s y-x\in D_K\text{ for some }s\bmod m\}
\]
is \(O_\tau(e^{-c_\tau m})\), uniformly in the stated band. The same holds for its intersection with the different-cyclic-code residual of [TRACE-799](physical_native_exact_seven_code_subtotal.md). Thus that residual can be restricted with exponentially small error to pairs with no shift in \(D_K\) at any alignment. Every retained alignment has more than \(K\) different symbols. Saturation deletes all roots for each listed shift, not just roots having a small Hamming distance. No bound for the ordinary unsaturated Hamming mask follows.

## 1. Finite comparison grammar

The centered difference has integer digits \(|j_t|\le4\) and the periodic Green representation
\[
 d_t=a\sum_{n\in\mathbb Z} r^{|n|} j_{t+n},\qquad
 r=\lambda^{-1},\qquad a=(4\sqrt2)^{-1}.
\]
It determines the horizontal sequence, and the first row of \(L\) then gives at most four momentum lifts, since \(4p_0\equiv3d_0-d_1\pmod1\).

If two aligned roots have the same letter at date \(t\), then \(|d_t|\le D<0.143\), with \(D=1/7+2\epsilon\) and \(\epsilon\) the conjugacy displacement plus the maximum cut displacement. If three consecutive dates agree, the central digit lies in \(\{-1,0,1\}\). After excising the radius-six neighborhoods of the mismatch dates, every core clock has this three-letter bound on its radius-four neighborhood (indeed on radius five). Reusing the Green inequality from [TRACE-799](physical_native_exact_seven_code_subtotal.md) there costs at most \(6ar^5/(1-r)<0.00020\) from tail digits bounded by four instead of one.

Adjacent equal nonzero digits are impossible inside a core. For example, a digit \(+1\) requires \(d_t\ge(1-2D)/6\), and two adjacent \(+1\)'s would give \(1\le 7D-(1-2D)/6<1\). If \(j_t=1\) and \(j_{t+1}=0\), the Green lower bound in the absence of a preceding \(-1\) is
\[
 a-2ar^2/(1-r)-6ar^5/(1-r)>0.1640>D.
\]
Thus \(j_{t-1}=-1\) and \(j_{t-2}\ge0\). Were \(j_{t-2}+j_{t+2}\ge0\), the lower bound \(a(1-r)-2ar^3/(1-r)-6ar^5/(1-r)>0.1440>D\) would again contradict equality of letters. Therefore \((j_{t-2},\ldots,j_{t+2})=(0,-1,1,0,-1)\). The same rule holds with reversed time and signs. If a core has any zero/nonzero adjacency, the five-symbol rule propagates the three-cycle within that core in both directions. Otherwise the core is all zero or fully alternating. This proves the claimed grammar, with no exclusion of sharp boundary ties.

An excision at \(k\) sites removes at most \(13k\) clocks and leaves at most \(k\) core intervals. Each removed clock may be treated as a period-one piece. Thus any member of \(D_K^0\) is described by at most \(\max(1,14K)\) contiguous pieces of period at most three. For positive \(k\), choices of excision sites, free symbols, templates and momentum lifts cost at most \(4\binom{m}{k}9^{14k}\) relative shifts; for \(k=0\) there are at most \(36\). The reflected set only doubles this bound. In particular \(|D_K|=\exp(o(m))\).

## 2. Liftwise signed suppression

Let \(C_m(v)=\sum_{x\in G_m}\beta_{x+v}\overline{\beta_x}\). Apply the proof of [TRACE-497, §§1, 4](physical_native_shadow_code_pressure.md) liftwise, rather than only its scalar pushforward conclusion. Choose \(\kappa\) small enough that the number of pieces is at most \(m/(10^4\log(2N))\) for large \(N\). If nonzero templates cover at least \(m/4\) clocks, there are at least \(m/12-14K\) nonzero scalar digits, hence at least half that many planar wrap digits by the four-state register. The [positive affinity bound, equation (2)](physical_arithmetic_radical_suppression_20261204.md#1-support-sensitive-physical-affinity) then gives \(|C_m(v)|\le C_\tau e^{-c_\tau m}\).

Otherwise zero templates cover more than \(3m/4\) clocks. For the zero-digit edges of each piece, the exact mod-four register of TRACE-497 is either nonzero throughout, in which case every planar wrap on that piece is nonzero, or zero throughout, in which case every wrap is genuinely zero. If nonzero-register pieces account for at least \(m/4\) clocks, use the same affinity; otherwise at least \(m/2\) clocks belong to at most \(14K\) disjoint genuine blank intervals, merging touching pieces. The [multiple-blank projection estimate, equation (6)](physical_native_shadow_code_pressure.md#4-arbitrary-periodic-pieces-without-ever-identifying-the-wrong-deck) trims or discards at most \(110\cdot14K\log(2N)+O(14K)\) clocks and pays at most \(16\cdot14K\log(2N)+O(14K)\) in logarithmic aperture cost. With the chosen \(\kappa\), the retained clean contraction dominates this cost and the true Fourier tail is exponentially small at fixed \(\tau\). Since \(v\ne0\), scalar subtraction is legitimate. Nontrivial lifts of the all-zero position word are precisely nonzero quarter-vertical shifts for which the centered planar wrap count is \(m\); they are already covered by affinity. The estimate extends from \(D_K^0\) to \(D_K\) by \(C_m(-v)=\overline{C_m(v)}\). Summing the subexponential number of directions preserves exponential smallness.

## 3. Boolean cyclic saturation

The exact coefficients satisfy \(\beta_{Lx}=\beta_x\). One proof is full finite Fourier inversion of the one-step moving-fibre conjugacy in [the exact half-lag transfer](physical_sharp_disjoint_half_lag_transfer_2026-12-08.md). Equivalently, use the exact Gaussian cyclic trace product [equation (4.8)](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md#44-product-traces) and the cyclic action and character in [the odd orbit trace, §9](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md#9-deck-transformations-and-cyclic-action-phases). Thus summing over shifts with multiplicity gives exactly \(m\sum_{v\in D_K}C_m(v)\), exponentially small.

If two distinct shifts \(s,s'\) accept the same ordered pair, putting \(v=L^s y-x\) and \(v'=L^{s'}y-x\) gives
\[
  (L^{s'-s}-I)L^s y=v'-v .
\]
For fixed \(v,v',s,s'\), each nonempty fibre in \(G_m\) has at most \(|\operatorname{Fix}(L^{\gcd(m,s'-s)})|\le C\lambda^{m/2}\) possible roots; \(x\) is then determined. The exact geometric modulus bound \(|\beta_x\beta_y|\le C5^{-m}\) is uniform by the [periodic modulus formula](physical_primitive_diagonal_phase_modulus_joint_20261208.md). Hence the absolute weighted cost of surplus multiplicities is at most \(C m^2|D_K|^2\lambda^{m/2}5^{-m}\), exponentially small. For same-orbit pairs inside this union use \(y=L^r x\), and a nonzero accepting shift solves \((L^{r+s}-I)x=v\) with \(r+s\ne0\bmod m\). The same proper-divisor fibre estimate gives exponential cost. Distinct-orbit pairs with identical cyclic words have exponentially small total absolute mass by TRACE-799. Thus restricting the signed deletion to the different-cyclic-code residual also has exponential error.

Using the exact geometric repartition of TRACE-799, the canonical form factor is \(4+o(1)\) plus the normalized signed exterior on genuinely different cyclic codes and \(L^s y-x\notin D_K\) at every shift. All included pair alignments differ in more than \(K\) cells. If the full limit is \(8/3\), this exterior must contribute \(-4/3\); the estimate does not evaluate it.

The liftwise contraction for low-complexity scalar displacement words is prior TRACE-497. The new steps are the finite-core sharp comparison grammar and its Boolean saturation and orbit exclusions. This is a geometric mask on the exact coefficients of the unmodified trace, not a sharp quantum-projector insertion. The [one-impulse result](physical_native_one_pulse_sharp_discrepancies.md) treats a separate genuinely rootwise selector. The [finite replay](../../computations/verification/replay_native_near_code_and_pulse.py) checks the Green thresholds and periodic finite profiles, not the signed limiting estimate. The [Lean grammar kernel](../../formalization/Bgs/NativeSevenCodeGrammar.lean) checks local integer triple propagation and the all-zero/alternating/three-periodic classification from the transition rules. It does not formalize the analytic bounds that produce those rules or any spectral estimate.
