# Original corrected lift: arbitrary chronological local words retain the half-expansion decay rate

Use the original literal physical map \(F\), \(U_N\), \(\tau=10^{-80}\), zero characteristic, \(N=41^n\), and the unchanged original TRACE-765 unmarked lift \(E_N\). Here "unchanged" means no mark-dependent fibre update or scalar reset. For a fixed finite family of real nonnegative Gevrey symbols \(0\le\chi_a\le1\) use the original base-identity uncorrected mark \(T_a=M_{\chi_{a,N}}E_N\) with the intermediate \(N^2\) ordinary Fourier truncation of the original smooth-run theorem. Constants may depend on the fixed family. In particular it may contain all subset sums of a fixed smooth partition of unity, including 0 or 1.

Let \(B_a=A_a U_N\), \(A_a=\mathcal A_N(\chi_a)\). The original actual moving local-aperture nuclear construction supplies for sufficiently local fixed supports, arbitrary word length \(t\) between its critical logarithmic scale and any fixed multiple of \(\log N\),
\[
 \|B_{a_t}\cdots B_{a_1}\|\le\|B_{a_t}\cdots B_{a_1}\|_1
             \le C(1+t)^C\sqrt N\,5.5^{-(t-1)/2}.
 \tag{1}
\]
The word can move arbitrarily among the local apertures. All symbols remain positive finite coherent effects, so at shorter times the physical operator norm is at most 1.

**Theorem.** For any fixed \(0<\beta<\frac12\log5.5\), for the same sufficiently local finite family the **unchanged** actual lift obeys, at all integer word lengths \(t\ge1\),
\[
 \boxed{\quad
 \|T_{a_t}\cdots T_{a_1}\|\le C_\beta \sqrt N(\log N)^{C_\beta}e^{-\beta t},
 \qquad
 \|T_{a_t}\cdots T_{a_1}\|_1\le C_\beta N^{3/2}(\log N)^{C_\beta}e^{-\beta t}.
 \quad}                                                       \tag{2}
\]
All norms are in the fixed-condition packet realization of the original lift. The bounds hold uniformly in the chosen chronology; no repeated constant aperture is needed. In particular one may choose \(\beta>\log2\). The result keeps almost the original physical half-expansion rate; an \(O(h)\) operator comparison at every step does not impose a new decay-rate ceiling.

For an arbitrary fixed finite family of smooth Gevrey \(0\le\chi_a\le1\), without a small support assumption, the second conclusion of the proof gives the uniform global operator bound
\[
           \|T_{a_t}\cdots T_{a_1}\|\le C e^{Ct/N}             \tag{3}
\]
for every chronology and \(t\ge0\). Thus any such word-dependent intervening return at \(t\le BN\) has bounded norm, even when its sequence of subset apertures is chosen by an earlier word. This is a true chronological old-lift bound, not a transfer with corrected branch-specific marks. It is not by itself a nuclear bound for an arbitrary coherent sum over different histories or a full alignment union theorem.

## 1. Uniform physical propagator between any two dates

