# Short-loop proof controls

Proof: [exact overlap and signed one-link kernel](../../../../mathematics/fixed-map/physical_native_short_loop_overlap_and_signed_kernel.md).

```sh
python computations/verification/replay_native_short_loop_overlap.py
```

The exact independent Python replay verifies cyclic bookkeeping at variable
cut lengths and the signed moving-frame ribbon formula after clearing the
growth multiplier. It does not evaluate the original numerical spectrum,
formalize shadowing or imply the marked transfer estimates.
