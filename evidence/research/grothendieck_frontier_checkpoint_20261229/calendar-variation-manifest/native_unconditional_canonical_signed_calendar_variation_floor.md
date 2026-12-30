# Unconditional positive signed-variation floor for the complete unmatched canonical triangular calendars

This concerns the literal original \(N=41^n\), \(\tau=10^{-80}\), zero characteristic, actual geometric primitive library and exact finite triangular self-inversive representation. Use the complete fixed canonical weight \(w(t)=16(1-4|t-3/2|)_+^2\) and \(V_N=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U_N^m|^2\). The proof gives a genuine nonzero lower bound in the **actual** canonical test itself, with no premise on the unknown spectrum law, and a necessary two-sided signed compensation even if that law holds.

For every represented ratio monomial, record its imbalance calendar: the number of different primitive orbits of each period \(d\) having each nonzero signed multiplicity difference \(\delta=k-\ell\). All common multiplicities are summed without restriction. This includes every possible calendar, not just selected degrees or a family of masked paths; for this clock range only finitely many can occur. Group a calendar and its global shore exchange into one cell, so each resulting signed cell score is real. In each cell first perform the exact triangular projection and mixed source derivative, then sum all actual clock scores with the nonnegative weight \(N^{-2}w(m/N)\). In particular all cancellation occurring within one cell, including across clocks, has been performed before any absolute values are taken. Let \(M_{+,N}\) and \(M_{-,N}\) be the total positive and negative variation masses of these real cell scores on the nonempty calendars (the fully matched cell is excluded).

**Theorem.** Unconditionally,
\[
 \liminf_{N\to\infty}(M_{+,N}+\frac{15527}{25}M_{-,N})\ \ge\ \frac{4571}{6000}.
                                                                            \tag{1}
\]
In particular
\[
 \liminf_{N\to\infty}(M_{+,N}+M_{-,N})\ \ge\ \frac{4571}{3726480}
         =0.0012266267\ldots .                                             \tag{2}
\]
If the required literal pair conclusion \(V_N\to8/3\) holds, then the actual unmatched part's total signed contribution tends to zero, but **both signs must remain present:**
\[
  \liminf M_{+,N}\ge\frac{4571}{3732480},\qquad
  \liminf M_{-,N}\ge\frac{4571}{3732480}                                   \tag{3}
\]
(each \(0.0012246549\ldots\)). Thus a proof by vanishing total variation of the complete represented unequal-primitive multiplicities is impossible. The lower bound is not on individual ungrouped paths, not a rank or operator negative-mass test, and not a hypothetical model with rephased monodromies. The finite signed sums and clock weights are the genuine original unmarked ratio representation. We make no assertion about whether the net actual unmatched correction tends to zero, or whether the full BGS limit holds.

## 1. Complete signed calendar and the one-period two-single cells

Use [TRACE1210](native_w6_projected_matched_full_canonical_plateau.md) for the exact triangular direct/reflected partition of the full physical center average, and its matched sector evaluation \(V_N^{\rm match}=8/3+O(N^{-1})\). The calendar bookkeeping is the ordinary primitive-difference grouping in [TRACE1213](native_triangular_short_total_primitive_imbalance_deletion.md): the represented monomials have nonnegative total input degree \(p\) and their output clock after either direct or reflected image is at least \(p\). Hence in the canonical band one can truncate through \(p\le\lfloor7N/4\rfloor\), and only finitely many primitives, local multiplicities and calendars enter. Global shore exchange (conjugation of physical coefficient factors with the two source variables swapped) preserves center balance, numerator sum cutoff, triangular reflection, mixed derivative and real clock weight. The unordered cells defined above therefore have real scores and partition the entire represented physical signed sum without omission or double counting. In particular
\[
 M_{+,N}-M_{-,N}=V_N-8/3+O(N^{-1}).                                     \tag{4}
\]

For an integer period \(d\) on the support of the same high band, let \(A_{N,d}\) denote the cell with exactly one positive unit imbalance and one negative unit imbalance, both of period \(d\), and no other nonzero imbalances. It necessarily uses two distinct primitives; it includes every ordered choice of those two, every common matched repetition on them and all other primitives, with no spatial selection. These cell scores are already invariant under shore exchange as real quantities. Distinct periods give distinct calendar cells, and none is matched.

The independently audited [TRACE1218](native_triangular_two_primitive_early_clock_feedback.md) gives the complete two-single resummation, including the pointwise uniform error in its scalar multipliers. In our interval \(5/4\le d/N\le 7/4\), neither of the exceptional reflection seams at periods near \(N/2\) and \(N\) is present. For every \(m/N\in[5/4,7/4]\), its ordinary hinge reduces **exactly** to \((m-d)_+\): the two terms with \((N-d)_+\) and \((N-2d)_+\) vanish, and \((m-d)_+\le N/2\). Put \(p_d=\operatorname{Tr}U_N^d\). The per-period response is therefore
\[
  \left(\frac{|p_d|^2}{d^2}-\frac1d\right)[(m-d)_++O(1)]
      +O(N^{-1})+O(e^{-cN}),                                              \tag{5}
\]
where the \(O(N^{-1})\) includes the period weight substitution \(W_d=1/d+O(N^{-2})\) times the \(O(N)\) shifted response. This is simply TRACE1218's signed local singleton extraction and uniform per-period shift error on this seam-free compact interval. Its native Fejér coarse arc estimate gives \(\sum_{5N/4\le d\le7N/4}|p_d|^2/d^2=O(N/\log N)\); hence the sum of absolute contributions from the \(O(1)\) multiplier in (5) is \(O(N/\log N)\) per output clock. This estimate, unlike an unweighted limit over interval indicators alone, allows any bounded real period-cell multiplier \(f(d/N)\).

