# Opposite exponential signs inside one constant-window no-shadow class

**Scope.** The original fixed-coupling odd-dimensional kicked cat, with \(1.9N\le m<2N\). The signed functional is the exact Weyl word-pair expansion of the unnormalized squared trace. The [fixed-block fibre selection](physical_fixed_block_thinned_exterior_20261208.md) found a positive subset \(E\) of exponential size and located a negative contribution in the full exterior. We show that its actual negative companion can already be chosen inside a genuine common constant-window no-shadow class. The cutoff mismatch density for this common host can be smaller than the original threshold. No assertion is made for the net mass of the full no-shadow class or the full pair law.

## 1. The host set and the shared window exclusion

Use the same fixed \(H\), named source anchors, physical fibre retention, and positive event \(E\) of the fixed-block argument. The source layout has \(k\sim m/(4H)\) anchors arranged in a triplet and otherwise doublets, with free gaps spread evenly. Let \(r\ge2\) be a sufficiently large integer fixed independently of \(N\). Retain both names of every \(r\)-th original source doublet and skip the triplet. There are \(\ell=k/r+O(1)\) retained names.

Define a host \(G\) by using only these names and requiring:

1. the same phase-blind displacement-fibre rule on each selected source word;
2. the oriented good source dictionary, an exact designated forward target occurrence for each selected word, and no other near occurrence in either orientation;
3. disjoint designated target blocks, with one local restriction: within each selected touching source doublet, the two designated target blocks must **not** touch in the same forward order on the cyclic target clock.

There is no full-cycle condition on the relative successor of the host. Nonetheless \(E\subset G\). In the positive event \(E\), two touching source blocks cannot have touching exact images in the same order: that would force a common directed successor in the entire source and target cycles, a fixed point of their relative permutation. Restricting the dictionary, retention and uniqueness conditions to fewer names preserves them. In particular removing other anchors cannot create an allowed touching target pair for the selected doublet.

For any forward relative lag, at least one of the two words in each complete selected doublet is more than \(D_0\) letters from a match: otherwise by uniqueness both would be at their designated positions and touch in the forbidden order. For a reverse lag every selected source word differs by more than \(D_0\) letters by the reversed-candidate ban. Original group/gap cells have length at most \(2.5m/k\) for large \(N\). Consecutive selected doublets are separated by at most \(3r\) original cells, including the cyclic wrap. Each new cell (from one selected doublet start to the next) therefore has length at most \(7.5r m/k\). A cyclic interval of length \(h\) contains at least \(h/(7.5r m/k)-2\) complete new cells. For \(h\ge120r m/k\) its mismatch fraction in any relative orientation and lag is eventually greater than \(.004/r\), since \(D_0/H\ge .149\) for the chosen \(H\). Thus every pair in \(G\), and hence in both \(E\) and \(G\setminus E\), avoids every near-common interval of length \(600rH\) or more at the common positive mismatch threshold \(\min(\delta_\tau,.002/r)\). The original ramp proof remains true at any such smaller fixed threshold.

## 2. A signed upper bound for the host

For any pure disjoint placement on the \(\ell\) names, let \(\alpha'\) and \(\beta'\) be its source and target cyclic successors. Write \(d\) for the number of cycles of \(\beta'(\alpha')^{-1}\). The ideal scalar-depolarized contraction has modulus at most \(N^{d-\ell}\), by the [exact wire calculation](physical_modular_switched_exterior_one_cycle_20261208.md), since each cycle trace of a unitary product has normalized modulus at most one.

The [relative robust tree bound](physical_robust_logarithmic_switched_20261208.md) works with \(N^{d-\ell}\) as its cap, rather than only when \(d=1\). If a named bad block is bypassed in both cyclic successions, first keep it fixed in both permutations: each succession changes by one transposition, and removing the newly fixed label after the two changes can increase the relative cycle count by at most one. Expanding one bad moment in matrix units costs at most \(N^4\), and eliminating a scalar depolarizer costs \(N\); with the possible extra wire cycle the cap grows by at most \(N^6\). The case with no surviving good moments is also covered by the trace norm bound \(N^2\). This estimate uses norm-contractive gaps and is valid inside the conditioned seeded argument. The same independent retained-word law and the same early relative error factors as in the fixed-block proof apply, with \(\ell\le k\). In particular there is no assertion of relative approximation to a possibly zero product of gap traces. We only need that the actual signed subtotal of the exact host cell has modulus at most
\[
   (1+o(1))a_N^\ell N^{d-\ell},
\]
uniformly over the pure target layouts, including the source dictionary and all robust target exclusions.

Drop all target restrictions for this upper bound. With \(T'=m-\ell H\), a cyclic order has at most \(m\binom{T'+\ell-1}{\ell-1}\) locations and gaps. The map \(\beta'\mapsto\beta'(\alpha')^{-1}\) is injective into the symmetric group on the names. The elementary cycle identity gives
\[
   \sum_{\pi\in\mathfrak S_\ell}N^{c(\pi)-\ell}
    =\prod_{j=0}^{\ell-1}(1+j/N)\le\exp(\ell^2/(2N)).
\]
Indeed the newest name either forms its own cycle or is inserted after any one of the existing names. Therefore for large \(N\),
\[
 |\nu(G)|\le 2m\binom{T'+\ell-1}{\ell-1}\exp(\ell^2/(2N)).
\]
The ratio \((T'+\ell-1)/(\ell-1)\) is at most \(5Hr+2\) for large \(N\). Dividing the logarithm of the last upper bound by \(k\) gives
\[
   k^{-1}\log |\nu(G)| \le r^{-1}[\log(e(5Hr+2))+1]+o(1),
\]
with a zero host trace interpreted as giving no obstruction to the estimate. Fix \(r\) large enough for the constant to be below \(0.1\), possible since \(H\) is fixed. The positive event \(E\) has real signed mass with logarithm divided by \(k\) at least \(\log(.89\cdot1.425)+o(1)>0.23\), by the exact fixed-block count. Hence its **disjoint actual** companion satisfies
\[
            \nu(G\setminus E)=-\nu(E)(1+o(1)).
\]
This is a cancellation between two exponential real signed budgets contained in one common no-shadow class. It does not evaluate \(G\) to polynomial precision, or say what the remaining pieces of the entire exterior contribute.

The [exact replay](../../computations/verification/physical_exponential_no_shadow_host_replay.py) checks shortcut deletion, cycle count weights, the local successor obstruction and the cyclic window bound. These finite checks are not a formalization or a spectral-law proof.
