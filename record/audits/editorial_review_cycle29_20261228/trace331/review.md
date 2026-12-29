# Historical TRACE331 — fresh shell-law redecision (cycle 29)
Baseline public commit 49dbe15a5312570fce93122744eea7081a19bc5b, tree d29961ab0e2f13acf789482e36bb010d391f862a; local equivalent 6e5e9a937ac6a4ebcde6ad4189326a0eb8bfcddb. Source theorem: mathematics/fixed-map/lineN5N18_gas_conditional.md, LINE N20 Thm A [CA-fp]. This is finite core-functional H1, not the general H1-bad tail, H4, or the literal original-map BGS limit.

## Reproduction
Use Python 3, numpy, mpmath and python-flint 0.8.0. Original missing historical N12 arrays are not recovered byte-for-byte; use the independently reconstructed exact equivalent coordinate witnesses from cycle27 and the source-bound N21 forward recurrence. See ../bgs-editor-v0-cycle27-abad/review.md, its SHA256SUMS, and /tmp/legacy-recheck326/portable for the regeneration recipe; verify all actual input hashes before use. The original IEEE standard-model + libm <=1 ulp and classical non-Strassen GEMV hypotheses are retained; this is CA-fp plus directed Arb exponent arithmetic, not full Arb on matrix products or Lean.
Commands from this directory (R=exact repo checkout, P=/tmp/legacy-recheck326, J=../bgs-editor-v0-cycle27-abad/outputs/actual-core.jsonl; set PYTHONPATH to python-flint installation where necessary):
```sh
python verify_sources.py --repo "$R" --prior "$P"
python enum_exact.py --repo "$R"
python -O enum_exact.py --repo "$R"
python digit_exact.py --repo "$R" --prior "$P"
python -O digit_exact.py --repo "$R" --prior "$P"
python run_gemv.py --repo "$R" --prior "$P" --shell 13 --workers 3 --out replay-j13.jsonl
python redecide_shells.py --repo "$R" --prior "$J" --fresh replay-j13.jsonl
python -O redecide_shells.py --repo "$R" --prior "$J" --fresh replay-j13.jsonl
```
Journal actual-j13 is the first 410 completed fresh original scalar/einsum rows (manual SIGINT/resume; exit 130 intentional, never presented as complete). gemv-j13 resumes only exact remaining IDs, without duplication. The combined journal is independently redecided by exact fractions. GEMV uses the same 55-term dot products, same operator indices and coefficients, same accumulation and same original worst-case directed roundoff/radius budget; rig.py allows arbitrary classical summation order. The exact two-way eigencoordinate correction is inherited from cycle27; the physical old-vector conditional bound is separate from the invariant true core pole and cannot turn an old residual hypothesis into an unconditional result.
Fresh maxima use positive radii inflated by nextafter, an exact rational outward square root and exact fractions; shell exponents use directed Arb256. The old scalar branch recomputes historical positive sums exactly, conservatively rounds each binary64 stored upper bound to its successor, leaving the original historical certificate premise unchanged. Historical rows and fresh rows remain separate, and each shell's fresh_full_pass field requires every eligible row.

## Completed result (Dec 28, 13:42:49 UTC)
- j13 complete, 4,304/4,304 eligible actual core pairs (8,608 windows), including 410 original scalar and 3,894 resumed GEMV, latter exited 0 after 358.4 seconds.
- j13 fresh C(0.2726) < 1.746670835e−5; independently converted true invariant core pole C(0.2726) < 1.746675319e−5. Both rho conventions satisfy the stronger 5.9e−5 cap for every complete shell j≥8; every eligible shell through j13 satisfies the original two strict caps.
- j14 eligible 8,487, actual matrix recurrence not rerun here. Exact rational historical scalar redecision gives C(0.2726)<1.290496884e−5, not a fresh j14 CA-fp certificate.
- j13 and j14 exact integer census 15,325 total classes (5,100 and 10,225 respectively), 12,791 eligible, 25,582 exact digit windows and 1,085,977 positions, all normal/-O agree. 813,300 small digit positions; no noise corrections or wrapped representatives encountered.
- Source authentication 41 repo files and 10 prior actual files; exact prior journal and manifest hashes in source-scope-hashes.json. 64 independently selected scalar/GEMV complex-disc overlaps exact. Normal/-O final redecision bytes identical, both exit 0. Corrupted source, exact word-gap and fresh metadata negatives reject (exit 1).
- No proof-breaking issue detected. TRACE331 historical claim remains scoped finite CA-fp; the actual recertification ends at j13 and explicitly does not close j14 fresh physical-coordinate recovery or any asymptotic tail.
