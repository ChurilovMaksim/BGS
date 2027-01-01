import json,zipfile,hashlib, pathlib,subprocess,re,copy,math
from collections import Counter
B=pathlib.Path('/workspace/scratch/2405303300ef/groth-20270101-next/hosted723_repair');R=pathlib.Path('/workspace/scratch/2405303300ef/groth-20270101-integrate')
H=lambda b:hashlib.sha256(b).hexdigest()
F=lambda p:H(p.read_bytes())
def digest(o):return H(json.dumps(o,sort_keys=True,separators=(',',':')).encode())
def load(z,p):return json.loads(z.read(p))
def norm(cmd,a):
 out=[]
 for c in cmd:
  if c==a['python']:out.append('$PYTHON');continue
  for k in sorted(('root','build','logs','certificates'),key=lambda k:-len(a[k])):
   if c==a[k] or c.startswith(a[k]+'/'):
    c='$'+k.upper()+c[len(a[k]):];break
  out.append(c)
 return out
P=json.loads((B/'plan.json').read_text());m=P['source_manifest'];plan=P['plan'];D={r['name']:r for r in plan}
assert len(D)==len(plan)==2639
z=zipfile.ZipFile(B/'aggregate.zip');assert len(set(z.namelist()))==len(z.namelist());d=load(z,'workspace.json');sha='fe2b9c7a92c79c8921285e3be10bb7488439ce8d'
assert d['input_commit']==sha and d['source_manifest']==m and digest(m)==d['source_tree_sha256_before']==d['source_tree_sha256_after']==P['source_tree_sha256']
assert d['complete_plan_sha256']==P['complete_plan_sha256']==digest(plan)
assert d['total']==d['passed']==len(D) and d['source_tree_unchanged'] and not d['git_status_before'] and not d['git_status_after']
assert all(H(z.read('checks/'+k))==v for k,v in d['artifact_file_sha256'].items())
rows={};counts=[]
for i in range(8):
 path=f'checks/_workspace_shard_receipts/{i}.json';r=load(z,path)
 assert H(z.read(path))==d['raw_shard_receipts'][i]['sha256']
 assert r['input_commit']==sha and r['source_manifest']==m and r['source_tree_unchanged'] and not r['git_status_before'] and not r['git_status_after'] and r['source_tree_sha256_before']==r['source_tree_sha256_after']==digest(m)
 assert r['complete_plan_sha256']==digest(plan) and r['passed']==r['total']==len(r['checks'])
 counts.append(r['total'])
 a=r['path_anchors']
 for v in r['checks']:
  n=v['name'];p=D[n];key=p['producer'] or n
  lane=0 if key.startswith('cpp_') or key in ('pell_floquet_regression','extremal_resonance') else 1+int.from_bytes(hashlib.sha256(key.encode()).digest()[:8],'big')%7
  expected=p['command'] if n!='momentum_phase_cue' else ['$PYTHON','$CERTIFICATES/momentum_phase_cue/'+p['source']]
  if n=='momentum_phase_cue':assert v['staged_source_unchanged'] and v['staged_source']==v['command'][1]
  assert n not in rows and lane==i and v['source']==p['source'] and v['sha256']==m[v['source']] and norm(v['command'],a)==expected,n
  assert v['exit_code']==0 and v['execution_status']=='passed' and v['source_unchanged'] and not v.get('output_artifact_error'),n
  assert H(z.read('checks/'+n+'.log'))==v['log_sha256'],n
  for o in v.get('declared_output_artifacts',[]):
   assert o['path'].startswith(a['logs']+'/')
   b=z.read('checks/'+o['path'][len(a['logs'])+1:]);assert len(b)==o['bytes'] and H(b)==o['sha256'],(n,o)
  rows[n]=v
assert rows=={r['name']:r for r in d['checks']} and set(rows)==set(D)
e=load(z,'checks/_explicit_replay_receipt.json');assert e['input_commit']==sha and e['source_manifest']==m and e['source_tree_sha256']==digest(m)
assert H(z.read('checks/_explicit_replay_receipt.json'))==d['explicit_replays']['receipt_sha256']
for k,v in e['logs'].items(): assert H(z.read('checks/_explicit_replays/'+k))==v
print('AGGREGATE PASS',len(rows),len(m),counts,len(e['logs']),len(d['artifact_file_sha256']))
z=zipfile.ZipFile(B/'manuscript.zip');d=load(z,'build_manifest.json');assert d['status']=='PASS' and d['sources_unchanged'] and not d['forbidden_warnings'];assert len(d['source_sha256'])==222
for k,v in d['source_sha256'].items():assert F(R/k)==v,(k,v)
for p in d['passes']:assert p['returncode']==0 and H(z.read(p['log']))==p['sha256']
assert H(z.read('BGS_unified.log'))==d['latex_log_sha256'];pdf=z.read('BGS_unified.pdf');assert H(pdf)==d['pdf_sha256'] and len(pdf)==d['pdf_bytes']
(B/'hosted.pdf').write_bytes(pdf)
info=subprocess.check_output(['pdfinfo',str(B/'hosted.pdf')],text=True);assert re.search(r'Pages:\s+'+str(d['page_count'])+r'\b',info)
print('MANUSCRIPT PASS',d['page_count'],d['pdf_sha256'])
