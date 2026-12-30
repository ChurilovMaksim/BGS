import ast,copy,hashlib,json,os,re,subprocess
from pathlib import Path
R=Path('repo');BASE='ef7fb8d229d86a4f3d3f59fd47c80a5128d08767';BT='0ec5eaf879843682c06dc638a0311d70ece1ecdb';assert subprocess.check_output(['git','-C','repo','rev-parse','HEAD'],text=True).strip()==BASE
E='evidence/research/grothendieck_heated_poisson_transport_2487_2489_20261230';C='manuscript/unified_sections/grothendieck_heated_poisson_transport_2487_2489.tex';M='mathematics/fixed-map/';D='computations/verification/';L='formalization/Bgs/';P=R/E
sha=lambda b:hashlib.sha256(b).hexdigest();digest=lambda p:sha(Path(p).read_bytes())
def raw(p):return subprocess.check_output(['git','-C','repo','show','HEAD:'+p])
def old(p):return json.loads(raw(p))
def putb(p,b):f=R/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
def put(p,b):putb(p,b.encode())
def w(p,b):put(p,json.dumps(b,ensure_ascii=False,indent=2)+'\n')
def original(path,h=None):
 p=Path('../')/path;b=p.read_bytes()
 if h:assert sha(b)==h,(p,h,sha(b))
 return b
rows=old('record/claims.json');inv=old('record/claim_verification_inventory.json');topics=old('record/mathematics_topics.json');epoch=old('record/claim_integration_epochs.json');ext=old('literature/external_dependencies.json');pointer=old('literature/metadata_audit.json');cache=old(pointer['cache']);assert len(rows['claims'])==2423 and len(ext['dependencies'])==len(cache['records'])==189
ids={r['id'] for r in rows['claims']};assets={};norm={};parts=[];adapters=[];allverify=[];alllean=[];registered=[];old_assets=set();titles={};boundaries={}
guard="if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n"
def store(asset,p,b):
 if (R/p).exists():assert (R/p).read_bytes()==b,p
 else:putb(p,b)
 asset[p]=sha(b)
def proofstore(asset,p,src):
 b=original(src);assert not any(c<32 and c not in (9,10) for c in b);bb=b'\n'.join(x.rstrip(b' \t') for x in b.split(b'\n'))
 if bb!=b:
  olds=b.split(b'\n');news=bb.split(b'\n');changes=[dict(line=i+1,suffix=x[len(y):].decode('ascii')) for i,(x,y) in enumerate(zip(olds,news)) if x!=y];assert b'\n'.join(y+olds[i][len(y):] for i,y in enumerate(news))==b;norm[p]=dict(checkpoint_sha256=sha(b),maintained_sha256=sha(bb),changes=changes)
 store(asset,p,bb)
def maintain(asset,tag,src,dst,kind):
 b=original(src);text=b.decode();orig=E+'/packets/'+tag+'-original-'+Path(src).name+'.txt';store(asset,orig,b)
 tree=ast.parse(text);changes=[];assertions=[x for x in ast.walk(tree) if isinstance(x,ast.Assert)]
 if assertions:
  class ReplaceAssert(ast.NodeTransformer):
   def visit_Assert(self,n):
    msg=n.msg if n.msg else ast.Constant('original finite predicate failed at line '+str(n.lineno));return ast.copy_location(ast.If(test=ast.UnaryOp(op=ast.Not(),operand=n.test),body=[ast.Raise(exc=ast.Call(func=ast.Name(id='RuntimeError',ctx=ast.Load()),args=[msg],keywords=[]))],orelse=[]),n)
  expected=ReplaceAssert().visit(tree);ast.fix_missing_locations(expected);text=ast.unparse(expected)+'\n';assert ast.dump(ast.parse(text),include_attributes=False)==ast.dump(expected,include_attributes=False);changes.append(dict(kind='assert_AST_to_explicit_runtime_error',count=len(assertions),original_bytes_retained=True));kind='explicit'
  if not any('if not __debug__' in line for line in text.splitlines()):text=guard+text;changes.append(dict(kind='optimizer_refusal'))
 old="str(Path(__file__).resolve().parents[1]/'signed-coproduct-recovered')";new="str(Path(__file__).resolve().parent)"
 if old in text:text=text.replace(old,new);changes.append(dict(kind='canonical_same_directory_import',old=old,new=new));kind='sibling'
 # Preserve exact literal mathematical predicates; no numerical changes.
 assert text.endswith('\n');store(asset,dst,text.encode());adapters.append(dict(tag=tag,original=orig,original_sha256=sha(b),maintained=dst,maintained_sha256=sha(text.encode()),kind=kind,changes=changes));return dst