Define
\[
 H(t)=\int_{5/4}^{7/4}w(u)(u-t)_+\,du .                                  \tag{6}
\]
Uniformly in \(t=d/N\) in the canonical band, the normalized clock sum of the hinge equals \(H(t)+O(N^{-1})\) by Lipschitz Riemann sums. Inserting bounded piecewise continuous \(f\) below and summing (5), using the above absolute error control, yields
\[
 \sum_d f(d/N) A_{N,d}=
  N^{-2}\sum_{5N/4\le d\le 7N/4}\frac{f(d/N)H(d/N)}{(d/N)^2}|p_d|^2
     -\int_{5/4}^{7/4}\frac{f(t)H(t)}t\,dt+O_f(1/\log N).                \tag{7}
\]
For the diagonal Riemann sum we use the particular piecewise Lipschitz product \(fH/t\) in the next section. Equation (7) uses the complete actual *physical* scalar energies at the very same canonical band as the output score; no earlier-clock CUE conjecture or positive action average is used.

## 2. A positive self-calibrated dual certificate and exact constants

Choose the bounded nonnegative multiplier
\[
        f(t)=\min\{15552/25,\ t^2w(t)/H(t)\},\qquad 5/4\le t<7/4,
                                                                            \tag{8}
\]
and extend it by 15552/25 at the upper endpoint (both original weights there are zero). The integral \(H(t)>0\) for \(t<7/4\). Then \(f(t)H(t)/t^2\le w(t)\) throughout the band, including endpoints, so the positive energy term in (7) is at most the original full \(V_N\). Also \(\sum_d f(d/N)A_{N,d}\ge-(15552/25) M_{-,N}\) because every selected \(d\) is one of the actual unmatched disjoint cells and all multiplier values are between 0 and 15552/25. Therefore, with \(Q=\int_{5/4}^{7/4} f(t)H(t)/t\,dt\),
\[
       (15552/25) M_{-,N}\ge Q-V_N-O(1/\log N).                                 \tag{9}
\]
This is the key signed high-band inequality: it is not obtained by replacing the complete ratio with its matched contribution or by bounding phase amplitudes individually.

For clarity the constant is elementary and conservative. On \([3/2,7/4]\), direct integration of \(w(u)=256(7/4-u)^2\) gives \(H(t)=(64/3)(7/4-t)^4\). Hence the second candidate in (8) equals \(12t^2/(7/4-t)^2\). For \(5/4\le t\le3/2\), monotonicity of \(H\) gives \(H(t)\ge H(3/2)=1/12\), while \(w\le16\) and \(t^2\le9/4\), so the second candidate is at most 432, below the cap \(F=15552/25\). Thus the cap changes branch only at
\[
      b=63/41,\qquad a=7/4-b=35/164,
\]
because \(b/a=36/5\) and \(12(36/5)^2=F\). On \([5/4,b]\) one has \(fH/t=tw\); on \([b,7/4]\) one has \(fH/t=FH/t\). The full \(\int tw=4\), by symmetry of the weight and its area \(8/3\). Subdivide the capped tail into 128 closed intervals with disjoint interiors, endpoints \(l_i=b+a(i-1)/128\), \(r_i=b+ai/128\), \(1\le i\le128\). The bound \(1/t\ge1/r_i\) on each gives
\[
 Q\ \ge\ 4-256\left(\frac7{12}a^3-\frac14a^4\right)
        +F\frac{64}{15}\sum_{i=1}^{128}
         \frac{(7/4-l_i)^5-(7/4-r_i)^5}{r_i}
      >\frac{6857}{2000}.                                                 \tag{10}
\]
All terms are rational and the final strict comparison is certified by exact integer-fraction accumulation in the finite replay; the lower sum is approximately \(3.4285032183\). The subtracted term is the exact integral of \(tw(t)\) on the capped upper tail; the added term integrates the lower bound for \(FH(t)/t\) on that same interval, without any floating-point premise. Both piecewise products used in (7) are Lipschitz, including at the seam of the cap and the zero endpoint.

Combine (9) with (4), transferring the unknown *same* \(V_N\) from the inequality to the signed masses:
\[
 M_{+,N}+\frac{15527}{25}M_{-,N}\ge Q-8/3-O(1/\log N)
       \ge 4571/6000-O(1/\log N).
\]
This proves (1); since each mass is nonnegative, the left side is at most \((15527/25)(M_++M_-)\), giving (2). If \(V_N\to8/3\), (9) gives \(\liminf M_-\ge(4571/6000)/(15552/25)=4571/3732480\); (4) then gives the identical lower bound for \(M_+\). No uniform boundedness of these masses is required.

**Scope.** The invariant is specific to the exact represented triangular matched/imbalance decomposition, not an assertion of a representation-independent notion of cancellation. It strengthens the earlier prefix Gram negative-mass compensation (TRACE1225) in a different direction: the test here is the original canonical weighted Heisenberg band, and the absolute variation is taken only after all within-calendar signed clock cancellation. The theorem does not show the actual net unmatched term has either sign, nor contradict possible weak Sine₂. Its force is that even the desired equality \(V_N\to8/3\) requires persistent compensation among these fully summed actual primitive imbalance cells; no proof based on their absolute deletion can succeed.
