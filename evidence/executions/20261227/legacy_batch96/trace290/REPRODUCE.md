# Portable historical replay

Bundle must be placed outside the repository working tree; Bash/GNU coreutils, little-endian x86_64 Linux, CPython 3.12 (observed 3.12.16), NumPy 2.3.5, SciPy 1.17.0, python-flint 0.8.0 (FLINT 3.3.1), installed using standard binary64 OpenBLAS 0.3.30 wheels. Observed NumPy BLAS ILP64, SciPy LP64; see `environment.log`. Create an isolated environment, e.g.:

```bash
python3.12 -m venv /tmp/bgs-audit-venv
source /tmp/bgs-audit-venv/bin/activate
python -m pip install --only-binary=:all: numpy==2.3.5 scipy==1.17.0 python-flint==0.8.0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
BUNDLE=/absolute/path/to/this/bundle
REPO=/absolute/path/to/BGS
# Verify received historical artifacts, then exact tracked input bytes:
(cd "$BUNDLE" && sha256sum -c ARCHIVE.sha256)
(cd "$REPO" && sha256sum -c "$BUNDLE/SOURCES.sha256")
# Must be a new (nonexistent) scratch path outside repository and bundle:
OUT=/tmp/bgs-audit-replay-new
bash "$BUNDLE/reproduce.sh" "$REPO" "$OUT"
(cd "$OUT" && sha256sum -c REPLAY.sha256)
```

`SOURCES.sha256` uses paths relative to BGS root. The manifest is authoritative for exact tracked input bytes; checkout ref during packaging e8522805af2568ec83d78557607e9ced91a56d59 (original numerical inputs unchanged; no assumption all later main contents are audited). `ARCHIVE.sha256` uses paths relative to bundle root, including historical logs and scripts. Reruns create a fresh `REPLAY.sha256`, not expected to be byte-identical (durations, numerical witnesses, wheel builds and BLAS dispatch may vary). Shell pipeline failure is fatal; all assertion-dependent checks require normal Python, the environment guard rejects incompatible dependencies. We ran the substantive original commands and verified archived outputs; portable scripts, guard, path preparation and result checkers were tested separately. The newly packaged wrapper itself was not rerun end-to-end to avoid duplicating lengthy computations. No branch or repository writes.

## TRACE290 details
The wrapper runs tracked `computations/verification/lineN2/code/e_r2_cert.py` from scratch with arguments `(FAMILY,4000,40,14,1)` for all four families 8V, 8E, 16V, 16E. No other input files needed. Creates `logs/e_r2_cert.jsonl` and one stdout log per family. `check_rates.py` demands exactly four unique families, exact parameters, positive witness minimum and finite outward rate strictly below each registered cap; matching stdout and JSONL records required. Historical `runs.log` all four exit0. One-ULP outward post-check is conservative. Scope: finite carry and Arb certificate for historical inherited model, with analytic max-principle correction in `review.md`; no new Lean certification or canonical fixed-pin BGS.
