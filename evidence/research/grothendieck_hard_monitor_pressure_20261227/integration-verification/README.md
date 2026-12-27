# TRACE1822–1826: immutable integration and verification record

Five scoped claims have been admitted to this candidate stack, with the original mathematical notes reproduced in full in the manuscript. This is not a claim that the BGS conjecture, the largest resonance gap or the unmonitored pinned law has been resolved.

| Claim | What the proof controls | Crucial restriction |
|---|---|---|
| 1822 | Stronger assigned Pell-cycle spacing and a one-copy Schmidt-leakage lower bound | Not a gap for arbitrary diffuse higher-rank modes. |
| 1823 | Matching near-unit singular count of order `N^4 lambda^(-h D2)` on the actual hard complementary monitor, including some strictly super-half-Ehrenfest clocks | `0 < alpha < 1/D2`, `h <= alpha log_lambda N`, and squared loss from `N^-gamma` to `1/[8(1+2h)]`; no effective width or endpoint. The long-time algebraic result is an upper bound near the unit circle. |
| 1824 | A fixed-time Bernoulli singular law, persistent normalized nonnormality, and collapse of the algebraic radial bulk | An inverse-polynomial-radius count is little-o of `N^4` without rate. The fixed-radius power saving is a different statement; the Bernoulli assertion does not extend to an arbitrary growing time. |
| 1825 | One rank-`O(N^(3+epsilon))`, accuracy-independent approximant to a logarithmic block, and algebraic/nuclear upper bounds | The precision order and counted radius are fixed in the stated implications. No matching eigenvalue lower bound, subleading resonance gap, or evaluation of the surviving signed trace. |
| 1826 | Positive polynomial singular plateau and fixed-order Rényi pressure slope of the normalized covariance | Includes order one and infinity, excludes order zero/exact rank, the clock endpoint and spectral entropy of the unmonitored unitary. |

**Versions.** Verified baseline tree `7fa139405ad8d93c7a63bbf7d2ff131c22c76342`; mathematical tree `bd4b5141f1e530c9cc09aeb94521b21fb0900c21`; typeset-corrected tree `bf0d330289823431cbde3902b55a572ec269f8ed`. The source and presentation are deliberately separate. The only post-science presentation correction touched the Unicode-to-TeX map and regression, then replaced three subscript-zero glyphs in one generated concordance line. The proof and registered boundary did not change. The preceding 1821 packet and its evidence remain untouched. Commit IDs and complete old/new path and blob IDs are in `receipts/git-object-deltas.json`; identical trees need not receive identical commit IDs across publishing methods.

**Independent checks.** All **1,739** older claims and inventory rows were retained. All **22,874** older paths survive; the graph adds 26 edges. The 128 external identities and their direct uses are unchanged; 39 transitive attachment entries were independently recomputed. The seven preceding claims and both open BGS targets were not restated. TRACE1822 is recovered from its five-asset original fragment; new source and independent review receipts for 1823–1826 are listed in the [packet record](../README.md). Three reviewers' contributions should not be conflated with three separate numerical executions: the analytic receipts and the finite programs have different jobs.

The five complete notes appended **84,033** bytes of canonical TeX. An independent replay matched that whole suffix and verified **839** explicitly delimited formula bodies, each in its own rendered proof. The first 1822 note uses plain-text notation, so the count of explicit formulas does not cover that note. Its complete original was byte-verified instead. The full **2,879-page** book passed its strict nonpublishing build (126 unchanged input hashes, no forbidden warnings; PDF SHA-256 `77c767d73701365129b97fe854e3eb262fe0854fdb23fe70f23cadc25ca366fc`). The final PDF text also contains all three repaired `K0` rank factors. The tracked PDF and maintained snapshot were not replaced.

Four independent finite programs ran successfully and all eight canonical Python `-O`/`-OO` controls refused optimized execution. Lean 4.33.1 compiled the four finite modules and a fresh `#print axioms` query examined all **32** theorem declarations; none uses `sorryAx` or any axiom outside `propext`, `Classical.choice`, and `Quot.sound`. Nineteen repository governance, registry, structural, rendering and source checks passed. These are local results; they do not represent fresh remote required checks, reviewers' approval of a merged tree, or full Lean formalization of the analytic claims.

## Reproduction

The sibling [frozen manifest](../frozen-1822-1826.json) fixes 23 source, kernel, fragment and review assets. They can all be reconstructed from this tree alone (`tools/restore_inputs.py`), with each original SHA-256 validated. Only nonidentical submitted verifier bytes need a separate small source fixture. Headered proofs are reversible, including the capped-pressure note's extra terminal newline. Original UTF-8 bytes for two receipts with Markdown hard breaks are preserved separately and re-hashed.

The existing [preceding renderer package](../../neumann_fixed_physical_monitor_and_gibbs_20261227/integration-verification/README.md) supplies the strictly pinned Pandoc wrapper (Pandoc 3.12.1 linux-amd64; set `BGS_PANDOC_BIN` to that exact executable). Its two preserved historical renderer modules are available in the immutable checkpoint `a70d97ba8feff16523345b69ec1db6a7c15147e2`, directory `record/checkpoints/neumann-20261227`. The new integrator never commits, pushes or publishes a PDF. Use an isolated, clean, detached worktree. The optional `--equivalent-base-tree` is a local content-addressed reproduction option for a differently authored upload of *exactly* the frozen baseline; it transfers no prior permissions or CI result.

```sh
set -eu
ROOT=$(mktemp -d)
python3 "$PACKET/tools/restore_inputs.py" --repo "$REPO" --out "$ROOT/inputs"
# HISTORICAL = extracted checkpoint directory described above.
# WRAPPER = executable pandoc_literal_profile_v2.py from the preceding packet.
# BASE = a commit with the exact preceding 1821 tree.
git -C "$REPO" worktree add --detach "$ROOT/science" "$BASE"
TREE=7fa139405ad8d93c7a63bbf7d2ff131c22c76342
python3 "$PACKET/tools/integrate.py" --repo "$ROOT/science" --inputs "$ROOT/inputs" \
  --historical "$HISTORICAL" --wrapper "$WRAPPER" --equivalent-base-tree "$TREE"
python3 "$PACKET/tools/integrate.py" --repo "$ROOT/science" --inputs "$ROOT/inputs" \
  --historical "$HISTORICAL" --wrapper "$WRAPPER" --equivalent-base-tree "$TREE" --apply
python3 "$PACKET/tools/preserve_receipt_hardbreaks.py" --repo "$ROOT/science" --inputs "$ROOT/inputs"
git -C "$ROOT/science" add -A
test "$(git -C "$ROOT/science" write-tree)" = bd4b5141f1e530c9cc09aeb94521b21fb0900c21
python3 "$PACKET/tools/verify_immutable_packet.py" --repo "$ROOT/science" --inputs "$ROOT/inputs" \
  --historical "$HISTORICAL" --wrapper "$WRAPPER" --out "$ROOT/source-audit.json"
```

`receipts/` includes the explicit source audit, finite/Lean/governance reports, the first build failure (not waived), and the subsequent full build. Complete relevant logs have raw SHA-256 values and path-normalized transcripts; private machine directories are not required to reproduce the experiment. Use the `--help` of the included replay scripts to run the canonical finite and Lean tests against a committed worktree. A fresh PDF under another TeX engine may have a different byte digest; the archive verification script checks this specific run as well as the production source hashes.
