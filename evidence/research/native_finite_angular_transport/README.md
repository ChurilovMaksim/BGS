# Literal native finite angular transport

**Scope:** BGS-TRACE-982, for `N=41^30` and `N=41^31`, literal
`tau=10^-80`, original zero-character matrix. Exact guard over the
analytic one-step nuclear comparison and the resulting circular
transport and half-mean adjacent gap estimates. No numerical
diagonalization, erasure-sign result, CUE benchmark, or tower limit.

Base: main `9d4595d93a04ffa05bb4387b28fa042c0f322cbb`,
verified source tree `f8747ce3065e3975af29c56957c9a34377ee25b1`.
On 20 December 2026 both equivalent invocations were executed in the project
environment (ordinary and optimization-level 2, using stdin with the
byte-identical verifier source because the review workspace was read-only).
Both returned success and byte-identical stdout.

```sh
python3 computations/verification/replay_native_finite_angular_transport.py
python3 -OO computations/verification/replay_native_finite_angular_transport.py
```

Source SHA-256: `11de2ec0c69eae739be8ed9f1acca4883598936cd510eb4371c01b453b855d0b`.
Stdout SHA-256: `5b1d41bd21ea7b74d087ab155a91ae9f3b390e84052360c05200a36c324281c1`.

```
n=30: eta < 81/10000000000; half-mean adjacent gap fraction > 27439/31250
n=31: eta < 11/5000000; half-mean adjacent gap fraction > 109747/125000
```

This checker uses standard-library integer and rational arithmetic; the
upward square roots are computed with integer square root at precision
`10^100`. The finite replay covers cutoff guards, recomputed modal
constants, and the final endpoints. The native algebra and one-step
transport reduction are separately proved and internally audited.
