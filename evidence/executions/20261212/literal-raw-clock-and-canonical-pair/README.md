# Actual literal raw clock bands, canonical pair discrepancy, and exact-prefix limits

Run from the root with assertions enabled:

- `python computations/verification/replay_native_literal_raw_clock_bands.py`
- `python computations/verification/replay_native_literal_canonical_pair.py`
- `python computations/verification/replay_native_literal_raw_grouped_fourth.py`

The first exhausts the relevant exact modular return residues and
reconstructs the raw Weyl average and finite bands. The second uses
directed integer arithmetic, two independently enclosed Fourier moment
meshes, and the complete CUE subtraction. The third rebuilds the raw
symbols independently, checks exact modular covariance and groups the
fourth-moment upper bound across 46,415 and 47,780 output classes.

These are certificates for two exact physical finite dimensions, not
floating diagonalizations. The comparison spectra that preserve the
exact logarithmic scalar prefix are separate from physical quantizations.
The all-start asymptotic Gram estimate and both comparison constructions
were independently checked analytically.
