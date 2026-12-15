# Marked logarithmic frame at the literal kick

TRACE-749. See the [maintained analytic proof](../../../mathematics/fixed-map/physical_native_marked_log_frame.md).
An independent audit checked both time orientations, the graph-transform
slope, the complete projected derivative (including endpoint terms),
the uniform logarithmic-lag packet bound, and the repeated-label Schur
normalization. Finite replay and Lean check only arithmetic controls,
not the analytic stable-bundle argument or any BGS limit.

Final snapshot local checks:
- Exact Python replay in ordinary mode and under `python -OO` produced
  identical SHA-256 `b189207f6caf61f6eaf44871ad478edd57aa6ca028aba7acb45df90810ff987b`.
- Lean 4.33.1 checked `Bgs/NativeMarkedLogFrameGuard.lean` standalone.
- Registry, source metadata, frozen-packet, repository structure,
  assertion-entry coverage and manuscript-reference checks passed.
- Final local Tectonic build: 430 pages; SHA-256
  `0d3bc823dff43df261412e4124c433ef76f39de9af38b35ed31036130d3707a7`.
