# Audit packet routing correction (27 December 2026)

A four-digit TRACE packet key was erroneously split at three digits in the
batch import script. This affected the claim-to-audit and replay links for
77 entries in batches 69–72. All underlying independent reports and
replay files had been preserved and executed. The links in the registry,
verification inventory, receipt and ledger are now aligned with the
actual inclusive numeric interval of the audited packet. This is a
provenance indexing correction, not a change to the scientific verdicts.

The coverage verifier now rejects a numbered four-digit packet whose
inclusive interval does not contain the associated claim.
