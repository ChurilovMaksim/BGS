#!/usr/bin/env bash
set -euo pipefail
BUNDLE=$(cd -- "$(dirname -- "$0")" && pwd); REPO=$(cd -- "$1" && pwd); OUT=$(realpath -m -- "$2")
[[ ! -e "$OUT" ]] || { echo 'Scratch path already exists' >&2; exit 1; }
[[ "$OUT/" != "$REPO/"* && "$OUT/" != "$BUNDLE/"* ]] || { echo 'Scratch must be outside repo/bundle' >&2; exit 1; }
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; unset PYTHONOPTIMIZE
(cd "$REPO" && sha256sum -c "$BUNDLE/SOURCES.sha256")
mkdir -p "$OUT"; cd "$OUT"; python "$BUNDLE/check_env.py" | tee environment.log
S="$REPO/computations/verification/lineN4/integration_checks/b16_schur_xy.py"
for parity in 0 1; do
 python "$S" V 4 1.2 55 60 128 "b16_schur_V_P${parity}.json" "$parity" 16 | tee "b16_schur_V_P${parity}.log"
 python "$S" E 4 0.8 40 60 128 "b16_schur_E_P${parity}.json" "$parity" 16 | tee "b16_schur_E_P${parity}.log"
done
python "$S" E 4 0.8 40 60 128 b8_schur_E.json 0 8 | tee b8_schur_E.log
# 3 independent nonoverlapping jobs; all exit codes collected.
python "$BUNDLE/cert8V_hybrid_slice.py" "$REPO" 0 150 >hybrid8V.log & p0=$!
python "$BUNDLE/cert8V_hybrid_slice.py" "$REPO" 150 275 >hybrid8V_150_275.log & p1=$!
python "$BUNDLE/cert8V_hybrid_slice.py" "$REPO" 275 400 >hybrid8V_275_400.log & p2=$!
failed=0; for pid in "$p0" "$p1" "$p2"; do wait "$pid" || failed=1; done; [[ "$failed" == 0 ]]
python "$BUNDLE/verify_combined_portable.py" "$REPO" "$OUT" | tee combined_portable.log
sha256sum *.json *.npy *.log > REPLAY.sha256
