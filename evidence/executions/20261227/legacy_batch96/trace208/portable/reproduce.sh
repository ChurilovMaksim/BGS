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
cp "$SRC/lineH/code/"{cert49_build.py,ghat_arb.py,rig_spec.py,bounds49.py,kappa_check.py} .
cp "$SRC/lineE/step2/lawlib.py" .
cp "$SRC/lineH/referee/code/ref_rig.py" .
cp "$SELF/verify_results.py" .
sha256sum *.py > source.sha256
[[ "$MODE" == prepare ]] && exit 0
if [[ "${SKIP_PIP:-0}" != 1 ]]; then
 "$PY" -m pip install --target "$WORK/deps" python-flint==0.8.0 numpy==2.3.5 scipy==1.17.0
fi
export PYTHONPATH="$WORK/deps${PYTHONPATH:+:$PYTHONPATH}" OPENBLAS_NUM_THREADS=${BGS_THREADS:-2} OMP_NUM_THREADS=${BGS_THREADS:-2}
case "$MODE" in
 targeted)
 "$PY" cert49_build.py E -1 2 0.85 22 3.5 150 40 0 prodE 128 18 | tee buildE.log
 "$PY" rig_spec.py prodE 0 rest 1.0 0 20 E0_rest.json | tee rest.log
 "$PY" cert49_build.py V -1 2 0.85 30 3.5 150 40 0 prodV 128 24 | tee buildV.log
 "$PY" verify_results.py | tee verify.log
 if "$PY" -O verify_results.py; then echo 'unexpected optimized pass' >&2; exit 1; fi;;
 full)
 # Full fresh source certificate; expensive. Use original scans and all required blocks.
 "$PY" cert49_build.py V -1 2 0.85 30 3.5 150 40 0 prodV 128 24 | tee buildV.log
 "$PY" cert49_build.py V -1 2 0.85 30 3.5 150 40 2,4,6 prodVr 128 24 | tee buildVr.log
 "$PY" cert49_build.py E -1 2 0.85 22 3.5 150 40 0,2,4,6 prodE 128 18 | tee buildE.log
 "$PY" rig_spec.py prodV 0 dom 1.5,1.55,1.6 0.05,0.08,0.1,0.13 32 v4_V0_dom.json | tee V0_dom.log
 for b in 2 4 6; do "$PY" rig_spec.py prodVr "$b" rest 1.45,1.5,1.55 0 24 "v4_V${b}_rest.json" | tee "V${b}_rest.log"; done
 for b in 0 2 4 6; do "$PY" rig_spec.py prodE "$b" rest 1.0,1.2 0 20 "v4_E${b}_rest.json" | tee "E${b}_rest.log"; done
 "$PY" ref_rig.py prodV 0 dom 1.5,1.55 0.05 32 prodV.json refV0.json | tee refV0.log
 "$PY" bounds49.py v4_V0_dom.json prodV.json v4_V{2,4,6}_rest.json prodE.json v4_E{0,2,4,6}_rest.json bounds49_v4.json | tee bounds49.log
 "$PY" - <<'PY' | tee full_verify.log
import json,pathlib
from flint import arb
assert __debug__
files=list(pathlib.Path('.').glob('v4_*.json'))
assert len(files)==8
for p in files:
 d=json.load(open(p)); assert d['certified'] and arb(d['F_R2_str'])<1
 if d['mode']=='dom': assert arb(d['F_R1_str'])<1
print('fresh 8/8 author spectral decisions plus bounds49')
d=json.load(open('refV0.json'));assert any(r['cert'] for r in d['res'])
print('fresh independent referee V0 as well (historical unpadded input caveat)')
PY
 ;;
 *) echo "unknown mode $MODE" >&2; exit 2;;
esac
sha256sum *_mid.npy *_rad.npy > data.sha256
