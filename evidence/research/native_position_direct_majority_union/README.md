# Direct majority alignment in the canonical position basis

**Scope:** BGS-TRACE-983. At literal \(\tau=10^{-80}\), on the un-erased original
zero-boundary map and every fixed positive compact \(m/N\) band, the direct
cyclic union with at least `ceil(201m/400)` position matches is the exact
cyclic contribution up to exponentially small error. This verifies a direct
slice of TRACE-356; reverse alignments, the half-width boundary and the
strict far signed contribution remain open. No remote CI or publication
claim is made by this receipt.

The independently reviewed proof checks the direct Ward contraction, finite
coset reduction, the completed-cycle small-component count, the common
folded seam, and first-unsafe-equality contraction on arbitrary entangled
inputs. The companion argument is used inside every low-order intersection,
not as a pairwise-only substitute for signed union counting. The reviewer
checked the precise native fixed-power entry ceiling and the one-step
mixing bound in the maintained sources, the cross-coset deficit \(1/40400\),
and the exact arithmetic guard \(2^{200}<10^{63}\). The folding mechanism of
TRACE-937 is prior work in the relative bases, not a basis-transfer theorem.

Base: main `eaf9884e3bba1ab942c6df9b3a82202769fea8f8`, verified tree
`a1f3cc1a658f5fd3b7a12cb8c89dcdaae70f0a0d`. On 20 December 2026 both
invocations ran using Node 24.24.0 and returned byte-identical stdout:

```sh
node computations/verification/replay_native_position_direct_majority_union.cjs
node --no-opt computations/verification/replay_native_position_direct_majority_union.cjs
```

Source SHA-256: `b30423cb3967f38d4069884a9ad3fefa194552e7998ba5c872285ec8149ac59f`.
Stdout SHA-256: `e6500f7539de120aea157d1ffd4faaf2ee26fe0a4d2c6b55ee18c1621aa9ec7f`.

```json
{"folded_two_shift_paths":274688,"folded_multi_shift_paths":397312,"strong_connected_checks":1502,"strong_extra_disconnected_checks":6694,"companion_gram_entries":2816,"exact_multi_shift_intersections":36,"ward_rate_integer":"PASS"}
```

The standard-library replay uses Gaussian integers after clearing powers of
5, with a two-state unitary, folded strand counts at most four, and clocks
at most nine. Structural checks additionally use up to six strands per
shore; the companion Gram uses group sizes at most five and powers at most
four. It certifies the enumerated finite identities, not the native
asymptotic onset, the analytic theorem independently of its proof, a Lean
formalization, or the open far sum.
