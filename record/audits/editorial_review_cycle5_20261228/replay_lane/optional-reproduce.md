### Curated historical light replay (optional)

The historical baseline is public commit `90fd6b29541e96263a832bd3c41a822509d7989d` (Git tree `9fbc8c5c788706ef9515c557969a077f4b72e730`); reproduce the old receipt selection from that tree and the repaired launcher from its integrated successor. For a deliberately bounded audit slice, use an isolated Python environment with
`requirements-legacy-light.txt` (ordinary `requirements.txt` plus
`python-flint==0.8.0`):

```sh
python -m pip install -r requirements-legacy-light.txt
python computations/verification/run_curated_legacy_light.py --list
python computations/verification/run_curated_legacy_light.py
python computations/maintenance/tests/test_curated_legacy_light.py
```

The runner checks its pinned receipt selection and source digests before running
anything, uses one numerical thread and `SYMPY_GROUND_TYPES=python` (the automatic
Flint-based SymPy backend can fail sorting finite-field factors in the preserved
PR551 verifier), and rejects optimized Python. Explicit Arb arithmetic still
uses python-flint. The lane has a per-replay timeout and exits nonzero on any
failure. This optional command rechecks selected exact finite guards and
archived scalar receipts; it does not regenerate dense arrays, run every
historical receipt, complete full analytical proofs, or compile Lean. The
ordinary CI and original requirements are unchanged. On an intended change to
the selection, review the new scripts and update the manifest deliberately.
