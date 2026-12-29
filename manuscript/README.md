# BGS consolidated research manuscript

Two editions serve different purposes:

- [Living research manuscript (current artifact receipt)](current_snapshot.json) and [TeX source](BGS_unified.tex): the continually reconciled technical record, including the claim concordance and source links. See the verified artifact and reconstruction instructions below; the direct [previous PDF snapshot](BGS_unified.pdf) is historical when the current artifact is chunked.
- [Standalone monograph (PDF)](monograph/BGS_standalone_edition.pdf) and [source archive](monograph/BGS_standalone_edition_source.tar.xz): a separate reader edition, not the continually updated PDF.

<!-- BEGIN GENERATED: manuscript snapshot (render_status.py). Do not edit by hand. -->

## Checked-in PDF artifact

The full current PDF is stored as verified exact byte parts for reproducible artifact transport. The direct `BGS_unified.pdf` is a historical snapshot, not this build.

Reconstruct the identical PDF with `python computations/maintenance/manuscript_pdf_parts.py --output BGS_unified_current.pdf` from the repository root.

- [BGS_unified.pdf.part01](artifacts/20261229_editorial_cycle55_final_review/BGS_unified.pdf.part01) — 9500000 bytes.
- [BGS_unified.pdf.part02](artifacts/20261229_editorial_cycle55_final_review/BGS_unified.pdf.part02) — 9500000 bytes.
- [BGS_unified.pdf.part03](artifacts/20261229_editorial_cycle55_final_review/BGS_unified.pdf.part03) — 6944327 bytes.

**4396 pages**; verified typesetting build on 2026-12-29 with pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian).

SHA-256: `a2630d77b45706bf6ef837c417c19215da96ceb1037e0891312ba72b1aa7ae80`.

**The TeX inputs have changed since this build.** The PDF is a historical snapshot until rebuilt.

[Build receipt](current_snapshot.json). Typesetting verification does not certify mathematical truth.

To store a new verified snapshot, first archive the exact current receipt using the history procedure below; run the manuscript builder with `--publish --artifact-label NEW_LABEL`, then rerun `render_status.py`. The builder never overwrites the historical direct PDF or deletes prior byte parts.

<!-- END GENERATED: manuscript snapshot (render_status.py) -->

## Historical editions

The dated receipts below refer to their original artifacts, not to the current PDF link above. The authoritative mathematical status is [STATUS](../STATUS.md).

### Exact current-cycle history (28 December 2026)

Only the latest living PDF's byte parts are kept in the active checkout.
The [immutable snapshot index](artifact_history.json) identifies the prior
PDFs by full Git commits and exact byte hashes; the original receipts and
all parts remain recoverable from Git history. The dedicated
`archive/manuscript-pdf-history` branch preserves these commits even if a
working branch is removed after integration. In a clone of this repository,
fetch that branch (use `--unshallow` if necessary) before verification. To reconstruct a dated PDF, without changing your
checkout or overwriting any manuscript source, use:

```sh
git fetch origin archive/manuscript-pdf-history
python computations/maintenance/manuscript_pdf_parts.py --list-history
python computations/maintenance/manuscript_pdf_parts.py --historical COMMIT --output BGS_historical.pdf
python computations/maintenance/manuscript_pdf_parts.py --check-history
```

<!-- BEGIN GENERATED: manuscript history (render_status.py). Do not edit by hand. -->

Latest 8 of 41 indexed archived snapshots (newest first). See the [complete immutable index](artifact_history.json) for all receipts.

