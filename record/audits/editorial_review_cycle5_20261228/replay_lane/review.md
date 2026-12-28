# Cycle 5 — independent targeted light replay audit

Public baseline Git commit `90fd6b29541e96263a832bd3c41a822509d7989d` has exact same tree as frozen local commit `cd29bcb85fe7c62ede76a518cc348916788bcade`, tree `9fbc8c5c788706ef9515c557969a077f4b72e730`. Git archive copied into standalone scratch (all 28,170 regular tracked files, including 89 executable). SHA-256 manifest of the whole exact scratch archive in `snapshot-files.sha256.gz`; pre-patch post-run full `sha256sum -c --quiet` exit 0. After minimal helper patch, rechecking all 28,169 unmodified tracked files (excluding precisely `computations/verification/legacy_receipt_replay.py`, plus newly added files absent from baseline manifest) again exit 0. New helper sha256 is `5e6014646476d451b01ec76bbf5b9d57e211b59e466b9d5166522b57fb59573a`. `selection.json` pins 25 entry scripts; optional manifest additionally pins 17 historical receipt files. No shared checkout, existing CI, sealed scripts, claim status, or heavy producer modified.

Nine requested claim IDs (FM005 and TRACE173/208/326/340/639/641/658/1406) select 25 historical replay scripts. Thirteen were previously missing from root auto-discovery: seven finite arithmetic guards and six archived scalar/portable redecisions. Other twelve selected because they are historically linked to these claims. Initial successful run under pinned environment used Python 3.12.16, python-flint 0.8.0, numpy 2.3.5, sympy 1.14.0, `SYMPY_GROUND_TYPES=python`, one BLAS thread. **25/25 PASS, 65.488 s wall, exit 0**, longest batch99 25.902 s. This is not a raw computation or full proof. Logs preserve code SHA, output/error digests, elapsed and exit statuses. No network install.

## Two observed reproducibility defects, both resolved

1. Standard pinned CI `.github/workflows/ci.yml:62,1037` installs `requirements.txt` only. It contains numpy, sympy, mpmath, matplotlib, scipy, but no Flint; `environment/runtime-manifest.json` points to same file. Existing V0 scalar replay imports `portable208-domv2/redecide_dom.py`, which imports Flint. First run 23/24 PASS, V0 failed ModuleNotFoundError, 78.125 s (`replays-without-flint.*`). Existing isolated package found locally; checksum inventory `flint-dependency.sha256`. Direct V0 PASS under this package; strict `F=0.8517799730446071,0.8844167873759143`, modulus enclosure `[1.8468347952245145,1.9468347952245144]`. This rechecks archived scalar/reflector data and pre/post hash receipts, not absent raw arrays.
2. With Flint present, SymPy 1.14 default backend becomes Flint and `evidence/executions/20261227/legacy_batch99/pr551/independent.py:59` fails `sp.factor_list(Fpoly)` with `TypeError: nmods cannot be ordered` in `polytools._sorted_factors`. Full second attempt 24/25 PASS, 48.879 s; direct reproducer stderr preserved. Explicit `SYMPY_GROUND_TYPES=python` restores exact finite-field factorization, direct PASS (deprecation warning only), initial pinned full 25 PASS. No arithmetic weakened and original sealed verifier untouched. This is an environment issue, not an assertion falsified by a counterexample.

## Raw helper selector defect and repair

The original mixed valid `BGS-FM-005` and nonexistent claim returns exit 0 and a finite selection (`mixed-unknown-selection.*`). The existing helper therefore can silently omit a mistyped or status-only selector. A minimal change to `legacy_receipt_replay.py` tracks actual finite replay matches for each explicit batch/claim; missing selector is argument error even with --all, while valid union selection unchanged. Synthetic tests check valid batch, valid claim, both, --all, mixed unknown, mixed status-only, unknown batch and --all with missing explicit claim; both test methods pass. Real mixed selector now exit 2. The exact original valid --list and patched curated --list are byte-identical; the curated manifest pins updated helper SHA. Original helper and original successful run remain tied to prior commit in `replays-original-helper-pinned-env.*`.

## Replay scope

Finite guards: FM005/006/007 exact Q(i) Fourier/group-ring (17,325 raw Weyl rows; not pressures or exponential ranks); TRACE639 2,336 controls plus finite phase/relay controls; TRACE641 772,095 controls; TRACE658 96,486 controls and exact hexagon counts; TRACE1406 exact Bezout/endpoints. These are finite consistency controls, not independent complete analytic proofs. Archived receipts include TRACE173 93 intervals/372 stored subcases; TRACE208 4 V and 4 E scalar strict certificates and associated provenance; TRACE223 122 rest plus 6 count and 6 disc checks; TRACE326 chain 3,660 raw row keys and 2,048 table rows; TRACE340 reconstructed exact KP finite receipt. Their actual original dense numerical calculation is separately recorded; it was not launched or regenerated here.

## Optional reproducibility lane (no current CI alteration)

