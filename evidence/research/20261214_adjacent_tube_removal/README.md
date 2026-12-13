# Adjacent signed Weyl tube removal

- BGS-TRACE-688. [Analytic proof](../../../mathematics/fixed-map/physical_native_adjacent_tube_removal.md).
- Independent audit: lifted finite-grid stationary phase, endpoint midpoint signs and modular seams, unnormalized coherent-projector trace norm and fixed vectors across clocks, arbitrary bounded fibres after summing physical aperture rows, and hard-mask boundary degrees.
- Replay `python3 computations/verification/replay_native_physical_adjacent_tube_removal.py` checks 297,976 additive residues, 297,976 Weyl product signs, 156,492 seam entries, 1,120 bare four-sheet entries, and 1,764 exact cyclotomic permuted rows. The separate 120-digit literal check of 588 apertures and 1,176 rows is a finite numerical diagnostic, not interval arithmetic.
- This controls a signed adjacent Weyl-label subtotal, not the remaining primitive orbit pair graph or the original full form factor.
