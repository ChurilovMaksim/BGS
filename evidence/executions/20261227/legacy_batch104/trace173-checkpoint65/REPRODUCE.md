# TRACE173 targeted reproducibility package

Use a checkout containing the archived Line B packet. This package contains local drivers, the exact CK dictionary (verified against original AST before use), and a separately hardened certifier copy. Source paths:
- computations/verification/lineB/independent_replay/code/t9_cert.py
- computations/verification/lineB/independent_replay/code/core.py
- computations/verification/lineB/second_reader/code/b1_intervals.json

Run from the package directory:

    bash reproduce.sh /absolute/path/to/BGS /outside/repo/scratch173 targeted

The script copies tracked inputs to scratch, installs python-flint==0.8.0, numpy==2.3.5, scipy==1.17.0 into scratch dependencies, pins one BLAS/OMP thread. Python3.12.16 was used (PYTHON=/path/to/python override). Use SKIP_PIP=1 only if PYTHONPATH already supplies these dependencies. prepare mode smoke-tests source copy, exact CK extraction and hashes without installing or running. Optimized Python rejected. No repository edits.

Targeted runs interval index0 and11, 4 a cases each; hardened branch index0 separately. Exact historical source hashes: t9_cert.py 391a0b2b6dd0eb5d7e4d79c47d78d7bcd71f9a5d4a827d57dea05b834072dc66; intervals 813e49acc7481a515d2d09a1a33fc3f1c046f81b9e23e8f2d9002f1dd2f938b1; core.original.py 2fe5c1747e218370ad6d01c1af5121ced01f741ca43fc5e47c78ef7849bea8c0. Fresh output hashes in ../SHA256SUMS; exact derived inequality checks in verify.log; output formatting or different BLAS may change candidate vector but a fresh strict inequality required, not hash equality of heuristic values.

Full future modes:

    bash reproduce.sh /absolute/path/to/BGS /outside/repo/scratch173-full full
    bash reproduce.sh /absolute/path/to/BGS /outside/repo/scratch173-hardened hardened-full

93/93 interval IDs and 372 valid subcases required. Historical ~11743 s total CPU and some high-eta runs require >3GB RAM. Don't run by default. Separate hardened algorithm improves directed Arb handling of dropped mass; remaining sparse binary64 arithmetic hypotheses stated in audit. Targeted run completed, full future modes **not** completed at time of audit. Preserve partial fresh scope, no full native BGS or new Lean.

Bundle prepare mode smoke-tested on actual checkout; full and targeted commands reproduce previously executed local commands, not a second independent rerun of wrapper itself.

Preferred resource-bounded complete future mode (now running in the audit environment):

    bash reproduce.sh /absolute/path/to/BGS /outside/repo/scratch173-guarded guarded-full

One worker, each interval in a fresh Python subprocess, memory guard requires 2.5GiB available below R=1200 and 4.5GiB at or above R=1200 (historical runner's thresholds), polls every 2s and stops on <0.7GiB available; no giant persistent sparse matrix across intervals. Valid complete output atomically moved to full_hardened/hardened_NNN.json only after exact Fraction redecision; process journal includes sha, duration, peak RSS. Rerun command to continue verified subset. If process dies abruptly and lock directory persists, inspect full_hardened/active.lock/pid and ensure process is no longer alive before removing that stale lock; never remove live lock. Full verify requires all 93 exact endpoint intervals and four a=0..3 valid cases each. Current full run not yet complete; progress separately logged. Source original arithmetic + hardened dropped-mass/rounding changes from audit. Upper bounds compared to conservative recorded .999820 and 1.43e7, not sharper historical numbers. 

## Frozen cumulative checkpoint (65 completed intervals)
This snapshot includes 65 fresh hardened receipts with exact digests, 64 per-interval driver logs and journal rows, and the independent trial log for index0. Run:
```
python verify_checkpoint.py
python -O verify_checkpoint.py   # must reject
sha256sum -c PACKAGE.sha256
```
The scalar verifier rechecks exact endpoint coverage, a=0,1,2,3, stored strict flags and recomputes padded bounds as exact binary floating-point fractions. This is receipt redecision, not sparse matrix recomputation. The checkpoint does not certify intervals 65..92. The live run was paused at a safe boundary and later restarted; this frozen checkpoint is independently reusable. To continue from the archived end with a prepared scratch directory, copy the supplied full_hardened directory to scratch, run the guarded-full wrapper (it validates and skips existing receipts), and allow indices 65..92 to finish. Keep the arithmetic assumptions and original-vs-hardened distinctions above.
