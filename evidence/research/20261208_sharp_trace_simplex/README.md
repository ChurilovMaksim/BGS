# Sharp trace simplex arithmetic and three-anchor replay

- [Proof and scope](../../../mathematics/fixed-map/physical_sharp_trace_simplex_20261208.md)
- [Exact replay](../../../computations/verification/physical_sharp_trace_simplex_replay.py)

From the repository root, run:

    python3 computations/verification/physical_sharp_trace_simplex_replay.py

Expected output:

    PASS: 468 CUE Vandermonde moments, 1170 finite cumulative identities, 4446 Gaussian-integer empirical variances, 101878 disjoint anchor placements and 38166 short-overlap placements.

The replay uses integer arithmetic throughout. It expands the Vandermonde density independently in small dimensions and checks the signed subset moment, compares the closed cumulative expression with direct sums over positive compositions, verifies the centered variance on finite spectra of fourth roots with arbitrary multiplicities in the tested range, and checks the clock geometry with modular interval masks. Running Python with `-OO` explicitly refuses to proceed. These checks do not certify the physical kick estimates or factorial convergence; no Lean verification is claimed for this packet.
