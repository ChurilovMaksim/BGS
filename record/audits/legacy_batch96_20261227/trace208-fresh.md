# TRACE208: fresh targeted raw matrix reconstruction and spectral certificate

Status: partial fresh independent replay of the historical computer-assisted result, strengthened by byte-identical raw matrix reconstruction for both decisive b=0 operators. No new failure; not all eight contours freshly computed.

## Reproducible environment and sources
Copied unchanged tracked lineH/code/cert49_build.py, ghat_arb.py, rig_spec.py; exact lawlib.py from lineE/step2 and independent ref_rig.py as supporting source. Historical absolute sys.path prefixes do not exist here, so the copied modules load from their local script directory without source changes. Installed Arb in /tmp/legacy-recheck173/deps. Python 3.12.16, python-flint 0.8.0, SciPy 1.17.0, NumPy 2.3.5, OpenBLAS 0.3.30 (environment.txt), normal nonoptimized interpreter. Same classical-zgemm binary64 premise as archived proof, not verifying BLAS implementation itself. Original sources hashes retained. No repository writes.

## Raw matrix reconstruction
E0: original builder E -1 2 0.85 22 3.5 150 40 0 prodE 128 18, D=3920. All analytic tail, truncation, trace norm and perturbation bounds exactly equal the archived prodE.json values. Both generated .npy files are **byte-identical** to archived certificate provenance:
- mid 382a79929e9dfe64cf81216a043b40ff4c8eefe75cc7d983ea6ac93b523a2447
- rad 8ceec97481082a2aad922405fee5b6a667a8f6bfac4d0c49d587f4aa6b7cc2a9
V0: original builder V -1 2 0.85 30 3.5 150 40 0 prodV 128 24, D=6762. Analytic bounds likewise exact match: delta1=.0020281190360283852, delta2=.000025925181676506128, Delta=.002595034444427391, Xnorm=.9471632169179018, trace_norm=10672.621462467892. Both generated arrays **byte-identical** to original dominant certificate:
- mid ee7f094edbb63d6d64c397361a1d12cacb15fcb9731b3b0f9a48bc2449f332c0
- rad 30185a212a4e4dadd4a4357505a3a78204ff4bd92dcb7ec43d6eff0bf3b958da

This directly ties the historical stored spectral decisions to exactly regenerated raw input matrices, rather than merely checking summary metadata. It does not freshly recalculate the stored V0 power norms or Householder residuals.

## Fresh spectral certificate
Original rig_spec.py prodE 0 rest 1.0 0 20 E0_rest.json: D=3920, 20 powers recomputed with original Arb/float-BLAS bound arithmetic, F_R2 in [0.05302959927 +/- 4.22e-12], strictly below 1. This certifies sigma(E0) inside |z|<1. Exact source parameters, actual .npy input hashes and all output enclosures are retained. Replayed verification asserts freshly computed bound strictly <1 and verifies byte comparisons. Optimized run rejected.

## Remaining
Full V0 spectral rerun (historical 1858s for 32 dense powers, dimension 6762) not done in this tranche; also other 6 sector contours not freshly run. They rely on previous historical computation and scalar redecision. Both primary raw b=0 inputs reconstructed exactly, eliminating the missing-input limitation for those operators. Further sector builders use the same tracked source; computational limitation, not missing historical environment. Do not mark entire TRACE208 as full fresh verification based on E0 alone.

No assertion for literal full fixed-map BGS, opposite sign s=+1, or Heisenberg intensity here.
