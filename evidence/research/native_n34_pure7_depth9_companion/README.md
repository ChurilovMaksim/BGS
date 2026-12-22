# Native pure inverse-rail depths 9 and 9–13: exact finite replays

The [alternating proof and all-word synthesis](../../../mathematics/fixed-map/native_n34_sixth_parallel_pure7_depth9.md) and its [nonalternating companion](../../../mathematics/fixed-map/native_n34_sixth_parallel_pure7_depth9_nonalternating.md) use the true finite chronological window and are disjoint at depth 9. The 9–13 corollary counts the existing [TRACE-1011 result](../../../mathematics/fixed-map/native_n34_sixth_parallel_pure7_all_words.md) exactly once. No sign is assigned to depth 9 alone. The replays check exact finite combinatorial and arithmetic guards; they are not an asymptotic proof or a numerical replacement for the chronology.

    node computations/verification/replay_native_n34_sixth_parallel_pure7_depth9_alternating.cjs | cmp - evidence/research/native_n34_pure7_depth9_companion/alternating_expected.json
    node computations/verification/replay_native_n34_sixth_parallel_pure7_depth9_nonalternating.cjs | cmp - evidence/research/native_n34_pure7_depth9_companion/nonalternating_expected.json
