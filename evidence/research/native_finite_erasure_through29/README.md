# Finite native erasure response: verification receipt

BGS-TRACE-980 concerns the original zero-character fixed-strength matrix and
the real part of its phase-adjusted mean trace after independent coordinate
retention. The derivative is taken at zero erasure depth; the sign is proved
for levels 1 through 29 and rare multiples 1 through 14. It is not a sign
for the unmarked form factor or an assertion on the infinite tower.

The exact replay regenerates the 32 native coefficients, the low-level lag
census, the split-prime lifting input, and the directed fractional bounds for
survival and real trace loss. The separate analytic proof justifies the
comparison inequalities. Internal independent review checked truncated
Hardy multiplication, the surviving-coordinate contraction identity,
the even-level collision bound, phase conventions, and the scope limit.

Commands, with byte-identical output:
```sh
python computations/verification/replay_native_finite_erasure_flux_through29.py
python -OO computations/verification/replay_native_finite_erasure_flux_through29.py
```

- Checker SHA-256: `f4b1447f248e384b059d2deef6eddffcf1bf686f4d2bd49fdce81d450314487e`.
- Standard output SHA-256: `2814c4f5c03c0ecc0ec4faeb265e17b96c5afe22f53c2f734acba7a6bee002cc`.
- At level 30 the sufficient comparison fails; neither sign is inferred.
