import json, pathlib
if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
p=pathlib.Path(__file__).parent
old={r['k']:r for r in map(json.loads,open('/tmp/bgs-audit-main/computations/verification/lineN15/logs/c3_mid.jsonl'))}
new=list(map(json.loads,open(p/'N13/logs/c_replay.jsonl')))
assert len(new)==len({r['k'] for r in new})
count=0; outside=0
for r in new:
    o=old[r['k']]
    for key in ['kind','name','h','s','G','e']:assert r[key]==o[key]
    for k in ['A','B']:
        for coord in ['re','im']:
            a,b=r[k][coord]; c,d=o[k][coord]; assert a<=d and c<=b,(r['k'],k,coord,a,b,c,d);count+=1
            outside+=not(c<=a<=b<=d)
print('fresh rows',len(new),'intersecting scalar intervals',count,'not wholly contained',outside)
