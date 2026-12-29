# Reproduce the current consolidated research state

## Current verification entry points

The [Scientific verification workflow](.github/workflows/ci.yml) is the
implemented CI matrix: metadata and structure, Python/C++ replay and its
maintenance tests, Lean, manuscript, and the Wave2 portable checks. The
[Independent manuscript build](.github/workflows/build-manuscript.yml) makes
a separate PDF artifact for manuscript-facing changes; the main workflow
supplies the required `manuscript` job. A workflow definition is not an
execution receipt.

The dated [1 November editorial receipt](evidence/executions/20261101/final_editorial/README.md)
records what was actually run at that snapshot, not a substitute for the
current workflow. Dated reproduction sections below stay scoped to their
own revisions. For the completed historical review, see the
[28 December audit](record/audits/legacy_historical_audit_20261228.md).
Heavy reproducibility packets have their own environment and resource contracts:
[TRACE173](evidence/executions/20261228/legacy_batch109/trace173-complete/REPRODUCE.md),
[TRACE208](record/audits/legacy_batch105_20261228/trace208-v0-full.md),
[TRACE307](evidence/executions/20261227/legacy_batch99/trace307/REPRODUCE.md), and
[TRACE326/327/335](evidence/executions/20261227/legacy_batch98/trace326/portable/REPRODUCE.md).
A scalar receipt redecision is not a fresh raw-data generation. The manuscript synchronization checks use Pandoc 3.12.1.

## December marked-return arithmetic

From the repository root, run:

```sh
python3 -m unittest discover -s computations/maintenance/tests \
  -p 'test_december_marked_return_replays.py' -v
```

This runs the three integer-only Node.js replays used in the
[marked readout](mathematics/fixed-map/physical_same_time_low_weyl_mark_readout_20261209.md)
[primitive-mark criterion](mathematics/fixed-map/physical_full_pair_equivalence_two_primitive_marks_20261209.md),
and [Pell antipodal phase calculation](computations/verification/physical_pell_antipodal_folded_phase_replay_20261209.cjs).
The expected counts are 3,058 compatible-grid and charge cases and 774
primitive grid, charge, and phase cases; the antipodal replay checks 472
shift coefficients, 360 tapers, and 44,448 modular plaquettes. Scientific
verification runs these tests through its existing maintenance-suite
discovery. None evaluates the physical marked traces or an asymptotic
pair limit.

## Trace closure checks, 22 October 2026

Run `python3 -O computations/verification/trace_closure_checks.py` for the
new exact rational and exponent checks. Then run the three renderers in
`computations/maintenance/` with `--check`,
`sync_finite_orbit_section.py --check`, and
`check_spectral_edition.py` in `computations/verification/`.
The [new receipt](evidence/executions/20261022/trace-closure/README.md)
distinguishes finite checks, analytic author check, primary-source inspection
and the new manuscript build. No old evidence is replaced.

## Final spectral source edition, 21 October 2026

Reconstruct/check every preserved source projection with
`python3 computations/maintenance/rebuild_spectral_corpus.py --check`.
Reproduce the bounded historical checks with
`python3 computations/verification/replay_spectral_corpus.py --output-dir /tmp/bgs-spectral-replay-results`
(numpy and mpmath required). The independent finite Hessian comparison is
`python3 -O computations/verification/weighted_trace_hessian_checks.py`.
[Exact contexts, exclusions and original/fresh receipts](evidence/executions/20261021/spectral-final/README.md)
and [scientific review](record/spectral_research/spectral_final_integration.md).

## Current consistency checks