Put \(\beta_*= (\log5.5)/2\) and choose \(\beta<\beta'<\beta_*\). For the local family, fix a sufficiently long block \(t_0=\lceil C_0\log N\rceil\) so (1) at \(t_0\) gives \(\|B_{t_0:1}\|\le e^{-\beta' t_0}\) uniformly over all words, since \((\beta_*-\beta')C_0>1/2\) with a fixed margin. For each remaining block \(v<t_0\), use (1) if it is at least the critical length; then \(\|B_{v:1}\|\le K_N e^{-\beta' v}\) with \(K_N=C\sqrt N(\log N)^C\). Below the critical length, \(\|B_{v:1}\|\le1\) and the same upper holds, since \(v\le (\log N)/\log5.5+O(1)\) there and \(\beta'<\beta_*\). Split any chronological segment into complete blocks and a single remainder. Its actual physical product therefore satisfies
\[
                 \|B_{t:s}\|\le K_N e^{-\beta'(t-s+1)}
                       \qquad(t\ge s),                       \tag{4}
\]
uniformly at all lengths. For an empty product use \(B_{s-1:s}=I\). This estimate uses the original moving theorem only on a fixed logarithmic window, not a WKB expansion carried to arbitrary times. For the arbitrary nonlocal family, use \(\|B_{t:s}\|\le1\) throughout instead.

## 2. Analytic primitive excursions vanish through first order for every chronology

Retain the original degree-one real packet Taylor comparison of the unchanged smooth mark theorem. Let \(h=N^{-1}\), \(\epsilon=\sqrt h\). Each \(T_a\) admits its degree-one coefficient polynomial \(\mathcal T_a(\zeta)\) with \(O(h)\) comparison at \(\zeta=\epsilon\), uniformly over this fixed finite family. Let \(P(\zeta)\) be the original unmarked analytic annular projector, \(Q(\zeta)=I-P(\zeta)\); its actual versions are \(P,Q\). Use the same fixed-condition adapted vacuum norm, analytic outer identifications \(\Phi(\zeta)\), inverse \(J(\zeta)\) (actual \(\Phi,J_P\)). For a fixed small complex coefficient disk, the bare complement norm .3, the degree-zero guiding \( \operatorname{Op}(\chi_{a,N})U_N\) of norm \(1+O(h)\), and the original tiny literal kick perturbation imply
\[
 \|Q(\zeta)\mathcal T_a(\zeta)Q(\zeta)\|,
 \|QT_aQ\|\le q_0<.41,\qquad
 \|\mathcal T_a(\zeta)\|+\|T_a\|\le C
 \tag{5}
\]
and all projector/identification norms are uniform. The original source obtains .4 by taking its disk small; choose \(q_0\le.4\) and later a fixed \(q_1\in(.4,.41)\) for convenience. This argument uses only a smooth symbol with sup at most one; local support is not needed for (5). The Gevrey Fourier moments and original smoothing retain \(\|T_a\|_1\le CN\) for each mark.

For each fixed finite word, the degree-zero outer vacuum word is precisely its physical guiding consecutive product with truncated ordinary Fourier matrices, and the degree-one coefficient vanishes by transverse parity; this is the original exact central-label vacuum identity. Normalizing the outer identification does not change it, since \(C P(\zeta)J_{\rm bare}=I+O(\zeta^2)\). Thus the outer moment for every fixed chronological segment agrees through degree one with the product of its zero-degree physical guiding steps, not just for powers of one mark. At a single step the true coherent effect differs from the truncated ordinary Fourier guiding matrix by \(O(h)\) in norm, by the original fixed-symbol AW/Weyl comparison.

For a chronological segment ending at date \(t\) of length \(\ell\ge2\), let \(X_{t,\ell}(\zeta)\) be the outer-identified primitive excursion: leave \(P(\zeta)\) at the first step, remain in \(Q(\zeta)\) for its \(\ell-2\) intervening steps, return at the final step. Explicitly it is the product
\[
 \Phi(\zeta)P(\zeta)\mathcal T_{a_t}(\zeta)Q(\zeta)
   \big[Q(\zeta)\mathcal T_{a_{t-1}}(\zeta)Q(\zeta)\cdots
        Q(\zeta)\mathcal T_{a_{t-\ell+2}}(\zeta)Q(\zeta)\big]
   Q(\zeta)\mathcal T_{a_{t-\ell+1}}(\zeta)P(\zeta)J(\zeta),
\]
with empty bracket for \(\ell=2\). The uniform analytic norm is at most \(C q_0^{\ell-2}\) by (5).

Both its coefficients of degrees zero and one vanish. To verify this without any long-time expansion, write \(F_{t,s}(\zeta)\) for the normalized compressed outer product of the chronological polynomial steps from \(s\) through \(t\), and \(O_t(\zeta)=F_{t,t}(\zeta)\). Set \(F_{s-1,s}=I\). The exact first-return block decomposition is
\[
 F_{t,s}(\zeta)=O_t(\zeta)F_{t-1,s}(\zeta)
       +\sum_{\ell=2}^{t-s+1}X_{t,\ell}(\zeta)F_{t-\ell,s}(\zeta).
 \tag{6}
\]
Indeed insert the last occurrence of \(P\) before the final return, with all earlier paths summed in the preceding outer product. Work modulo \(\zeta^2\), where \(F_{t,s}\) equals the consecutive zero-degree guiding product and \(O_t\) equals its final step. For length two, (6) makes \(X_{t,2}\) vanish at both degrees. Induct on the length for all possible segments: the earlier excursion terms vanish modulo \(\zeta^2\), and the last excursion, with \(F_{s-1,s}=I\), must vanish as well. This argument only uses the fixed-word coefficient identity, for each finite length separately.

Cauchy on the fixed disk now bounds \(\|X_{t,\ell}(\epsilon)\|\le C h q_0^{\ell-2}\), uniformly all lengths and chronologies. Replacing the polynomial operators and projectors by the actual ones costs \(O(h)\) per outer factor, and telescoping the inner compressions, each of norm at most \(q_1\), gives the actual bound
\[
 \|X_{t,\ell}\|\le C h(\ell+1)q_1^{\max(\ell-3,0)},\quad
 \|O_t-B_{a_t}\|\le Ch .                                     \tag{7}
\]
For the latter use the single-step fixed-symbol AW/Weyl norm comparison in addition to the parity identity. All actual maps in (7) are on the same fixed physical outer identification space. The important gain is a **summable primitive-excursion defect**, not a product comparison error growing with the length of the whole chronology.

## 3. Variation of constants and full lift decay

Apply (6) to actual products, put \(D_t=O_t-B_{a_t}\), and solve the recurrence by the physical time-dependent propagator:
\[
 F_{t,s}=B_{t:s}
 +\sum_{j=s}^{t}B_{t:j+1}
     \left[D_j F_{j-1,s}
        +\sum_{\ell=2}^{j-s+1}X_{j,\ell}F_{j-\ell,s}\right].
 \tag{8}
\]
This follows by elementary iteration of the inhomogeneous first-order recurrence, with any earlier outer histories already in \(F\). Let \(a_1=C\), \(a_\ell=C(\ell+1)q_1^{\max(\ell-3,0)}\) for \(\ell\ge2\), so every defect in brackets is bounded by \(h a_\ell\) times the earlier outer product. In the local case insert (4), and induct universally over all chronological segments to prove
\[
                         \|F_{t,s}\|\le2K_N e^{-\beta(t-s+1)}.
 \tag{9}
\]
The empty segment has norm 1. Under the induction bounds at all smaller lengths \(n-\ell\), (8) at length \(n\) is at most
\[
 K_N e^{-\beta' n}
   +2hK_N^2 e^{-\beta n}
       \sum_{j=1}^n e^{-(\beta'-\beta)(n-j)}
       \sum_{\ell=1}^{j} a_\ell e^{\beta\ell}.
\]
Both series are bounded by fixed constants: \(\beta'<\beta_*\) with \(\beta<\beta'\) and \(q_1e^\beta<1\). Since \(hK_N=O(N^{-1/2}(\log N)^C)=o(1)\), the second term is eventually at most \(K_N e^{-\beta n}\), proving (9). This perturbative induction does not require the marked outer subspace to be invariant.

In the nonlocal case the physical products are contractions. The identical recurrence gives \(\|F_{t,s}\|\le (1+C_1h)^{t-s+1}\) for \(C_1\ge\sum_\ell a_\ell\). Indeed at length \(n\), substituting smaller bounds in (8) and using \(\sum_{j=1}^n(1+C_1h)^{j-1}=((1+C_1h)^n-1)/(C_1h)\) proves this by induction.

For the full original lift, use the exact first/last crossing formulas (the time-dependent versions of the original smooth-run formulas). An outer-to-inner or inner-to-outer block is a sum over one boundary crossing, with a consecutive inner interval of norm \(\le q_1^j\), one bounded crossing factor and a complete compressed outer subword \(F\). An inner-to-inner block has either the all-inner word or two crossings, two end inner intervals and one arbitrary compressed outer middle subword. These formulas are finite decompositions of the position of the first/last outer visit, with no commutation or change of projectors. In the local case insert (9): the sums of \(q_1^j e^{\beta j}\) and their double products converge; the all-inner word is smaller than the same bound. In the nonlocal case use the bound \((1+C_1h)^n\) and the same geometric sums with no positive exponent loss. The actual projector norms and identification costs are fixed. This proves respectively the operator bounds in (2) and (3). Finally estimate any one endpoint step in trace norm \(O(N)\) and the remaining local word in operator norm (including the empty product when necessary) to obtain the nuclear assertion in (2).

The proof strengthens the original true moving-aperture decay transfer in one specific direction relevant to cyclic relative-alignment unions: an arbitrary chronology of local subset apertures has almost the physical half-expansion decay rate on the unchanged lift, not a poorer rate obtained by multiplying separate \(O(h)\) block errors. In a covered cluster of overlapping matches, each occupied date's allowed subset can be represented by one such local effect; a fixed-bit start count grows at most \(2^\ell\) along a length-\(\ell\) cluster and may now be paid against a rate \(\beta>\log2\). Likewise long intervening words of arbitrary subset apertures have uniformly bounded norm on proportional clocks by (3). A full relative-alignment union still requires a global weighted sum over first-orbit words and the treatment of overlapping constraints. Neither that summation nor a positive Abel or canonical bound is asserted here.
