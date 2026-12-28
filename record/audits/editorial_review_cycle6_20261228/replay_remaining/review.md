# Cycle 6 — all remaining historically excluded bounded replays

Public baseline commit `dff7d777ea67dccc2321a131e4eda2824e0898d9` (same tree supplied by integration root), exact local commit `5c0c76d42f563e32f05784f3ae1c9e4cdb0a881f`, tree `3403cb003468684789ede4a7957fc35e0f9de41d`. Fresh git archive in isolated scratch; `snapshot-files.sha256.gz` pins all 28,247 extracted regular files; post-run full rehash exit 0. No shared checkout, source proof, sealed replay or CI modified. The archived initial 36 non-autodiscovered scripts were divided into 13 from cycle5 (7 finite +6 archived redecision) and remaining 23 here, all bounded finite guards. All 23 source hashes equal their original census and the current helper-selected receipt metadata. `targets.json` records exact source hashes, 182 linked claim IDs, batch IDs, imports, AST assertion counts and potential I/O census. AST review found no raw file I/O, subprocess, dense matrix or external calls in the 23 scripts; four seeded random generators were inspected (7651540,9927,1790,14). No heavy raw computations launched.

## Result

- Direct targeted replay, one subprocess at a time, 120 s timeout per target, pinned optional environment (Python 3.12.16, NumPy 2.3.5, SymPy 1.14.0, python-flint 0.8.0, `SYMPY_GROUND_TYPES=python`, one thread): **23/23 PASS**, exit 0, 24.159 s wall, no stderr, no timeouts.
- Direct optimized-mode tests: **23/23 expected behaviors**, exit 0, 15.114 s wall. Thirteen scripts depend on `assert` and explicitly reject `-O` (all exit 1), ten have no assertions and implement explicit raise-based checks (all exit 0, byte-identical stdout hashes to normal). No false claim that explicit checks are removed by optimization. Existing optional wrapper still prohibits -O.
- Current existing helper plus alternate manifest: exactly 23 representative claim selectors, no unrelated files, all 23 selected code hashes and stdout hashes identical to direct normal replay; **23/23 PASS**, exit 0, 24.533 s wall. Manifest pins batches 97/108/109 receipt hashes and current runner hash. Negative manifest tests reject an omitted script, changed receipt SHA, changed code SHA, unknown explicit claim. No new reproducibility defect found.
- Full prior exclusion census 36/36 scripts exercised across cycles 5–6; those 36 are not all repository evidence or all raw computations. Cycle5 also ran 12 other linked historical replays. No scientific status changed. `claim-census.json` maps exactly 182 associated claims (181 `proved`, one `verification-pending`) to primary source digests and boundary text. TRACE1866 remains **conditional implication only**, native high-tail premise still unavailable. Checks of finite algebra or sufficient implication do not prove that premise, the raw fixed-map limit, or complete Lean formalization. No fatal counterexample or cascade was observed.

## Minimal optional integration

Only one new optional manifest `patch/computations/verification/curated_legacy_remaining.json`, using already merged existing runner and pinned requirements; existing first-stage manifest not modified. Reproduce after installing `requirements-legacy-light.txt` in isolated Python environment:

```sh
python computations/verification/run_curated_legacy_light.py --list
python computations/verification/run_curated_legacy_light.py
python computations/verification/run_curated_legacy_light.py --manifest computations/verification/curated_legacy_remaining.json --list
python computations/verification/run_curated_legacy_light.py --manifest computations/verification/curated_legacy_remaining.json
```

Baseline commit for the second manifest is public `dff7d777ea67dccc2321a131e4eda2824e0898d9`; install the manifest from the reviewed successor or copy from this audit. Existing first-stage runs 25 scripts, second 23; 48 total distinct script entrypoints, of which 36 from previous exclusion list and 12 additional linked historical scripts. Normal measured total under ~2 minutes on local host, no runtime guarantee on CI. Keep optional until explicit CI review; never weaken/replace existing compulsory checks. Direct audit can also be rerun with `python replay_targets.py --root /path/to/frozen/source --targets targets.json --output normal.jsonl --timeout 120` and `--optimized` separately; package lists output/code SHA, elapsed, exit statuses and guard behavior. This is bounded receipt re-execution only.