Run the scientific-registry, repository and bibliographic metadata audits first.
For a fail-closed local replay of all read-only commands in the two relevant
CI jobs, run `python computations/maintenance/registry_preflight.py --output-dir /tmp/bgs-preflight-NEW` with a fresh output directory. It compares its fixed command plan with the checked-in workflow before executing, writes per-command logs and hashes, and stops on failure. This does not replace the independently hosted computation, Lean and manuscript gates.
For a new external theorem ID, also record the explicit scoped admission in the reviewed external epoch and run `python -m unittest computations.maintenance.tests.test_external_epoch_preservation` before opening the frozen PR. Do not silently extend the admitted-ID set or change sealed contracts.
Also run render_claim_registry.py --check, render_errata.py --check and
render_research_views.py --check from computations/maintenance/.
The verification inventory is a separate historical risk/provenance surface.
Check its metadata with `python computations/maintenance/reconcile_claim_inventory.py --check`.
For reviewed existing claim edits that only preserve state and append receipt
links, run the same tool with `--reviewed-id BGS-TRACE-...` for each changed
claim. It validates the exact previous Git blob, requires the full changed-ID
set (including dependency changes), and updates only inventory metadata and
the mechanical Lean-link tag; it does not adjudicate theorem validity or risk. The new exact local Git blob is stored so consecutive reviewed edits before a commit remain reproducible; no ref or index is moved.
New/removed IDs, state/evidence-tier changes, removed links and registry-policy
changes require explicit manual classification instead. Review the diff and
run all consistency and proof gates before integration.
[The 20 October reconciliation audit](archive/record/repository_reconciliation_20261020.md) records
execution scope at that historical snapshot. Dated integration checkers pin their original source
and manuscript hashes; they are not perpetual gates for later revisions.

The canonical editable publication entry point is `manuscript/BGS_unified.tex`. Current registered status is in `record/claims.json` and its generated view; the dated narrative is `record/claim_ledger.md`; the consolidation audit is `record/final_consolidation_audit_20260906.md`.

The 4 October actual-start comparison, cluster obstruction, logarithmic
phase bounds and circular relaxation are reviewed in `archive/record/general_start_review_20261004.md`.
Their finite controls require the pinned Python requirements and run as:

```sh
python3 computations/verification/coboundary_general_start.py \
  --output build/general-start-replay.json
python3 computations/verification/circular_dyson_relaxation.py \
  --output build/circular-dyson-replay.json
```

This checks finite normalizations, geometry and prior kernel conventions;
it is not a Brownian simulation or an asymptotic BGS certificate.

The finite-orbit section has a maintained mathematical source and a
hand-edited TeX-canonical exposition. The legacy command
`python computations/maintenance/sync_finite_orbit_section.py --check`
now confirms only the protective SKIP; it does not check equivalence.
The 22 September proof, audit, source-level Lean kernels and exact finite
regressions are indexed in `archive/record/integration_20260922.md`.

The 24 September audit of the submitted 87-page fixed-map article and the
exact boundaries of its three retained claims are in
`archive/record/submitted_article_review_20260924.md`. The attached source and
outputs were replayed in isolation; the compact maintained versions can be
reproduced with:

```sh
python -S computations/verification/frozen_seven_cut.py \
  --output build/frozen_seven_cut.json
python -S computations/verification/frozen_total_minors.py \
  --output build/frozen_total_minors.json
python -S computations/verification/frozen_antireversor.py \
  --output-dir build/frozen_antireversor
cmp archive/evidence/20260924/frozen_seven_cut.json build/frozen_seven_cut.json
cmp archive/evidence/20260924/frozen_total_minors.json build/frozen_total_minors.json
cmp archive/evidence/20260924/antireversor/certificate_result.json \
  build/frozen_antireversor/certificate_result.json
```

The antireversor reference CSVs can be compared in the same manner.
Alternatively select these three names with repeated `--only` arguments
in `verify_workspace.py`. None of these finite computations evaluates the
unproved sine-kernel or Abel limits.

The next two submitted continuations are audited in
`record/two_continuations_review_20260924.md`. To reproduce their retained
integer-only regression for `BGS-FM-010`:

```sh
python -S computations/verification/frozen_arithmetic_traces.py \
  --output build/frozen_arithmetic_traces.json
cmp archive/evidence/20260924/frozen_arithmetic_traces.json \
  build/frozen_arithmetic_traces.json
```

This checks finite fixed-point counts and a rational kick-coefficient
margin, not the all-dimension proof, the effective `BGS-FM-011` bound,
or any microscopic statistic.

To check the finite normalizations of the two-clock Gram falsifier and
the pair-resolvent identity (`BGS-TRACE-008`, `BGS-RES-006`), run:

```sh
python -S computations/verification/gram_resolvent_normalization.py
```

The eight deterministic finite cases do not establish the asymptotic
counterexample or the fixed-map CUE limit; their proofs and boundaries
are in `mathematics/trace-bridge/two_clock_gram_falsifier.md` and
`mathematics/fixed-map/fixed_map_resolvent_frontier.md`.

