# Legacy batch 112: TRACE1883–1884

Read `review.md` for the independent referee proof and scope verdict. The audited base is exact main `aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6`; direct scientific source bytes were equal at the read-only union snapshot. Registered and independent replays are distinct from full analytic and Lean proof. No BGS asymptotic or native comparison result has been promoted. The source-sign correction in TRACE1883 is explicit: the primitive-ground field approximates the NEGATIVE determinant logarithm; Hardy norm conclusion unchanged. `edit_source.py --repo /path/to/BGS` is a guarded candidate for source and TeX wording fixes; never modifies archived originals. `registry-operations.json` and `snapshot-candidates.json` are semantic integration proposals, root should reconcile to actual final head. The exact source/antecedent hashes and original reviewed source provenance are in `source-scope-hashes.json`.

Reproduce exact independent finite tests (uses numpy with only bounded integer arrays for the direct N41 cyclotomic matrix multiplication and direct resonant-origin integration; other predicates exact Fraction/integer arithmetic):

```sh
python independent.py | diff -u outputs/independent.log -
python -O independent.py | diff -u outputs/independent-O.log -
```

From repository root rerun the five registered verifiers listed in `source-scope-hashes.json`. Their own `-O` negative gates intentionally fail; the two W6 verifiers use synthetic floating stress fixtures, not literal native monodromy replays. `outputs/` retains each fresh result. Compile the three exact existing Lean source copies in `lean/` using Lean 4.33.1 then separately import them using `LEAN_PATH` equal to the build directory and execute `ImportCheck.lean`; actual named theorem/axiom outputs retained. Ordinary axioms only; no full-source formalization claim. Use a temporary build directory rather than adding compiled files to the repository.