## Per-script outcomes

| Exact path | Normal exit | Seconds | Optimized behavior |
|---|---:|---:|---|
| `computations/verification/replay_legacy_trace15261532_independent.py` | 0 | 0.235 | explicitly rejected (exit 1) |
| `computations/verification/replay_legacy_trace15331538_independent.py` | 0 | 0.350 | explicitly rejected (exit 1) |
| `computations/verification/replay_legacy_trace15391541_independent.py` | 0 | 0.191 | explicitly rejected (exit 1) |
| `computations/verification/replay_legacy_trace15421547_independent.py` | 0 | 0.343 | explicitly rejected (exit 1) |
| `evidence/executions/20261228/legacy_batch108/trace1594-1602/independent_exact.py` | 0 | 0.742 | explicitly rejected (exit 1) |
| `evidence/executions/20261228/legacy_batch108/trace1603-1611/independent_exact.py` | 0 | 0.299 | explicit checks retained; same stdout SHA |
| `evidence/executions/20261228/legacy_batch108/trace1612-1613/independent_exact.py` | 0 | 1.378 | explicit checks retained; same stdout SHA |
| `evidence/executions/20261228/legacy_batch108/trace1700-1720/independent_exact.py` | 0 | 0.722 | explicitly rejected (exit 1) |
| `evidence/executions/20261228/legacy_batch108/trace1721-1734/independent_exact.py` | 0 | 6.832 | explicit checks retained; same stdout SHA |
| `evidence/executions/20261228/legacy_batch108/trace1740-1753/independent_exact.py` | 0 | 0.275 | explicit checks retained; same stdout SHA |
| `evidence/executions/20261228/legacy_batch108/trace1760-1772/independent_exact.py` | 0 | 1.360 | explicitly rejected (exit 1) |
| `evidence/executions/20261228/legacy_batch108/trace1773-1781/independent_exact.py` | 0 | 0.076 | explicit checks retained; same stdout SHA |
| `evidence/executions/20261228/legacy_batch108/trace1782-1790/independent_exact.py` | 0 | 0.628 | explicit checks retained; same stdout SHA |
| `evidence/executions/20261228/legacy_batch108/trace1791-1799/independent_exact.py` | 0 | 0.208 | explicitly rejected (exit 1) |
| `evidence/executions/20261228/legacy_batch108/trace1800-1808/independent_exact.py` | 0 | 0.783 | explicit checks retained; same stdout SHA |
| `evidence/executions/20261228/legacy_batch108/trace1818-1826/independent_exact.py` | 0 | 0.488 | explicitly rejected (exit 1) |
| `evidence/executions/20261228/legacy_batch108/trace1827-1835/independent_exact.py` | 0 | 2.985 | explicitly rejected (exit 1) |
| `evidence/executions/20261228/legacy_batch109/trace1809-1817/independent_guard.py` | 0 | 2.620 | explicit checks retained; same stdout SHA |
| `evidence/executions/20261228/legacy_batch109/trace1836-1844/independent_exact.py` | 0 | 0.808 | explicitly rejected (exit 1) |
| `evidence/executions/20261228/legacy_batch109/trace1845-1853/independent_guard.py` | 0 | 0.054 | explicit checks retained; same stdout SHA |
| `evidence/executions/20261228/legacy_batch109/trace1854-1862/independent.py` | 0 | 2.035 | explicitly rejected (exit 1) |
| `evidence/executions/20261228/legacy_batch109/trace1863-1872/independent.py` | 0 | 0.101 | explicitly rejected (exit 1) |
| `evidence/executions/20261228/legacy_batch109/trace1876-1880/independent_guard.py` | 0 | 0.569 | explicit checks retained; same stdout SHA |
