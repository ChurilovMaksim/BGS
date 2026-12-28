# Exact hosted printed-axiom and claim-link census

The successful mandatory [Lean job 161590971903](https://github.com/ChurilovMaksim/BGS/actions/runs/52253682733/job/161590971903) tested the merge of PR head `d6d34a4e57c311d5c9509fe6bd56be735fce5906` into `07345afd1d4d5aaf0ce7027748ce959f77780819`, synthetic merge `3c811570c11721d628acdc8e866dfc481adc62f9`. All 9,412 jobs completed. The retained raw decoded log has SHA-256 `887fbb4242e7f549bcef1b44ce74c39bedd6518250fdd6a1b862587d0752727f`. Every one of the 706 active Lean source files was compared byte-for-byte to the tested head; the structural graph and exact claim-file scope were checked.

The parser reconciles **every one of 3,859** source `#print axioms` occurrences, including 70 wrapped outputs and one duplicate declaration with identical axioms. The source path, line, actual directive name and source digest are bound individually. Across **3,858 unique printed declarations** in 547 files, 1,006 disclose no axioms, 2,815 only the three ordinary axioms, and 37 native generated assumptions. All 37 match the per-file lexical native-decide census. There is no unexpected printed axiom. Eight printed unqualified `choice` names occur only in two source files with `open Classical`; an actual pinned Lean fixture reproduced both `[choice]` and the full `[Classical.choice]` form.

The library still has **990** distinct claim-file links across 809 claims, with 644 linked files: 144 linked files have no per-declaration print in this job, affecting 188 links. The detailed inventory deliberately labels these as built/reachable with no named print, potentially statement-only; a print elsewhere in a file does not establish equivalence to any registry claim. This is not a full compiled-environment axiom audit, and does not discharge analytic assumptions or establish the BGS limit.

The complete [compressed census](printed_axiom_census.json.gz) carries all source hashes, print rows, and claim-file inventory; [summary](summary.json) lists the exact no-print linked files. Normal and optimized Python outputs are byte-identical. Real log mutations for an unknown/sorry axiom, a mismatched declaration, a missing print and truncated wrapped output all reject under normal and optimized Python. These are negative controls, not actual Lean failures.

Reproduce against the exact tested source checkout with its contemporaneous registry claim-file links:

```bash
D=record/audits/editorial_review_cycle14_20261228/lean_census
python "$D/parse_census.py" --root . --tested-commit d6d34a4e57c311d5c9509fe6bd56be735fce5906 \
  --log "$D/hosted_job_161590971903.log.gz" --output /tmp/axiom_census.json
```

Later changes to proof source bytes or claim-file links deliberately fail the source-binding check. Use the exact historical commit for reproduction, retaining the audit scripts from this supplement.
