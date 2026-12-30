from spec import *
import subprocess,os,ast,copy
BASE='1af5515c1eaf8cb1ca8ac8f652d682566158fe2a';BT='82507e57a45bc05d39926641c2d8d93445f0d5ed';assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==BASE
def raw(p):return subprocess.check_output(['git','-C',str(R),'show','HEAD:'+p])
def old(p):return json.loads(raw(p))
def put(p,b):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b if isinstance(b,bytes) else b.encode())
def js(p,d):put(p,json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def dh(b):return hashlib.sha256(b).hexdigest()
M='mathematics/fixed-map/';D='computations/verification/';L='formalization/Bgs/';manifest={};adapt=[];norm={};archive={};parts=[];tests=[];les=[];rows=old('record/claims.json');inv=old('record/claim_verification_inventory.json');topics=old('record/mathematics_topics.json');epoch=old('record/claim_integration_epochs.json');ext=old('literature/external_dependencies.json');pointer=old('literature/metadata_audit.json');cache=old(pointer['cache']);assert len(rows['claims'])==len(inv['claims'])==2462 and len(ext['dependencies'])==len(cache['records'])==198
def ref(a,d,b):put(d,b);a[d]=dh(b)
def canon(a,d,b):
 bb=b'\n'.join(y.rstrip(b' \t') for y in b.split(b'\n'));bb=bb.rstrip(b'\n')+b'\n' if bb.endswith(b'\n\n') else bb
 if b!=bb:
  norm[d]=dict(checkpoint_sha256=dh(b),maintained_sha256=dh(bb));archive[d]=dict(original_sha256=dh(b),original_utf8=b.decode())
 ref(a,d,bb)
def maintain(a,src,ptag):
 original=src.read_bytes();s=original.decode();rawp=E+'/originals/'+ptag+'-'+src.name+'.txt';canon(a,rawp,original);tree=ast.parse(s);changes=[]
 if any(isinstance(v,ast.Assert) for v in ast.walk(tree)):
  class Explicit(ast.NodeTransformer):
   def visit_Assert(self,n):
    nmsg=n.msg or ast.Constant('original finite predicate failed at line '+str(n.lineno));return ast.copy_location(ast.If(test=ast.UnaryOp(op=ast.Not(),operand=n.test),body=[ast.Raise(exc=ast.Call(func=ast.Name(id='RuntimeError',ctx=ast.Load()),args=[nmsg],keywords=[]))],orelse=[]),n)
  total=sum(isinstance(v,ast.Assert) for v in ast.walk(tree));tree=Explicit().visit(tree);ast.fix_missing_locations(tree);s=ast.unparse(tree)+'\n';assert ast.dump(ast.parse(s))==ast.dump(tree);changes.append(dict(kind='assert_AST_to_explicit_runtime_error',count=total))
 tree=ast.parse(s);unw=[n for n in tree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute) and n.value.func.attr=='write_text' and "with_suffix('.json')" in ast.unparse(n.value.func.value)]
 if unw:
  assert len(unw)==1;n=unw[0];assert n.lineno==n.end_lineno;lines=s.splitlines(keepends=True);lines[n.lineno-1]='';s=''.join(lines);changes.append(dict(kind='remove_redundant_sibling_json_write',original_line=ast.unparse(n)))
 if 'if not __debug__:' not in s:s="if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n"+s;changes.append(dict(kind='optimizer_refusal'))
 for match in list(re.finditer(r"(?<![.])(?:pathlib[.])?Path\(__file__\)[.]with_name\('([^']+[.]md)'\)",s)):
  before=match.group();name=match[1];pr=M+name;after="("+before.split('.with_name')[0]+".resolve().parents[2] / 'mathematics' / 'fixed-map' / "+repr(name)+")";assert (R/pr).read_bytes()==(src.parent/name).read_bytes() and s.count(before)==1;s=s.replace(before,after);changes.append(dict(kind='canonical_frozen_proof_locator',before=before,after=after,proof=pr,sha256=sha(R/pr)))
 dest=D+src.name;ref(a,dest,s.encode());adapt.append(dict(tag=ptag,original=rawp,original_sha256=dh(original),checkpoint_path=str(src.relative_to(W)),maintained=dest,maintained_sha256=sha(R/dest),changes=changes));return dest
