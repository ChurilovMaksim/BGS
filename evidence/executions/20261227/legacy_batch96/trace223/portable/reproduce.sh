#!/usr/bin/env bash
set -euo pipefail
if (( $# < 2 )); then echo "usage: $0 REPO SCRATCH [targeted|full|prepare]" >&2; exit 2; fi
SELF=$(cd "$(dirname "$0")" && pwd -P)
export BGS_REPO=$(cd "$1" && pwd -P); mkdir -p "$2"; WORK=$(cd "$2" && pwd -P)
MODE=${3:-targeted}; PY=${PYTHON:-python3}
case "$WORK/" in "$BGS_REPO/"*) echo "scratch must be outside repository"; exit 2;; esac
[[ -z "${PYTHONOPTIMIZE:-}" ]] || { echo "Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE." >&2; exit 1; }
"$PY" -c 'import sys; sys.exit(0 if __debug__ else 1)'
cd "$WORK"; SRC="$BGS_REPO/computations/verification"
cp "$SRC/lineJ/code/"{certG_build_sector.py,gstates_sector.py,rig_dom3b.py,rig_disc.py,rig_spec.py} .
cp "$SRC/lineI/dom_v3/"{gstates.py,law.py} .
cp "$SELF"/{verify_results.py,full_driver.py} .
sha256sum *.py > source.sha256
[[ "$MODE" == prepare ]] && exit 0
if [[ "${SKIP_PIP:-0}" != 1 ]]; then
 "$PY" -m pip install --target "$WORK/deps" python-flint==0.8.0 numpy==2.3.5 scipy==1.17.0
fi
export PYTHONPATH="$WORK/deps${PYTHONPATH:+:$PYTHONPATH}" OPENBLAS_NUM_THREADS=${BGS_THREADS:-2} OMP_NUM_THREADS=${BGS_THREADS:-2}
case "$MODE" in
 targeted)
 BGS_SECTOR=4 "$PY" certG_build_sector.py V 9 2 5 1.2 60 2.5 150 40 1:3,2:1,0:1,1:2,1:5,0:3,1:0,0:2 V_2_s4 128 60 | tee build.log
 "$PY" rig_dom3b.py V_2_s4 1 3 0.8 32 dom.json | tee dom.log
 "$PY" rig_disc.py V_2_s4 1 3 0.07946484 1e-9,1e-8,1e-7 32 disc.json | tee disc.log
 "$PY" rig_spec.py V_2_s4 0 rest 1.176 0 64 rest_b0.json | tee rest.log
 "$PY" verify_results.py | tee verify.log
 if "$PY" -O verify_results.py; then echo 'unexpected optimized pass' >&2; exit 1; fi
 sha256sum *_mid.npy *_rad.npy > data.sha256
 grep '^3a2e256f2e4363579888a1c4673a80e746578de99e2b14f786654ac8dbb0ea81  V_2_s4_b1_mid.npy$' data.sha256 || echo "NOTE: dominant midpoint differs from historical (fresh certificates still decide theorem)" ;;

 full) "$PY" full_driver.py | tee full.log;;
 *) echo "unknown mode $MODE" >&2; exit 2;;
esac
