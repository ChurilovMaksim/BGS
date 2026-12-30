import ast,copy,hashlib,json,os,re,subprocess
from pathlib import Path
R=Path('repo');BASE='033f7c6f24da7de014cacd69d5a8b2876c9d8e37';BT='819d69aca47da1b645432dce29538fb364711560';assert subprocess.check_output(['git','-C','repo','rev-parse','HEAD'],text=True).strip()==BASE
E='evidence/research/grothendieck_fixed_echo_heat_cmv_2481_2486_20261230';C='manuscript/unified_sections/grothendieck_fixed_echo_heat_cmv_2481_2486.tex';M='mathematics/fixed-map/';D='computations/verification/';L='formalization/Bgs/';P=R/E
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
rows=old('record/claims.json');inv=old('record/claim_verification_inventory.json');topics=old('record/mathematics_topics.json');epoch=old('record/claim_integration_epochs.json');ext=old('literature/external_dependencies.json');pointer=old('literature/metadata_audit.json');cache=old(pointer['cache']);assert len(rows['claims'])==2417 and len(ext['dependencies'])==len(cache['records'])==187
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
# Keep each original manifested packet and review bytes unchanged.
for num,tag,title,directory,mfile,proofs,checks,lean,lean_count,audits,deps,external,bound in CONFIG:
 a={}; mf=directory+'/'+mfile;mb=original(mf);m=json.loads(mb);store(a,E+'/packets/'+tag+'-manifest.json',mb)
 manifest=m.get('files_sha256',m.get('files',{}));assert manifest
 files={}
 for k,v in manifest.items():
  p=k if Path('../'+k).is_file() else directory+'/'+k;h=v['sha256'] if isinstance(v,dict) else v;files[p]=original(p,h)
 pp=[];vv=[];lp=L+lean
 for p in proofs:
  src=directory+'/'+p;dest=M+p;proofstore(a,dest,src);pp.append(dest)
 for p in checks:
  src=directory+'/'+p;stem=Path(p).stem.replace('-','_');dst=D+(stem if stem.startswith('verify_') else 'verify_'+stem)+'.py';kind='explicit' if any(isinstance(n,ast.Assert) for n in ast.walk(ast.parse(original(src)))) else 'guarded';vv.append(maintain(a,tag+'-'+stem,src,dst,kind))
 store(a,lp,original(directory+'/'+lean));
 for p,b in files.items():
  if p.startswith(directory+'/') and Path(p).name not in {*proofs,*checks,lean}:
   store(a,E+'/packets/'+tag+'-'+Path(p).name,b)
 for p in audits:store(a,E+'/audits/'+tag+'-'+Path(p).name,original(p))
 if num==2483:
  # The root authorised this exact scoped proof packet as TRACE2483 in the relay; no separately fabricated audit.
  store(a,E+'/audits/cmv-depth-root-binding.md',b'# Exact root integration binding\n\nRoot handoff explicitly approves the CMV-depth packet at TRACE2483, with adaptive Gram and backward current-state hypotheses remaining open. This records the integration authorization, not a separate invented proof audit. Original manifest and both proof sources are preserved.\n')
 prior=[]
 for dep in deps:
  d=next(x for x in rows['claims'] if x['id']==dep)
  for p in (d.get('proof_dependencies') or [d['source']]):
   if p not in prior:prior.extend(pin_prior(a,[p]))
 # Render all maintained proof notes exactly; do not generate or touch canonical Pass-1/2 chapters.
 for i,p in enumerate(pp):parts.append(dict(id=str(num),name=tag,proof=Path(p).name,**(dict(verifiers=[Path(v).name for v in vv],l=lean,lean_count=lean_count) if i==0 else {}),italics=[]))
 register(num,title,bound,'Exact frozen proof and prior dependency closure; original manifested evidence retained, maintained finite verifiers adapt only assertion/guard/import structure; bounded Lean kernels only; no asymptotic inference from tests.',deps,external,a,pp+prior,pp,vv,[lp])
for a in assets.values():
 for f in a:assert (R/f).is_file()
