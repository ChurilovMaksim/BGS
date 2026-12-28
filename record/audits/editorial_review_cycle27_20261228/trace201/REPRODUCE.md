Python3.12, NumPy2.3.5, SciPy1.17.0, python-flint0.8.0; 1–2 OpenBLAS classic binary64 threads. Unset PYTHONOPTIMIZE for original assertion-based builder and power verifier. Exact baseline public dbdd7cd05bfdd63f0b8b09578957643b070e9f2e.

In this package directory, with actual raw arrays available (RAW.sha256):
  python verify_source.py --repo "$REPO"
  python independent_grid.py --repo "$REPO" --eta 2.25
  python -O independent_grid.py --repo "$REPO" --eta 2.25
Repeat eta 1.25,1.5,1.75,2.5. All exact rational original and tightened certificates plus scalar all-m results are recomputed.

For metadata-only portable package, regenerate actual matrices in a fresh copy with empty raw/:
  python build_grid.py V raw/2.25/V 2.25 "$REPO"
  python build_grid.py E raw/2.25/E 2.25 "$REPO"
Repeat all five eta; then sha256sum -c RAW.sha256. If rerunning with different environment changes fresh identities, rerun complete actual proof and bind that new result; never substitute different bytes into old receipt. Complete actual replay in a new copy with empty outputs/ and raw/:
  python run_grid.py --repo "$REPO" --eta 1.25,1.5,1.75,2.25,2.5
  python analytic_grid.py --eta 2.25 > outputs/analytic-2.25-normal.json
Then repeat analytic outputs for all five points and independent_grid.py as above. Negative scripts accept only designated strict failed proof-bound controls.
