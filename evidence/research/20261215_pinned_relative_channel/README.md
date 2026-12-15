# TRACE-763: complete native relative channel

15 December 2026. The maintained proof establishes operator-norm
convergence of the nonidentity graph compression to a trace-class
integer-cover word operator for the original fixed kick. An independent
proof audit checked the exact ordinary-Weyl filter, input/output
projection and center average, the nonzero-chord null sets, central
source uniqueness, and the leading coefficient. This is a monitored
single-step channel, not the unmonitored form factor.

Run `python computations/verification/replay_native_reflection_graph.py`
and repeat with `python -OO`. Script SHA-256:
`cb384dfe92e141e340af22ec8cf915c172ac0bbcf0fc045d8dfbaeeb9bc388ee`.
The external normal and optimized receipts matched exactly at SHA-256
`9327d7a4763a2da53554f22e6777e9fcd776b1423f189556146fba9f8a388390`.
At 215 decimal digits, 957 direct relative CP kernels from the
modular change of variables agree with the doubled adjoint matrix at
\(N=3,5,7,9,11\) to \(4.25\cdot10^{-217}\). The four leading
raw entries at each of \(N=3,5,7,9,11,19\) match their alias-aware
finite sine slope up to \(1.68\cdot10^{-79}\) after division by the
literal kick. Exact integer replay includes 57,060 monomial rows,
172 negative raw alias signs, 252 off-graph zeros, 24,336 ordered
word pairs, 2,748 integer endpoint matches and 6,727 modular
rank-one support checks. These are finite identities, not observations
of the asymptotic operator norm.

The file `formalization/Bgs/NativePinnedRelativeChannelGuard.lean`
(SHA-256 `b6e8a87f244955bbc9a25a0f476550b3b5760c2bcb28d2dd7df5e553c411088a`)
compiled with Lean 4.33.1. It covers integer phase doubling, unique
nonwrapping source, the force floor, and the first horizontal inputs.
It does not formalize Weyl calculus or operator-norm asymptotics.

Independent Tectonic 0.17.0 build: 437 pages, SHA-256
afe5eef34a72dc6ffd7a161617ec8f07e6abb79ad0b05e6b27a7947ec82c8063.
The maintained build gate passed with immutable input files.
Registry, metadata, canonical repository and text-byte checks passed.
These are packaging and consistency checks, not mathematical certificates.

Final combined manuscript: local Tectonic 0.17.0, 437 pages,
SHA-256 058966208c7e60784026e987baf5aa366f4451a927cbf2a4c417e453ccb2de88.
Registry, metadata, canonical repository and maintained text checks passed.
