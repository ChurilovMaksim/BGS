#!/usr/bin/env bash
# Exact small environment scans, not the full project. Never overwrite receipts.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
out="${1:?Supply a new output directory outside this evidence folder}"
test ! -e "$out"
mkdir -p "$out"
out="$(cd "$out" && pwd)"
case "$out/" in "$here/"*) echo 'Output must be outside the evidence directory' >&2; exit 1 ;; esac
lean --version | grep -Eq 'version 4\.33\.1([ ,)]|$)'
for d in old new; do (
 mkdir -p "$out/$d/Bgs"
 cp "$here/pilot_scan/$d/Bgs/NativeQuadraticQuarticGuard.lean" "$out/$d/Bgs/"
 cp "$here/pilot_scan/$d/"{Bgs.lean,Scan.lean} "$out/$d/"
 cd "$out/$d"
 export LEAN_PATH="$PWD" BGS_AXIOM_SCAN_OUT="$PWD/scan.json"
 lean -t 0 -o Bgs/NativeQuadraticQuarticGuard.olean Bgs/NativeQuadraticQuarticGuard.lean > compile.log
 lean -t 0 -o Bgs.olean Bgs.lean >> compile.log
 lean -t 0 Scan.lean >> compile.log
); done
PYTHONPATH="$here" python - "$here" "$out" <<'PY'
import hashlib,json,pathlib,sys
from gate import validate
here,out=map(pathlib.Path,sys.argv[1:])
policy=json.loads((here/'native_policy.initial.json').read_text())
for label,want in [('old','PENDING_REVIEW'),('new','PASS')]:
    p=out/label
    scan=json.loads((p/'scan.json').read_text())
    archived=json.loads((here/'pilot_scan'/label/'scan.json').read_text())
    if scan != archived:
        raise SystemExit('actual environment differs from archived scan: '+label)
    modules={name:hashlib.sha256((p/path).read_bytes()).hexdigest() for name,path in [
        ('Bgs','Bgs.lean'),('Bgs.NativeQuadraticQuarticGuard','Bgs/NativeQuadraticQuarticGuard.lean')]}
    result=validate(scan,dict(head='pilot',tree='pilot',closure_sha256='pilot',modules=modules),policy)
    if result['status']!=want:
        raise SystemExit(f'{label}: {result["status"]} != {want}')
    (p/'replay-policy-result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(f'PASS {label}: {want}, {result["declarations"]} declarations, {result["axiom_edge_counts"]}')
PY
