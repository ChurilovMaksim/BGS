# Post-Heisenberg Work intake, 2 December 2026

Exact input: submitted "BGS_Post_Heisenberg_Signed_RU (1).md", 230270 bytes,
SHA-256 5e64230d16b046837b133c6ef4bef98506343b53de0f5d085565b25fe05e3273.
The older §§1–8 are not claimed as new. Fixed-word freeness at the prescribed
pin already has a project proof. No status is changed in the claim registry.

| Submitted component | Disposition |
|---|---|
| §9.1 orbit reduction | Retains the earlier proof dependencies, including the signed repeat/cross-term removal. Not a new unconditional replacement for them. |
| §§9.2–9.3 exact sign pairing and Haar variance | Re-derived from the alternant, including both boundaries and multiple spectra. Accepted in the linked proof. |
| §9.4 half-trace formula | Exact reconstruction for odd dimension accepted. The extension that inserts approximate orbit data and the quantitative conditioning proof are not asserted by this intake. |
| §10 fixed-word law | Already known at the pin; not re-registered. The all-fixed-nonzero-coupling two-variable mixed transition theorem is separately proved in the linked note. |
| §§11–14 changes of scale, phase and time | Not endpoint theorems at the literal coupling, true spectrum and original unit time step. No promotion in this intake. |
| §§15–17 physical finite certificates and response | All five supplied code blocks replayed. Independently checked the Cayley derivative and quadratic modular phase identities and re-derived the second variation formula. Those checks do not certify every analytic estimate used by the finite bounds. Do not extrapolate the Taylor expansion to a fixed nonzero kick as dimension tends to infinity. |

[Reviewed proof and extension](../../mathematics/fixed-map/post_heisenberg_signed_minor_reduction.md).
Exact replay commands (Python 3; no dependencies for these two commands):

    python computations/verification/post_heisenberg_signed_minor_replay.py
    python computations/verification/post_heisenberg_cayley_phase_replay.py

Results: 1888 signed-mask identities and 160 half-trace reconstructions over
the field with 101 elements, including repeated roots; 90 Cayley increments
and 65940 quadratic phases at powers of 11. The second replay tests only
the finite congruences, not the p-adic counting bound or the analytic
propagator remainder. The submitted five numerical blocks ran with SymPy
1.14.0 and mpmath 1.3.0. No claim of Lean verification is made.

Next mathematical target is the nonaveraged signed sum over the full
distinct-primitive complement or the equivalent physical edge sum. Exact
Haar covariance verifies the signs of the algebra, not the deterministic
estimate. No result here implies the physical plateau, general pair law,
or Sine2.

The isolated finite \(11^{36}\) comparison was subsequently reviewed in the
[finite response supplement](work_post_heisenberg_finite_response_20261202.md).
