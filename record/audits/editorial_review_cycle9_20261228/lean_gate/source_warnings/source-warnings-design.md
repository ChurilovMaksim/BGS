# Draft complementary source/warnings gate, pinned Lean/Lake 4.33.1

This is a separate design, NOT an active mandatory CI change. Environment census only checks serialized declarations and their axiom dependencies. It cannot certify anonymous examples that disappear during elaboration. A full source build and conservative source checks must complement the environment gate.

## Measured fixtures

Compiler is official Lean 4.33.1 commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Lake 5.0.0-src+819816b. `warnings-fixtures/run.sh` executed three isolated clean Lake projects with `lake --wfail --no-ansi build`:

* `example : True := True.intro`: exit 0.
* `example : False := by sorry`: exit 1, declaration uses sorry warning and build fails.
* `set_option warn.sorry false in example : False := by sorry`: exit 0. This is a negative control exposing the need for separate source policy; it is not acceptable production source.

`lean -t 0 -DwarningAsError=true AnonymousSorry.lean` also returned exit 1. However the `warn.sorry false` option can suppress the warning itself. Thus neither compiler warning escalation nor Lake warning failure alone is sufficient.

The real environment scan in `fixtures-anonymous-observed.log` returns PASS for both an anonymous `example : False := by sorry` and an anonymous native_decide example. Their anonymous proof is not serialized as a declaration; named/private declarations were checked by the previous six fixtures. This is an explicitly demonstrated **scope limit**, not evidence that the anonymous examples were trustworthy. The lexical and fresh-build layers reject the first; anonymous native evidence needs stable names or source-level independent review and must not be described as an axiom-free named theorem.

## Exact official mechanism and source locators

The installed official pinned compiler source is distributed with the verified v4.33.1 archive. See also the official tag:

* `https://github.com/leanprover/lean4/blob/v4.33.1/src/lake/Lake/CLI/Help.lean` `--wfail` help; `src/lake/Lake/CLI/Main.lean` near 287 sets `failLv := .warning`.
* `src/lake/Lake/Config/LeanConfig.lean` near 166–178: `leanOptions` and `moreLeanArgs` are supported, unlike `weakLeanArgs` which do not affect trace. A root-package `moreLeanArgs` option could impose `-DwarningAsError=true`, but no need to change the project yet: the tested CLI `--wfail` fails logged warnings. Lean’s CLI `-t 0` is explicit for the scanner and independent file tests. Do not assert a full project zero-trust recheck is affordable until measured.
* `https://github.com/leanprover/lean4/blob/v4.33.1/src/Lean/Log.lean` near 55–60 and 113: `warningAsError` converts warning severity. `src/Lean/AddDecl.lean` 69–96: `warn.sorry` option may suppress the warning, and the emitted warning is tagged `hasSorry`.
* `src/lake/Lake/Config/Workspace.lean` 433–435: `clean` removes ALL packages' build outputs, not just the root. Do not run `lake clean` against a shared dependency cache. Use a disposable exact source checkout with fresh root output directory.

## Proposed CI sequence (review and trial stage only)

1. Check out exact candidate head/tree, pin compiler and committed `lake-manifest.json`, record `lean --version`, `lake --version`, source SHA roster and package revisions. Reject dirty/drifting source and unexpected active modules.
2. Run the conservative `source_warnings_guard.py` against exact committed active source and compare current bytes and module roster. It masks nested comments, handles ordinary/raw strings and quoted identifiers while retaining string bytes conservatively, and flags `sorry/admit/sorryAx`, `warn.sorry`, `warningAsError` and `debug.skipKernelTC`. All 706 active source files in exact baseline passed. 16 synthetic tests passed both default and optimized Python. This is not a general Lean parser or adversarial macro security checker; a reviewer must inspect metaprograms, generated syntax/options, and any reported native trust. It may reject harmless diagnostic strings deliberately. No lexical scope promotion to complete mathematical proofs.
3. Fetch official pinned Mathlib dependency cache (not arbitrary root Bgs oleans). Ensure no root .olean/.ilean build artifacts exist. On a disposable fresh checkout execute `lake --wfail --no-ansi build` with `set -o pipefail`, preserve full raw log and exit status. A clean root is necessary: cached completed targets can suppress source warning re-emission. Do not allow silent root artifact reuse or ignore warnings. First run this as informative/nonmandatory to enumerate pre-existing unrelated warnings and fix them carefully; no broad blanket suppression or weaker check.
4. After successful clean build, run the actual environment scanner with `lake env lean -t 0 ...` and serialized roster/explicit native policy. Reject unknown/sorry axioms, unreviewed native edges, missing modules, unexpected unsafe/partial; only declare named-environment policy PASS if actual complete compiler scan succeeded. Require explicit review of source-level anonymous native examples: name/print them and preferably convert to kernel proofs where tested. A named finite guard remains a constituent, not the associated analytic theorem.
5. Record exact tested head/tree, build log, full scan receipt, source hashes, compiler/dependency identity and review notes; no binary artifacts need be committed. Any candidate change invalidates receipt. Keep external dependency caches and large `.olean` binaries outside repository.

`lake --wfail` and the source guard were demonstrated against fixtures and the source guard against exact current baseline. Full Bgs warning build/environment scan intentionally NOT run; targeted TracePartitionBridge `lake build +Bgs.TracePartitionBridge` timed out after 300s while the three dependency jobs were started, leaving no completed target. Do not claim local compilation of that theorem. Existing exact CI records retain their own scope.
