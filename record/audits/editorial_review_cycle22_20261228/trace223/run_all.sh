#!/usr/bin/env bash
set -u
set -o pipefail
export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2
D=$(cd "$(dirname "$0")" && pwd)
MAN=$1;PRIMARY=$2;RAW=$3;MODE=$4;OUT=${5:-$D}
[[ $MODE == normal || $MODE == optimized ]] || { echo "unknown mode" >&2; exit 2; }
mkdir -p "$OUT"
if compgen -G "$OUT/$MODE-*.exit" >/dev/null || compgen -G "$OUT/$MODE-*.json" >/dev/null; then echo "refuse stale receipt destination $OUT" >&2; exit 2; fi
O=(); [[ $MODE == optimized ]] && O=(-O)
for case in V_2_s4_b1_disc V_-2_s0_b1_disc V_-2_s2_b0_disc V_-2_s4_b2_disc V_2_s0_b2_disc V_2_s6_b0_disc; do
 family=${case%_b*_disc}
 pre="$RAW/$family"
 [[ $case == V_2_s4_b1_disc ]] && pre="$PRIMARY"
 for radius in 1e-7 1e-8;do
   f="$OUT/$MODE-$case-$radius"
   python "${O[@]}" "$D/independent_rankone_disc.py" --manifest "$MAN" --case "$case" --prefix "$pre" --radius "$radius" --out "$f.json" > "$f.log" 2>"$f.stderr"
   rc=$?; echo "$rc" >"$f.exit"; [[ $rc == 0 ]] || exit "$rc"
 done
done
f="$OUT/$MODE-primary-negative"
python "${O[@]}" "$D/independent_rankone_disc.py" --manifest "$MAN" --case V_2_s4_b1_disc --prefix "$PRIMARY" --radius 1e-9 --require-negative --out "$f.json" >"$f.log" 2>"$f.stderr";rc=$?;echo "$rc" >"$f.exit"; [[ $rc == 0 ]] || exit "$rc"
f="$OUT/$MODE-primary-too-small"
python "${O[@]}" "$D/independent_rankone_disc.py" --manifest "$MAN" --case V_2_s4_b1_disc --prefix "$PRIMARY" --radius 1e-9 --out "$f.json" >"$f.log" 2>"$f.stderr";rc=$?;echo "$rc" >"$f.exit"; [[ $rc != 0 ]] || { echo "negative ordinary call unexpectedly passed" >&2; exit 3; }
