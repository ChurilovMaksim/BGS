# Handoff: TRACE1822–1863 reconciliation

Base main: 50afdcf3f7763da15405a96cc794c55e9b1af9e0; incoming #575:
150430e425c73d8af3c1f000dd9308d2ba053505. Merge base
3a9ac01891cbd500fd725f9ccdf5798b7b77f1fb. All 1739 prior claim rows were
preserved semantically exactly; only the 42 incoming TRACE1822–1863 rows
were appended. Existing historical review/evidence retained. Inventory
selects current-main old rows and incoming new rows, with exact blob hash.
External dependency metadata is recomputed from the union. One independently
reviewed exact EXT-DR-2009 successor is admitted with complete hash binding
and a negative rollback control; other historical contracts are not relaxed.
The captionless TRACE1863 longtable is normalized by the existing maintained
normalizer, without altering any formula or claim.

Local preflight: exact legacy external-contract tests including tampering;
scientific registry 1781 claims / 129 external dependencies; bibliographic
metadata (1163 mutation tests); repository structure, maintained text,
strict manuscript references and frozen packet gates passed. Local tools:
Python 3.12.16; these are not the complete pinned remote CI. Historical
scientific checks on the incoming exact tree and the prior scoped proofs
remain separate; no claim that this integrated tree has passed mandatory
remote CI, nor that BGS or TRACE005 is proved.
