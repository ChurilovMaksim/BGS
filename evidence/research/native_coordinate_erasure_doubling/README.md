# Native coordinate-erasure depth doubling

**Scope:** BGS-TRACE-981. Replays a nonzero bare residue at (N=41);
not the real sign or quantitative size of the literal doubling derivative.
The coupling transfer is analytic in the proof, not a floating-point
evaluation. Haar expected-energy limits are likewise analytic and are
not certified by this finite program.

Base: main `c7c0963c944ff17a079fc778aaa80c7f33e4fda1`,
verified source tree `09478465f5fb9ed7cbe2bae0288231a3b2bc67ac`.
On 20 December 2026 both equivalent invocations were executed in the project
environment (ordinary and optimization-level 2, using stdin with the
byte-identical verifier source because the review workspace was read-only).
Both returned success and byte-identical stdout.

```sh
python3 computations/verification/replay_native_coordinate_erasure_doubling.py
python3 -OO computations/verification/replay_native_coordinate_erasure_doubling.py
```

Source SHA-256: `95332685e84574f2ae3487ac9e8097f9b4a00d7447008e9c923af2bbb1f38eae`.
Stdout SHA-256: `c294e68d6f88845ad0bb6b65d54329a7d04a0c0fa73b23494d1f6f25d77e9165`.

```
BGS native erasure doubling N=41: 41 ports, clocks 52..71, F_83
normalized clock residues: 55,18,41,69,58,66,32,60,16,67,17,16,51,4,64,15,66,26,19,43
weighted bare residue: 66
```

The program uses standard-library integer arithmetic only; matrix size 41,
at most 71 powers, both conjugate phase embeddings, all 41 Jacobi
deletions, and separate direct compression checks at clocks 1, 52 and
71 for port 13. An independent internal replay gave the same normalized
clock vector and residue. Neither replay tests large dimensions, computes
the physical derivative numerically, or estimates the signed native limit.
