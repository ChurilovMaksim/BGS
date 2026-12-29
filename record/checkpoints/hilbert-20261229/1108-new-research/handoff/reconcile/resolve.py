"""Non-destructive semantic union; run only on this private conflicted trial."""
from pathlib import Path
import subprocess as sp,json,hashlib,copy,re,collections
B='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'; M='2f1a41217ee7909469028b35c7749d225d13de2a'; H='53b9a3a0efdd4c69a9ab1babea585c4ff00aeb17'
g=lambda *args:sp.check_output(['git',*args]); raw=lambda c,p:g('show',c+':'+p); obj=lambda c,p:json.loads(raw(c,p))
def tri(p):return [obj(c,p) for c in (B,M,H)]
def dump(p,z):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2,ensure_ascii=False)+'\n')
def union3(a,b,c):
 if a==b:return copy.deepcopy(c)
 if a==c or b==c:return copy.deepcopy(b)
 if type(a)==list:
  assert all(t in b and t in c for t in a) and not any(t in c for t in b if t not in a);return copy.deepcopy(b+[t for t in c if t not in b])
 if type(a)==dict:
  assert set(a)==set(b)==set(c);return {k:union3(a[k],b[k],c[k]) for k in a}
 if type(a)==str and b.startswith(a) and c.startswith(a):return b+c[len(a):]
 raise AssertionError((str(a)[:50],str(b)[:50],str(c)[:50]))
def ordinary(p):
 b,m,h=tri(p);z=union3(b,m,h);dump(p,z);return z
def rowunion(p,key):
 b,m,h=tri(p)
 assert h[key][:len(b[key])]==b[key] and [i['id'] for i in b[key]]==[i['id'] for i in m[key]]
 z=copy.deepcopy(h);z[key]=m[key]+h[key][len(b[key]):];assert len({i['id'] for i in z[key]})==len(z[key])
 # All non-row fields are project policy or date and must agree wherever both changed.
 for f in b:
  if f!=key and f not in ('source_blob_sha','last_reconciled','updated'):z[f]=union3(b[f],m[f],h[f])
 return z
assert g('rev-parse','HEAD').decode().strip()==H
p='record/claims.json';z=rowunion(p,'claims');assert json.loads(Path(p).read_bytes())['claims']==z['claims'];dump(p,z);claims=z['claims'];assert len(claims)==2145
p='record/claim_verification_inventory.json';z=rowunion(p,'claims');z['source_blob_sha']=g('hash-object','record/claims.json').decode().strip();dump(p,z)
ordinary('record/claim_integration_epochs.json');ordinary('record/mathematics_topics.json')
p='literature/external_dependencies.json';z=ordinary(p);contracts=z['dependencies'];assert len(contracts)==168 and len({x['id'] for x in contracts})==168
p='formalization/Bgs.lean'; a,b,c=[raw(i,p).decode().splitlines() for i in (B,M,H)]
assert not set(a)-set(b) and not set(a)-set(c) and not (set(b)-set(a))&(set(c)-set(a));Path(p).write_text('\n'.join(c+[i for i in b if i not in a])+'\n')
p='computations/maintenance/tests/test_external_epoch_preservation.py';ss=Path(p).read_text();pat=r'^<<<<<<< HEAD\n(.*?)^=======\n(.*?)^>>>>>>> [0-9a-f]+\n'
def testfix(m):
 a,b=m.groups();assert a.replace('116','105')==b;return a.replace('116','129')
ss,n=re.subn(pat,testfix,ss,flags=re.M|re.S);assert n==2;Path(p).write_text(ss)
p='computations/verification/wave2_integration_audit.py';ss=Path(p).read_text()
def fix(m):
 a,b=m.groups()
 if 'EXT-ETINGOF' in a and a.lstrip().startswith("'EXT-ETINGOF"):
  assert b.strip()=="'EXT-LI-SZE-2008-NUMERICAL-RANGE'}";return a.rstrip()[:-1]+',\n'+b
 assert 'reviewed Li-Sze contract differs' in b and 'newly admitted Hilbert analytic contract' in a;return a+b
ss,n=re.subn(pat,fix,ss,flags=re.M|re.S);assert n==2;Path(p).write_text(ss)
# New cache combines verified nonimpact observations, never mutates old provenance.
p='literature/metadata_audit.json';ptrs=tri(p);caches=[obj(c,pt['cache']) for c,pt in zip((B,M,H),ptrs)]
def rowmap(d):return {x['id']:x for x in d['records']}
m0,mm,mh=map(rowmap,caches); impact={'direct_claim_dependencies','transitive_claim_dependencies'}
def stripped(d):return {k:v for k,v in d.items() if k not in impact}
for k,x in m0.items():assert stripped(mh[k])==stripped(x)
rs=copy.deepcopy(mm);rs.update({k:v for k,v in mh.items() if k not in mm})
byid={c['id']:c for c in claims}
prop={}
def reach(i,seen=()):
 if i in seen:raise ValueError(i)
 if i in prop:return prop[i]
 z=set(byid[i]['external_dependencies'])
 for j in byid[i]['dependencies']:z |= reach(j,(*seen,i))
 prop[i]=z;return z
for i in byid:reach(i)
for k,x in rs.items():
 direct={i for i,c in byid.items() if k in c['external_dependencies']};trans={i for i in byid if k in prop[i]}-direct
 x['direct_claim_dependencies']=sorted(direct);x['transitive_claim_dependencies']=sorted(trans)
out=copy.deepcopy(caches[1]);out['records']=[rs[x['id']] for x in contracts]
new='evidence/source_metadata/registry_metadata_20261229_editorial_science_2208'
rev='record/audits/editorial_science_union_2208_20261229/bibliographic_union.md'
out['scope']='Exact union of audited editorial main 2f1a41217 and science through TRACE2208. All nonimpact fields preserved; direct and transitive IDs recomputed on the merged claim graph.';out['current_review']=rev
out['previous_review']=ptrs[1]['review'];out['merged_parent_reviews']=[*out.get('merged_parent_reviews',[]),*[p['review'] for p in ptrs[1:] if p['review'] not in out.get('merged_parent_reviews',[])]]
dump(new+'.json',out);Path(new+'.sha256').write_text(hashlib.sha256(Path(new+'.json').read_bytes()).hexdigest()+'  '+Path(new+'.json').name+'\n')
pt=copy.deepcopy(ptrs[1]);pt.update(cache=new+'.json',digest=new+'.sha256',review=rev);dump(p,pt)
Path(rev).parent.mkdir(parents=True,exist_ok=True);Path(rev).write_text('# Reviewed external-contract union through TRACE2208\n\nThe 144 exact source contracts in editorial main 2f1a41217 (including Li–Sze) and all 24 nonoverlapping later scientific contracts are retained. The non-impact fields of each parent observation are preserved; direct and transitive claim IDs alone are recomputed on the exact new graph. The original source caches, authentication digests, application reviews, full-contract pins and 39 historical contracts remain in place. No new source or inference is imported by reconciliation. See ['+ptrs[1]['review']+'](/'+ptrs[1]['review']+') and ['+ptrs[2]['review']+'](/'+ptrs[2]['review']+').\n')