for z in claims:
 n=z['n'];cid='BGS-TRACE-'+str(n);assert all(any(r['id']==d for r in rows['claims']) for d in z['deps']);a={};srcs=[];vv=[];ll=[]
 for pf in z['proofs']:
  f=M+pf.name;canon(a,f,pf.read_bytes());srcs.append(f);parts.append(dict(id=cid,path=f,raw_sha256=sha(pf)))
 for src in z['checks']:vv.append(maintain(a,src,str(n)+'-'+src.stem))
 for src in z['lean']:
  dest=L+src.name;ref(a,dest,src.read_bytes());ll.append(dest)
 for spath,v in z['assets'].items():
  p=Path(spath);assert sha(p)==v; keys=set(z['proofs']+z['checks']+z['lean'])
  if p in keys:continue
  name=E+'/sources/'+str(n)+'/'+str(p.relative_to(W)).replace('/','--');canon(a,name+('.txt' if p.suffix in ('.py','.lean') else ''),p.read_bytes())
 prior=list(z['prior'])
 for d in z['deps']:
  oldr=next(r for r in rows['claims'] if r['id']==d);prior+=oldr.get('proof_dependencies') or [oldr['source']]
 deps=list(dict.fromkeys(srcs+prior))
 for f in deps:assert (R/f).is_file();a[f]=sha(R/f)
 source=M+'registration_trace_'+str(n)+'.md';review=E+'/README.md'
 text='# '+cid+': '+z['title']+'\n\n'+z['boundary']+'\n\n## Exact direct proof and imported inputs\n\n'+'\n'.join('- ['+Path(f).name+']('+os.path.relpath(R/f,(R/source).parent)+'): SHA256 `'+a[f]+'`.' for f in deps)+'\n\n[Scoped independent review and exact artifacts](../../'+review+').\n';ref(a,source,text.encode())
 ev=[E+'/MANIFEST.json',E+'/finite_replay.json',E+'/canonical_render.json',E+'/review_receipts.json',E+'/README.md']+[p for p in a if p.startswith(E+'/sources/') or p.startswith(E+'/originals/')]
 row=dict(id=cid,title=z['title'],state='proved',ledger_status='PROVED AT STATED SCOPE; FINITE KERNELS ONLY IN LEAN',source=source,dependencies=z['deps'],dependency_scope='Exact proof and prior input closure. Numerical and bounded Lean controls are not substitutes for the analytic proof.',external_dependencies=z['external'],evidence=ev,verifiers=vv,formalization=ll,manuscript=[C],proof_dependencies=deps,boundary=z['boundary']);rows['claims'].append(row);i=copy.deepcopy(inv['claims'][-1]);i.update({k:row[k] for k in ('id','title','state','ledger_status','boundary','evidence','verifiers','formalization')});i['receipt_counts']={k:len(row[k]) for k in ('evidence','verifiers','formalization')};inv['claims'].append(i);epoch['after_wave3'].append(dict(id=cid,state='proved',source=source,disposition='2026-12-30. '+z['boundary']+' Hosted CI is separate.',review=review));topics['topics']['fixed-map'].extend(srcs+[source]);manifest[cid]=a;les+=ll;tests+=vv
js('record/claims.json',rows);blob=(R/'record/claims.json').read_bytes();inv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest();js('record/claim_verification_inventory.json',inv);js('record/claim_integration_epochs.json',epoch);js('record/mathematics_topics.json',topics);put('formalization/Bgs.lean',raw('formalization/Bgs.lean').decode().rstrip()+'\n'+'\n'.join('import Bgs.'+Path(x).stem for x in les)+'\n')
summary='Sixteen independently reviewed claims separate the full Sine2 law at positive vanishing Brownian time from the actual unheated BGS limit, the true finite native tower from shrinking-coupling asymptotics, and marked echoes, filters and dissipative dynamics from original unmarked statistics. The literal fixed-strength unmarked limit remains open.'
bb='## 2026-12-30: Native operator observability, positive circular heat, finite Riesz teeth and marked profiles\n\n'+'\n\n'.join('**BGS-TRACE-'+str(z['n'])+' (proved):** ['+z['title']+'](../'+M+'registration_trace_'+str(z['n'])+'.md). '+z['boundary'] for z in claims)+'\n\n'
for p in ['record/claim_ledger.md','mathematics/results.md','RESEARCH.md']:
 t=raw(p).decode();i=t.index('\n')+1;put(p,t[:i]+'\n'+(summary+'\n' if p=='RESEARCH.md' else bb)+t[i:])
