#!/usr/bin/env bash
set -euo pipefail
if (( $# < 2 )); then echo "usage: $0 REPO SCRATCH [full|targeted|prepare]" >&2; exit 2; fi
SELF=$(cd "$(dirname "$0")" && pwd -P); REPO=$(cd "$1" && pwd -P); mkdir -p "$2"; WORK=$(cd "$2" && pwd -P)
MODE=${3:-full}; PY=${PYTHON:-python3}
case "$WORK/" in "$REPO/"*) echo "scratch must be outside repository" >&2; exit 2;; esac
[[ -z "${PYTHONOPTIMIZE:-}" ]] || { echo "Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE." >&2; exit 1; }
"$PY" -c 'import sys; sys.exit(0 if __debug__ else 1)'
export WORK REPO SELF
"$PY" - <<'PYSET'
import pathlib,shutil,os
W=pathlib.Path(os.environ['WORK']);R=pathlib.Path(os.environ['REPO']);B=pathlib.Path(os.environ['SELF'])
assert all("'" not in str(x) and '"' not in str(x) and '\\' not in str(x) for x in (W,R))
files={
 'N6/code/cert_core.py':'lineN6/code/cert_core.py','N6/logs/n_cert.json':'lineN6/logs/n_cert.json',
 'N8/logs/n8_cert_fam.json':'lineN8/logs/n8_cert_fam.json',
 'N12/code/a_ops.py':'lineN12/code/a_ops.py','N12/code/f_adapted.py':'lineN12/code/f_adapted.py',
 'N13/logs/b_arb.json':'lineN13/logs/b_arb.json','N14/code/digits.py':'lineN14/code/digits.py',
 'N15/code/rig.py':'lineN15/code/rig.py','N15/logs/c3_mid.jsonl':'lineN15/logs/c3_mid.jsonl',
 'N15/logs/nh_table_rig_2048.json':'lineN15/logs/nh_table_rig_2048.json',
}
for dest,source in files.items():
    dest=W/dest;dest.parent.mkdir(parents=True,exist_ok=True);src=R/'computations/verification'/source
    if dest.suffix=='.py':
        s=src.read_text().replace('/workspace/bgs-lineN',str(W))
        if 'if not __debug__:' not in s:s='if not __debug__:\n    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")\n'+s
        dest.write_text(s)
    else:shutil.copyfile(src,dest)
for src in B.rglob('*.py'):
    dest=W/src.relative_to(B);dest.parent.mkdir(parents=True,exist_ok=True)
    s=src.read_text().replace('/tmp/legacy-recheck307',str(W)).replace('/tmp/legacy-recheck326',str(W)).replace('/tmp/bgs-audit-main',str(R))
    dest.write_text(s)
for q in ['N12/logs','N21/logs','nh/logs']:(W/q).mkdir(parents=True,exist_ok=True)
PYSET
cd "$WORK"; find N6 N8 N12 N13 N14 N15 N21 nh -type f \( -name '*.py' -o -name 'n_cert.json' -o -name 'n8_cert_fam.json' -o -name 'b_arb.json' -o -name 'c3_mid.jsonl' -o -name 'nh_table_rig_2048.json' \) -print0 | sort -z | xargs -0 sha256sum > source.sha256
[[ "$MODE" == prepare ]] && exit 0
if [[ "${SKIP_PIP:-0}" != 1 ]]; then "$PY" -m pip install --target "$WORK/deps" python-flint==0.8.0 numpy==2.3.5 scipy==1.17.0 mpmath==1.3.0; fi
export PYTHONPATH="$WORK/deps${PYTHONPATH:+:$PYTHONPATH}" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
# Coordinate data may legitimately differ in last bits from historical files; do not reuse across different environments.
if [[ ! -f N12/logs/a_ops.npz || ! -f N12/logs/adapted_norm_t0.0_k0.45.npz ]]; then
 "$PY" N12/code/f_adapted.py 0.45 1 0.0 > regenerate.log
fi
sha256sum N12/logs/{a_ops,adapted_norm_t0.0_k0.45}.npz > coordinate_data.sha256
cd "$WORK/N21/code"
"$PY" conv_c.py test > "$WORK/fresh_test.log"
"$PY" adapted_core.py > "$WORK/adapted_core.log"
"$PY" coord_bridge.py > "$WORK/coord_bridge.log"
"$PY" redecide_bridge.py > "$WORK/coord_bridge_redecision.log"
"$PY" input_bridge.py > "$WORK/input_bridge.log"
"$PY" coord_residual.py > "$WORK/coord_residual.log"
"$PY" tail_DT.py 36 60 16 > "$WORK/fresh_tail.log"
"$PY" sample.py > "$WORK/fresh_samples.log"
cd "$WORK/nh/code"
"$PY" nh_fp.py lip > ../logs/lip.out
# Fresh table run must begin with empty journal; resume if already complete (otherwise fail closed).
if [[ -f ../logs/nh_fp_p0.jsonl ]]; then
 [[ $(wc -l < ../logs/nh_fp_p0.jsonl) == 2048 ]] || { echo "incomplete NH journal, preserve it before starting separately" >&2; exit 2; }
else
 "$PY" nh_fp.py 0 1 > ../logs/table.out
fi
"$PY" verify_nh.py | tee ../logs/verify_nh.log
cd "$WORK/N13/code"
"$PY" b2_quad.py > ../logs/fresh_b2_quad.log
"$PY" verify_quad.py | tee "$WORK/fresh_quad_partition.log"
cd "$WORK/N21/code"
case "$MODE" in
 full) "$PY" full_replay.py --workers "${BGS_WORKERS:-3}" | tee "$WORK/full_replay.log";;
 targeted) "$PY" full_replay.py --workers "${BGS_WORKERS:-3}" --limit 100 | tee "$WORK/targeted_replay.log";;
 *) echo "unknown mode" >&2; exit 2;;
esac
"$PY" aggregate_full.py | tee "$WORK/full_final.log"
"$PY" coverage.py | tee "$WORK/full_coverage.log"
if "$PY" -O aggregate_full.py; then echo 'unexpected optimized pass' >&2; exit 1; fi
if [[ "$MODE" == full ]]; then "$PY" digit_bridge.py | tee "$WORK/digit_bridge.log"; "$PY" -c 'import json,os; d=json.load(open(os.environ["WORK"]+"/full_replay_summary.json"));assert d["complete"] and d["rows"]==3660'; fi
cd "$WORK"
sha256sum full_replay.jsonl full_replay_summary.json full_final.log coord_bridge.json coord_residual.json input_bridge.json adapted_core.json fresh_quad_partition.json nh/logs/nh_fp_p0.jsonl N21/logs/tail_DT_36_60_KK16.json > fresh_data.sha256
