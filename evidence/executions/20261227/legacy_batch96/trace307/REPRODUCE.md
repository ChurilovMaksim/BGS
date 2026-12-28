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

## TRACE307 details (PARTIAL FRESH CA; never a full archived replay)
`prepare_replay.py` creates N6/N12/N13 scratch code/log dirs, copies tracked N6 cert_core.py and n_cert.json, N12 a_ops.py and f_adapted.py, N13 c_replay.py, rebasing literal `/workspace/bgs-lineN` prefix to new scratch. No tracked input changes or old cache reuse. `f_adapted.py 0.45 1.0 0.0` builds a_ops.npz and adapted_norm_t0.0_k0.45.npz anew; allow >1 GB disk (+ RAM for matrix caches). Both regenerated hashes recorded in `REGENERATED.sha256`; exact historical excluded defining input hashes are in tracked EXCLUDED.md and `review.md`. The archived historical regenerated hashes are provided separately; do **not** demand new byte match or treat regenerated arrays as exact old inputs. The wrapper then reruns strict Arb128 postprocessing of all 1560 archived boxes (exactly 1350 unique pair terms), and direct Arb96 sample `c_replay.py 0 20` for freshly regenerated defining arrays, demanding exactly 20 unique matched row metadata and 80 nonempty coordinate intersections with archived C3 boxes. These are consistency checks, not old-array inclusion, full raw-chain replay or new NH Lyapunov certification. `STATUS.txt` explicitly remains PARTIAL; absence/mismatch of original defining arrays cannot be resolved by regeneration alone. Even if both hashes matched, this procedure checks only 20 raw rows. No promotion to full fresh certificate, no downstream theorem affirmed unconditionally. Huge regenerated arrays deliberately not in portable historical bundle; they can be reconstructed by this wrapper (not byte-identical to original). `review.md` states precise remaining requirement and no known counterexample.
