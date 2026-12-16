# All native three-cut timings: verification scope

The exact replays cover cyclic offset reconstruction including ties and the seam, two-period subgroup arithmetic with noncoprime periods, exact short-clip phase controls, and independent wrapped finite subgroup packing. They are finite controls, not proofs of the asymptotic band result.

- [all times three cut chronology](../../../computations/verification/verify_bgs_all_times_three_cut_chronology.cjs): byte-identical normal and strict replay, output digest `8cd6611250a16f5ec52ff685c92b1ef6cac089c3ef21d09627ccf93d4c044ccd`.
- [two short wall rational](../../../computations/verification/verify_bgs_two_short_wall_rational.cjs): byte-identical normal and strict replay, output digest `d5727b072dd1ada9f47003191eaf684a068f3c92f52963928cfc9155fe304c56`.
- [subgroup short returns](../../../computations/verification/verify_bgs_subgroup_short_returns.py): byte-identical normal and strict replay, output digest `8dfa1a8ab06893868d309d1b88503757ee4af8a1c1f1e9ef86eef651bb3395db`.

[Main proof](../../../mathematics/fixed-map/physical_native_all_times_three_cut.md) · [Lean timing and exponent guards](../../../formalization/Bgs/NativeAllTimesThreeCutGuard.lean).

Independent review checked actual paired weights, once-counting, all-long log-scale Gibbs transfer, one-short same-orbit phases and width, double-short distinct-centre packing and the common hierarchy. The all-long and one-short envelope supports are disjoint; no small signed weight for arbitrary raw subsets is inferred.
