# Checks for the maximal-center hard-trace sign

**BGS-TRACE-991.** The maintained [proof](../../../mathematics/fixed-map/native_maximal_hard_trace_sign.md)
and its coefficient, sign, and remainder calculations were independently
reviewed. The finite-coupling sign is proved analytically, not simulated
at large dimension.

From the repository root, run
```sh
python computations/verification/replay_native_maximal_hard_trace_sign.py
python -OO computations/verification/replay_native_maximal_hard_trace_sign.py
```
The [receipt](expected.jsonl) checks the 32 native seeds, all five
residue intersections, 800 primitive-character cases, 100 clock-count
inequalities, seven small exact conic energies, and the rational
remainder guard for all \(n\le25\). Neither the executable nor the proof
concerns the weighted \(q\)-terminal at nonzero coupling.
