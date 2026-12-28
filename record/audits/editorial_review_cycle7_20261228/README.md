# Seventh scientific and editorial review — 28 December 2026

The audit continues existing mathematical verification, not a purported proof
of the literal original-map BGS limit.

## Mathematical statement, scope and manuscript synchronization

The [TRACE1797 correction](trace1797_scope_reconciliation.json) fixes a genuine
asymptotic precision error in equation (6): from only `r_N/N → γ` one obtains
`r_N log N − O(N) = (γ+o(1))N log N`, not `γ N log N − O(N)`. As an explicit
check on the distinction take γ=1/2 and `r_N=floor(N/2−N/sqrt(log N))`; the
Haar rank is exactly `r_N!` eventually and Stirling yields a negative
`N sqrt(log N)` correction. The actual divergence and obstruction to the
complete-channel route still follow. The direct consumer TRACE1800 treats fixed
degree, not this overprecise remainder. The mathematical status and native BGS
boundary remain unchanged.

The [TRACE1796 scope](trace1796_scope_reconciliation.json) distinguishes the
order-N reference and conditional scalar envelope from an actual native pin
estimate; complete-channel norm mixing at linear degree is a formally
sufficient but geometrically obstructed route, not a refutation of scalar
estimates. Relative two-table differences are divided by Haar reference
moments and measured only at the specified exponential precision. The
[TRACE1797 weighted companion](trace1797_companion_scope_reconciliation.json)
separates lower bounds for the numerical certificate from actual intensity,
requires both N and r growing, and states Duhamel norm conditions as sufficient,
not necessary for trace equality. The geometric cluster bound is an upper
count and entropy gain is at most sublinear, not an exact cardinality.

Two already-recorded errata had not reached the reading manuscript. The
[TRACE1403 composition count](trace1403_manuscript_reconciliation.json) uses
`floor(m Hbar)` for the signed absolute-displacement budget, not
`m floor(Hbar)`. The preceding forward queue has integer mean and retains its
valid former count. [TRACE1358 placement count](trace1358_manuscript_reconciliation.json)
uses three free choices per marker when lengths vary, not two; the free
logarithmic rank threshold absorbs the additional polynomial factor. The
previously corrected canonical proofs are unchanged. For TRACE1377 the physical Gram domain was already present, and the [second derivative premise](trace1377_manuscript_reconciliation.json) now explicitly requires `m>=2`. Other sampled errata already present in the manuscript include the once-counted least cyclic period, finite-stopping margin, and the O(1) full-field scalar sewing error. Two raw TeX emphasis commands were
also repaired. Three sections 267–269 received full mathematical typography,
with all equation tags and labels retained.

## Exact full historical Lean print census

The [census review](lean_census/review.md) and [compressed machine receipt](lean_census/axiom_receipt.json.gz)
reconstruct every exact #603 compiler print event, checking source command,
name and tested source bytes. Counts: 3,748 events / 3,747 distinct names;
976 axiom-free events, 2,733 ordinary foundational events (including eight
raw short-name choice events), and 39 explicitly native-trust events. No
unexpected printed axiom name or conflicting duplicate was found. There are
1,425 lexically identified theorem/lemma declarations without individually
matched prints; this is a disclosure gap, not an enumeration of compiler-proved
axiom-free results. In 28 modules, 89 lexical native-decision tokens lack any
corresponding native-trust print in that module; 34 directly linked claims keep
their scoped proof status with that trust boundary. The parser now handles both
wrapped records and apostrophe-suffixed names. The [#602 exact comparison](lean_census/comparison_602.json)
corrects one prior FM009 classification: an old wrapped print was overlooked.
The 60 cycle-five mappings should be read as 48 individually printed theorem
occurrences, three built theorem names without individual prints, nine
statement definitions. Earlier receipts are retained; this is an explicit
addendum, not a silent rewrite. Normal/optimized reproduction and negative
controls verify the exact historical receipt.

For high-priority TRACE672/673, a [pending disclosure pilot](native_guard_disclosure_draft.json)
appends 13 named `#print axioms` commands to the two existing rational guard
modules. The [append-only source verifier](verify_native_guard_disclosure_draft.py)
checks the old proof text byte-for-byte, the exact new bytes, and all names in
normal and optimized Python. The extra compiler prints are not yet observed;
no theorem body or proof method was changed. Broader environment-level trust
checking and any kernel-only arithmetic replacement require separate tested
work.

## Root verifier discovery and exact selective replay

The [workspace route audit](workspace_route/review.md) identifies 12 previously
omitted bounded, directly linked root scripts that have no maintained invoking
route in its checked census. All 12 pass directly and all 13 focused actual
workspace commands pass after repair (12 explicit root checks plus historical
`--all --list` structural selection of 326 archived entries). Eleven scripts
retain exact output in optimized mode; one correctly rejects optimized Python.
The old default receipt-helper invocation returned success after merely
printing usage. The new route validates actual metadata, not unwanted dense
execution. The 12 new reviewed entries are explicitly registered with a
missing-file guard; existing mandatory checks remain unchanged. Other 262
unclassified root candidates are not asserted all unexecuted or invalid.
The full archive includes exact source identity, 21 focused unit controls,
full assertion-policy pass, and workspace logs. No finite replay is converted
into a full proof or a raw dense reproduction.

No cascading invalidity of the further native research was established.

The first local manuscript build caught an overlong unbreakable source filename
in §268; the [reader-facing link repair](overfull_reconciliation.json) changes
only its typography. The final [three-pass build](manuscript_build.json) has
3,213 pages, no forbidden overflow/reference warnings, unchanged checked TeX
inputs and exact PDF SHA-256
`9fc057df0fb0de4c5bb38e5a6f908b6506c9cee84289fd582b688f4e25bfc5de`.
Sampled pages 2317, 2319, 2321–2323 and 2325 were checked against this final PDF.
The current PDF byte parts reconstruct exactly.
