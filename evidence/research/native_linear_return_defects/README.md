# Native linear defect cancellation via a Schur logarithm

## Scope

For the literal original fixed-strength uncut map, the signed near-match subtotal excluding rotations is o(1) up to cN/log N defects across all return counts. At macroscopic counts the unmarked original physical sum admits any common threshold with fixed B/k<1/2 on the test band. The exact equal-occupation sector permits arbitrary norm-bounded trace marks and every fixed B/k<1/2 on macroscopic bands; there is no corresponding claim for unrestricted marked totals. None of these estimates determines the full signed band or a fixed-strength Sine2 law.

- [Analytic source 1](../../../mathematics/fixed-map/physical_native_linear_hamming_schur_log.md)
- [Analytic source 2](../../../mathematics/fixed-map/physical_native_return_intensity_and_replica_overlap.md)

## Independent internal review and exact controls

Analytic proof and independent internal review only; not external refereeing.
The [finite replay](../../../computations/verification/replay_bgs_native_linear_defect_exact.py) checks exact toy identities, not the native asymptotic.

```text
300 exact scalar factor, feedback and half-plane identities
Finite toy controls only; no native spectral computation.
85752 exact shifted residue, amplitude and row-budget controls
69888 exact finite cyclic replica mask controls
147 exact scalar-Schur threshold inequalities
Exact length-four/five residue minima: (6, 37), (22, 187); scalar derivative > 1
Finite arithmetic only; no native spectral computation.
Finite arithmetic only; no native spectral computation.
```

Ordinary Python and optimized runs agree. No native spectral computation or Lean proof is claimed.