`patch/` contains optional `requirements-legacy-light.txt`, manifest, launcher, minimally strengthened existing helper and two selection-only test files. The launcher pins the helper and historical receipt hashes, exact selection and requested IDs; missing Flint preflight exits nonzero with clear install message (`missing-prerequisite.*`). Twelve initial prioritized scripts tested with direct `-O` all reject, as does existing helper; the additional Bezout script has explicit initial `__debug__` guard. Unit tests exercise correct selection, missing path, helper SHA mismatch, receipt SHA mismatch, timeout cap, unknown claim and optimized rejection; both methods PASS. CI can optionally run this slice after dependency install with time budget ~2 minutes; do not replace ordinary CI or historical raw reproduction. `optional-reproduce.md` gives standalone instructions.

No mathematical counterexample, downstream cascade or new proof promotion identified. Remaining 23 prior excluded scripts are not freshly replayed here (30 bounded +6 scalar total; thirteen selected).

## Initial all-pass run per-script census

| Script | Prior exclusion class | Exit | Seconds |
|---|---|---:|---:|
| `computations/verification/replay_legacy_batch99_receipts.py` | archive scalar or portable receipt redecision; not original heavyweight replay | 0 | 25.902 |
| `computations/verification/replay_legacy_critical_bezout.py` | finite arithmetic guard (not dense) | 0 | 1.190 |
| `computations/verification/replay_legacy_fresh_certificate_receipts.py` | archive scalar or portable receipt redecision; not original heavyweight replay | 0 | 0.054 |
| `computations/verification/replay_legacy_full_chain_receipts.py` | archive scalar or portable receipt redecision; not original heavyweight replay | 0 | 0.369 |
| `computations/verification/replay_legacy_trace03400340_reconstructed_kp.py` | archive scalar or portable receipt redecision; not original heavyweight replay | 0 | 17.100 |
| `computations/verification/replay_legacy_trace06390639_repair.py` | finite arithmetic guard (not dense) | 0 | 0.284 |
| `computations/verification/replay_legacy_trace06390639_second.py` | finite arithmetic guard (not dense) | 0 | 0.470 |
| `computations/verification/replay_legacy_trace06410641_repair.py` | finite arithmetic guard (not dense) | 0 | 0.242 |
| `computations/verification/replay_legacy_trace06580658_repair.py` | finite arithmetic guard (not dense) | 0 | 0.114 |
| `computations/verification/replay_legacy_trace06580658_second.py` | finite arithmetic guard (not dense) | 0 | 0.316 |
| `computations/verification/replay_legacy_trace14041410_replay.py` | other historical receipt linked by requested claim | 0 | 1.496 |
| `computations/verification/replay_legacy_trace170176.py` | other historical receipt linked by requested claim | 0 | 4.778 |
| `computations/verification/replay_legacy_trace206212.py` | other historical receipt linked by requested claim | 0 | 1.392 |
| `computations/verification/replay_legacy_trace206212_redecide208.py` | other historical receipt linked by requested claim | 0 | 0.066 |
| `computations/verification/replay_legacy_trace208_v2_receipt.py` | other historical receipt linked by requested claim | 0 | 0.085 |
| `computations/verification/replay_legacy_trace208_v4_receipt.py` | other historical receipt linked by requested claim | 0 | 0.110 |
| `computations/verification/replay_legacy_trace208_v6_receipt.py` | other historical receipt linked by requested claim | 0 | 0.087 |
| `computations/verification/replay_legacy_trace326332_boxsum.py` | other historical receipt linked by requested claim | 0 | 1.373 |
| `computations/verification/replay_legacy_trace340346_replay.py` | other historical receipt linked by requested claim | 0 | 3.522 |
| `computations/verification/replay_legacy_trace634640_independent_guards.py` | other historical receipt linked by requested claim | 0 | 3.443 |
| `computations/verification/replay_legacy_trace641647_replay.py` | other historical receipt linked by requested claim | 0 | 0.539 |
| `computations/verification/replay_legacy_trace655661_independent_guards.py` | other historical receipt linked by requested claim | 0 | 0.791 |
| `computations/verification/verify_legacy_fm005007.py` | finite arithmetic guard (not dense) | 0 | 1.031 |
| `evidence/executions/20261228/legacy_batch105/trace208-v0/replay_scalar_receipt.py` | archive scalar or portable receipt redecision; not original heavyweight replay | 0 | 0.473 |
| `evidence/executions/20261228/legacy_batch109/trace173-complete/verify_checkpoint.py` | archive scalar or portable receipt redecision; not original heavyweight replay | 0 | 0.056 |

## Final patched-helper full replay

Exact same 25 replay code hashes/claims/batch mappings with repaired helper and pinned environment: **25/25 PASS**, exit 0. Wall measurement: `real	1m16.934s; user	1m14.282s; sys	0m2.538s`. Full per-script outputs, hashes and timing in `replays.json`. No skipped or timed-out replays. Remote baseline identity was supplied/verified by integration root; the downstream audit verified local frozen tree independently; the public object is not present in this local clone.
