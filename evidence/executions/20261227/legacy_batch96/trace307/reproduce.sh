#!/usr/bin/env bash
set -euo pipefail
BUNDLE=$(cd -- "$(dirname -- "$0")" && pwd); REPO=$(cd -- "$1" && pwd); OUT=$(realpath -m -- "$2")
[[ ! -e "$OUT" ]] || { echo 'Scratch path already exists' >&2; exit 1; }
[[ "$OUT/" != "$REPO/"* && "$OUT/" != "$BUNDLE/"* ]] || { echo 'Scratch must be outside repo/bundle' >&2; exit 1; }
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; unset PYTHONOPTIMIZE
(cd "$REPO" && sha256sum -c "$BUNDLE/SOURCES.sha256")
python "$BUNDLE/prepare_replay.py" "$REPO" "$OUT"; cd "$OUT"
python "$BUNDLE/check_env.py" | tee environment.log
python N12/code/f_adapted.py 0.45 1.0 0.0 | tee regenerate.log
sha256sum N12/logs/a_ops.npz N12/logs/adapted_norm_t0.0_k0.45.npz | tee REGENERATED.sha256
python "$BUNDLE/postprocess_arb.py" "$REPO/computations/verification/lineN15/logs/c3_mid.jsonl" | tee postprocess.log
python N13/code/c_replay.py 0 20 | tee raw_sample.log
python "$BUNDLE/check_sample_portable.py" "$REPO" "$OUT" | tee sample_compare_portable.log
printf '%s\n' 'PARTIAL FRESH CA: only 20 fresh rows with regenerated defining arrays; original archived defining data not retrieved, no full new NH+raw replay.' | tee STATUS.txt
sha256sum *.log *.txt REGENERATED.sha256 N13/logs/c_replay.jsonl N12/logs/adapted_norm_t0.0_k0.45.json > REPLAY.sha256
