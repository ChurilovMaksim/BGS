# One clean winding block: exact finite controls

The threshold proof concerns the literal pinned map and arbitrary translated kicks in the isolated aperture. The finite singular-value enclosures below are for the actual compressed product, not for a full periodic trace or for the signed displacement test at the Planck radius.

## Checks on 14 December 2026

Each Python script passed in both normal and -OO modes with identical output on Python 3.12.16. Both use only the standard library. Run each file from the repository root with python PATH and python -OO PATH. Lean 4.33.1 compiled the standalone guard directly, not a full Lake build.

* Exact rational aperture replay: 1,920 cycles and 60,672 edges. The 45,472 retained edges included 25,516 nonzero gauge shifts and 7,648 cases outside the centered cell after scaling. This tests the integer lift, periodicity, selected-edge aperture, affine update and parity identity, not the values of the physical path amplitudes.
* Finite physical singular enclosures: the single length is the floor of log base lambda of N, the double length the ceiling of twice this logarithm. Columns count non-scalar singular values in [1-error,1], with the rest in [0,error]. The verified error is 4 B tau N < 10^-70 throughout. The perturbation transfer in U7 does not hold with a uniformly small error as N grows.
* Lean: exact integer coordinate change, affine recurrence, even remainder for the Weyl gauge change, and uniqueness of a small multiple of N. No analytic estimate or limiting statement is claimed as formalized.

| N | single length | double length | single count | double count | double plus four count |
| --- | --- | --- | --- | --- | --- |
| 127 | 2 | 6 | 4 | 0 | 0 |
| 257 | 3 | 7 | 4 | 0 | 0 |
| 511 | 3 | 8 | 14 | 0 | 0 |
| 1021 | 3 | 8 | 56 | 0 | 0 |
| 2047 | 4 | 9 | 40 | 0 | 0 |
| 4093 | 4 | 10 | 158 | 0 | 0 |

## Source SHA-256

```text
3f957c619b8eddc8808d199d8095042d6f392a4df2a6dbd89d5d40b5817d0764  computations/verification/replay_native_uncentered_deck_aperture_exact.py
1c3722b7e70456b3d4a96eba5f08f89e503d7a27e37641915abe46f4ae7236d5  computations/verification/replay_native_clean_blank_singular_certificate.py
ded71d55385c3d869adf736e8b78a472f2bc149e784378811b8ac6083aaf79dd  formalization/Bgs/NativeUncenteredDeckGuard.lean
```
