# Finite coherent marked-energy bounds for the original map

The [finite all-time comparison](../../../../mathematics/fixed-map/marked_energy_finite_all_time.md)
controls the normalized root energy for both signed marks at the prescribed coupling.
The [bounded-weight arbitrary-time readout](../../../../mathematics/fixed-map/marked_uniform_readout_and_rounding_barrier.md)
is separate from its explicitly altered-quantizer counterexample. None
of these results establishes the original spectral limit.

From the repository root, reproduce these checks with:

```sh
python3 computations/verification/marked_energy_20261210/replay_marked_energy_finite_all_time.py
python3 computations/verification/marked_energy_20261210/replay_marked_sibling_109.py --verification-dir computations/verification
python3 computations/verification/marked_energy_20261210/replay_primitive_edge_operator_tail.py
```

The first fixes the exact Fourier bounds and compares sixteen small
physical matrix words at 112 digits; eight are stress tests at a
larger, nonphysical coupling. The second runs prior exact certificates
and propagates their rational sign margins for three huge physical
dimensions, without diagonalizing any such matrix. The third compares
the finite Weyl first variation with its Duhamel enclosure for fifteen
dimension/cutoff pairs; this is not a trace or eigenvalue calculation.
`finite-matrix-replay.json` and `early-edge-tail.json` are dated evidence
from the isolated pre-integration script paths, before adding the
repository import of the maintained Fourier builder. They are not
source hashes for the later integration files.
