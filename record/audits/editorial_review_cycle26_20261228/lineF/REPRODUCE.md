Python3.12, NumPy2.3.5, SciPy1.17.0, python-flint0.8.0, classical binary64 OpenBLAS, 1–2 threads. Keep PYTHONOPTIMIZE unset for original assertion-dependent builder/power routines. REPO is the pinned public exact baseline in review.md. ADAPTED is the exact previous regenerated coordinate archive from prior legacy_batch98/trace326 portable reproduction (SHA in review.md, not missing historical original).
In this directory with exact raw files:
  python verify_source.py --repo "$REPO"
  python independent_scalars.py
  python -O independent_scalars.py
  python redecide_resolvent.py --mode normal
  python -O redecide_resolvent.py --mode optimized
  python verify_sample_nodes.py --mode normal
  python reassemble_N21.py --repo "$REPO" --adapted "$ADAPTED" --mode normal
  python -O reassemble_N21.py --repo "$REPO" --adapted "$ADAPTED" --mode optimized
For metadata-only transfer regenerate raw in a fresh copy:
  python build_actual.py V raw/V
  python build_actual.py E raw/E
  sha256sum -c RAW.sha256
Actual power replay into fresh distinct output paths, e.g.
  python source/rest_dyadic.py raw/V/V 0 1 64 outputs/rest-V0.json
(similarly V2,V6,E0,E2,E4,E6)
  python source/dom_anchored.py raw/V/V 4 1 2e-6 1,2,3,4,5,6,8,12,16,24,32,40,64 outputs/dominant-original.json
(similarly r1e-7 and 8e-8 with matching distinct names)
  python independent_analytic.py > outputs/analytic-normal.json
  python independent_disc.py --raw raw/V --analytic outputs/analytic-normal.json --radius 7e-8 --out outputs/local-refined-7e-8.json
  python independent_resolvent.py --raw raw/V --analytic outputs/analytic-normal.json --out outputs/resolvent-final-normal.json
Repeat independent computations with optimized mode and distinct output paths. Rerun candidate last bits may vary with BLAS; authenticate actual source and raw input identities within new run and redecide strict certificate. No raw historical identity assumed.
