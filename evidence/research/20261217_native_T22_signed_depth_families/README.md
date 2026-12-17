# Signed depth families of the literal finite T22 trace

This records exact rational evaluation of the finite signed quadratures, closure counts, and strict guard arithmetic underlying [TRACE-810](../../../mathematics/fixed-map/physical_native_41_n33_T22_signed_depth_families.md). Independent checks cover the alternating phase, rank-two unit lifts, root/clock conditioning, chronological wrap and ties, stationary sums, exceptional subset sieve, and finite tail. The local verifier uses only Python's standard library. Run both

    python computations/verification/replay_native_41_n33_T22_signed_depth_families.py
    python -OO computations/verification/replay_native_41_n33_T22_signed_depth_families.py

from the repository root. The runs must have identical stdout and exit successfully. They reproduce finite algebra and rational interval guards for the analytic proof; they do not diagonalize the physical map, establish all analytic estimates by computation, or certify the open full signed trace. No Lean proof for this specific theorem is claimed.