def register(number,title,bound,dep_scope,dep_ids,external,asset,proof_paths,source_paths,verify,lean):
 cid='BGS-TRACE-'+str(number);assert cid not in ids and set(dep_ids)<=ids;ids.add(cid);source=M+'registration_trace_'+str(number)+'.md'
 row=dict(id=cid,title=title,state='proved',ledger_status='PROVED AT STATED SCOPE; FINITE KERNELS ONLY IN LEAN',source=source,dependencies=dep_ids,dependency_scope=dep_scope,external_dependencies=external,evidence=[E+'/MANIFEST.json',E+'/finite_replay.json',E+'/canonical_render.json',E+'/README.md',E+'/verifier_adaptations.json']+sorted(set(asset)-{*proof_paths,*verify,*lean}),verifiers=verify,formalization=lean,manuscript=[C],proof_dependencies=proof_paths,boundary=bound)
 rows['claims'].append(row);put(source,'# '+cid+': '+title+'\n\n'+bound+'\n\n## Exact proof sources\n\n'+dep_scope+'\n\n'+'\n'.join('- ['+Path(p).name+']('+os.path.relpath(R/p,(R/source).parent)+'): SHA256 `'+asset[p]+'`.' for p in proof_paths)+'\n\nSee the [independently reviewed packet](../../'+E+'/README.md).\n')
 asset[source]=digest(R/source);topics['topics']['fixed-map'].extend(source_paths+[source]);ii=copy.deepcopy(inv['claims'][-1]);ii.update({f:row[f] for f in ['id','title','state','ledger_status','boundary','evidence','verifiers','formalization']});ii['receipt_counts']={f:len(row[f]) for f in ['evidence','verifiers','formalization']};inv['claims'].append(ii);epoch['after_wave3'].append(dict(id=cid,state='proved',source=source,disposition='2026-12-30. '+bound+' Hosted CI is separate.',review=E+'/README.md'));assets[cid]=asset;allverify.extend(verify);alllean.extend(lean);registered.append(cid);titles[cid]=title;boundaries[cid]=bound
def pin_prior(asset,paths):
 for p in paths:assert (R/p).is_file();asset[p]=digest(R/p)
 return paths
from config import CONFIG
cpath='evidence/source_metadata/registry_metadata_20261230_grothendieck_heated_poisson_transport_2487_2489.json'
for num,tag,title,packets,audits,deps,bound in CONFIG:
 a={};pp=[];vv=[];ll=[];lean_info=[]
 for idx,(directory,mfile,proofs,checks,leans) in enumerate(packets):
  ptag=tag+'-'+str(idx+1);mf=directory+'/'+mfile;mb=original(mf);m=json.loads(mb);store(a,E+'/packets/'+ptag+'-manifest.json',mb)
  manifest=m.get('files_sha256',m.get('sha256',m.get('files',{})));assert manifest
  files={}
  for k,v in manifest.items():
   p=k if Path('../'+k).is_file() else directory+'/'+k;h=v['sha256'] if isinstance(v,dict) else v;files[p]=original(p,h)
  for p in proofs:
   src=directory+'/'+p;dest=M+p;proofstore(a,dest,src);pp.append(dest)
  for p in checks:
   src=directory+'/'+p;stem=Path(p).stem.replace('-','_');dst=D+(stem if stem.startswith('verify_') else 'verify_'+stem)+'.py';kind='explicit' if any(isinstance(n,ast.Assert) for n in ast.walk(ast.parse(original(src)))) else 'guarded';vv.append(maintain(a,ptag+'-'+stem,src,dst,kind))
  for lean,count,namespace in leans:
   lp=L+lean;store(a,lp,original(directory+'/'+lean));ll.append(lp);lean_info.append(dict(path=lp,decl_count=count,namespace=namespace))
  for p,b in files.items():
   if p.startswith(directory+'/') and Path(p).name not in {*proofs,*checks,*[l[0] for l in leans]}:store(a,E+'/packets/'+ptag+'-'+Path(p).name,b)
 for p in audits:store(a,E+'/audits/'+tag+'-'+Path(p).name,original(p))
 prior=[]
 for dep in deps:
  d=next(x for x in rows['claims'] if x['id']==dep)
  for p in (d.get('proof_dependencies') or [d['source']]):
   if p not in prior:prior.extend(pin_prior(a,[p]))
 for i,p in enumerate(pp):parts.append(dict(id=str(num),name=tag,proof=Path(p).name,**(dict(verifiers=[Path(v).name for v in vv],lean_info=lean_info) if i==0 else {}),italics=[]))
 register(num,title,bound,'Exact frozen proof and prior dependency closure; original manifested evidence retained, maintained finite verifiers adapt only assertion/guard/import structure; bounded Lean kernels only; no asymptotic inference from tests.',deps,[],a,pp+prior,pp,vv,ll)
for a in assets.values():
 for f in a:assert (R/f).is_file()
