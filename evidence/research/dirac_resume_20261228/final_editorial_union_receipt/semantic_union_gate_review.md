# Independent active metadata and scientific gate verification of semantic main union

Candidate materialized without agent edits at <checked local worktree> Parent inputs exact: main 9c7c54a43b251887029d496f8463efc62351fb90; research 3ab21136400b039e5aa6f641d582063870252222; base 07345afd1d4d5aaf0ce7027748ce959f77780819. Candidate registry SHA256 5c0bbc23d954b05f25bcec16fc0126e3add8bf92b973cca3591bbf37085d441e. Selected cache evidence/source_metadata/registry_metadata_20261228_editorial_main_union_9c7c54a4_3ab21136.json SHA256 22e5f0775f871d04e5214567641b1e5decf130c3b8d1d5c39d74c88b5a68aa55 equals its published digest; pointer review exists.

Retrieved exact parent pointer/cache blobs via git show from separate read-only bare clone for main/base and read-only research commit. Candidate preserves all three byte-for-byte, with corresponding retained hashes:
- Base active d9e07e5b2fe0848dd95b8be667ae12a0becbe41764bd5ea156f02da0a46903c1.
- Main active abb1a12fe5e11128ef2e0892f7256cf9890491cc361a14ee5f64b9fcb92f28e2.
- Research active d575823d68942a31b79bba0799c40953063098adf3375bb8ef6b60b226da3c22.

Compared each metadata record after excluding only exact direct/transitive claim-dependency sets. Main changed 20 nongraph records relative to common base; research changed 7, with empty intersection. Union preserves the exact expected nongraph record for every ID, including source observations, accepted_registry_fields, locators, application status/review, coverage and scope. No mismatch/additional mutation. All 139 IDs match the union of parent active record IDs. Main and base supplemental_review_provenance 23-key dictionaries are exact equal; research active cache had the identical 23 keys as a list only. Candidate restores the exact full dictionary. Both main supplemental_editorial_review_census and supplemental_editorial_cycle10_impact exactly retained. No claim of new source retrieval or new theorem applicability.

Independent reverse-edge BFS on candidate claim graph regenerated every direct and transitive external-dependency set (139 source identities, 1997 claims); zero mismatch. Recomputed union cache SHA and verified exact pointer selection. The pointer review accurately documents semantic reconciliation and nonclaim (not CI or proof verification).

Read-only actual commands, PYTHONDONTWRITEBYTECODE=1:
- python computations/verification/bibliographic_metadata_audit.py --root [union] --self-test: PASS, 1253 mutation tests; 139 cached identities match; scoped application coverage maintained; explicit nonclaim metadata does not establish theorem applicability.
- python computations/verification/scientific_registry_audit.py: PASS, 1997 claims and 139 external dependencies. This exercises the new main path canonicality, all claim/path/graph rules, historical direct source and contract snapshot checks, and scoped nonproved/partial dependency gates.

The actual candidate therefore passes these two scientific metadata gates; no CI, Lean, computation or manuscript full gate is inferred. Any later candidate change requires the exact-head checks again.
