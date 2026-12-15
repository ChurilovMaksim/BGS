# BGS-TRACE-771: Extensive compensation in free-time hard three-port apertures

15 December 2026. Internal independent review checked exact free-time once-counting in the full affine box, growing-support uniform estimates for the literal coherent/comb coefficients, the two positive gates, and exact nested logarithmic compensation. The exterior comparison uses the prior unconditional O(N/log N) trace-energy bound; it neither evaluates the O(1) remainder nor assumes CUE.

Run `python computations/verification/replay_native_free_time_apertures.py`
and repeat with `python -OO`. Both runs matched byte for byte with
Python 3.12.16 and SymPy 1.14.0; mpmath 1.3.0 is used only for the
printed diagnostics. Source SHA-256:
`205239f335023a405d2f0de46544b8987a25044f85820804fc23ddb791852a9d`.
Stdout SHA-256:
`255fba7e8397ba1a66c1b2265a8d08e8e3e903848676352598599c625bbcfc93`.

The exact replay covers 9,462 free clock, inverse, and cyclic start
identities at periods no greater than 94; 25 polynomial-density
leaf area identities; the three-seam half-density and Jacobian;
the fourth tent moment \(46117/3360\) and free timing normalization;
and the rational error-rate and nested logarithmic coefficients.
These controls do not test physical orbit cancellation.

The module `formalization/Bgs/NativeFreeTimeApertureGuard.lean`
(SHA-256 `b1311589be3dde2adca301d3b0f9db7def82195436f32a5311ed7e8e060e8bc7`)
compiled directly with Lean 4.33.1. It checks free translation,
inverse, fourth-moment, and rate identities. It does not formalize
the analytic dynamics, the trace estimates, or a full form-factor limit.

Proof-source SHA-256: `8e71f1d215457182cbf480024db16c5e8eeecbca1de75b597fa0842c630524bb`.

The separate stable-dominant core and collar are also included. The
finite replay checks their small phase and wide cone factors, with a
numerical diagnostic core coefficient 4.3786265312955726182e-6.
No disjointness relative to the other gates is asserted.

The final combined canonical manuscript built independently with
Tectonic 0.17.0, using pinned Pandoc 3.12.1 for source gates.
It has 439 pages, PDF SHA-256
`6125f67bd82a70e9adc1a1d49d3010ab5bd6426e6c57ab7b32bd5855eafc6c05`.
The fixed and growing AP and free-time summaries are on pages
319–320. The strict reference check found 685 labels and 265
references with no unresolved or duplicate labels. Both AP
replays and the shared free-time replay matched in normal and
optimized Python, and all three finite Lean guards compiled
directly with Lean 4.33.1. The 834-claim registry, 89-record
metadata audit (803 negative controls), repository structure,
maintained text, generated views, frozen packet check, and both
historical source seals passed locally. This is not a hosted CI
run or a rebuild of all Lean dependencies.
