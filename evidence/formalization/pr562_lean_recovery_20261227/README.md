# Independent local Lean recovery candidate for historical audit PR #562

Scope: local verification of an exact detached sparse checkout of PR head b8fea7ced97c3f83a9b62a5436b807dcda9d35fe, checked still open against parent f793fb0cafc9b1118c1533e45fe43325dfdebff0; main observed 2d720705998a7cb87cd29a57019cd5bd63f257ba. This independent repair is directly stacked on that exact head. No rebase, merge, remote push, or edits to another branch. This does not constitute a complete CI pass or a new analytic result.

## Source and patch

Original blob SHAs:
- formalization/Bgs/Trace212CompositeGauss.lean 5eddba3bae2cb280e5295e6000df6a5acf7ae1ce
- formalization/Bgs/Trace212QuadraticPhase.lean 611aa7cb102464bfab66214419084daeaf687ef4
- formalization/Bgs/ActivationLawGuard.lean ee506a2a6b9aa201af8429418019d64b57656fa2
- formalization/Bgs/LineGDilution.lean 7d956a8b19b5e12fc5bcc4b177776551842b18fc

Independent GitHub CI readback: Scientific verification run 52096855007, formalization job 161088576391. Its three errors were exactly missing beta in invocation of G_norm, multiplicative association mismatch in pell_norm_one, and a redundant grind after solved zero case. Other seven verification jobs passed, including computation and independent manuscript; this is old-head evidence only.

Original independently checked three-file patch SHA256 (the source changes themselves are in this repair commit; no redundant patch artifact is included): 849f02b604432206d7bc67fef183c00d3a3c51b4573e18ad4a3c49e223599a95. Changes only these three proof lines, preserving theorem statements/imports/axiomatic intent. Git apply --check and diff --check PASS; tracked diff exactly three inserted and three deleted lines in three files.

## Lean

Lean executable version 4.33.1 commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. The pinned formalization/lake-manifest.json SHA256 is 0f4d0d744cc68bb9f6c3cc863f08a69a2b06d23e7e47254b993d9b34a869bd6e and matches the read-only reused Mathlib cache from the separately active BGS checkout. No shared cache/build files changed. Compiler outputs remained in a temporary local build directory; no generated olean files are included in this repair.

Unmodified LineGDilution compiled (exit 0). Baseline Trace212CompositeGauss reproduced its exact CI error at line 140 locally (baseline-Trace212CompositeGauss.log). Patched exact Trace212CompositeGauss compiled exit 0 with unchanged import and printed all six axioms with no sorryAx (patched-Trace212CompositeGauss.log).

The full Mathlib import for the other two modules took unusually long in this environment. Redundant baseline local checks were interrupted, since their exact original errors were already authenticated in CI. For additional mechanical evidence, independently compiled each entire patched declaration/proof body with only its first umbrella import replaced in separate, temporary test harnesses (not included here because the exact unchanged-import replay subsequently passed):
- narrow-Trace212QuadraticPhase.lean: Mathlib.Algebra.BigOperators.Ring.Finset and Mathlib.Tactic.Ring; all declarations compiled exit 0, including pell_norm_one, whose printed axioms are [propext].
- narrow-ActivationLawGuard.lean: Mathlib.Data.Rat.Lemmas and Mathlib.Tactic.NormNum; all declarations compiled exit 0 and printed literal_harmonic_margins with only usual axioms.
These were interim same-version pinned-cache checks; the test harness files are NOT proposed changes to repo imports. Subsequently, the original umbrella-import files **also compiled exactly as patched**, with exit 0 for each of the three changed modules (serial exact replay finished). No test harness replacement is involved in this final exact result. All printed axioms were checked and none contains `sorryAx`. Full aggregate lake build and fresh all-check head CI are still mandatory.

Exact final module logs (SHA256):
- `patched-Trace212CompositeGauss.log`: `21d7a5dab53b7e5ab5c027289f6826da165cd4434620cf4149b472149162c11b`
- `patched-Trace212QuadraticPhase.log`: `e10bc83530fd9cb867cf1a6a4f35045a01a7c8caaecc53ef8af8963c877009aa`
- `patched-ActivationLawGuard.log`: `335ec5d225621218d2cee2738c9481cda5f86c731e6daa46a784551926c5f1fa`

## Independent finite controls

finite_scope_checks.py executed in normal Python (finite-scope.log, PASS): 130253 difference coefficient checks over odd moduli with units, 3596 exact affine residue histograms, 14641 Pell inner products, 121 norm checks, and 99 activation normalizations using exact integers and Fraction. Negative controls: -O, -OO and PYTHONOPTIMIZE=1 each fail closed with exit 1 and exact required message. This verifies finite algebra only, not the general native analytic proof.

Reproduce finite controls with `python3 finite_scope_checks.py` from this evidence directory; the three optimized runs intentionally fail. Reproduce the actual Lean gate with the repository’s pinned Lean toolchain and `lake build` from `formalization/`. No remote writes were made during independent recovery.
