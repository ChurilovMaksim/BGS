# Portable TRACE1965–1966 independent review
Run from package root:
- python independent.py; python -O independent.py (match outputs).
- Registered two verifier paths in source-scope-hashes.json run from exact main checkout (normal PASS, optimized rejection).
- From lean/ run Lean 4.33.1 on each *Finite.lean with -o corresponding .olean, then LEAN_PATH="$PWD" lean ImportCheck.lean; reject any unexpected axioms or sorryAx.
- sha256sum -c SHA256SUMS validates all retained files.
No repository edits, no new solution search. Registry and snapshot proposals are for root integration only; recompute on exact final integrated tree.
