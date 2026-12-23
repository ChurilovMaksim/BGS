# Scope and exact replay

The [primary proof](../../../mathematics/fixed-map/native_foreign_four_cycle_public_reduction.md) was independently reviewed, including lower positive-rank endpoint pairings, common bounded spline cutoff, complex foreign-only formula and joint mirror convention, and the log-free spectral criterion. It is a scoped analytic reduction, not a proof of the required occupancy or the full spectral limit.

The finite replay checks exact rational spline partition moments, clock residue congruences, and conditioned moments of the common integer shift distribution; it does not simulate the physical operator. Run from the repository root:

```sh
python computations/verification/native_four_cycle_spline_cutoff_exact.py
python -OO computations/verification/native_four_cycle_spline_cutoff_exact.py
```

Expected: 100 spline moment vectors, 32,100 congruences, 1,605 residue-degree moment cases. The boundedness of the Riesz projection used in the proof is derived there; historical attribution and the sharp-constant reference are not additional premises. The fixed-map occupancy criteria remain open.
