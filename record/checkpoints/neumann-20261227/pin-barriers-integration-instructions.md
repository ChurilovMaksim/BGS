# TRACE-1760–1765 integration, publication helper and local consolidation instructions

## A. Six pin-barrier claims

Shared script: neumann_integrate_pin_barriers.py (SHA a86640b7667ff869abd4aea3edfdbaa157f4f7d2b76aed13d91252cf78364ec9).
Run plan/hash preflight without a repository first. Apply only to an authorized explicit working tree with TRACE-1750–1753 already integrated, not to an unrelated tree:

    python3 /workspace/shared/bgs-neumann-drafts/neumann_integrate_pin_barriers.py
    python3 /workspace/shared/bgs-neumann-drafts/neumann_integrate_pin_barriers.py --root /path/to/authorized-worktree --pandoc /path/to/pandoc-3.12.1 --apply

Exact input proof hashes verified by script. Six new rows preserve the actual-native versus nonnative distinctions; full reviewed primary texts and corroborating companions are appended to canonical fixed-map TeX, without regenerating the hand-edited earlier chapter. Existing EXT-ROY-2016 gets one exact additional-use reviewed extension for TRACE1764, retaining its original sealed hash, all previous amendments, identity and observations. No extra external leaf is added. Reconciliation refreshes graph attachment coverage and deterministic views. Every new verifier is fail-closed before ordinary imports; all linked finite Lean kernels separately exist and compile. Full target-head computation/Lean/PDF/CI are still required.

Tested on immutable #538 78956760dc094141da8e1086119a6fdd3d5696e7 in a separate disposable checkout. Saved exact local test tree f7c3dd4277fc275de73b2d2f05b07514efdf9afd and manifest pin-integration-1760-1765-test-manifest.json (SHA 769aa9f214fdf8cfc83588b0e54d6981f88dda79e47bdcacd8a01da5cfb2dffc). 1687 branch claims, 125 external identities, 1127 metadata negative mutations, Wave2/Wave3 and 12 exact historical negative controls, strict references 2810 labels/1748 refs all passed. Test checkout removed on owner's explicit instruction.

## B. A temporary branch-only canonical PDF helper (DRAFT; not executed)

temporary-proof-branch-pdf.workflow-draft.yml (SHA 4e7e11e57a23991d6232eba64ce877fd9bb429e90336fcd9b529b686816433bd). Replace both placeholders with the one exact own proof branch and its fully reviewed current source head; never install on main or another agent's branch. Only if the person's ordinary repository rights and Actions contents-write permission permit the operation, add the helper as the sole changed path in one existing-branch normal fast-forward commit. The builder is read-only and the isolated publisher is contents-write; no pull_request_target, arbitrary workflow dispatch, external credentials, secrets, force, rules bypass, or other branches. The publisher does not execute source-tree code with its write token; it verifies a same-event artifact and canonical receipt/hash, stages exactly the PDF and snapshot JSON, and uses an advertised old ref pre-push check plus ordinary non-force push.

Official docs: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow (new workflow_dispatch requires default-branch file); https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow (GITHUB_TOKEN push does not normally trigger push CI; PR creation/update runs may require approval). Use ordinary push event exact branch/path only. If workflow creation or token push is denied by permissions/rules, STOP; do not broaden permissions, use alternate credentials, or bypass a required approval. Workflow YAML parsed, all shell blocks syntax-checked, no steps executed.

After the helper's exact branch-only commit succeeds, inspect the published PDF and snapshot hashes/inputs; remove helper in a new ordinary authorized commit and rerun render_status.py as the repository documents, or transport the rendered snapshot README content through the ordinary connector update. No helper workflow survives in final PR source tree. Fresh full independent required checks on the final resulting immutable head and latest base are mandatory, not the helper's build. GITHUB_TOKEN-generated results cannot be used to count missing CI. Check actual base/head/branch permissions before choosing any action.

## C. Local-only consolidation reproducibility

resolve_bgs_consolidation_dryrun.py SHA 96c83f33fa04ca693758c90ab5eb43407f0e8f419ea187199b9f34516a10ec69 is NOT a merge/branch mutation tool: it only resolves the exact previously audited 15-path conflict shape inside an explicitly named disposable bgs-consolidation* checkout with the virtual result staged. (The authoritative current script hash is the sha256sum of the file itself: 96c83f33fa04ca693758c90ab5eb43407f0e8f419ea187199b9f34516a10ec69 was printed at initial creation; compare actual contents before use.) Preconditions: fetch latest main and target research head into a separate local Git store, choose explicit common base, virtual merge with git merge-tree --write-tree --merge-base=..., create detached worktree at the exact main, then git read-tree --reset -u of the virtual merged tree locally. Run:

    python3 /workspace/shared/bgs-neumann-drafts/resolve_bgs_consolidation_dryrun.py \
      --root /tmp/bgs-consolidation-REVIEWED_BASE \
      --main EXACT_NEW_MAIN --research EXACT_RESEARCH_SHA --base EXACT_COMMON_BASE \
      --expected-added EXACT_COUNT --manifest /shared/path/local-manifest.json

Test: main 2730f79783de8e573d14135bdd76330615722480, research 78956760dc094141da8e1086119a6fdd3d5696e7, explicit base 91d25a6b39052faefd2650cfec09c28cf475b730, 92 additions. Exact tree 27730d2b14e7c66d4e0bfd7f190aaca774c34a18 in /tmp/bgs-consolidation-2730f79, manifest consolidation-2730f79-78956760-manifest.json SHA 13bf9aa4ff4f2cefa6e6c5af3db5c63ea4c3d4d79f7a9ca0eae4e9e849d5fc08. Every main claim and every exclusive new claim preserved exactly, 7 explicit metadata graph attachment changes remain for independent final scope review. Full local registry/structure/epoch/strict refs passed. No remote branch or merge was performed. Recompute fresh main and final research head before a real integration. Do not blanket choose ours/theirs or discard checked predecessor proofs, historical audits or exact source snapshots. Full final computation/Lean/PDF and independent CI remain mandatory.