# New external contracts: primary PDFs independently inspected at the printed locators.
cpath='evidence/source_metadata/registry_metadata_20261230_grothendieck_fixed_echo_heat_cmv_2481_2486.json'
add=[dict(id='EXT-FAURE-TSUJII-2013-FIXED-MODE',authors=['Frédéric Faure','Masato Tsujii'],title='Prequantum transfer operator for symplectic Anosov diffeomorphism',identifier='arXiv:1206.0282v2',pinned_version='arXiv v2, 10 May 2013, primary PDF 197 pages',locator='Theorem 1.15 printed p.15 (PDF index 14), Remark 1.13 p.14 (index13), Definitions 1.9,1.11,7.12 p.116 (index115), Definition 5.9 p.87 (index86).',mapping='Fixed integer prequantum mode anisotropic Sobolev Hilbert completion and essential spectral radius bound. The actual literal fixed-K mark, absence of peripheral resonances for the physical map, and uniform finite-window transfer are proved separately. No high-mode band estimate imported.',dependency_role='Prior fixed-mode anisotropic spectral result only.',source_url='https://arxiv.org/pdf/1206.0282v2',checked_on='2026-12-30',project_sources=[M+CONFIG[0][5][1],E+'/metadata_reconciliation.md']),dict(id='EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG',authors=['Emmanuel Cépa','Dominique Lépingle'],title='Brownian particles with electrostatic repulsion on the circle: Dyson’s model for unitary random matrices revisited',identifier='DOI:10.1051/ps:2001109',pinned_version='ESAIM Probability and Statistics 5 (2001), 203–224, 22-page primary PDF',locator='Theorem 2.2 printed p.208 (PDF index5); Equation (2.53) and Theorem 3.1 p.214 (index11).',mapping='Strong synchronous circular Dyson solution and noncollision at gamma=1 after time scaling, for distinct starts. Repeated-start extension only via finite heat Feller continuity; no infinite process construction or native spectral conclusion imported.',dependency_role='Prior finite circular SDE well-posedness and noncollision only.',source_url='https://www.numdam.org/item/PS_2001__5__203_0.pdf',checked_on='2026-12-30',project_sources=[M+CONFIG[-1][5][0],E+'/metadata_reconciliation.md'])]
observations=[('0b597be8902e94f5b1a7adf4cbf1b85953a7ea4cd89166d485efbb739831e23b',197),('c4b026562ce0863c581ca8baefb388270b500081cd6a6046733b3314da01251e',22)]
for x,(h,n) in zip(add,observations):
 x['metadata_audit']=cpath+'#'+x['id'];assert x['id'] not in {z['id'] for z in ext['dependencies']};ext['dependencies'].append(x)
 fields={k:x.get(k) for k in ['title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses']}
 cache['records'].append(dict(id=x['id'],checked_on=x['checked_on'],accepted_registry_fields=fields,identity_status='verified',field_coverage=dict(title='primary PDF first page',authors='primary PDF first page',identifier='primary source identity and exact version',version_date='primary first page',theorem_locator='Primary PDF pages independently directly checked'),source_observations=dict(url=x['source_url'],response_sha256=h,page_count=n,locator=x['locator']),application_status='scoped_application_checked',application_review=x['mapping'],direct_claim_dependencies=[],transitive_claim_dependencies=[]))
 epoch['external_dependency_extension']['added_ids'].append(x['id'])
 epoch['external_dependency_extension']['scope']+=' Reviewed 2026-12-30: '+x['id']+' admitted narrowly for TRACE2481 or TRACE2486 at the explicit source locator; no earlier contract altered.'
# Full exact contract checks at the existing fail-closed epoch gate.
f='computations/verification/wave2_integration_audit.py';txt=raw(f).decode();anchor="    allowed.add('EXT-VV-2009-CAROUSEL-TERMINAL')";assert txt.count(anchor)==1
for x in add:anchor2="\n    allowed.add('"+x['id']+"')";txt=txt.replace(anchor,anchor+anchor2)
anchor='    amended={}';assert txt.count(anchor)==1
for x in add:
 key=x['id'];h=sha(json.dumps({k:v for k,v in x.items() if k!='metadata_audit'},ensure_ascii=False,sort_keys=True,separators=(',',':')).encode());txt=txt.replace(anchor,"    new_contract={name:value for name,value in active["+repr(key)+"].items() if name!='metadata_audit'}\n    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=="+repr(h)+",'newly admitted exact narrow contract differs: "+key+"')\n"+anchor)
put(f,txt)
w('record/claims.json',rows);blob=(R/'record/claims.json').read_bytes();inv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest();w('record/claim_verification_inventory.json',inv);w('record/mathematics_topics.json',topics);w('record/claim_integration_epochs.json',epoch);w('literature/external_dependencies.json',ext)
put('formalization/Bgs.lean',raw('formalization/Bgs.lean').decode().rstrip()+'\n'+'\n'.join('import Bgs.'+Path(x).stem for x in alllean)+'\n')
summary='Six independently scoped fixed-difference echo, wide heat, CMV depth, native coherent mask, fixed-microscopic calendar and slow diffeomorphism results; literal all-odd common-origin microscopic Sine2 and J2 remain open.'
bb='## 2026-12-30: Fixed-echo, heat and CMV depth scoped results\n\n'+'\n\n'.join('**'+cid+' (proved):** ['+titles[cid]+'](../'+M+'registration_trace_'+cid.split('-')[-1]+'.md). '+boundaries[cid] for cid in registered)+'\n\nIndependent reviews: ['+E+'](../'+E+'/README.md).\n\n'
for p in ['record/claim_ledger.md','mathematics/results.md','RESEARCH.md']:
 t=raw(p).decode();i=t.index('\n')+1;put(p,t[:i]+'\n'+(summary+'\n' if p=='RESEARCH.md' else bb)+t[i:])