w('record/claims.json',rows);blob=(R/'record/claims.json').read_bytes();inv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest();w('record/claim_verification_inventory.json',inv);w('record/mathematics_topics.json',topics);w('record/claim_integration_epochs.json',epoch);w('literature/external_dependencies.json',ext)
put('formalization/Bgs.lean',raw('formalization/Bgs.lean').decode().rstrip()+'\n'+'\n'.join('import Bgs.'+Path(x).stem for x in alllean)+'\n')
summary='Three independently scoped actual slow-heated separation, exact Poisson/full one-ratio heat and positive moving transport/time-mixture results; literal all-odd common-origin microscopic Sine2 and J2 remain open.'
bb='## 2026-12-30: Slow-heated separation, Poisson/full one-ratio and moving transport results\n\n'+'\n\n'.join('**'+cid+' (proved):** ['+titles[cid]+'](../'+M+'registration_trace_'+cid.split('-')[-1]+'.md). '+boundaries[cid] for cid in registered)+'\n\nIndependent reviews: ['+E+'](../'+E+'/README.md).\n\n'
for p in ['record/claim_ledger.md','mathematics/results.md','RESEARCH.md']:
 t=raw(p).decode();i=t.index('\n')+1;put(p,t[:i]+'\n'+(summary+'\n' if p=='RESEARCH.md' else bb)+t[i:])
w(E+'/MANIFEST.json',dict(schema='bgs-exact-source-scope-packet-v1',base_commit=BASE,base_tree=BT,assets=assets,normalizations=norm,boundary=summary));w(E+'/verifier_adaptations.json',dict(scope='Exact original evidence files retained; explicit AST-equivalent assert to RuntimeError guards and canonical same-directory verifier import; no mathematical predicate or numerical computation changed.',adaptations=adapters));put(E+'/README.md','# Exact scoped slow-heated separation, Poisson/full one-ratio and moving transport packet\n\n'+summary+'\n\n'+'\n\n'.join('### '+cid+'\n\n'+boundaries[cid] for cid in registered)+'\n\nProof review, finite computation, formal checked kernels and hosted CI are distinct.\n')
for rec in cache['records']:
 direct={r['id'] for r in rows['claims'] if rec['id'] in r.get('external_dependencies',[])};cl=set(direct)
 while True:
  more={r['id'] for r in rows['claims'] if cl.intersection(r.get('dependencies',[]))}-cl
  if not more:break
  cl.update(more)
 for field,cur in [('direct_claim_dependencies',direct),('transitive_claim_dependencies',cl-direct)]:
  prev=rec[field];assert set(prev)<=cur and cur-set(prev)<=set(registered);rec[field]=prev+sorted(cur-set(prev))
cache['scope']='All 189 prior contracts and source observations retained unchanged; three new scoped claim dependency closures only.';w(cpath,cache);dpath=cpath[:-4]+'sha256';put(dpath,digest(R/cpath)+'  '+Path(cpath).name+'\n');pointer.update(cache=cpath,digest=dpath,review=E+'/metadata_reconciliation.md');w('literature/metadata_audit.json',pointer);put(E+'/metadata_reconciliation.md','# Existing source contracts preserved\n\nAll 189 prior source contracts and source observations retained exactly. Prior FLOW014 arbitrary-start circular Dyson heat theorem, BGS-TRACE-2470 exact finite-hole character and BGS-TRACE-2480 retrospective theorem are used only within their registered scopes. No new external theorem dependency or native fixed-pin universality claimed.\n')
p='computations/verification/scientific_registry_audit.py';s=raw(p).decode().replace('GROTH_FIXED_ECHO_HEAT_RANGE = frozenset(range(2481,2487))','GROTH_FIXED_ECHO_HEAT_RANGE = frozenset(range(2481,2487))\nGROTH_HEATED_POISSON_TRANSPORT_TEX = "'+C+'"\nGROTH_HEATED_POISSON_TRANSPORT_RANGE = frozenset(range(2487,2490))');s=s.replace('    groth_fixed_echo_heat_numbers = None','    groth_heated_poisson_transport_numbers = None\n    groth_fixed_echo_heat_numbers = None');i=s.index('        if i in GROTH_FIXED_ECHO_HEAT_RANGE:');j=s.index('        if i >= FRONTIER_START',i);s=s[:j]+s[i:j].replace('GROTH_FIXED_ECHO_HEAT_RANGE','GROTH_HEATED_POISSON_TRANSPORT_RANGE').replace('groth_fixed_echo_heat_numbers','groth_heated_poisson_transport_numbers').replace('GROTH_FIXED_ECHO_HEAT_TEX)','GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX)').replace('if GROTH_FIXED_ECHO_HEAT_TEX not','if GROTH_HEATED_POISSON_TRANSPORT_TEX not').replace('Grothendieck fixed-difference echo, heat and CMV depth','Grothendieck heated separation, Poisson pair and moving diagonal transport')+s[j:];put(p,s)
p='computations/maintenance/verify_workspace.py';s=raw(p).decode();line='REVIEWED_ROOT_STANDALONE_CHECKS = frozenset({\n';assert s.count(line)==1;s=s.replace(line,line+''.join("    '"+Path(v).stem+"',\n" for v in sorted(allverify)));put(p,s)
Path('next_meta.json').write_text(json.dumps(dict(E=E,C=C,base=BASE,tree=BT,parts=parts,assets=assets,normalizations=norm,adaptations=adapters),ensure_ascii=False,indent=2)+'\n');print('registered',len(rows['claims']),'claims',len(ext['dependencies']),'external',len(allverify),'verifiers',len(alllean),'Lean')
