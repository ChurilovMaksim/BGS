# Formalization and replay provenance

The new TRACE-1165 Lean module formalizes the finite weighted selection
and two real inequality steps only; it awaits exact-head formalization
CI. Previously linked TRACE-639/672/806/822 constituent source bytes
match the successful formalization job 160997969549 at head 237619bf.
The broader proofs retain their registered scope and status.

The FORMAL-001 source snapshot is refreshed after appending only these
new historical constituent notes to formalization/README.md; no
previously reviewed formal-interface contract was changed.

The new receipt runner was smoke-tested on TRACE-1165 and its inventory
mode enumerated all distinct linked finite scripts. Neither inventory
mode nor the finite replay result is a proof-status promotion. The
runner rejects optimized Python.