w(E+'/MANIFEST.json',dict(schema='bgs-exact-source-scope-packet-v1',base_commit=BASE,base_tree=BT,assets=assets,normalizations=norm,boundary=summary));w(E+'/verifier_adaptations.json',dict(scope='Exact original evidence files retained; explicit AST-equivalent assert to RuntimeError guards and canonical same-directory verifier import; no mathematical predicate or numerical computation changed.',adaptations=adapters));put(E+'/README.md','# Exact scoped fixed-difference echo, heat and CMV depth packet\n\n'+summary+'\n\n'+'\n\n'.join('### '+cid+'\n\n'+boundaries[cid] for cid in registered)+'\n\nProof review, finite computation, formal checked kernels and hosted CI are distinct.\n')
for rec in cache['records']:
 direct={r['id'] for r in rows['claims'] if rec['id'] in r.get('external_dependencies',[])};cl=set(direct)
 while True:
  more={r['id'] for r in rows['claims'] if cl.intersection(r.get('dependencies',[]))}-cl
  if not more:break
  cl.update(more)
 for field,cur in [('direct_claim_dependencies',direct),('transitive_claim_dependencies',cl-direct)]:
  prev=rec[field];assert set(prev)<=cur and cur-set(prev)<=set(registered);rec[field]=prev+sorted(cur-set(prev))
cache['scope']='All 187 prior contracts and source observations preserved unchanged; two narrow fixed-mode prequantum and circular strong-solution primary inputs explicitly added; six new claims only.';w(cpath,cache);dpath=cpath[:-4]+'sha256';put(dpath,digest(R/cpath)+'  '+Path(cpath).name+'\n');pointer.update(cache=cpath,digest=dpath,review=E+'/metadata_reconciliation.md');w('literature/metadata_audit.json',pointer);put(E+'/metadata_reconciliation.md','# Exact narrow primary inputs\n\nTwo new explicit narrow source contracts, without change to any previous record. Faure–Tsujii 2013 arXiv v2 primary PDF SHA256 '+observations[0][0]+'; Theorem1.15 printed p.15, Remark1.13 p.14, Definitions7.12 p.116 and5.9 p.87. Cépa–Lépingle 2001 primary PDF SHA256 '+observations[1][0]+' independently downloaded and Theorem2.2 p.208, Eq(2.53)/Theorem3.1 p.214 read directly. Katori–Tanemura lattice-start Dyson kernel is prior, already credited via FLOW-018/EXT-KT-2009, exactly unchanged. No native microscopic universality imported.\n')
p='computations/verification/scientific_registry_audit.py';s=raw(p).decode().replace('GROTH_RETROSPECTIVE_RANGE = frozenset(range(2480,2481))','GROTH_RETROSPECTIVE_RANGE = frozenset(range(2480,2481))\nGROTH_FIXED_ECHO_HEAT_TEX = "'+C+'"\nGROTH_FIXED_ECHO_HEAT_RANGE = frozenset(range(2481,2487))');s=s.replace('    groth_retrospective_numbers = None','    groth_fixed_echo_heat_numbers = None\n    groth_retrospective_numbers = None');i=s.index('        if i in GROTH_RETROSPECTIVE_RANGE:');j=s.index('        if i >= FRONTIER_START',i);s=s[:j]+s[i:j].replace('GROTH_RETROSPECTIVE_RANGE','GROTH_FIXED_ECHO_HEAT_RANGE').replace('groth_retrospective_numbers','groth_fixed_echo_heat_numbers').replace('GROTH_RETROSPECTIVE_TEX)','GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX)').replace('if GROTH_RETROSPECTIVE_TEX not','if GROTH_FIXED_ECHO_HEAT_TEX not').replace('Grothendieck fixed positive microscopic Dyson-time retrospective Sine and moment transfer','Grothendieck fixed-difference echo, heat and CMV depth')+s[j:];put(p,s)
p='computations/maintenance/verify_workspace.py';s=raw(p).decode();line='REVIEWED_ROOT_STANDALONE_CHECKS = frozenset({\n';assert s.count(line)==1;s=s.replace(line,line+''.join("    '"+Path(v).stem+"',\n" for v in sorted(allverify)));put(p,s)
Path('next_meta.json').write_text(json.dumps(dict(E=E,C=C,base=BASE,tree=BT,parts=parts,assets=assets,normalizations=norm,adaptations=adapters),ensure_ascii=False,indent=2)+'\n');print('registered',len(rows['claims']),'claims',len(ext['dependencies']),'external',len(allverify),'verifiers',len(alllean),'Lean')
