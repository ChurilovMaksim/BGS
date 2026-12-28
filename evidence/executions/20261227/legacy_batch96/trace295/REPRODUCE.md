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

## TRACE295 details
Inputs all enumerated in source manifest: tracked Schur script + exact internal block permutation JSON (relative imports), exact stored 8V comparison R array, scalar Line F error certificates and 16V/E tail certificates. No extra data preparation needed. Five fresh tracked Schur runs produce JSON and binary64 x/y/d witness arrays. The exact final assembly recomputes the diagonal condition from the x/y witness, not rounded d. Three fresh independent 8V hybrid-slice commands cover roots 0..149,150..274,275..399 (400 initial dyadic cells, adaptive subdivisions). CPU-intensive SVD; about several minutes to tens of minutes depending on BLAS/core count. Allocate several GB RAM, three workers each single-threaded. `cert8V_hybrid_slice.py` verifies its local partition, explicitly emits done/covered bounds, and independently derives all coefficient blocks. Portable assembly validates all logs have unique pre/done records, positive finite cell bounds, exact rational disjoint full cover, positive finite witness vectors, and all four strict registered output inequalities. Historical `hybrid8V.log` used a complete sequential run, and its first 150 root cells were combined with the two slice logs; wrapper replays just those first 150 to same mathematical purpose. Historical logs are immutable evidence; fresh logs not necessarily identical. For 8V this is CA-fp+Arb with explicit standard complex product IEEE rounding and SVD residual+Gram bounds, **not** original pure-Arb dense full matrix norm rerun. Line F tails remain inherited. See `review.md` for the analytical assumptions; no wider physical-map conclusion. The archived `cert8V_hybrid.py` original all-root source is included for alternative sequential replay, not necessary for wrapper.
