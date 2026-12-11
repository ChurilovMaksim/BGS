# Literal native clocks one through three: finite checks

The replay regenerates directed real action intervals and verifies the supplied lattice bases by exact arithmetic rather than trusting a reduction engine. Independent finite short-clock fixtures and explicit interval tests support the stated quantitative theorem. Neither these finite checks nor the full proved fixed-clock theorem give a Heisenberg-time limit.

```sh
python computations/verification/replay_native_pinned_joint_phase_law.py
python computations/verification/replay_native_literal_trace_support_recurrence.py
cd formalization
lake env lean Bgs/NativeLiteralJointPhaseLatticeGuard.lean
lake env lean Bgs/NativeLiteralTraceSupportRecurrenceGuard.lean
```
