#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
D=$(cd "$(dirname "$0")" && pwd)
R=$1; RAW=$2; OUT=$3
[[ ! -e "$OUT" ]] || { echo "Refusing stale output destination: $OUT" >&2; exit 2; }
mkdir -p "$OUT"
PY=${PYTHON:-python}
run(){
 label=$1; exp=$2; shift 2
 set +e
 { time "$@" >"$OUT/$label.json" 2>"$OUT/$label.stderr"; } 2>"$OUT/$label.time"
 rc=$?
 set -e
 echo "$rc" >"$OUT/$label.exit"
 if [[ "$exp" == pass ]];then [[ "$rc" == 0 ]] || { echo "$label failed" >&2;exit 3; }
 else [[ "$rc" != 0 ]] || { echo "$label unexpectedly passed" >&2;exit 3; };fi
}
for mode in normal optimized;do
 opt=();[[ "$mode" == optimized ]] && opt=(-O)
 run source-$mode pass "$PY" "${opt[@]}" "$D/verify_source.py" --repo "$R"
 run math-input-$mode pass "$PY" "${opt[@]}" "$D/verify_math_inputs.py" --repo "$R"
 run analytic-$mode pass "$PY" "${opt[@]}" "$D/independent_analytic.py" --out "$OUT/analytic-data-$mode.json"
 run analytic-negative-$mode fail "$PY" "${opt[@]}" "$D/independent_analytic.py" --negative --out "$OUT/analytic-negative-data-$mode.json"
 run raw-$mode pass "$PY" "${opt[@]}" "$D/independent_radius.py" --raw-dir "$RAW"
 run raw-negative-$mode fail "$PY" "${opt[@]}" "$D/independent_radius.py" --raw-dir "$RAW" --negative
 run scalar-$mode pass "$PY" "${opt[@]}" "$D/independent_scalar.py" --repo "$R" --analytic "$OUT/analytic-data-$mode.json" --radius "$OUT/raw-$mode.json"
 for neg in disc outer trace plan;do
 run scalar-negative-$neg-$mode fail "$PY" "${opt[@]}" "$D/independent_scalar.py" --repo "$R" --analytic "$OUT/analytic-data-$mode.json" --radius "$OUT/raw-$mode.json" --negative "$neg"
 done
 run rest-$mode pass "$PY" "${opt[@]}" "$D/independent_rest.py" --repo "$R" --analytic "$OUT/analytic-data-$mode.json"
 run rest-negative-$mode fail "$PY" "${opt[@]}" "$D/independent_rest.py" --repo "$R" --analytic "$OUT/analytic-data-$mode.json" --negative
 run downstream-$mode pass "$PY" "${opt[@]}" "$D/independent_trace209.py" --scalar "$OUT/scalar-$mode.json"
 run downstream-negative-$mode fail "$PY" "${opt[@]}" "$D/independent_trace209.py" --scalar "$OUT/scalar-$mode.json" --negative
done
for kind in math-input analytic-data raw scalar rest downstream;do
 cmp "$OUT/$kind-normal.json" "$OUT/$kind-optimized.json"
done
echo 'PASS normal/optimized all six numerical and independent input receipts; every negative control rejected'
