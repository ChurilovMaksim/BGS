import os,sys,pathlib,zipfile,json,hashlib
from pathlib import Path
os.chdir(Path(__file__).parent);root=Path('source727').resolve();sys.path.insert(0,str(root/'computations/verification'));import wave2_portable_replay as p
h=p.historical; cached=p.sealed_source_bytes(root)
contract=h.strict_json(cached[h.CONTRACT]);inputs=h.strict_json(cached[h.INPUTS]);pins={rel:x['sha256'] for rel,x in inputs['files'].items()}
r={}
for f in sorted(Path().glob('wave2-portable*.zip')):
 z=zipfile.ZipFile(f);j=json.loads(z.read('replay_manifest.json')); rows=j['tasks'];o=[];scoped=z.read('runtime_scoped_snapshot_manifest.json');assert json.loads(scoped)['files']==pins
 for a in j['artifacts']:
  assert h.digest(z.read(a['path']))==a['sha256']
 for t,q in zip(contract['tasks'],rows,strict=True):
  name=t['name']; assert name==q['name'];raw=z.read(name+'.actual.raw');x=z.read(name+'.expected.raw');assert x==cached[t['expected']] and h.digest(raw)==q['actual_raw_sha256'] and q['exit_status']==0
  ctx={'optimization':0,'source_digest':h.digest(cached[t['source']]),'extra_digests':{h.digest(cached[v]) for v in t['extra_sources']},'historical_manifest_digest':contract['historical_manifest_sha256'],'scoped_manifest_digest':h.digest(scoped),'snapshot_pins':pins}
  with p.portable_comparison_scope(): res=h.compare(h.strict_json(x),h.strict_json(raw),t,ctx)
  assert res['scientific_sha256']==q['scientific_sha256']
  for key in ('expected_provenance','observed_provenance','numeric_relations','numeric_diagnostics'):assert res[key]==q[key]
  o.append([name,res['scientific_sha256']])
 r[f.stem]=o
assert len(r)==2 and len(list(r.values())[0])==8 and list(r.values())[0]==list(r.values())[1];print(json.dumps(r,sort_keys=True));Path('portable.crosscheck.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n')