Byte-level delivery provenance is recorded in `archive/delivery-20260906/README.md`. Historical divergent branch heads/tree SHAs are recorded in `archive/branch-snapshots/README.md`; their source trees are deliberately not vendored into `main`.

## Git checkout and ZIP/archive execution

The runner supports two explicit source modes. In a Git checkout, it requires
an initially clean worktree unless `--allow-dirty` is deliberately supplied.
It hashes tracked and nonignored untracked files, checks content again after
execution, and records the initial local `HEAD` as `input_commit`. That local
commit is not a verified upstream identity: `upstream_commit` remains null.
Do not initialize a synthetic Git repository to make an archive look upstream.

A ZIP without `.git` must use an explicit file SHA-256 manifest. The archive
publisher should generate a manifest for the exact bytes being distributed,
ship it alongside the archive, and publish its SHA-256 through the delivery
channel. If no publisher manifest exists, the recipient can create a local
baseline before running checks:

```sh
logs=$(mktemp -d)
python computations/maintenance/workspace_sources.py --root . \
  --output "$logs/archive-source-manifest.json"
python computations/maintenance/verify_workspace.py \
  --archive-manifest "$logs/archive-source-manifest.json" \
  --build build/cmake --logs "$logs/checks" \
  --output "$logs/workspace-verification.json"
```

Note: `--logs` must point outside the repository (CI uses
`$RUNNER_TEMP/checks`). An in-tree `--logs` directory breaks checks that
require external output directories (e.g. `charge_strengthening_replay`,
which refuses in-repo output).

The manifest schema is `bgs-archive-source-manifest-v1`, with an explicit
`files` map from relative POSIX paths to SHA-256 and `upstream_commit: null`.
A recipient-created manifest only establishes a baseline for those local
bytes; it does not authenticate the publisher, original ZIP, or upstream
revision. Keep the original manifest rather than regenerating it after a
failed comparison. For archives, both commit fields and Git status fields
are null. Neither a hash match nor a successful check is a proof certificate.

Archive inventory includes historical evidence and binary inputs. It excludes
only the generated/developer directory names listed in
`computations/maintenance/workspace_sources.py` (notably `build`, `.git`,
virtual environments, Python caches, `.lake`, and scratch directories).
Manifest files must live outside the inventoried tree, for example in `build/`.
Missing, modified, added, unsafe-path, and symlink inputs fail closed; input
changes during execution fail after saving the execution report. Archive mode
cannot be combined with `--allow-dirty`, and cannot replace Git mode inside a
Git checkout. Outputs and build artifacts must stay in `build/` or outside the
source root. An archive nested inside another repository does not inherit its
parent's commit identity.

The cheap provenance and byte-hygiene controls are:

```sh
python -m unittest discover -s computations/maintenance/tests -v
python computations/verification/text_control_audit.py
```

These tests exercise temporary Git and non-Git fixtures, unknown/missing
versions, changed/missing/added source files, unsafe paths, and mutation during
execution. Temporary test commits have no relation to project provenance.
The byte audit rejects every C0 byte except TAB and LF in maintained UTF-8
text; binary formats and immutable `archive/`, `evidence/`, and `papers/`
history are explicitly outside its editing policy.

## Dependencies and execution limits

Use Python with the exact package versions in `requirements.txt` (CI targets
Python 3.13), CMake >= 3.20, a C++20 compiler, and Boost development headers.
The workspace runner rejects missing, unknown, or mismatched pinned Python
package versions before running checks. Selected C++ checks also require
identifiable CMake/compiler/Boost versions. The Boost probe preprocesses
`boost/version.hpp` with the selected compiler;
use `--boost-include` for an explicit include directory. Unreadable or
inconsistent version macros are rejected.
Python-only focused runs do not require CMake, C++, or Boost; direct
standard-library scripts may still run without the pinned scientific packages,
but the workspace runner requires the complete pinned Python environment.
Missing executables and timeouts are recorded as failed checks, never passes.