| Snapshot | Pages | Exact immutable receipt |
|---|---:|---|
| 2026-12-29 cycle54 complete scoped review (4395 pages) | 4395 | [GitHub: 9f1ed786f1](https://github.com/ChurilovMaksim/BGS/blob/9f1ed786f198cc247496252ec7a7293d5bcc2cd5/manuscript/current_snapshot.json) |
| 2026-12-29 editorial cycle53 (4395-page exact snapshot) | 4395 | [GitHub: 590575ecde](https://github.com/ChurilovMaksim/BGS/blob/590575ecdeb52aafad86fd4716ac4d6e09195197/manuscript/current_snapshot.json) |
| 2026-12-29 editorial cycle52 (4396-page exact snapshot) | 4396 | [GitHub: a1a7604cb3](https://github.com/ChurilovMaksim/BGS/blob/a1a7604cb34291bbe0990b930e72b99a16790234/manuscript/current_snapshot.json) |
| 2026-12-29 editorial cycle47 (4396-page exact snapshot) | 4396 | [GitHub: b838d11915](https://github.com/ChurilovMaksim/BGS/blob/b838d11915ed6c2d92fc0c8d3d80ee73780fe487/manuscript/current_snapshot.json) |
| 2026-12-29 editorial cycle44 (4396-page exact snapshot) | 4396 | [GitHub: c478c33869](https://github.com/ChurilovMaksim/BGS/blob/c478c33869898217c8016a149f40542aeae5fe31/manuscript/current_snapshot.json) |
| 2026-12-29 editorial cycle40 (4395-page exact snapshot) | 4395 | [GitHub: b17ed73e59](https://github.com/ChurilovMaksim/BGS/blob/b17ed73e59ad94c22d696ae3fa6c943e052ac11a/manuscript/current_snapshot.json) |
| 2026-12-29 exact current-main union editorial cycle38 (4394-page snapshot) | 4394 | [GitHub: 3cd1dc574c](https://github.com/ChurilovMaksim/BGS/blob/3cd1dc574c272d633672325b861fcd4fd0bcd2d7/manuscript/current_snapshot.json) |
| 2026-12-28 recovered editorial cycle 35 | 3228 | [GitHub: 27919b4ea0](https://github.com/ChurilovMaksim/BGS/blob/27919b4ea07c267ea9fa0769f28bd4d755da075c/manuscript/current_snapshot.json) |

<!-- END GENERATED: manuscript history (render_status.py) -->

For maintainers: fast-forward the archive branch to the verified published
commit holding the old current PDF, then fetch it and run
`--record-historical FULL_COMMIT --label LABEL` while that exact PDF is still
current. This validates every old snapshot and records the new one atomically,
without removing any files. Remove old parts only after the new typesetting
receipt and exact current PDF have independently passed verification. The local publisher uses an exclusive publication lock; a crash may leave it in place. Do not remove a remaining lock until you have confirmed that no publisher is running and the current receipt and its exact parts are intact.


## 20 December 2026: native return statistics and finite spectral masks

TRACE-977–978 record the sharp ordered arrival Gram, an Abel bound for
its compressed return energy, and signed tests of two finite eigenpair
masks at the previously certified dimension. They do not determine the
canonical signed limit. The historical snapshot had
**685 A4 pages** and SHA-256
`0c8165e00f989a337756b259ebba66ea97a6b0632905e4ec443691a9fbc2ef0a`.
See [the exact finite replay and build receipt](../evidence/research/native_return_stats/README.md).

## 20 December 2026: widened tracking and native late-clock response

TRACE-972–976 add exponential compatible-fibre tracking, a growing
Haar aperture bound, exterior transfer for larger protected cubes, and
native late-clock covariance tests, and an entropy bound that separates
the physical Gaussian-Boolean eigenword sector. The canonical signed value
is still open. The intermediate widened-tracking build had
**684 A4 pages** and SHA-256
`8b07f397aa69368e5fa03f5e910b98fc6832a042926e315af07a94f3a961c04f`.
See the [build and finite controls receipt](../evidence/research/native_wide_packet_bridge/README.md).

## 20 December 2026: native fixed-pin response

TRACE-968–971 record stability of the frozen sectors, a finite
algebraic differential corollary, the outer tangent, and the spectral
crowding diagnostic. The literal canonical limit is still open.
The [response edition](https://github.com/ChurilovMaksim/BGS/blob/8cd96cfd11689665411510d1c452fb7ae338471a/manuscript/BGS_unified.pdf) has **682 A4 pages** and SHA-256
`492a4e96469f4bcc0669be6c27f670753e08c38d3607447cc70c51560265f7fe`.
See the [build and finite controls receipt](../evidence/research/native_frozen_kick_response/README.md).

## 20 December 2026: further original-map sector results

TRACE-964–967 add the invariant replica projection, the surviving
eigenpair representation, compensation inside protected Hall cubes and the
rotation-saturated W6 component. The two exact sector evaluations, −4/3
and −4, belong to different algebraic decompositions. Neither closes
TRACE-005 or BGS-001.

The [earlier 20 December PDF](https://github.com/ChurilovMaksim/BGS/blob/aa7cf479a9aab7d8bd961c0a50e337d1b82e2512/manuscript/BGS_unified.pdf) has **681 A4 pages** and SHA-256
`ecd0bfdcbed11280821d7713874566020ba79d6325360c96bbdf00e054af4ae0`.
See the [build and scope receipt](../evidence/research/native_heisenberg_sector_packet/README.md).

## 19 December 2026: full source reconciliation

The unified TeX now includes the [December synthesis](unified_sections/december_synthesis.tex)
and detailed complementary proofs for [earlier and parallel branches](unified_sections/editorial_earlier_parallel.tex),
[return and orbit assignments](unified_sections/editorial_fixed_map_early.tex), and
[signed sectors and rare clocks](unified_sections/editorial_fixed_map_late.tex).
Appendix A locates explicit mentions, including inclusive TRACE ranges. Appendix C
gives every registered entry its official status, a bounded scope cue, and its
primary proof source. The [machine-readable coverage map](../record/manuscript_coverage.json)
also lists all maintained topical notes, including supporting notes without a
separate registered claim. A prose locator is not a verdict that a full theorem
is restated, and an appendix-only entry is not an omitted source.

To refresh both manuscript-generated layers after a registered change:

```sh
python computations/maintenance/render_manuscript_scope.py
python computations/maintenance/render_appendix_a.py
python computations/maintenance/audit_manuscript_references.py --check --strict-labels
python computations/maintenance/build_unified_manuscript.py --output-dir build/unified-paper
```

The [checked 19 December PDF](https://github.com/ChurilovMaksim/BGS/blob/482a975233af121b0720ca13f9c6096d9977444a/manuscript/BGS_unified.pdf) has **680 A4 pages** and SHA-256
`7d868694cafcfd8aa4a702698d0c54d6e990d1aee31f01b41156c63202759420`.
The [edition audit](../record/audits/manuscript_reconciliation_20261219/README.md)
records the exact input scope, the structure and reference checks, and the
separate page-level checks. These checks do not certify new proofs.
Historical receipts below refer to their dated artifacts.


## November fixed-map continuation

The unified sources now include
[the November section](unified_sections/november_fixed_map_continuation.tex).
It distinguishes the new pending high-overlap route, finite Pell witnesses,
arithmetic exact-spectrum controls, and proved abstract transfer implications.
The [maintained notes](../mathematics/fixed-map/archive_continuation/README.md)
contain the detailed statements and reproduction links.
The November checked-in snapshot was the validated 382-page pdfLaTeX build
(SHA-256 af416f17b8d437a4450df27b035a137aec6ee4b1c89367e6cb19b72bf6568ce8). The new section was also reviewed on pages 270–271.


## Fixed-map update, 18 November 2026

The conclusion adds the sevenfold oldspace singular spectrum, its Haar
comparison, and the finite Pell witnesses for the prescribed band-two test.
The Lines I–N chapter now states the squarefree hypothesis at the eligible
prime indices. The consolidated PDF has 380 pages. The repository builder
passed its reference, destination and box checks. See the
[verification record](../evidence/research/20261118_oldspace_spectrum/README.md)
for the proof and certificate boundaries.

## Final polish pass, 5 November 2026

The abstract (`front_matter.tex`), the introduction (`ch01_introduction.tex`) and the conclusion
(`unified_sections/ch15_conclusion.tex`) now describe eight phases and the registry as of 5 November 2026 (438 claims:
353 proved, 17 verification-pending, 25 conditional, 42 open, 1 refuted). Phase VIII (BGS-TRACE-337..355) has no section
of its own: it is summarized in those three places and listed in Appendix A, and its proofs stay in
`mathematics/fixed-map/lineN_span_theorem.md` and the `computations/verification/{h6_p0,h7_scope,h5_ceiling,lemma_s}/`
reports. The conclusion's "Draft note" label is now "Scope note", the reading map (`figures/fig_reading_map.tex`) shows the
"Lines B--H" and "Lines I--N" parts and no longer marks Chapter 15 as a draft, and two headings that read "eta two" now
typeset \(\eta=2\). No chapter was reordered and section and theorem numbers are unchanged. The rebuilt PDF has
**380 pages**, 0 overfull boxes and no unresolved references (builder status PASS; receipt:
[final_polish](../evidence/executions/20261105/final_polish/README.md)).

## Final editorial pass, 1 November 2026

The abstract (`front_matter.tex`), the introduction and guide (`ch01_introduction.tex`) and the conclusion
(`unified_sections/ch15_conclusion.tex`) now describe the whole programme in seven phases, from the September arithmetic
chapters to Lines I–N, with the registry counts of that date (419 claims). A `\part*` divider "Lines B--H" now precedes the Line C–H
sections; section and theorem numbers are unchanged. That build had **381 pages**, 0 overfull boxes and no unresolved
references; see "Historical integration and verification" below. Dated sections below describe earlier revisions.

## Phase-4 Pass 2: chapter assembly, 25 October 2026

The manuscript now reads as chapters. Part dividers mark chapter
boundaries in reading order (31 dividers; 14 with table-of-contents
entries). Input order is unchanged, so the table of contents follows
reading order even where it interleaves chapters: Chapter 13 (shells,
tomography) precedes Chapter 12 (fixed-map frontier) in the contents
because the shell files precede the fixed-map files in the input
sequence. The current build has **339 pages**, 0 errors, 0 undefined
references or citations, 0 overfull boxes, and 13 underfull boxes
(the same underfull count as the Pass-1 baseline).

Reading order: front matter (title, notation — the notation section
now has a table-of-contents entry), Chapters 2–14, Appendix A (claim
index, mentions rescanned after this pass: 122 hits / 68 distinct IDs),
Appendix B (provenance and verification), the supplement, and the
references. Chapter 7 (Floquet, coboundary and smooth resonance fields)
is now a single file,
`unified_sections/ch07_floquet_coboundary_resonance.tex`, holding the
Floquet, weighted-echoes, and coboundary material in the original input
order; the three previous files are retained in the tree but no longer
wired into the build. Appendix B now carries the provenance and
verification record in place of the compiled audit chapter:
`audit_and_frontier.tex` and the Chapter 15 conclusion seed
(`unified_sections/ch15_conclusion_seed.tex`) are retained in the tree
unwired, and `consolidation_addendum.tex` stays compiled, since its
record exists nowhere else. The 16 registry-labelled claim paragraphs
of the fixed-map frontier deferred in Pass 1 are resolved: 13 became
16 numbered theorems (70.1–70.16) with pointer sentences to Appendix A,
and 3 stay as prose — the chapter index list, BGS-FLOW-020 (scope
genuinely uncertain), and BGS-TRACE-011 (assertions diffuse across its
subsection with proof prose interleaved). No content was cut anywhere;
the disclosure footnote in the root file is unchanged.

## Trace closure edition, 22 October 2026

The [new section](unified_sections/inserted_trace_closure.tex)
closes TRACE-109/110 and presents TRACE-112/113. The current three-pass
build has **324 pages**, no unresolved references or citations, and no
horizontal overflow. The new section's three pages were visually inspected;
two inherited long-path overflows were corrected by typesetting alone.
[Build receipt](../evidence/executions/20261022/trace-closure/manuscript_build.json)
and [scientific review](../record/spectral_research/trace_closure.md).
Earlier build counts and warnings below refer to their dated revisions.
The microscopic signed hierarchy and BGS remain open.


## Final spectral edition, 21 October 2026

The new [spectral section](unified_sections/spectral_corpus_one_step_returns.tex)
summarizes TRACE-108--111 with exact proved/conditional boundaries.
The current three-pass build has **322 pages**, no unresolved references,
and no overflow in the new section. Three new-section pages were inspected.
Two inherited long-path overflows remain in older sections and are recorded
in the [build receipt](../evidence/executions/20261021/spectral-final/manuscript_build.json).
The [thematic proof edition](../mathematics/spectral_research/README.md)
and [integration review](../record/spectral_research/spectral_final_integration.md)
control mathematical status. Earlier dated build claims below refer to their
original source revisions.

[BGS_unified.tex](BGS_unified.tex) is the single maintained publication root
on `main`. It presents the research corpus; current registered status is
in [claims.json](../record/claims.json), with the dated narrative in
[the claim ledger](../record/claim_ledger.md), followed by canonical
mathematical sources under [mathematics/](../mathematics/README.md).

**Current continuation, 19 October 2026:** the new
[phase-cluster section](unified_sections/circular_phase_trace_schemes.tex)
records fixed-trace laws, the full four-port cancellation and second-defect sum,
the joint quartic family for tau<1/9, and the exact positive Cauchy-source boundary.
[Maintained mathematical sources](../mathematics/trace-bridge/phase_ensemble_continuation.md)
control its scope. The feedback and fixed-channel implications retain their
explicit conditional inputs. The frozen-model signed hierarchy and BGS remain open.

The accepted three-pass build has **311 pages**, with no horizontal overflow
or unresolved references/citations and unchanged TeX input hashes.
[Build receipt](../archive/evidence/executions/20261019/repository-integration/manuscript_build_accepted.json)
and the rejected first-build logs are retained.
[Remote workflow disposition](../archive/evidence/executions/20261019/repository-integration/publication_c49e351.json)
records startup failures without executed code steps; remote build success is not asserted. The rejected build exposed an
inherited unbreakable source path; only its typesetting was corrected. Earlier page counts and visual checks refer to their original source
revisions; they do not certify this later section. The 12 October manuscript
summary's unresolved trajectory premise was subsequently addressed by TRACE-080
in its explicit startup/cutoff regime. Microscopic reference identification
and the fixed propagator remain separate open obligations.

The [scientific corpus atlas](../docs/corpus_atlas.md) maps the seven
principal subject areas to their canonical proofs, bibliography and evidence
and records why retained historical copies must not be deleted in bulk.

## Mathematical content and submission coverage

The [phase-channel/jet section](unified_sections/phase_channel_jets.tex)
presents TRACE-053/054/056, including the optimal matrix coefficient $4/3$,
and explicitly retains TRACE-055 as verification-pending. TRACE-055 is
therefore not in the same status class as TRACE-053/054/056: it has no
maintained proof source in `mathematics/` (its registry source is the
dated research checkpoint `record/research_checkpoint_20261008.md`) and
must not be cited as a reconstructed analytic result. The
[attached-PDF review](../literature/phase_channel_jet_sources_20261008.md)
states which final-section assertions have maintained proofs and which
remain unpromoted. The consolidated build is not a blanket acceptance of
the submitted 293-page article.

The fixed-map chapter includes FM-018/019's auxiliary gap results. FM-020's
[original-channel theorem](../mathematics/fixed-map/original_channel_gap.md) closes the
original two-copy microscopic-rate question. Nonlinear quenched control,
higher-copy estimates, signed noise removal and deterministic BGS retain
separate open boundaries. Earlier wording about the original rate is
superseded at precisely this scope.

## Maintained, TeX-canonical and generated sources

The six `unified_sections/return_*.tex` chapters, the fixed-map frontier
and the finite-orbit resonance chapter are **hand-edited TeX-canonical
sections**. Their converted theorem environments and numbering must be
preserved. Edit these TeX files directly and reconcile any changed theorem
statement or hypothesis against the related maintained Markdown proofs;
neither representation may silently strengthen the other. The three legacy
synchronizers (`sync_return_sections.py`, `sync_fixed_map_section.py` and
`sync_finite_orbit_section.py`) **refuse regeneration**. Their `--check`
mode prints `SKIP` and **does not detect drift**; do not interpret its
zero exit code as evidence of mathematical or textual equivalence.

Other genuinely generated sections follow the declared regeneration or
fail-closed check commands. The distinct generated and hand-edited source
contracts are in [generated_sources.json](../record/generated_sources.json).
Sequential `*_partN.tex` files are non-overlapping source segments, included
in order to preserve recovered text bytes. They are not competing manuscripts.
Return-law equation tags use the `Ret.` prefix.

A read-only [TeX source/citation audit](../computations/maintenance/audit_manuscript_references.py)
checks the complete included source closure, citation keys and bibliography
uniqueness before both CI manuscript builds. It reports unresolved or
duplicate cross-reference labels separately, without pretending that a
well-formed reference establishes mathematical validity.

## Sections compiled through nested inputs (corrected in Pass 0)

Two files in `unified_sections/` do **not** appear as direct `\input` lines of
[BGS_unified.tex](BGS_unified.tex), but both **are** part of the build rooted at
that file (verified against the transitive `\input` closure in Pass 0; the
earlier "excluded from the build" labels were stale and are corrected here):

| File | Status |
|---|---|
| `unified_sections/cayley_curve_uniform.tex` | Compiled through the nested `\input` at `unified_sections/cayley_scaling.tex:60` |
| `unified_sections/intermediate_old_layers.tex` | Merged into `unified_sections/literal_time_multiplicity_bounds.tex` in Pass 0 (previously a nested `\input` at line 42); its content remains in the build |

No content was dropped in this correction.

Eight further sections (the Wiener block) appear as direct `\input` lines of
[BGS_unified.tex](BGS_unified.tex) since Pass 0; they were previously reached
through [consolidation_addendum.tex](consolidation_addendum.tex) (formerly
`final_delivery_note.tex`), which now holds only the consolidation addendum
record; they are part of the build.

## Build

From the repository root:

```sh
python computations/maintenance/build_unified_manuscript.py --output-dir build/unified-paper
```

If `pdflatex` is not installed, the builder falls back to Tectonic (`$TECTONIC` or
`tectonic` on `PATH`; force either with `--engine pdflatex|tectonic`). The same
gates apply to both engines (no overfull boxes, no unresolved references or
citations, no duplicate labels, unchanged inputs, parsed page count), and
`build_manifest.json` records `engine_kind`. pdfLaTeX remains the CI engine.

The builder writes generated artifacts under the requested output directory.
[REPRODUCE_unified.md](../REPRODUCE_unified.md) documents the environment,
source modes and wider verification procedure.

Focused [publication scopes](../papers/README.md) refer to canonical sources
without duplicating proof authority. Old standalone articles are recoverable
from Git history. The retained `finite_orbit_note.tex` is an immutable
execution input named by the [22 September manifest](../archive/evidence/20260922/run_manifest.json),
not a second maintained publication root.


## Editorial architecture for a continuing research manuscript

The current LaTeX title, PDF metadata, and abstract explicitly identify
the programme's central **open** deterministic spectral target and distinguish
the BGS 1984 GOE motivation from this unitary-class Sine$_2$ model.
The structure and order of all incorporated scientific sections are preserved
to maintain the research record; readers should not infer theorem
dependencies from chapter adjacency. The PDF bibliography now includes both
the original BGS paper and the cited loop-equation characterization, and
uses published metadata for the Lounici–Meziani–Peyré tomography article.



The full manuscript is deliberately retained and maintained as an **ongoing
research monograph**. It is not a completed BGS proof, a journal-ready
single-result paper, or a disposable log. The long chronological development
remains useful, but later sections must be read subject to the current
[claim ledger](../record/claim_ledger.md) and explicit corrections.

For readers interested in the original central question, use this route:
[exact model and fixed-map frontier](../mathematics/fixed-map/fixed_map_resolvent_frontier.md)
→ [joint-trace bridge](../mathematics/trace-bridge/trace_to_local_statistics_bridge.md)
→ [actual-map intensity/path theorems](../mathematics/fixed-map/position_chain_mixing.md)
→ [balanced pair frontiers](../mathematics/trace-bridge/phase_ward_identity.md)
→ [still-open obligations](../mathematics/open_questions.md).
For the broader mathematical programme, follow the
[topic navigator](../mathematics/topics/README.md) and the manuscript
table of contents. The research programme has multiple related but
noninterchangeable asymptotic regimes.

**Editorial guardrails:** preserve the existing TeX root, section input order,
stable labels, theorem statements and protected generated sections unless
their authoritative mathematics is deliberately re-reviewed. Improve the
reader-facing entry points and supplement them with explicit source links
rather than repeatedly reworking the manuscript or silently changing old
proofs. The [editorial reading map](../docs/editorial_guide.md) states the
protocol. A successful LaTeX build is typesetting evidence, not proof evidence.

## Historical integration and verification

The 28 October Aristotle integration updates the canonical TeX sources (the
claim index, provenance appendix, tomography chapter and conclusion) and carries
the ERR-060 pure-loss correction without replacing earlier manuscript sections.
The previous `BGS_unified.pdf` snapshot was regenerated on 5 November 2026 (final polish
pass) from the then-current TeX sources, including the chapter "Lines I--N and the conditional
gas theorem" (`unified_sections/lines_I_N_gas_theorem.tex`), the part divider for
Lines B--H, and the abstract, introduction and conclusion revised for Phase VIII. It is a 380-page
local build (`build_unified_manuscript.py --engine auto --publish`, pdfTeX, TeX Live 2026,
0 overfull boxes, no unresolved references; PDF sha256
181d84d53a9cc14c4c101d6d1f3075c8bb32be1a93b96e15da3f5b7902e0497a, receipt in
[`evidence/executions/20261105/final_polish/`](../evidence/executions/20261105/final_polish/README.md)).
The previous 381-page build of 1 November 2026 (Tectonic 0.17.0, PDF sha256
b2a63e5039736b5ab0fa049faebcc0647e6006836917b9dcc2f479531c97d3e7) is recorded in
[`evidence/executions/20261101/final_editorial/`](../evidence/executions/20261101/final_editorial/README.md).
An earlier 379-page build is recorded in
[`evidence/executions/20261101/final_presentation/`](../evidence/executions/20261101/final_presentation/README.md);
the TeX source stays authoritative. The 343-page build recorded in the [historical integration
receipt](../evidence/formalization/aristotle_20261027/receipt.json) is not a
post-merge GitHub Actions verification.

[The research record](../record/README.md) indexes the 11–19 October continuations.
[The repository audit](../archive/record/repository_reconciliation_20261020.md) records current
source/build checks separately from historical receipts. Integration does not
imply submission, independent refereeing or BGS closure.
