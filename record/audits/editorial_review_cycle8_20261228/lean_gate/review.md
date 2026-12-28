# Cycle 8 — compiler-environment axiom gate design (pending actual Lean)

Exact source baseline 69448669c6fafc1e08ba616d9010aaff4a1b0507,
tree c2aa6ab7b40ea75f1de7fabb7c493585fcc83689.
Source preflight independently passed: 706 Bgs project modules and
three pinned configuration files; closure SHA256
2594afe259df6d377fc515bb58fcb3fc9125087268b0d34820df11eec30e94be.
This is a source manifest, not a compiler receipt. No Lean/lake/elan
binary was available locally. The scanner, actual compiler controls,
and pilot names/prints require a successful pinned remote compile;
do not activate the draft as a required CI gate before then.

## Verified pinned APIs, not guessed convenience functions

All sources below are from the official Lean 4.33.1 tag:

1. [Lean/Util/CollectAxioms.lean, lines 34–71, 105–145](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Lean/Util/CollectAxioms.lean).
   The public collectAxioms accepts a Name in a MonadEnv monad and returns
   an array of axiom names. It walks kernel declaration types/values for
   definitions, theorems and opaque declarations, caches results, and uses
   the imported axiom extension for precomputed exported declarations.
   Private bodies are required for names without exported entries.
   In particular an unknown constant can return an empty footprint:
   the scanner checks visibility and fails on missing axiom metadata.
2. [Lean/Environment.lean, lines 79–93, 100–119, 128–171, 677–683, 1102–1119, 2118–2185, 2226–2253](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Lean/Environment.lean).
   Environment.constants is the constant map. Actual source module
   identity is determined by getModuleIdxFor? and the indexed moduleNames
   array of the import header, not declaration namespace string prefix.
   ModuleData.constNames and constants are the serialized declaration
   roster; IR-only extra names are deliberately not kernel declarations.
3. [Lean/Data/SMap.lean, lines 75–105](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Lean/Data/SMap.lean):
   fold, toList and iteration are available for both stages of the
   environment map.
4. [Lean/Elab/Import.lean, lines 129–148](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Lean/Elab/Import.lean)
   establishes that an ordinary non-module source file imports private
   data and loads environment extensions. Hence the scanner deliberately
   starts with ordinary import Bgs, not module/public import.
   This is essential: auditing only exported declarations can miss
   private and unused project assumptions. The scanner checks private
   import roster, hasData and trustLevel zero.
5. [Lean/Elab/Command.lean, lines 115–117, 205–210](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Lean/Elab/Command.lean)
   and [Init/Notation.lean, lines 654–658](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Init/Notation.lean):
   run_cmd evaluates CommandElabM, which has MonadEnv and IO lifting.
6. [Lean/Declaration.lean, lines 388–432, 468–484](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Lean/Declaration.lean):
   ConstantInfo constructor kinds and isUnsafe/isPartial, name and type
   metadata are present. Scan includes all project-owned constants, not
   only named theorem declarations.
7. [Lean/Meta/Native.lean, lines 33–81](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Lean/Meta/Native.lean)
   and [Lean/Elab/Tactic/Decide.lean, lines 53–64](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Lean/Elab/Tactic/Decide.lean):
   native evaluation creates an auxiliary axiom asserting a closed
   Boolean expression equals true. The generated name and exact Boolean
   equality shape are only a *candidate* classification, never sufficient
   evidence of trusted native provenance. A malicious manually declared
   axiom could imitate the naming convention.
8. [Lean/Data/Json/Basic.lean, lines 167–216](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Lean/Data/Json/Basic.lean)
   and [Lean/Data/Json/Printer.lean, lines 156–185](https://raw.githubusercontent.com/leanprover/lean4/v4.33.1/src/Lean/Data/Json/Printer.lean)
   establish JSON constructors/mkObj/compress for the machine receipt.

## Draft architecture

EnvironmentAxiomScan.lean enumerates the exact kernel environment by
compiler ownership. Module names in the selected Bgs roster are checked
independently by gate.py against the exact Git tree and on-disk source
files; no textual declaration namespace assumption. Each declaration
includes the structural Name components (string/numeric distinct),
actual module, kind, unsafe/partial flags, and individual axiom array.
Generated native candidates include source module, kind and closed
Boolean-equality shape. A project-owned axiom must be in the scan roster
and have itself in the transitive axiom footprint.

The gate runs this scanner itself after the exact successful Lake build
using lake env lean, checks compiler version, source closure before/after,
and receipt structure. Ordinary axioms are allowed only by their exact
structural names propext, Classical.choice, Quot.sound; pretty-printed
short choice is not blindly accepted. Any sorryAx, unknown axiom, or
inconsistent project-axiom metadata fails. Unsafe/partial and unreviewed
native-edge trust return PENDING_REVIEW, a nonzero status. No automatic
approval by name pattern, file link, or claimed finite proof. Review
exceptions are specific to declaration+axiom identities, source hashes
and the complete pinned source/configuration closure digest, with a
nonempty review explanation. Stale/unused exceptions fail. The initial
policy deliberately has no exceptions (native assumptions must first
be inspected and bound to exact results).

Live command after successful exact clean-tree build, with draft files
available outside the library imports:

    python gate.py --root /path/to/BGS --expected-head <verified commit> \
      --policy native_policy.initial.json --output-dir /tmp/bgs-axiom-run

Exit 0 PASS, 1 failure, 2 pending review; unexpected validation/scan
exceptions also fail nonzero. Do not enable in mandatory CI until real
pinned compiler fixtures pass, full current scan is audited, and explicit
finite native exceptions are reviewed. Do not substitute the historical
#print-axioms log for this environment run.

## Verification completed and requested next steps

test_gate.py: 11 synthetic controls passed standard and Python -O:
ordinary axiom acceptance, sorry rejection, unused direct axiom
rejection, missing self-edge rejection, unapproved native pending,
spoofed native shape rejected, absent project-axiom row rejected,
exact reviewed native exception/source drift, module/private roster
mismatch, duplicate declaration, raw short choice rejected.
These verify policy behavior on supplied synthetic records, not actual
Lean elaboration or complete environment collection.

compiler_fixtures.py: actual small isolated module fixtures designed
for private ordinary theorem, private sorry, unused private axiom,
private native decision, fake native-name False axiom. It must run using
the pinned binary and require private witnesses actually appear in the
scanner. Local execution explicitly BLOCKED (no Lean executable).
Proposed next stronger cross-check against header.moduleData.constNames
from every Bgs module (pinned Environment.lean 2123–2158): require every
serialized project declaration name is represented in scanned targets,
flag any cross-module duplicate ownership before approval. Current
draft uses actual env.constants with compiler ownership; independent
serialized roster comparison and fixture verification would further
reduce accidental omission risk.

pilot/named_guard.patch exposes stable names for the six native finite
polynomial examples plus the two omega examples in
NativeQuadraticQuarticGuard.lean, preserving exact original propositions
and proof scripts, adding individual axiom disclosures. No mathematical
strengthening is claimed by naming alone. In particular the larger
TRACE745/746 analytic claims remain not fully formalized.

The scanner is not independent kernel rechecking of untrusted cached
oleans (clean exact build provenance and pinned dependencies still
required; a separate trusted leanchecker audit is desirable). A
conservative marker check forbids literal debug.skipKernelTC true,
not an exhaustive semantic detection of arbitrary elaborator plugins.
A successful footprint gate still does not establish equivalence
between formal theorem statement and registry claim, correctness of
physical model assumptions, or any BGS conjecture. No new BGS theorem,
new proof strength or gate PASS is asserted in this uncompiled draft.
