# First independent legacy proof audit replay

Base: 91d25a6b39052faefd2650cfec09c28cf475b730.
Four independent exact finite verifiers executed on 27 December, with
assertion optimization disabled. See the individual text receipts in
this directory and the [per-claim audit](../../../../record/audits/legacy_batch1_20261227/review_receipt.json).

- Cayley: 135 designs, odd primes at most 79.
- FM: 10 exact symbolic/rational arithmetic identities.
- Trace: 5295 cycle coefficients, 360 anchored group-ring coefficients,
  12 signed rational weighted sums, 3450 integer occupancy bounds.
- RES-006: 12 rational-complex matrix identities.

These checks do not prove the analytic asymptotics, external theorem
inputs or the open BGS limit; Lean constituent compilation is a separate
exact-head CI gate.

## Existing main CI invocation failure (TRACE-363)

The computation job on base main 91d25a6b (run 51974690308) failed
because the maintained replay `replay_h209_margins` was called without
its required regenerated-matrix directory. Its no-argument mode now
regenerates coefficient matrices in a private temporary directory,
compares the archived coefficient/bound inputs byte-for-byte, and
executes the same exact margin checks. The explicit directory mode is
unchanged. The local default replay output in `h209-default-replay.json`
is byte-identical to the existing historical `pell-margins.json`.
This repairs the invocation, without suppressing checks or reclassifying
the exact arithmetic as an asymptotic theorem.
