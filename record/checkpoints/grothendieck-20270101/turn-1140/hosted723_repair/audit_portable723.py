import json,zipfile,hashlib, pathlib,math,sys
B=pathlib.Path('/workspace/scratch/2405303300ef/groth-20270101-next/hosted723_repair');R=pathlib.Path('/workspace/scratch/2405303300ef/groth-20270101-integrate')
H=lambda b:hashlib.sha256(b).hexdigest()
F=lambda p:H(p.read_bytes())
def digest(o):return H(json.dumps(o,sort_keys=True,separators=(',',':')).encode())
def load(z,p):return json.loads(z.read(p))
def loc(d,p):
 parts=p.split('/')[1:]
 for k in parts[:-1]:d=d[int(k)] if isinstance(d,list) else d[k]
 return d, int(parts[-1]) if isinstance(d,list) else parts[-1]
import ast
tree=ast.parse((R/'computations/verification/wave2_portable_replay.py').read_text())
translations=next(ast.literal_eval(a.value) for a in tree.body if isinstance(a,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='HISTORICAL_PIN_TRANSLATION' for t in a.targets))
allout=[]
for arch in ('haswell','zen3'):
 z=zipfile.ZipFile(B/(arch+'.zip'));m=load(z,'replay_manifest.json');c=load(z,'replay_contract.original.json'); C={t['name']:t for t in c['tasks']}
 assert m['status']=='passed' and m['original_sources_unchanged'] and m['copied_inputs_authenticated'] and len(m['tasks'])==8
 for a in m['artifacts']:
  b=z.read(a['path']);assert len(b)==a['bytes'] and H(b)==a['sha256']
 out={}
 for t in m['tasks']:
  n=t['name'];c=C[n];e=z.read(n+'.expected.raw');a=z.read(n+'.actual.raw')
  assert H(e)==t['expected_raw_sha256']==F(R/c['expected']) and H(a)==t['actual_raw_sha256'] and F(R/c['source'])==t['source_sha256'],n
  assert t['status']=='passed' and t['exit_status']==0
  x,y=json.loads(e),json.loads(a)
  for k,policy in c['provenance_fields'].items():
   assert x[k]==t['expected_provenance'][k] and y[k]==t['observed_provenance'][k]
   if policy in ('historical_pins','extra_digest'):
    if n=='rounding' and k=='source_pins':
     xx=dict(x[k]); assert set(t['historical_pin_translation'])==set(translations)
     for key,(old,new) in translations.items():
      assert xx[key]==old and y[k][key]==new and any(F(R/f)==new for f,hh in json.loads((B/'plan.json').read_text())['source_manifest'].items() if hh==new),(key,old,new,xx[key],y[k][key])
      xx[key]=new
     assert xx==y[k]
    else:assert x[k]==y[k],(arch,n,k,policy)
   del x[k],y[k]
  for p,pol in c.get('numeric_diagnostics',{}).items():
   xx,k=loc(x,p);yy,j=loc(y,p);v,w=xx[k],yy[j]
   assert type(v) in (int,float) and type(w) in (int,float) and math.isfinite(v) and math.isfinite(w) and min(v,w)>=0
   if n=='rounding' and p.startswith('/floating_split_controls/') and p.split('/')[-1] in ('reverse_norm','P_centered_norm'):
    ii=int(p.split('/')[2])
    for q in (x['floating_split_controls'][ii],y['floating_split_controls'][ii]):
     pp=q['p'];eps=q['epsilon'];root=q['root_reconstruction_error'];bound=q['bound']
     assert pp in (5,11) and q['N']==pp*pp and root<2e-12 and eps<=bound+2e-12 and q['P_centered_norm']<=2*bound+4e-12
     cap=2*(eps+root)+2e-12
     assert abs(q['reverse_norm']-1/pp)<=cap and q['P_centered_norm']<=cap
   elif pol['comparison']=='finite_nonnegative_exclusive_upper_bound':assert max(v,w)<pol['exclusive_upper_bound']
   else:assert abs(v-w)<=pol['absolute_tolerance']+pol['relative_tolerance']*abs(v)
   yy[j]=v
  assert json.dumps(x,sort_keys=True,separators=(',',':'))==json.dumps(y,sort_keys=True,separators=(',',':')),n
  assert digest(y)==t['scientific_sha256']
  out[n]=digest(y)
 allout.append(out)
 print(arch,'PASS',len(out))
assert allout[0]==allout[1]
print('PORTABLE BOTH EXACT SCIENTIFIC PROJECTED IDENTITIES PASS')
