# TRACE-764: actual half-clock reflected relative decks

15 December 2026. Independent proof audit checked the common cap,
absolute lattice-slab and tail estimates, exact drifting Bloch
intertwining, signed mask factorization, and the Fourier \(L^1\)
bound of the hard irrational diamond. The larger cutoff is a
signed deck sum before absolute values over finite pairs; neither
bound evaluates the far decks or the unmarked form factor.

Run `python computations/verification/replay_native_reflected_relative_decks.py`
and repeat with `python -OO`. Script SHA-256:
`19455581e4e492acf83bd4f3faa57a0fe5914633fc5cf8bf5b71c0e6edaf6d82`;
identical receipt SHA-256:
`109db4cb3d1fc8bc95718cd17a78c78436d1ecec8c8f7fab0e5d039bbc83a62a`.
This checks exact toy-length word caps at \(N=343,j=300\) for the
actual shift support, ordinary alias signs, two-way slab and shell
counts, exact rational four-step rate margins, and the bare
\(7^a\) outside-cutoff witness. At literal coupling and 260 digits,
finite Weyl intensity identities at \(N=3,5,7,9\) have residual
at most \(4.07\cdot10^{-261}\), and 2,432 truncated one-step
arm deck/label pairs at \(N=5\) match the reduced finite products.

The independent signed-Bloch verifier is
`computations/verification/replay_native_drifting_bloch_decks.py`,
SHA-256 `a4380fcfaea973fd7234e6b6b03438139ea50e6cffac5ac6a65a70faf22f3f6c`.
Its normal / `-OO` stdout SHA-256:
`703b934fa6cc63fedc08a2bd9fd8da6474178e3f5f31bad893db6a30d4634214`.
Exact cyclotomic-sign arithmetic checks 150 intertwiners
(72 noncentered inputs) on \(N=3,5,7,9,11\) at three nontrivial
characters and 15 two-clock products that distinguish drift order.
It verifies 48,618 skew entries, 570 unitary permutation columns,
and 888 mask sums against exact finite character inversion
(815 nonzero), with over 33,000 negative alias terms.
The rational exponent checks cover \(1.7627\) and the literal
near-natural asymptotic. These are finite replay checks, not
numerical evidence for a Fourier norm bound or for an asymptotic
onset at the extremely small fixed kick.

The file `formalization/Bgs/NativePinnedRelativeDeckGuard.lean`
(SHA-256 `963a6e4c93036da0cd2ed5534b2a0d8c4c3243551699e164fbbead62daafd7aa`)
compiled with Lean 4.33.1. It checks ordinary alias rebasing,
transpose drift, the reflected relative-mask character identity,
and even-offset parity. The analytic weighted caps and hard
Fourier bound are not Lean statements in this file.

Final combined manuscript: local Tectonic 0.17.0, 437 pages,
SHA-256 058966208c7e60784026e987baf5aa366f4451a927cbf2a4c417e453ccb2de88.
Registry, metadata, canonical repository and maintained text checks passed.
