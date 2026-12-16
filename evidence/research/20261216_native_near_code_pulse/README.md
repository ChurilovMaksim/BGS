# Sharp near-code exclusion, geometric one-impulse sectors and exterior pressure

**Claims:** BGS-TRACE-800, BGS-TRACE-801 and BGS-TRACE-802. **Date:** 16 December 2026.

- [TRACE-800](../../../mathematics/fixed-map/physical_native_near_code_saturation.md) proves the finite-core scalar comparison grammar and uses the prior liftwise winding estimate to remove a saturated Boolean family of relative displacement classes. Outside that family any cyclic alignment differs at more than a fixed small multiple of m/log(2N) letters. The error concerns the whole displacement classes, not an ordinary, root-dependent Hamming selection.
- [TRACE-801](../../../mathematics/fixed-map/physical_native_one_pulse_sharp_discrepancies.md) proves positive absolute weight with zero signed limit for an actual one-discrepancy family at one synchronized rooting. Under arbitrary cyclic re-rooting the exact-one absolute mass is of order N; only o(N) signed mass is proved for that narrower selection. For the Boolean family with at most ceil(log²(2N)) differences the two classical-action halfcircle subtotals are opposite of order N and the net is smaller than every inverse polynomial. These are geometric pair selections in the exact unmodified trace, not sharp quantum projection insertions.

- [TRACE-802](../../../mathematics/fixed-map/physical_native_full_exterior_action_pressure.md) gives an exact classical-action harmonic law and the residue-dependent exponential canonical absolute pressure prefactor on the remaining exterior, as well as opposite actual signed halfcircle subtotals. It does not evaluate their unselected net.

Separate independent internal proof reviews checked the Green tail allowance, propagation and quarter-deck register, exact cyclic re-rooting and simultaneous-witness bounds; the physical positive mass witness, periodic transfer with moving sharp cuts, exact quantum phase factors, and the difference between signed and absolute normalizations. This is not external peer review. The separate Lean module formalizes the integer grammar leaf of TRACE-800 only, not the Green bounds, physical trace or any signed asymptotic.

```sh
python computations/verification/replay_native_near_code_and_pulse.py
python -OO computations/verification/replay_native_near_code_and_pulse.py
```

Lean 4.33.1 directly compiled `formalization/Bgs/NativeSevenCodeGrammar.lean`. The classifier prints only `propext`, `Classical.choice`, and `Quot.sound`. No admitted assumption is present. The full aggregate build has not yet been run on this prospective bundle.

The two replay outputs agree. They check 88,572 cyclical integer words against a bounded real difference, 121 exact bare one-pulse periods with 8,228 clock positions (31 period-four repetitions with a single different letter), the strict finite-window Green inequalities, the exact canonical moments 8/3, 4 and 361/60, and 2,810 finite endpoint weights plus 144 exact quadratic geometric-tail identities. These checks do not sample the physical trace and do not estimate the exterior signed residual.