Build C++ executables afresh from this source tree before a complete replay.
The original momentum-phase verifier is byte-pinned and has a hard-wired
evidence destination. The workspace runner stages that verifier unchanged
under a new log directory and hashes its fresh result; it does not overwrite
or restore the retained evidence.
The runner fingerprints executed binaries/interpreters, sources and logs, but
does not prove that a preexisting binary was built from a given source. Python
package artifact hashes and the OS toolchain are not a hermetic lock. Actual
versions are recorded; Lean/TeX builds are separate and are not inferred from
a Python/C++ pass. Source fingerprints detect before/after changes, not a
transient modification restored during execution. Do not edit inputs while
verification is running.

Run the cheap fail-closed metadata and structural gates first:

```sh
python computations/verification/scientific_registry_audit.py
python computations/verification/repository_audit.py
```

Then install the pinned Python requirements before scientific computation:

```sh
python -m pip install -r requirements.txt
```

Build and execute the maintained C++/Python verification surface:

```sh
cmake -S . -B build/cmake -DCMAKE_BUILD_TYPE=Release
cmake --build build/cmake --parallel
logs=$(mktemp -d)
python computations/maintenance/verify_workspace.py \
  --build build/cmake \
  --logs "$logs/checks" \
  --output "$logs/workspace-verification.json"
```

To reproduce only the ten return-law checks (without compiling C++):

```sh
python computations/maintenance/verify_workspace.py \
  --build build/cmake --logs build/return-checks \
  --output build/return-checks/manifest.json \
  --only general_cat_return_laws --only phase_space_return_gas \
  --only periodic_point_trace_comparison --only fixed_harmonic_return_gas \
  --only analytic_kick_return_gas --only even_period_spin_resonance \
  --only hyperbolic_return_pressure --only pell_resonance_lattice \
  --only return_trace_obstruction --only return_local_limits
```

A focused manifest records its selection and does not certify the complete
historical suite. Each return-law producer receives a separate JSON output
path; the runner records the source hash, exit status and log hash.

To replay the two 23 September checks without compiling C++, select them
explicitly. The first uses exact rational arithmetic for a finite symbol
check; the second is a floating-point finite-matrix diagnostic:

```sh
python computations/maintenance/verify_workspace.py \
  --build build/cmake --logs build/frozen-checks \
  --output build/frozen-checks/manifest.json \
  --only frozen_full_lag_gap --only frozen_kick_rank
```

The additional nonlinear pressure result has a focused exact Fourier
regression. This verifies its coefficient and fixed-point algebra, not the
analytic pressure theorem or quantum universality:

```sh
python computations/verification/nonlinear_pressure_variance.py \
  --output build/nonlinear_pressure_variance.json
cmp archive/evidence/20260923/nonlinear_pressure_variance.json \
  build/nonlinear_pressure_variance.json
python computations/maintenance/verify_workspace.py \
  --build build/cmake --logs build/nonlinear-check \
  --output build/nonlinear-check/manifest.json \
  --only nonlinear_pressure_variance --allow-dirty
```

Read `record/nonlinear_pressure_review_20260923.md` for the proof audit and
the precise source dependencies of `BGS-FM-006`.

Build every active Lean module with the version pinned in
`formalization/lean-toolchain`. Source presence is not compilation evidence:

```sh
(cd formalization && lake build)
```

The six return-law sections, the fixed-map frontier and the finite-orbit
resonance section are now hand-edited TeX-canonical exposition. Do not
regenerate them from Markdown: the legacy synchronizers refuse write mode
to preserve the theorem environments. Reconcile changed mathematical
statements and hypotheses manually against their proof sources. The
[generated-source policy](record/generated_sources.json) distinguishes
these curated TeX files from genuinely generated surfaces.

Use the current CI pin, Pandoc 3.12.1; the legacy return-law synchronizer
checks that version even in check mode. The 6 October repaired-source build
with Pandoc 2.17.1.1 and the earlier 3.1.3 renderer are historical. Before
building, mirror the current CI commands:

```sh
python computations/maintenance/sync_return_sections.py --check
python computations/maintenance/sync_finite_orbit_section.py --check
python computations/maintenance/sync_fixed_map_section.py --check
python computations/maintenance/audit_manuscript_references.py --check --strict-labels
```

The three legacy synchronization checks report SKIP for the protected
sections, not a proof of Markdown/TeX agreement. The reference audit checks
the included TeX source closure, citations and cross-references, not theorem
validity.

Other included manuscript sections are directly maintained TeX. Build the
canonical manuscript with pdfLaTeX without writing a generated PDF into the
source tree:

