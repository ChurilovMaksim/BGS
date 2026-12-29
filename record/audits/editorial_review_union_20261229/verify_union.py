#!/usr/bin/env python3
"""Exact union check, read-only. Fetch the three named historical commits."""
import hashlib,json,pathlib,subprocess,sys
P=pathlib.Path(__file__).resolve().parents[3]
B='1637562f510cb0e9fcd4b990729a0751692ab319'
L='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
A='c5503321a87c8a07ba981d6e33cdf406216f393e'
def need(x,msg):
 if not x:raise ArithmeticError(msg)
def cmd(*a):return subprocess.check_output(['git','-C',str(P),*a])
def read(ref,path):return json.loads(cmd('show',ref+':'+path))
def rows(d):return {x['id']:x for x in d['claims']}
def tri(b,l,r):
 out=dict(l)
 for k in r:
  if k not in l or l[k]==b.get(k):out[k]=r[k]
  else:need(r[k]==b.get(k) or r[k]==l[k],'conflicting parent row '+k)
 return out
u=tri(*(rows(read(ref,'record/claims.json')) for ref in (B,L,A)))
final=rows(json.loads((P/'record/claims.json').read_text()))
need(set(u)==set(final),'claim ID union mismatch')
changed={k for k in u if u[k]!=final[k]}
expected={f'BGS-TRACE-{n}' for n in [1848,*range(1861,1869)]}
need(changed==expected,'unexpected row differences '+str(changed^expected))
for k in changed:
 need(u[k]['state']==final[k]['state'],'state changed '+k)
 for field in ('evidence','verifiers','formalization','dependencies','proof_dependencies'):
  need(set(u[k].get(field,[]))<=set(final[k].get(field,[])),'lost '+field+' '+k)
def tree(ref):
 items=cmd('ls-tree','-r','-z',ref,'mathematics','formalization/Bgs').split(b'\0')
 out={}
 for entry in items:
  if not entry:continue
  meta,path=entry.split(b'\t',1)
  mode,typ,sha=meta.split()
  if typ==b'blob' and (path.endswith(b'.lean') or (path.endswith(b'.md') and b'/topics/' not in path and path not in [b'mathematics/README.md',b'mathematics/results.md',b'mathematics/open_questions.md'])):out[path.decode()]=sha.decode()
 return out
p=tri(*(tree(ref) for ref in (B,L,A)))
changes=[]
for rel,sha in p.items():
 path=P/rel;need(path.is_file(),'lost source '+rel);data=path.read_bytes()
 got=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
 if got!=sha:changes.append(rel)
expected_sources={'mathematics/fixed-map/literal-counting-staircase-transport.md','mathematics/fixed-map/literal-finite-prefix-and-sharp-comparator-defect.md','mathematics/fixed-map/literal-primitive-log-and-clark-transfer.md','mathematics/fixed-map/native_bandlimited_winding_highpass.md','mathematics/fixed-map/winding_variance_critical_harmonic_interpolation.md'}
need(set(changes)==expected_sources,'unexpected proof byte changes '+str(set(changes)^expected_sources))
need((P/'formalization/Bgs/CarryTransportConstituents.lean').is_file(),'new constituent module absent')
print(json.dumps({'status':'PASS','complete_claim_rows':len(u),'explicit_cycle38_rows':sorted(changed),'parent_proof_and_lean_paths':len(p),'explicit_cycle38_source_changes':sorted(changes),'scope':'exact union preservation, not mathematical proof review'},indent=2))
