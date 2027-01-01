# Stretched-exponentially scarce extensive relative-deck histories and their temporal information price

Use exact 46f193c395e9a04efd7cf489b91fa2bdd8e63ee2487f70758d9ee8ceec7be633 and its quenched lift 32b6381480ce731cf6614d7a27195e7d1b13047441c13153ab2202f9104ca776. Their second-moment bound has a floor s_N=O(N^.988 polylog N); using Markov directly loses the actual tiny volume of histories which beat that floor. Here the extensive exceptional history volume above any fixed multiple of s_N is exponentially small in k λ/|L|. We also obtain a quantitative entropy cost for any correlated relative-deck process preserving extensive transmission, and an order-one coherent separation between temporally locked and independently varied *genuine* winding bases at sub-Heisenberg duration.

Let d=N⁴, a=N^(-.9)/(2|L|), L the fixed logarithmic actual library at N=41ⁿ, k the prescribed number of marked dates. At each marked date use one common relative integer deck for both shores, actually M_(y+z) by the exact deck identity (4) of 32b63814…. For the reference distribution P the k shifts are independent uniform on a deck of size N². Between marks everything is as in that proof: any unmarked contractions and interposed unitaries, possibly predictable, do not increase S=||prefix||_F² and each preceding input is independent of the *current* fresh choice conditionally on the past.

## 1. Killed prefix and entropy

Fix a level s_N<R≤d. Kill a trajectory on first crossing below R, and define Z_j=S_j 1_{S_j≥R} just after its jth mark. In a killed history no subsequent S can rise. While a history is live, conditional loss at the next mark from a live pre-mark S is at least a(S−s_N)≥a(1−s_N/R)S. If unmarked contractions first push S below R it is already killed. Thus, writing b_R=a(1−s_N/R),

    E_P[Z_(j+1)|past] ≤ (1−b_R) Z_j,
    P{S_final≥R} ≤ (d/R)(1−b_R)^k ≤ (d/R) exp(−b_R k).                             (1)

These estimates also hold for a single common deck z_j used at every physical base x simultaneously, with S=∫||prefix(x)||_F² dν(x). Indeed before killing, the conditional trace bound integrates linearly with exactly the same s_N (ν a probability law); pathwise contraction at all x, and therefore of the integral, remains valid. This is not a bound for the supremum over an arbitrary continuum of bases. Consequently the pathwise greedy construction may minimize the **whole integral** over a single finite deck, independent of x. The same choice works without enumerating independent control words for different bases.

For any other law Q on these same k-shift strings with the same predictable background rule, let p=Q{S_final≥R}. The two-event log-sum inequality gives, with natural logs,

    D(Q||P) ≥ p[b_R k−log(d/R)] − h₂(p).                                           (2)

Indeed the discarded complement term is −(1−p)log P(Aᶜ)≥0 after separating the binary entropy. Since P is uniform on the k strings' product alphabet, the left side equals 2k log N−H_Q(z₁,…,z_k), equivalently the sum of mean conditional entropy deficiencies, regardless of disjoint-pair dependence, long memory or singular physical generation by a hidden parameter. The formula is stated for a fixed schedule (or an identically specified predictable rule with exactly k marks), before disclosing the shifts; additional randomness common to the experiment can be fixed or conditioned upon. With R=cN or R=N^.995 and k=N^(.9+ξ), 0<ξ<.1, the RHS for fixed p>0 is Ω(p N^ξ/log N). A deterministic set of strings retaining integrated extensive mass therefore has uniform reference mass at most exp(−N^(ξ−o(1))), not merely o(1). A process with o(kN^(-.9)/log N) total conditional deficit cannot retain extensive transport with probability bounded away from zero in this regime. This is a relative temporal entropy statement in the controlled native diagnostic. The original process need not have anything near the maximal deck entropy; no claim that its natural base satisfies this entropy budget is made.

## 2. A coherent native frame gives a sharp locked-versus-fresh contrast at sub-Heisenberg time

Suppose now the actual r≥cN orthonormal horizontal frame with common integrated polynomial-winding squared defect e²=N^(-1+o(1)) exists, exactly the unresolved converse hypothesis of turn-0150 2f75b7c3. At a frozen real base x use the symmetric lazy mean M⁺_x=(I+E_b Re R(H_b(x)))/2. This only mixes the actual gates and their corresponding inverse words together with the identity; its expectation is selfadjoint and 0≤M⁺≤I. The trace budget and (1) hold with these symmetric gates, since E and its exact block pinching are unchanged. Let F_x be the pointwise isometry of r columns and take T=k=floor N^(.9+ξ), 0<ξ<.1, strictly below Heisenberg time. Scalar Bernoulli on the spectrum and the actual frame's defect imply

    ∫ ||(M⁺_x)^k F_x||_F² /r ≥ 1−2k ∫Tr[F_xF_x* (I−M⁺_x)]/r
                                ≥1−O(k e²)=1−o(1).                                   (3)

If the *same* relative shift z is used on every date, the frozen product is Q_z(M⁺_x)^k Q_z*, with exactly the same full Frobenius transport as for the unshifted product, and (3) holds on Q_zF_x. Thus **every time-locked shift** retains integrated Frobenius mass ≥(1−o(1))r (regardless of its marginal distribution). For fresh relative shifts, in contrast, (1) says that outside a set of probability exp(−N^(ξ−o(1))) the *entire* integrated product mass is below N^.995. In particular its output on any frame, even selected after seeing the realized history, is at most that total. The deterministic integrated greedy selection gives the stronger O(N^.988 polylog N) bound on the same initial physical family.

For example with the very same initial unshifted F_x, compare the unmodified (3) output with a good freshly varied realized product P(x)F_x. The joint Hilbert L² reverse triangle gives

    (∫||(M⁺_x)^k F_x−P(x)F_x||_F² /r)^(1/2) ≥ 1−o(1).                              (4)

Thus the unmodified extensive hypothesis compels an **order-one operational separation** by temporal deck coherence, with no total-sector projector acting anywhere on a realized path. Even with marginal shift uniform at every date, a perfectly locked path and a genuinely independent path need not be remotely comparable on this observable. One may place the entire k-date diagnostic as a vanishing fraction of a Heisenberg window, with identity backgrounds elsewhere; more general histories remain covered by (1), but (3)'s positive lower explicitly uses the frozen symmetric unmodified mean. An arbitrary unmeasured deterministic U_N word is not equal to these means, and replacing every input/output transition by a compensating change of chart would cancel the gauge differences, as in 32b63814…. The original coherent horizontal-frame nonexistence and the signed unmarked correlation remain open.
