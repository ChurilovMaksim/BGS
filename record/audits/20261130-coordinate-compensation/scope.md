# Raw reconnection coverage and signed compensation: scope and finite replay

30 November 2026. Independent internal mathematical review covers the low-order repair and the two-sided logarithmic size of the two signed subseries in the [companion note](../../../mathematics/fixed-map/raw_reconnection_coverage_and_signed_compensation.md). Its cancellation input is the separate [protected-suffix theorem](../../../mathematics/fixed-map/sparse_edits_partial_matching_theorem.md) at no unmatched positions, not a new matrix estimate. The rotation exclusions and the grouping have been kept as explicit conditions.

The [previous growing-order long-arc source](../../../mathematics/spectral_research/proofs/research_round5_2026_10_21/dual_directed_encounter_growing_order_cancellation.md), section 7, already proves positive coherent mass per prescribed long, distinct-port diagram and its compensation within the appropriate signed class. The new size statement is for the aggregate all-arcs strict class at a specific square-root cutoff: both opposite-sign pieces have logarithm of order \(\sqrt N\log N\). The lower proof uses an explicit factorial family of one-cycle matchings and a deterministic output-cut recovery argument. It is not a novelty claim for unitarity-based compensation itself.

The raw coverage result concerns a **union with the admissible class**; the raw class alone need not have negligible signed mass. Its few-jump repair is a deterministic chain completion with no assumption about the minimum original block length or visibility. It uses the ordinary regularity exception as an absolute bound only on extra members, not as a replacement for the whole signed sum.

Replay from the repository root with `python -O computations/verification/bgs_raw_reconnection_replay.py`. See [observed output](result.json) and [receipt](receipt.json). All tests are finite, deterministic standard-library exact integer/rational checks, with failures active under `-O`:

- `repeat_subword_rank`: 21,088 graphs for rank of coincident cyclic substrings.
- `raw_repairs_short_proper_empty_peak_ratio`: 3,005 raw repair controls, including 2,711 with short blocks, 2,893 with a nonempty proper pinned set, and 110 with no pins; the maximum observed ratio of resulting to original cuts is the displayed rational fraction. This observed ratio is not an analytic bound.
- `one_cycle_generations_and_recovery`: generated 1, 3, 21, 231 and 3,465 distinct one-cycle matchings through twenty endpoints, then checked exact output cut recovery in 212 regular finite instances. This does not approximate the trace at physical large dimensions.

No formalization of the analytic estimates, external peer review, or priority is claimed. The full signed Heisenberg comparison, all-order factorial moments and BGS remain open.
