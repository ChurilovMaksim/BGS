import json,hashlib,difflib,subprocess
from pathlib import Path
r=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
p='record/claims.json'; t=(r/p).read_text(); d=json.loads(t); by={c['id']:c for c in d['claims']}; rid='BGS-TRACE-1866'; c=by[rid]
deps={k for k,v in by.items() if rid in v['dependencies']}
down=set(deps)
while True:
 x={k for k,v in by.items() if down.intersection(v['dependencies'])}
 if x<=down:break
 down|=x
if deps or down:raise ArithmeticError((deps,down))
fields={c['source'],*c['verifiers'],*c['formalization'],*c['evidence']}
# Compare reviewed direct antecedents, exact-prefix comparator and most recent genuine native structural routes.
for n in [113,689,1864,1865,1867,1868,1869,2103,2104,2105,2106,2107,2108,2109]:
 v=by[f'BGS-TRACE-{n}'];fields.add(v['source']);fields.update(v.get('proof_dependencies',[]))
fields.add('record/audits/editorial_review_cycle21_20261228/independent_trace1866/independent_native_hightail.py')
out={}
for path in sorted(fields):
 pth=r/path
 if not pth.is_file():raise OSError(path)
 current=hashlib.sha256(pth.read_bytes()).hexdigest()
 old=subprocess.run(['git','-C',str(r),'show',base+':'+path],capture_output=True)
 prev=hashlib.sha256(old.stdout).hexdigest() if old.returncode==0 else None
 out[path]={'baseline_sha256':prev,'union_sha256':current,'identical':prev==current}
Path('source-hashes.json').write_text(json.dumps({'origin':base,'direct_descendants':sorted(deps),'transitive_descendants':sorted(down),'registry_count':len(by),'paths':out},indent=2)+'\n')
a=c['boundary']; b=a+' Independent hostile audit: TRACE113 all-time exponential bound and low-mode positivity alone do not imply native high tail; simple half-cell periodic nonnative spectra satisfy that cap yet T_K grows as N²/log² N, and independently reviewed TRACE1867 exact-native-prefix comparator supplies the same obstructing lower bound beyond its actual logarithmic cutoff. No registered downstream consumer. Keep state verification-pending: no asymptotic native upper or falsification established.'
j=t.index('"id": "'+rid+'"'); end=t.index('"id": "BGS-TRACE-1867"',j); block=t[j:end]
old=json.dumps(a,ensure_ascii=False); new=json.dumps(b,ensure_ascii=False)
if block.count(old)!=1:raise ArithmeticError('unique exact boundary')
u=t[:j]+block.replace(old,new)+t[end:]
Path('trace1866-registry.patch').write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
print('claims',len(by),'children',len(deps),'descendants',len(down),'pins',len(out),'identical',sum(x['identical'] for x in out.values()),'new or absent baseline',sum(x['baseline_sha256'] is None for x in out.values()))
