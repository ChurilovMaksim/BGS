# TRACE1815–1821: independent revision and execution record

This appendix records the retrieval of the predecessor's seven scoped results, the exact version reviewed, and what the tests do **not** establish. It does not merge or publish the branch and does not resolve TRACE005 or BGS001.

| Stage | Exact identity | Result |
|---|---|---|
| Checkpoint | `a70d97ba8feff16523345b69ec1db6a7c15147e2` | All 70 source payloads and seven input fragments match the recorded SHA-256 digests. The original unfrozen manifest is preserved verbatim. |
| Base | commit `74381ba36121129df0f249ac555951a9ff0726d2`, tree `8f4bf1d6f044466ab678170e628d40a0bd079b8c` | PR #558's tree through TRACE1814, **not** today's main. |
| Scientific overlay | tree `7cf67fd98cfc3b78d02366ebf4caf331cbf8e557` | 1,732 prior registry and inventory rows unchanged; seven new claims, all 14 primary/companion texts, 32 author/independent analytic review files, 13 finite scripts and 11 scoped Lean modules. 22,767 prior paths retained, 59 new dependency edges; no historical external identity or attachment removed. |
| Typeset correction | tree `e99b906d7fada1cc960c02d911fe60f3acda1a7e` | A strict whole-book run caught missing Λ and Θ in the generated TRACE1820 Appendix C excerpt. Two explicit case-sensitive glyph mappings restored them. The generated appendix changed only these two symbols; no scientific source or registry changed. A dedicated regression test distinguishes λ/Λ and θ/Θ. |

**Actual executions:** all 13 exact/numerical finite checks passed and all 26 `-O`/`-OO` controls refused optimized execution. Lean 4.33.1 compiled the **11 modules**, then a second query checked every one of their **50 declared theorems**: 21 were axiom-free; the remaining 29 used only standard `propext`, `Classical.choice`, or `Quot.sound` (no `sorryAx`). These small formal kernels do not formalize the seven complete analytic results. Nineteen repository governance, registry, sync, historical-input, and manuscript-reference tests passed. These checks are not a claim about a protected `main` merge, fresh remote CI, a full `lake build`, or exhaustive counterexamples to an infinite-dimensional theorem.

**Rendering:** the original wrapper bytes were unavailable. Its SHA was not passed off as the new tool and its guard was not disabled. The replacement accepts only two reviewed argument forms and pins the Pandoc executable itself. It reproduced the complete previously published eleven-note TeX suffix byte for byte (SHA-256 `cae293d4cd7438ae031a2e1349e726d04cab3910e4a77d501d40f28a5d878928`); all 376 explicitly delimited historical formula bodies were preserved. The new fourteen-note appendix suffix is 287,860 bytes (SHA-256 `7bbb16dce4d65bfd65736b8c55732132239d16ea5b0ca313e365e3e720fffe94`); its five explicitly delimited formula bodies survived. Most new notation is plain text in the source, so this delimiter check is not a blanket proof of rendered semantics. The full standalone notes compiled to 60 pages. The **corrected full monograph** compiled strictly to **2,859 pages** with 126 unchanged source hashes and no forbidden warnings. PDF SHA-256 `45851edc46806cb258dc81350c37f82c2f9fa241a213cb4406785a1b104c70e5`; the missing symbols were verified in the final PDF's extracted text. This was a nonpublishing build: the tracked PDF and maintained snapshot were not replaced.

**Scientific boundary:** supercritical pressure is a **lower** rank bound only; this packet does not yield a matching upper bound, a growing-time monitored gap, or the pinned microscopic BGS law. A finite control, an analytic review, a SHA-256 receipt, and a Lean kernel are distinct forms of evidence. Of the 128 external identities, the single new direct use is `EXT-POPESCU-2023` for TRACE1815; the 39 changed attachment entries were independently recomputed.

## Replay and provenance

