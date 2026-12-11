# Local verification receipt, 11 December 2026

**Scope.** This is a fixed-coupling forward position-renewal packet. The notes
are mathematical proofs conditional only on the stated earlier project
semiclassical inputs; the exact finite checks below do not verify WKB or
Heisenberg limits. No novelty or external peer review claim.

- \(k_a-1\) has a \(5\cdot10^6\tau\) pointwise bound uniform in classical
  time, positive real-part lower bound for the limiting forward resolvent,
  and eventual fixed-compact-bidisk invertibility; sufficiently high-order
  regularized trace logarithms converge. No near-boundary dimension-uniform rate.
- Fixed unequal bidegrees of the actual unnormalized forward trace logarithm
  vanish. The proof uses the quadratic signature to close lengths one and two.
- The balanced *mean-zero* fixed coefficient \((2,2)\) has a positive
  all-odd limit between \(0.0015\tau^3\) and \(0.0017\tau^3\).
  The full uncompressed coefficient is \(1/2\) plus this mean-zero value.
  Unmodified trace-square on Heisenberg scales is not inferred.

## Replays

From the repository root:

    python3 computations/verification/forward_position_distortion_replay_20261211.py
    python3 computations/verification/native_forward_two_two_replay_20261211.py
    lean formalization/Bgs/ForwardBalancedTwoTwoNumerals20261211.lean

Verified exit zero for both Python scripts and Lean **4.33.1**, standalone Std.
The first script checked 640 cone recurrences, 42 exact toy resolvent principal
minors, and the finite \(N=3\) genuine-grid \(K_{12}\) lower bound \(>0.57\).
The second script checked the direct ordered Fourier word sum against a
separate dynamic aggregation at all necessary positive and negative modes.
For positive mode one the cubic rows contained 8 and 9 nonzero words of
weights \(-342160-26880i\) and \(749760+63320i\). A separately enumerated
175 one-step quartic paths reproduced exactly the **prior** TRACE-108 coefficient.
All 300 unordered two-clock quadratic signatures through clock 24 were distinct.
The Lean executable guard exhaustively evaluated all positive modes 1 through 4
for all degrees 1 through 3 by solving the final label rather than listing all
words. Four scalar integer identities/inequalities were checked by kernel
reduction with no axioms. The executable guard is not an end-to-end Lean
formalization of the physical theorem.

## Input file digests (SHA-256)

- compact note: 78b4cd06c9bd05039fd540e578fa32b90f4c51ee2fe37549d6ab23630edf52dc
- unbalanced note: 91b5bef08af014dc1b22ce4d86e3b07d88ea714895e336f534d7b46da04c1479
- balanced note: 8ff67640cbe447a0377fd297efaf4ba229aa0c4b894eb6b55e0dd8ed67d1561b
- distortion replay: 821e0119ca6ea67de69d4a1c89ce1f9c9c49e24700053d66459046d8b3fc4a21
- two-two replay: 67db822428ad276a225689f1c55fc328fd5b7edc4dcea5284d0ff01e52dfa284
- Lean numerical guard: 98ee2b4e32747dc46e3ea7cef0eaf2de5764eb2d12edbc3bd58942b20dba3263

Prior fixed-power phase separation, plane-flatness, the expansion of the
forward renewal bridge, and the one-step negative quartic are attributed in
the notes. Internal review of live main and claim-ID allocation belongs to
the integrating branch; no remote state was changed in this local replay.