```sh
python computations/maintenance/build_unified_manuscript.py \
  --output-dir build/unified-paper
```

If `pdflatex` is not installed, the builder falls back to Tectonic (`$TECTONIC` or
`tectonic` on `PATH`; force either with `--engine pdflatex|tectonic`). The same
gates apply to both engines (no overfull boxes, no unresolved references or
citations, no duplicate labels, unchanged inputs, parsed page count), and
`build_manifest.json` records `engine_kind`. pdfLaTeX remains the CI engine.

The default build writes the PDF only to the chosen out-of-tree directory.
The direct historical `manuscript/BGS_unified.pdf` is not overwritten.
For a new living artifact, first preserve the exact current receipt in the
[historical snapshot index](manuscript/README.md#exact-current-cycle-history-28-december-2026).
Then run the verified build with `--publish --artifact-label NEW_LABEL` to
store exact byte parts and the current receipt locally; refresh
`render_status.py`. Prior parts remain until separately verified pruning.
The local publish operation never updates a GitHub branch or deletes an
older PDF.

Important audit correction: the earlier recorded 93-page manuscript check was a successful build of the reconstructed 204-file consolidation corpus with the current master TeX. It was not a proof that the then-current clean Git checkout was self-contained; that checkout was missing several `\input` targets. The cleanup commit fixes that defect and the structural audit now fails whenever any canonical TeX input is absent.

The active stack is Python/C++/Lean/TeX. Julia is retired and `repository_audit.py` rejects tracked `.jl`, `Project.toml`, and `Manifest.toml` files anywhere in the checkout, including `archive/`.

The finalization-era GitHub Actions attempts that were inspected had `runner_id=0`/no executed steps, so no green cloud-CI claim is inferred from them. Local verification evidence and cloud-runner status must remain separate.

Repository synchronization does not change mathematical scope: fixed-strength
microscopic BGS/GOE/COE/GUE universality remains open, and finite certificates
or obstruction results are not promoted to that theorem.

The machine-readable scientific state is split deliberately:
`record/claims.json` controls registered status and supplies stable IDs and
cross-layer links; `record/claim_ledger.md` is the dated narrative and does
not override the registry,
`literature/external_dependencies.json` pins load-bearing external theorem
locators, and `environment/runtime-manifest.json` describes the intended
execution environment. A scientific release should preserve all four.

Reproduce the new analytic illustration with
`python computations/analysis/return_obstruction_figure.py`. The plotted curves
are analytic limits and lower bounds, not measured cat-map spectra.
## Fixed-map supplement

The additional dependency `scipy==1.17.0` is pinned in `requirements.txt`.
From the root run:

```sh
python computations/maintenance/verify_fixed_map_supplement.py
python computations/maintenance/sync_fixed_map_section.py --check
```

The first command checks every retained inventory hash and Python source,
and runs 28 isolated finite replays, including independent C++ replay and
weighted minors through N=23. Results go to `build/fixed-map-replay/`.
Exploratory echo and redesigned-symbol monodromy simulations, and Wolfram
scripts, retain their dated evidence and are not counted as fresh runs.
The new Lean kernel is included in the pinned `lake build`; its current
execution status must be read separately from earlier 16-module reports.
See [the publication review](archive/record/fixed_map_publication_20260920.md).

## Scoped loop-reduction controls

The algebra checker is dispatched once by the maintained verifier aggregate.
The regression suite lives under maintenance/tests and separately exercises
normal/optimized success, injected failure, portable output and silent import:

```sh
python3 computations/verification/loop_test_reductions.py
python3 -O computations/verification/loop_test_reductions.py
python3 -m unittest discover -s computations/maintenance/tests -p test_loop_test_reductions.py -v
python3 -O -m unittest discover -s computations/maintenance/tests -p test_loop_test_reductions.py -v
```

These are exact finite algebra controls, not asymptotic mixed-loop proofs.

## 11 October checked continuation

The canonical mathematical status is in archive/record/chat_integration_20261011.md.
The curated exact controls use the pinned Python environment and a C++ compiler:

```bash
python3 computations/verification/circular_phase_controls.py
python3 computations/verification/bibliographic_metadata_audit.py --self-test
python3 computations/verification/scientific_registry_audit.py
python3 computations/maintenance/audit_manuscript_references.py
```

For a fresh version-2 bounded manifest, run from the repository root with a
new output directory and all inputs listed in the integration contract:

```bash
python3 computations/verification/circular_phase_controls/audit_tools/run_experiment.py \
  --root . --contract computations/verification/circular_phase_controls/integration_contract.json \
  --input computations/verification/circular_phase_controls.py \
  --input computations/cpp/circular_phase_ssyt_verifier.cpp \
  --input computations/verification/circular_phase_controls/scripts/exact_checks.py \
  --input computations/verification/circular_phase_controls/scripts/pfaffian_controls.py \
  --input computations/verification/circular_phase_controls/scripts/cumulant_formula_controls.py \
  --input computations/verification/circular_phase_controls/scripts/run_controls.py \
  --input computations/verification/circular_phase_controls/audit_tools/run_experiment.py \
  --input computations/verification/circular_phase_controls/audit_tools/validate_manifest.py \
  --input computations/verification/circular_phase_controls/integration_contract.json \
  --output build/chat-research-reproduction \
  --result build/chat-research-reproduction/summary.json \
  --timeout 60 --max-output-bytes 1048576 --max-memory-bytes 1073741824 \
  --max-cpu-seconds 50 --max-cores 1 --max-threads 1 \
  -- python3 computations/verification/circular_phase_controls.py \
  --output build/chat-research-reproduction
```

Validate its manifest with the same directory's validate_manifest.py and --root .
The Wolfram sources are computations/wolfram/circular_phase_20261011.wl and
computations/wolfram/walsh_clock_20261011.wl. The circular source's prior
remote exact Boolean receipt is preserved; local full-workspace verification
does not execute Wolfram. The 11 October Lean receipt built 23 finite kernels; those
kernels do not formalize the analytic path or universality proofs. The Mathlib
Jack arithmetic remains an uncompiled draft. The local execution packet
documents an IO.appPath adapter, which changes application-location lookup
only and does not alter Lean's kernel.

## Reviewed Schur continuation

The 11 October disposition is [the cavity continuation](archive/record/cavity_continuation_20261011.md).
The prior integration and its receipts retain their earlier source scope.
The new finite controls are reproduced by:

```sh
python3 computations/verification/schur_censoring_and_clock.py
cmake --build build --target schur_censoring_energy_verifier
./build/schur_censoring_energy_verifier
```

For a fresh bounded receipt, use a new output directory and all four declared
inputs:

```sh
python3 computations/verification/circular_phase_controls/audit_tools/run_experiment.py \
  --root . --contract computations/verification/schur_censoring_contract.json \
  --input computations/verification/schur_censoring_and_clock.py \
  --input computations/verification/circular_phase_controls/audit_tools/run_experiment.py \
  --input computations/verification/circular_phase_controls/audit_tools/validate_manifest.py \
  --input computations/verification/schur_censoring_contract.json \
  --output build/cavity-reproduction \
  --result build/cavity-reproduction/results.json \
  --timeout 90 --max-cpu-seconds 80 --max-memory-bytes 1073741824 \
  --max-output-bytes 1048576 --max-cores 1 --max-threads 1 \
  -- python3 computations/verification/schur_censoring_and_clock.py \
  --output build/cavity-reproduction/results.json
python3 computations/verification/circular_phase_controls/audit_tools/validate_manifest.py \
  build/cavity-reproduction/manifest.json --root .
```

The Wolfram source is `computations/wolfram/schur_censoring_20261011.wl`.
These controls do not execute an asymptotic proof or an analytic Lean check.

## Optional lossless PDF packaging

After the canonical TeX build, the published PDF may be losslessly repacked when distribution size limits require it. Install PyMuPDF 1.26.6 and zopfli 0.2.3.post1 in a scratch environment and run `python computations/maintenance/compact_unified_pdf.py /path/to/ordinary-build/BGS_unified.pdf /path/to/packed.pdf --receipt /path/to/compact_snapshot.json`. The verifier compares every decompressed page stream, page text, geometry, link destinations and outline and selected rendered pixels; no downsampling or source modification. If published, `manuscript/current_snapshot.json` records the packed PDF hash and size with the separate raw-build and packaging receipt. The ordinary independent TeX build remains the authoritative source check.
