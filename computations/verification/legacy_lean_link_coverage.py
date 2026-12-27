#!/usr/bin/env python3
"""Replay source-bound Lean compilation receipts; no new theorem inference.
The actual CI job is recorded separately. This verifies current registry links,
transitive import membership and exact source SHA of the deposited receipt.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]

def current_imports():
    reachable=set(); todo=['formalization/Bgs.lean']
    while todo:
        name=todo.pop()
        if name in reachable:
            continue
        p=ROOT/name
        assert p.resolve().is_relative_to(ROOT.resolve()) and p.is_file(), name
        reachable.add(name)
        for line in p.read_text().splitlines():
            if line.startswith('import '):
                for module in line.split()[1:]:
                    if module.startswith('Bgs'):
                        todo.append('formalization/'+module.replace('.','/')+'.lean')
    return reachable

def main():
    receipt=json.loads((ROOT/'record/audits/legacy_lean_link_coverage_20261227.json').read_text())
    assert receipt['schema']=='bgs-legacy-lean-link-coverage-v1'
    assert receipt['build_status']=='success'
    claims={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
    reachable=current_imports();pairs=set();passed=[];drift=[];recorded=[]
    for row in receipt['rows']:
        cid,f=row['id'],row['file']
        assert (cid,f) not in pairs, (cid,f)
        pairs.add((cid,f))
        if row['status']=='PASS_SOURCE_IDENTICAL_COMPILED_MODULE':
            recorded.append(row)
            if cid not in claims or f not in claims[cid]['formalization'] or f not in reachable or not (ROOT/f).is_file():
                drift.append((cid,f,'no longer linked/imported'));continue
            if hashlib.sha256((ROOT/f).read_bytes()).hexdigest()!=row['tested_source_sha256']:
                drift.append((cid,f,'source changed since tested head'));continue
            passed.append(row)
    assert len(recorded)==receipt['compiled_links'] and len(pairs)==receipt['all_links']
    assert len({r['id'] for r in recorded})==receipt['compiled_linked_claims']
    print(f"Compiled source links still identical: {len(passed)} across {len({r['id'] for r in passed})} claims; no whole-claim inference.")
    if drift:
        print('SOURCE DRIFT: revalidation required, not counted as currently compiled:',json.dumps(drift))

if __name__=='__main__':
    main()
