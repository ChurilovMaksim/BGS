# Exact final consolidation corrections, 27 December 2026

Prior immutable reviewed local tree: `2ea76bf68d2eb89aa9da3b7aba006f82e319f621` (main `2730f79783de8e573d14135bdd76330615722480`, #540 `c183bd78a2b9ef9fb19e733e2fb3ef71e1d25162`, TRACE1770–1777). No mathematical claim row, result, external source contract, prior receipt, or archived input changed.

## Assertion-entry safety

`computations/verification/verify_neumann_critical_rankone.py` inherited an existing fail-closed guard after imports, which violates the maintained assertion-entry policy. Moved its exact required RuntimeError to canonical early placement before imports. The non-guard file bytes (including every mathematical predicate) are identical before and after.

- Before SHA-256: `e503bf580b177f5cb0f8973a96de4c9cef65fcbd865274cf8040c842ca0b1887`; blob `6904c2d8da9fd94cc09c328eb49904d420759735`.
- After SHA-256: `718b95bd2233ca031e2df54002629c37dd56fb0e4d635e2999d341848690378e`; blob `c89d550184f5fee1bef59948dc5104566a5424e8`.
- All non-guard bytes SHA-256: `9a97c6ca2714c582155f361597ed0b9470b623a9df43dfe78e1fd8ba97231c9d`.

## Correct the existing immutable TRACE1613 source hyperlink

In `mathematics/fixed-map/native_literal_heisenberg_uniform_deck_conditional_energy.md` §1 second bullet and matching TeX hyperlink, the old commit link `91d25a6b39052faefd2650cfec09c28cf475b730` to TRACE1551 source returned GitHub API 404: file absent at that older base. The independently audited [actual pinned source at the reviewed #510 head](https://github.com/ChurilovMaksim/BGS/blob/c69afca35684ba1fa7e8fe7f43104f14d7f8f7ed/mathematics/fixed-map/native_sharp_one_copy_joint_holonomy_gap_and_bridge_coercivity.md) exists with Git blob `ea5eac922376087afcdf3742018db9774e79edab`, identical to the deposited source in the consolidated tree. The cited phase-uniform joint gap, §1 input (1), is precisely the displayed estimate; only the hyperlink target changes. No historic receipt is rewritten and the mathematical source is identical outside that exact URL.

- TRACE1613 file before SHA-256: `07ad41cf01995a913b10c05d545b034efd61b1031502721382b706dceba5f9a4`; blob `dfd44012f9a4b94cdb7bcbdb6d3febb188119ea1`.
- TRACE1613 file after SHA-256: `b9ecc0f81b7c027da68cc682d8b462efb9d989d64104d81a42081f8f5ac03713`; blob `6bc481dccedc203b1e7aaf78fead7d37b8778efa`.
- Old/new exact source commit: `91d25a6b39052faefd2650cfec09c28cf475b730` -> `c69afca35684ba1fa7e8fe7f43104f14d7f8f7ed`.

## Manuscript formatting only

For TRACE1770–1777 appended proof rendering, corrected bare LaTeX math-only tokens, moved existing equation tags outside nested split displays, rendered original set differences and exponents accurately where Markdown treated literal carets as paired superscript delimiters, and broke long filenames and two display bounds. The mathematical Markdown source files for all these new claims are byte-identical to their independent reviewed inputs; no proof assumption, formula, or conclusion was changed. The original verified historical PDF remains checked in until the canonical manuscript publication and exact new head checks.
