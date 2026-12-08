# Fixed-block fibre selection in the signed exterior

The [maintained proof](../../../mathematics/fixed-map/physical_fixed_block_thinned_exterior_20261208.md) calculates an exponential positive signed subset and the opposing leading exterior contribution. The original coefficient sum and the map are unchanged; the hard selection is part of the proof's event definition.

Run the exact standard-library replay from the repository root:

    python3 computations/verification/fixed_block_thinning_replay.py

Coverage: 421,692 weighted words and independent permuted convolution, 276 strict prefix overshoots, exact rational fibre and normalized law comparisons, 2,000 Weyl conjugations (1,612 with a nontrivial discarded phase), and 3,536 exact squared-modulus Hölder comparisons. This checks finite identities rather than the analytic estimates, the net microscopic pair law, or a new Lean certificate.