js(E+'/MANIFEST.json',dict(schema='bgs-exact-source-scope-packet-v2',base_commit=BASE,base_tree=BT,assets=manifest,normalizations=norm,exact_utf8_attachment_archive=archive,boundary=summary));js(E+'/verifier_adaptations.json',dict(adaptations=adapt));put(E+'/README.md','# Exact source and scope ledger\n\n'+summary+'\n\n'+'\n\n'.join('### BGS-TRACE-'+str(z['n'])+': '+z['title']+'\n\n'+z['boundary'] for z in claims)+'\n')
newids={row['id'] for row in rows['claims'][-len(claims):]};cpath='evidence/source_metadata/registry_metadata_20261230_neumann_recovered_2526_2541.json'
for rec in cache['records']:
 direct={r['id'] for r in rows['claims'] if rec['id'] in r.get('external_dependencies',[])};cl=set(direct)
 while True:
  more={r['id'] for r in rows['claims'] if cl.intersection(r.get('dependencies',[]))}-cl
  if not more:break
  cl.update(more)
 for fld,cur in [('direct_claim_dependencies',direct),('transitive_claim_dependencies',cl-direct)]:
  prev=rec[fld];assert set(prev)<=cur and cur-set(prev)<=newids;rec[fld]=prev+sorted(cur-set(prev))
cache['scope']='All 198 established contracts and source metadata unchanged. Only direct/transitive claim use is extended to new rows. TRACE2533 reuses Liu at the existing dimension threshold; TRACE2534 inherits the precise old cyclic kernel through FLOW014.';js(cpath,cache);dpath=cpath[:-4]+'sha256';put(dpath,sha(R/cpath)+'  '+Path(cpath).name+'\n');pointer.update(cache=cpath,digest=dpath,review=E+'/metadata_reconciliation.md');js('literature/metadata_audit.json',pointer);put(E+'/metadata_reconciliation.md','# Prior source attribution\n\nThe established 198 exact reference contracts are unchanged. TRACE2533 uses the same rank-two scalar-compression statement as TRACE2524. TRACE2531 and TRACE2532 use the covariance tail of that source, not its imported optimal count. The positive-time kernel in TRACE2534 is inherited via FLOW014/EXT-KLZF-2022, not a new identity. TRACE2529 separately restates the finite radial Jacobian identity of its named unregistered raw precursor; TRACE2491 is the older shape-area control. TRACE1409 is a contextual observation-inequality precedent for TRACE2526/2527.\n')
p='computations/verification/scientific_registry_audit.py';s=raw(p).decode();anchor='NEUMANN_FACTORIAL_CONTROL_RANGE = frozenset(range(2518,2526))';assert s.count(anchor)==1;s=s.replace(anchor,anchor+'\nNEUMANN_RECOVERED_2541_TEX = "'+C+'"\nNEUMANN_RECOVERED_2541_RANGE = frozenset(range(2526,2542))');anchor='    neumann_factorial_control_numbers = None';assert s.count(anchor)==1;s=s.replace(anchor,anchor+'\n    neumann_recovered_2541_numbers = None');i=s.index('        if i in NEUMANN_FACTORIAL_CONTROL_RANGE:');j=s.index('        if i >= FRONTIER_START',i);p0=s[i:j];s=s[:j]+p0.replace('NEUMANN_FACTORIAL_CONTROL_RANGE','NEUMANN_RECOVERED_2541_RANGE').replace('neumann_factorial_control_numbers','neumann_recovered_2541_numbers').replace('NEUMANN_FACTORIAL_CONTROL_TEX)','NEUMANN_FACTORIAL_CONTROL_TEX,NEUMANN_RECOVERED_2541_TEX)').replace('if NEUMANN_FACTORIAL_CONTROL_TEX not','if NEUMANN_RECOVERED_2541_TEX not').replace('Reciprocal heat, sharp thresholds, contact erasure and native aperture returns','Recovered native heat, observability and marked-profile chapter')+s[j:];put(p,s)
p='computations/maintenance/verify_workspace.py';s=raw(p).decode();key='REVIEWED_ROOT_STANDALONE_CHECKS = frozenset({\n';assert s.count(key)==1;put(p,s.replace(key,key+''.join("    '"+Path(v).stem+"',\n" for v in sorted(set(tests)))))
js(E+'/proof_sources.json',parts);print('registered',len(rows['claims']),len(cache['records']),len(parts),len(les),len(tests),'raw canonicalization',len(norm))
