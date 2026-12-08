# Finite checks for the all-lag half-clock threshold

The [maintained proof](../../../mathematics/fixed-map/physical_half_clock_signed_collision_20261208.md) bounds one once-counted signed geometric subtotal above half a clock, and separately proves exponentially large absolute ambiguity at half a clock. Neither concerns independently translated Weyl histories.

Run:

    node computations/verification/physical_half_clock_collision_replay.cjs

The finite safe-integer deck calculations check 16,157,792 literal root-pair comparisons through period four and 30,776 subgroup points through period five. The Fourier constants use exact BigInt Gaussian integers. No physical phases are evaluated in this replay, and the proof is not formalized in Lean.
