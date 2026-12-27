import json, pathlib, sys
if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
p=pathlib.Path(sys.argv[2]); repo=pathlib.Path(sys.argv[1])
old={r['k']:r for r in map(json.loads,open(repo/'computations/verification/lineN15/logs/c3_mid.jsonl'))}
new=list(map(json.loads,open(p/'N13/logs/c_replay.jsonl')))
assert len(new)==20 and {r['k'] for r in new}==set(range(20))
count=0; outside=0
for r in new:
    o=old[r['k']]
    for key in ['kind','name','h','s','G','e']:assert r[key]==o[key]
    for k in ['A','B']:
        for coord in ['re','im']:
            a,b=r[k][coord]; c,d=o[k][coord]; assert a<=d and c<=b,(r['k'],k,coord,a,b,c,d);count+=1
            outside+=not(c<=a<=b<=d)
print('fresh rows',len(new),'intersecting scalar intervals',count,'not wholly contained',outside)
