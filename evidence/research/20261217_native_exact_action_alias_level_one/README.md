# Reproduction: original-clock action aliases and a marked amplifier

[Exact amplifier](../../../mathematics/fixed-map/physical_native_exact_geometric_level_one_amplifier.md) · [Single-layer and all-alias theorem](../../../mathematics/fixed-map/physical_native_raw_action_layers_and_alias_projection.md) · [Hash receipt](receipt.json).

On the original fixed-strength map this packet proves a marked level-one amplifier and an exact alias projection. The nonzero marked charge has an explicit leading asymptotic on the 41-power tower; the unmarked value is the projected zero mode and is not evaluated.

Run `python -B computations/verification/replay_native_exact_action_alias_level_one.py` and `python -B -OO computations/verification/replay_native_exact_action_alias_level_one.py` from the root. Outputs are byte-identical. The finite replay checks 171 low-clock rational Gauss charge tests, the directed derivative enclosure, 66 canonical edge checks and 1,224 tiling checks. The analytic bundle, transfer and contour results are in the proofs, not replaced by this replay.

Independent internal audit checked finite-(s,m) heat trace cutoffs and exact transpose/period normalization, the conversion from sqrt(h) to N^(-1/2), the signed derivative orientation and endpoint Taylor, and the original-clock projection with its zero-mode scope. No Lean certificate or external referee report is asserted for these proofs.
