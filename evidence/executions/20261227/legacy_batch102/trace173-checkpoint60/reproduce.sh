#!/usr/bin/env bash
set -euo pipefail
if (( $# < 2 )); then echo "usage: $0 REPO SCRATCH [targeted|full|hardened-full|guarded-full|prepare]" >&2; exit 2; fi
SELF=$(cd "$(dirname "$0")" && pwd -P)
REPO=$(cd "$1" && pwd -P); mkdir -p "$2"; WORK=$(cd "$2" && pwd -P)
MODE=${3:-targeted}; PY=${PYTHON:-python3}
case "$WORK/" in "$REPO/"*) echo "scratch must be outside repository"; exit 2;; esac
[[ -z "${PYTHONOPTIMIZE:-}" ]] || { echo "Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE." >&2; exit 1; }
"$PY" -c 'import sys; sys.exit(0 if __debug__ else 1)'
cd "$WORK"
SRC="$REPO/computations/verification/lineB"
cp "$SRC/independent_replay/code/t9_cert.py" .
cp "$SRC/independent_replay/code/core.py" core.original.py
cp "$SRC/second_reader/code/b1_intervals.json" .
cp "$SELF"/{core.py,t9_hardened.py,run_subset.py,run_hardened.py,check_fresh.py,full_guarded.py,global_guard.py} .
# Extract dictionary from original AST and compare exact parsed Fractions; avoid cypari2.
"$PY" - <<'PY'
import ast
from fractions import Fraction as Fr
def ck(p):
    tree=ast.parse(open(p).read())
    ass=[x for x in tree.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='CK' for t in x.targets)]
    assert len(ass)==1
    return eval(compile(ast.Expression(ass[0].value),p,'eval'),{'__builtins__':{},'Fr':Fr,'Fraction':Fr})
assert ck('core.original.py')==ck('core.py')
PY
sha256sum core.original.py core.py t9_cert.py t9_hardened.py b1_intervals.json > source.sha256
[[ "$MODE" == prepare ]] && exit 0
if [[ "${SKIP_PIP:-0}" != 1 ]]; then
 "$PY" -m pip install --target "$WORK/deps" python-flint==0.8.0 numpy==2.3.5 scipy==1.17.0
fi
export PYTHONPATH="$WORK/deps${PYTHONPATH:+:$PYTHONPATH}" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
"$PY" global_guard.py | tee global_guard.log
case "$MODE" in
 targeted) "$PY" run_subset.py 0 11 | tee subset.log; "$PY" run_hardened.py 0 | tee hardened.log;;
 full) "$PY" run_subset.py $(seq 0 92) | tee full.log;;
 hardened-full) "$PY" run_hardened.py $(seq 0 92) | tee hardened_full.log;;
 guarded-full) "$PY" full_guarded.py --mode hardened | tee guarded_full.log; exit 0;;
 *) echo "unknown mode $MODE" >&2; exit 2;;
esac
"$PY" check_fresh.py | tee verify.log
if [[ "$MODE" == full || "$MODE" == hardened-full ]]; then
 "$PY" - "$MODE" <<'PYCOUNT'
import sys,json,pathlib
p='hardened' if sys.argv[1]=='hardened-full' else 'fresh'
rows=[json.load(open(f)) for f in pathlib.Path('.').glob(p+'_*.json')]
assert len(rows)==93 and {r['idx'] for r in rows}==set(range(93))
print('93/93 fresh interval outputs, four valid a per interval required; see verify.log')
PYCOUNT
fi
if "$PY" -O check_fresh.py; then echo 'unexpected optimized pass' >&2; exit 1; fi
sha256sum *_*.json > fresh.sha256
