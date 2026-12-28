#!/usr/bin/env bash
set -euo pipefail
BUNDLE=$(cd -- "$(dirname -- "$0")" && pwd); REPO=$(cd -- "$1" && pwd); OUT=$(realpath -m -- "$2")
[[ ! -e "$OUT" ]] || { echo 'Scratch path already exists' >&2; exit 1; }
[[ "$OUT/" != "$REPO/"* && "$OUT/" != "$BUNDLE/"* ]] || { echo 'Scratch must be outside repo/bundle' >&2; exit 1; }
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; unset PYTHONOPTIMIZE
(cd "$REPO" && sha256sum -c "$BUNDLE/SOURCES.sha256")
mkdir -p "$OUT/logs"; cd "$OUT"; python "$BUNDLE/check_env.py" | tee environment.log
for fam in 8V 8E 16V 16E; do python "$REPO/computations/verification/lineN2/code/e_r2_cert.py" "$fam" 4000 40 14 1 | tee "$fam.log"; done
python "$BUNDLE/check_rates.py" "$OUT" | tee check_rates.log
sha256sum *.log logs/e_r2_cert.jsonl > REPLAY.sha256
