# Native rotation meeting law: verification scope

[Proof](../../../mathematics/fixed-map/physical_native_rotation_meeting_deficit.md) · [Exact replay](../../../computations/verification/verify_bgs_rotation_meeting_deficit.py) · [Finite Lean arithmetic](../../../formalization/Bgs/NativeRotationMeetingGuard.lean).

Independent internal audit checked the ordered translation-graph count, finite cyclic gap pinning, the summable relative mixing error, and the treatment of the two exceptional offsets in coefficient norm. The signed meeting statement is derived for a fixed non-canonical compact weight and an Abel weight. No canonical distinct-no-meeting sign is inferred.

Run `python computations/verification/verify_bgs_rotation_meeting_deficit.py` and `python -OO computations/verification/verify_bgs_rotation_meeting_deficit.py` from the repository root. Both runs gave 3,072 exact pinned-loop intersections, 2,364 translation-defect cases, 332 contact-PGF coefficient comparisons, and the canonical and signed-constant checks. The logs were byte-identical (SHA-256 `35dd397f92b46c7239750b1aec3db75c4554cac0f844b22cfedf418942e0fce2`). The tests use integer and rational fixtures, not a simulation of the physical limit.

`lean formalization/Bgs/NativeRotationMeetingGuard.lean` was compiled with Lean 4.33.1. Its five guards check the finite rank defect arithmetic, bandwidth separation and signed constants only, not the analytic theorem.
