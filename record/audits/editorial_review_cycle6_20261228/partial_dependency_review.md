# Explicit dependency review of partial historical audits

At exact starting tree `3403cb003468684789ede4a7957fc35e0f9de41d`, the
historical review contains two PARTIAL judgments: TRACE307 (registered proved
in historical [CA-fp] scope, original raw vectors unavailable) and TRACE1866
(verification-pending, native high-tail estimate unproved). This review does
not change their scientific statuses. It studies every direct registered
consumer, including conditional and open claims. The existing proved-to-
nonproved edge guard alone cannot express the TRACE307 case because the
registry's mathematical-status field and reproducibility status differ.

## Findings

TRACE1866 has no direct registered consumers. Its native high-tail premise
must not be treated as discharged. TRACE307 has exactly ten direct consumers:

| Consumer | State | Scope of dependence |
|---|---|---|
| TRACE299 | conditional | H2 historical premise, conditional assembly only |
| TRACE301 | open | finite C3 radii; H1 tail and renormalized KP assumptions open |
| TRACE302 | proved | independent N21 two-sided H4 replacement |
| TRACE318 | proved | arithmetic implication at supplied interaction cap, idealized floors |
| TRACE321 | proved | archived finite C3 activity enclosures and scalar aggregation |
| TRACE322 | proved | stronger TRACE335 replacement, not defective old conversion |
| TRACE325 | conditional | historical H2 premise plus unresolved H0, H1, H5–H8 and full margin |
| TRACE326 | proved | freshly certified true functional with equivalent witnesses |
| TRACE331 | proved | finite core shell census and archived boxes, not unproved H1 tail |
| TRACE335 | proved | fresh two-sided true conversion with equivalent witnesses |

The [archival-status adjudication](../legacy_batch102_20261227/trace307-archival-status.md)
establishes the fresh invariant core and robust conditional old-coordinate
bridge without identifying regenerated vectors with the missing historical
ones. TRACE301/321/331 were specifically compared against their prior exact
review records: the first remains open; 321 redecides 5,109 activity records
and distinct short-class aggregates but not the complete historical anchor
rebuild; 331 independently enumerates all 20,434 class/carry labels and exact
stored sums but inherits core boxes. H4 conversion was not rerun shellwise;
these finite classes are not evidence of the full H1 tail. Their historical
[CA-fp] boundary must remain visible. Neither the core data nor the comparison
map imply the native fixed-pin limit. TRACE299/325 remain conditional, and
TRACE318 proves only an arithmetic implication at the stated input.

The [typed ledger](../../reviewed_partial_audit_dependencies.json) records
all ten edges and latest partial-audit receipt identities. A new validator
requires the exact census, edge set, consumer and dependency states, nonempty
scope and canonical existing review links; tests reject missing, stale,
changed and unsafe edges and a changed partial-status census. This is a
structural fail-closed check, not an automated proof of the adjudications.
No confirmed downstream collapse was found in the reviewed graph.
