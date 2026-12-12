# Signed half-lattice carry turns and finite parabolic pair bounds

Run `python computations/verification/replay_native_literal_signed_carry_turns.py`
and `python computations/verification/replay_native_literal_parabolic_canonical_lower.py`
from the repository root with assertions enabled.

The first is a standard-library exact calculation of 31,727 carry states
and 4,687,965 transitions, with directed rounding and explicit signed
complex discs at the stated finite clocks. The second certifies the
canonical weight and CUE comparator used in the sharper finite lower.
Neither is an extrapolation in dimension or a floating eigensolve.
Independent proofs separately checked the exact Weyl phases, chirp,
filter correction, spectral transport and positive-density bound.
