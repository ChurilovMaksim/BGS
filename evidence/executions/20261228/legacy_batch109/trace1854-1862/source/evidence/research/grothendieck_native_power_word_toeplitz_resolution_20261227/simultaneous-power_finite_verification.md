# Execution and independent review receipt: one spatial code for actual positive powers

Article: `hard_monitor_simultaneous_power_compressions.md` SHA-256 `207ceed2d6206fb6f34d11c969532943920f674bb444311d904eb6db041673de`.

Finite checker: `check_simultaneous_power_compressions.py` SHA-256 `7f1c567a8b368cbd89bfca9ae0107ab66a9922a64d852fe7dd7ac1944fd903e7`. Lean source: `HardMonitorPowerWindowFinite.lean` SHA-256 `579c86cb0df0ab79a981b7892442d9e04df4f64a2d3000b46d67e39c1291f16b`.

Independent analytic review: `audit_simultaneous_power_compressions.md` SHA-256 `9bc6f24c2266242143c5acf0562c61eb4caad09d99b8749642f006a12dd8fcf2` (exact article above). The mathematical target is one code for the *actual* positive powers of the native monitored contraction, not repeated use of a compressed one-step operator. For general contractions the article proves a known sine filtering factor with a dimension cost. Unfiltered polynomial approximation uses a fixed strict radius; no claim of an exact moment match or of eigenvalue transfer is made here.

## Finite replay, Python 3

Normal assertions-enabled execution exited 0 with this stdout (SHA-256 `8a1cc0abf9d1a2f691c8dd3c2a1e7cfed83dc9bd04000762ec6f826479c4c8a8`):

```text
PASS: common true-power, target dilation and Poisson-defect checks
arbitrary_magnitude_noise_same_code=7; exact_poisson_moments=525; negative_delay_feedback=4; negative_reversal_orientation=6; positive_sine_filter_corridor=1348; single_gram_true_moment_transfer=14; strict_noncommuting_unfiltered_powers=14; unit_delay_and_filtered_native_powers=56
Dense floating and exact rational tests are finite controls, not proofs of the native colored-subspace input or of unmonitored dynamics.
```

The `-O`, `-OO`, and `PYTHONOPTIMIZE=1` negative executions each exited 1 before reporting any tests. In all three cases the final diagnostic was:

```text
RuntimeError: Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.
```

Tests exercise exact rational telescoping, determinate negative controls and small finite matrix residuals. The checker does not verify native asymptotic dynamics.

## Narrow standalone Lean replay

`Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)`. The compiler exited 0, seven named axiom reports, no `sorryAx`. Complete output SHA-256 `f9f914fb83bbaefc101995accae9490609a41523ff67861a04b7fb1d2e7ad2ef`:

```text
'Bgs.HardMonitorPowerWindowFinite.bilinearDefectTelescopes' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorPowerWindowFinite.testedDate' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorPowerWindowFinite.noiseDate' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorPowerWindowFinite.sameOrbitBeforeFeedback' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorPowerWindowFinite.forwardPhase' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorPowerWindowFinite.gramLower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorPowerWindowFinite.finiteFeedback' does not depend on any axioms
```

These are finite scalar/integer and orientation lemmas, not a Lean formalization of the full analytic theorem or its native input.