`manifests/` preserves the predecessor's unchanged proposal and seven reviewed fragments, plus the separately named, locally authorized dry and frozen manifests. The integration executable checks all 77 original hashes, exact base commit and tree, the versioned comparator, historical renderer, actual executable, and independently reproduced receipt before it acts. The missing original wrapper was neither fabricated nor replaced in the archive. `receipts/git-object-deltas.json` gives complete path and old/new object IDs. `receipts/summary.json` and the other JSON files separate finite, Lean, structural, rendering and local build evidence. Full selected command transcripts are in the three `*-logs.json` files; absolute machine paths alone were normalized. Each entry supplies the SHA-256 of the original unnormalized output. Build initialization succeeded with Tectonic 0.17.0; on another engine or platform a successful fresh PDF can have a different byte digest.

For an independent replay, fetch the two Git objects above in the project repository. From an ordinary shell use a disposable directory; `REPO` below is the repository with those objects, and `PACKET` this evidence directory. `BGS_PANDOC_BIN` must point to `bin/pandoc` from the official [Pandoc 3.12.1 linux-amd64 release](https://github.com/jgm/pandoc/releases/tag/3.12.1); the archive and executable digests are both in `receipts/summary.json`. A normal system Pandoc is not substituted.

```sh
set -eu
ROOT=$(mktemp -d)
mkdir "$ROOT/inputs"
CHECKPOINT=a70d97ba8feff16523345b69ec1db6a7c15147e2
BASE=74381ba36121129df0f249ac555951a9ff0726d2
git -C "$REPO" archive "$CHECKPOINT" record/checkpoints/neumann-20261227 |
  tar -xf - -C "$ROOT/inputs" --strip-components=3
git -C "$REPO" worktree add --detach "$ROOT/science" "$BASE"
python3 "$PACKET/tools/replay_renderer_profile_v2.py" --repo "$ROOT/science" \
  --inputs "$ROOT/inputs" --wrapper "$PACKET/tools/pandoc_literal_profile_v2.py" \
  --out "$ROOT/replay"
python3 "$PACKET/tools/integrate_local_scoped_1815_1821_v2.py" \
  --root "$ROOT/science" --inputs "$ROOT/inputs" --scratch "$ROOT/scratch" \
  --manifest "$PACKET/manifests/local-1815-1821-dry.json" \
  --pandoc "$PACKET/tools/pandoc_literal_profile_v2.py"
python3 "$PACKET/tools/integrate_local_scoped_1815_1821_v2.py" \
  --root "$ROOT/science" --inputs "$ROOT/inputs" --scratch "$ROOT/scratch" \
  --manifest "$PACKET/manifests/local-1815-1821-frozen.json" \
  --pandoc "$PACKET/tools/pandoc_literal_profile_v2.py" --apply
python3 "$PACKET/tools/finalize_1817_evidence_index.py" --repo "$ROOT/science"
git -C "$ROOT/science" add -A
SCIENCE_TREE=$(git -C "$ROOT/science" write-tree)
test "$SCIENCE_TREE" = 7cf67fd98cfc3b78d02366ebf4caf331cbf8e557
python3 "$PACKET/tools/immutable_overlay_audit_v2.py" --repo "$ROOT/science" \
  --target "$SCIENCE_TREE" --inputs "$ROOT/inputs" --receipt "$ROOT/replay/renderer-replay.json" \
  --out "$ROOT/structural.json"
```

The immutable-tree mode does not depend on preserving a local commit ID when the same tree is uploaded elsewhere. Run `targeted_finite_v2.py`, `targeted_lean_v2.py`, and `governance_v2.py` using their `--help` options on a committed copy of the exact source you intend to verify. For a strict new whole-book build, use `python3 computations/maintenance/build_unified_manuscript.py --engine tectonic --output-dir <new-output>`; do not add `--publish` for verification. The supplied `verify_strict_pdf_receipt.py` additionally compares the archived run's PDF identity, its 126 sources, and the repaired glyphs against actual Git objects.
