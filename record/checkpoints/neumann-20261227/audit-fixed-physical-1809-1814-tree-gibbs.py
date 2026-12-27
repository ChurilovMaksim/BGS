#!/usr/bin/env python3
"""Independent exact immutable-tree preservation audit of TRACE1809–1814.
No checkout writes; all source paths/rows/cache and rendered appended proof TeX
from Git objects, plus build receipt source hashes. Existing finite gate runs
checked as receipts, not duplicated in this structural audit."""
if not __debug__: raise RuntimeError('Assertions required')
import ast,collections,hashlib,importlib.util,json,os,re,subprocess,sys
from pathlib import Path
D=Path('/workspace/shared/bgs-neumann-drafts');W=Path('/workspace/scratch/cc682add259f/bgs-followup-1809-1814');BASE='639e80d9adbc4c665a69bd6ba9c7ccbdf13d2813';BT='a5e92834eabc3a356386c8fc530c784c2934e3d0';E='evidence/research/neumann_fixed_physical_qualitative_followup_20261227';M='mathematics/fixed-map';IDS={f'BGS-TRACE-{k}' for k in range(1809,1815)};T=sys.argv[1]
def git(*args):return subprocess.check_output(['git','-C',str(W),*args])
def raw(t,p):return git('show',t+':'+p)
def load(t,p):return json.loads(raw(t,p))
def sha(x):return hashlib.sha256(x).hexdigest()
def idx(rows,key='id'):return {x[key]:x for x in rows}
def paths(t):
 return {path.decode(): head.decode().split()[2] for entry in git('ls-tree','-r','-z',t).split(b'\0') if entry for head,path in [entry.split(b'\t',1)]}
def dep(s):return s if s.startswith('BGS-') else 'BGS-TRACE-'+s
F=D/'fixed-physical-1809-1814-local-frozen-inputs.json';f=json.loads(F.read_bytes());assert sha(F.read_bytes())=='6c03a9e0d039336444d45b65ea660820bebf7830606ed000a719af5e9886d3a4'
assert f['freeze_approved'] and f['base_commit']==BASE and f['base_tree']==BT and git('rev-parse',BASE+'^{tree}').decode().strip()==BT
assert git('cat-file','-t',T).strip()==b'tree';bp,tp=map(paths,(BASE,T));assert set(bp)<=set(tp);changed={p for p in bp if bp[p]!=tp[p]};added=set(tp)-set(bp)
bc,nc=[idx(load(t,'record/claims.json')['claims']) for t in (BASE,T)];assert len(bc)==1726 and len(nc)==1732 and set(nc)-set(bc)==IDS and all(nc[k]==v for k,v in bc.items())
assert bc['BGS-TRACE-005']==nc['BGS-TRACE-005'] and bc['BGS-BGS-001']==nc['BGS-BGS-001']
bi,ni=[load(t,'record/claim_verification_inventory.json') for t in (BASE,T)];bir,nir=[idx(x['claims']) for x in (bi,ni)];assert set(nir)-set(bir)==IDS and all(nir[k]==v for k,v in bir.items());assert ni['source_blob_sha']==tp['record/claims.json']
# Preserve every prior mathematical proof payload, old direct evidence, finite verifier and Lean byte wherever those paths are actual historical evidence. Generated navigation/registry paths may legitimately change, audited below.
priorproof={r['source'] for r in bc.values()};source_overlap=changed&priorproof;assert source_overlap=={'mathematics/open_questions.md','formalization/README.md'},source_overlap
for p in source_overlap:
 old=raw(BASE,p);new=raw(T,p);h,tail=old.split(b'\n',1);assert new.startswith(h+b'\n') and new.endswith(tail);addition=new[len(h)+1:len(new)-len(tail)];assert addition.startswith(b'\n') and addition.endswith(b'\n\n'),(p,addition)
 if p=='mathematics/open_questions.md':assert b'Still open actual pin' in addition and b'No transfer from conditional to pinned scalar.' in addition
 else:assert b'finite arithmetic and exact identity gates only, not full formalizations' in addition
prioratt={p for r in bc.values() for fld in ('evidence','verifiers','formalization') for p in r.get(fld,[])}
overlap=changed&prioratt;assert not {p for p in overlap if p.startswith(('mathematics/','evidence/research/','computations/verification/','formalization/Bgs/'))},overlap
assert {p for p in priorproof|prioratt if p in bp}<={p for p in priorproof|prioratt if p in tp};assert {p for p in priorproof|prioratt if p not in bp}=={p for p in priorproof|prioratt if p not in tp}
for cid in IDS:
 v=nc[cid];i=nir[cid];assert v['state']=='proved' and 'SCOPED' in v['ledger_status']
 for fld in ('title','state','ledger_status','boundary','evidence','verifiers','formalization'):assert v[fld]==i[fld]
 assert i['receipt_counts']=={x:len(v[x]) for x in ('evidence','verifiers','formalization')} and i['spof']=='unformalized_analytic_chain' and not i['unevidenced']
 for fld in ('source','evidence','verifiers','formalization','manuscript'):
  pp=v[fld] if isinstance(v[fld],list) else [v[fld]];assert all(p in tp for p in pp),(cid,fld)
print('PASS exact 1726 prior registry/inventory rows, target open unchanged; prior path count',len(bp),'added',len(added),'prior changed',len(changed),'prior generated attachment overlap',sorted(overlap))

# All old manuscript scope rows remain, prior locator list can only be extended.
bo,no=[load(t,'record/manuscript_coverage.json') for t in (BASE,T)];br,nr=[idx(x['claims']) for x in (bo,no)];assert set(nr)-set(br)==IDS;dloc={}
for key,v in br.items():
 q=nr[key];df={k for k in set(v)|set(q) if v.get(k)!=q.get(k)}
 if df:
  assert df=={'prose_locators'} and all(z in q['prose_locators'] for z in v['prose_locators']),(key,df);dloc[key]=[z for z in q['prose_locators'] if z not in v['prose_locators']]
assert no['registry_sha256']==sha(raw(T,'record/claims.json'))
for cid in IDS:assert nr[cid]['source']==nc[cid]['source'] and nr[cid]['registered_boundary']==nc[cid]['boundary'] and nr[cid]['prose_locators']
print('PASS prior manuscript scope locators retained; new old-row references',dloc)

# Independent exact external identity and attachment closure; no new leaves, direct use or historical change.
assert raw(BASE,'literature/external_dependencies.json')==raw(T,'literature/external_dependencies.json')
for p in ('ERRATA.md','manuscript/current_snapshot.json','manuscript/BGS_unified.pdf','literature/references.bib','manuscript/unified_bibliography.tex','literature/bibliography.md','computations/verification/wave2_integration_audit.py','computations/maintenance/tests/test_external_epoch_preservation.py'):
 assert raw(BASE,p)==raw(T,p),p
be=load(BASE,'literature/external_dependencies.json');ext=idx(be['dependencies']);assert len(ext)==128
bo,no=[load(t,'record/claim_integration_epochs.json') for t in (BASE,T)];br,nr=[idx(x['after_wave3']) for x in (bo,no)];assert set(nr)-set(br)==IDS and all(nr[k]==v for k,v in br.items());assert all(bo[k]==no[k] for k in bo if k!='after_wave3')
for cid in IDS:assert sha(json.dumps(nc[cid],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()) in nr[cid]['disposition']
oldptr,newptr=[load(t,'literature/metadata_audit.json') for t in (BASE,T)];assert oldptr['cache']==f['old_cache'];assert oldptr['cache'] in tp and bp[oldptr['cache']]==tp[oldptr['cache']]
oldcache,newcache=[load(t,p['cache']) for t,p in [(BASE,oldptr),(T,newptr)]];oldr,newr=[idx(v['records']) for v in (oldcache,newcache)];assert set(oldr)==set(newr)==set(ext)
rev=collections.defaultdict(set)
for cid,row in nc.items():
 for depid in row.get('dependencies',[]):rev[depid].add(cid)
fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses');deltas={}
for key,new in newr.items():
 old=oldr[key];df={k for k in set(old)|set(new) if old.get(k)!=new.get(k)};assert df<={'transitive_claim_dependencies'},(key,df)
 for k in fields:assert new['accepted_registry_fields'].get(k)==ext[key].get(k)
 direct={cid for cid,row in nc.items() if key in row.get('external_dependencies',[])};todo=list(direct);seen=set(direct)
 while todo:
  for z in rev[todo.pop()]:
   if z not in seen:seen.add(z);todo.append(z)
 tr=seen-direct;assert direct==set(old['direct_claim_dependencies'])==set(new['direct_claim_dependencies']) and tr==set(new['transitive_claim_dependencies']);ot=set(old['transitive_claim_dependencies']);assert ot<=tr and tr-ot<=IDS
 if tr!=ot:deltas[key]=sorted(tr-ot)
assert len(deltas)==38 and raw(T,newptr['digest']).decode().split()[0]==sha(raw(T,newptr['cache']))
report=raw(T,newptr['review']).decode()
for key,ds in deltas.items():assert f'- {key}: direct additions none; transitive additions {", ".join(ds)}; no removals.' in report,(key,ds)
for cid in IDS:
 todo=list(nc[cid]['dependencies']);seen=set()
 while todo:
  z=todo.pop()
  if z not in seen:seen.add(z);todo.extend(nc[z]['dependencies'])
 assert not seen&{'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'}
print('PASS external 128 identity and contract rows, old cached source observations, no direct additions; exact 38 independently recomputed transitive deltas and epoch hashes')

# Exact source and archive bytes, registry-approved fields, verifier AST and Lean.
for src,h in f['sha256'].items():assert sha((D/src).read_bytes())==h,(src,h)
for src,h in f['source_fragment_sha256'].items():assert sha((D/src).read_bytes())==h,(src,h)
proofs={};audits={};leans={};verifs={}
for row in f['claims']:
 cid=row['id'];reg=nc[dep(cid)];assert reg['title']==row['title'] and reg['dependencies']==list(map(dep,row['dependencies'])) and reg['boundary']==row['boundary'] and reg['external_dependencies']==row['external_dependencies']
 assert reg['source']==M+'/'+row['proof'] and reg['evidence']==[E+'/README.md']+[E+'/'+z for z in row['evidence']] and reg['formalization']==['formalization/Bgs/'+z+'.lean' for z in row['lean']] and reg['verifiers']==['computations/verification/'+v['dest'] for v in row['verifiers']]
 items=[(row.get('source_file',row['proof']),row['proof'],None)]+[(x['file'],x['dest'],x['scope']) for x in row['companions']]
 for src,dest,scope in items:
  p=M+'/'+dest;blob=raw(T,p);ls=blob.decode().splitlines(keepends=True);assert ls[1]=='\n' and ls[2].startswith('**Registry:** BGS-TRACE-'+cid+'.' if scope is None else '**Companion to BGS-TRACE-'+cid+'.** '+scope),(p,ls[:4]);assert (ls[0]+''.join(ls[3:])).rstrip()+'\n'==(D/src).read_text().rstrip()+'\n';proofs[p]=sha(blob)
 for src in row['evidence']:
  p=E+'/'+src;assert raw(T,p)==(D/src).read_bytes();audits[p]=sha(raw(T,p))
 for z in row['lean']:
  src=z+'.lean';p='formalization/Bgs/'+src;assert raw(T,p)==(D/src).read_bytes();leans[p]=sha(raw(T,p))
 for vr in row['verifiers']:
  p='computations/verification/'+vr['dest'];src=vr['file'];old=(D/src).read_text();new=raw(T,p).decode()
  def normalized_ast(s,allow_doc=False):
   t=ast.parse(s);t.body=[z for z in t.body if not (isinstance(z,ast.If) and ast.unparse(z.test)=='not __debug__')]
   if allow_doc and t.body and isinstance(t.body[0],ast.Expr) and isinstance(t.body[0].value,ast.Constant) and t.body[0].value.value=='Finite exact or numerical scoped verification, not the analytic theorem.': t.body=t.body[1:]
   return ast.dump(t,include_attributes=False)
  allow_doc=ast.get_docstring(ast.parse(old)) is None;assert normalized_ast(old)==normalized_ast(new,allow_doc),(p,'non-guard AST differs');tree=ast.parse(new);guards=[(i,x) for i,x in enumerate(tree.body) if isinstance(x,ast.If) and ast.unparse(x.test)=='not __debug__'];assert len(guards)==1 and len(guards[0][1].body)==1 and isinstance(guards[0][1].body[0],ast.Raise) and not guards[0][1].orelse;assert all(isinstance(z,ast.Expr) and isinstance(z.value,ast.Constant) and isinstance(z.value.value,str) or isinstance(z,ast.ImportFrom) and z.module=='__future__' for z in tree.body[:guards[0][0]]);verifs[p]=sha(new.encode())
for src,dest in f.get('archival_evidence',{}).items():p=E+'/'+dest;assert raw(T,p)==(D/src).read_bytes();audits[p]=sha(raw(T,p))
assert len(proofs)==11 and len(leans)==10 and len(verifs)==11
bt,nt=[load(t,'record/mathematics_topics.json')['topics'] for t in (BASE,T)];assert all(set(bt[k])<=set(nt[k]) for k in bt);assert set(nt['fixed-map'])-set(bt['fixed-map'])==set(proofs)
bg,ng=[load(t,'record/scientific_dependencies.json') for t in (BASE,T)];assert set(ng['nodes'])-set(bg['nodes'])==IDS;ed=lambda v:{(x['from'],x['to'],x['type']) for x in v['edges']};assert ed(bg)<=ed(ng) and bg['terminal_open_claims']==ng['terminal_open_claims'];newedges=ed(ng)-ed(bg);assert all(x[0] in IDS or x[1] in IDS for x in newedges)
baselean=raw(BASE,'formalization/Bgs.lean');finallean=raw(T,'formalization/Bgs.lean');assert finallean.startswith(baselean.rstrip()+b'\n');assert all(('import Bgs.'+Path(x).stem+'\n').encode() in finallean for x in leans)
print(f'PASS all {len(f["sha256"])} frozen raw hashes plus {len(f["source_fragment_sha256"])} fragments; {len(proofs)} proof payloads/header only, {len(audits)} audit/archive bytes, {len(leans)} Lean, {len(verifs)} non-guard AST+true guards, {len(newedges)} graph edges')

# Independent replay of full published TeX using exact renderer input and pinned Pandoc.
sys.dont_write_bytecode=True
p=D/'neumann_integrate_native_followup_1778_1781_a359_base.py';sp=importlib.util.spec_from_file_location('renderer_old',p);oldmod=importlib.util.module_from_spec(sp);sp.loader.exec_module(oldmod)
p=D/'neumann_integrate_fixed_physical_1809_1814.py';assert sha(p.read_bytes())=='122668757388fe98220d7af41c429bd022150443f6f13b306dca5153784aca38';sp=importlib.util.spec_from_file_location('renderer_new',p);newmod=importlib.util.module_from_spec(sp);sp.loader.exec_module(newmod)
tex='manuscript/unified_sections/fixed_map_frontier.tex';prefix=raw(BASE,tex);final=raw(T,tex);assert final.startswith(prefix)
pandoc=str(D/'pandoc_harmonic_literal_wrapper.sh');parts=[]
for row in f['claims']:
 cid=row['id'];p=M+'/'+row['proof'];parts.append(newmod.render_latex(oldmod,raw(T,p).decode(),cid,pandoc))
 for z in row['companions']:p=M+'/'+z['dest'];parts.append(newmod.render_latex(oldmod,raw(T,p).decode(),cid+'-companion-'+Path(z['dest']).stem,pandoc))
assert len(parts)==11 and final==prefix+''.join(parts).encode(),('render replay mismatch',sha(final),sha(prefix+''.join(parts).encode()))
print('PASS full 11 proof TeX renderer replay byte exact, prior fixed-map prefix preserved, appended SHA',sha(final[len(prefix):]))
# Independent formula-body preservation check beyond renderer determinism.
suffix=final[len(prefix):].decode();norm=lambda a:re.sub(r'\s+','',a);snorm=norm(suffix);pattern=re.compile(r'\\\[(.*?)\\\]|\\\((.*?)\\\)|\$\$(.*?)\$\$|\$([^$\n]+?)\$',re.S);formula_count=0
for path in proofs:
 for match in pattern.finditer(raw(T,path).decode()):
  body=next(x for x in match.groups() if x is not None);assert norm(body) in snorm,(path,body);formula_count+=1
assert formula_count==376 and suffix.count(r'\emph{')==6
assert all(z in suffix for z in [r'S_{a,b}=U_N^{a_1}\otimes U_N^{a_2}\otimes\overline{U_N^{b_1}}\otimes\overline{U_N^{b_2}}',r'J*U(I\ensuremath{-}P)VJ',r'\widetilde U',r'\widehat Y'])
print('PASS all 376 explicitly delimited math bodies occur intact modulo whitespace in appended TeX; six prose emphasis and critical adjoint/endpoint/hat forms retained')
# Validate 126 strict-compilation source hashes on final immutable tree.
if len(sys.argv)>2:
 BM=Path(sys.argv[2]);bm=json.loads(BM.read_bytes());assert bm['status']=='PASS' and bm['sources_unchanged'] and not bm['forbidden_warnings'] and bm['page_count']>0 and len(bm['source_sha256'])==126
 for p,h in bm['source_sha256'].items():assert p in tp and sha(raw(T,p))==h,(p,h,sha(raw(T,p)))
 print('PASS all 126 strict typeset source input hashes exact final immutable tree; pages',bm['page_count'],'PDF',bm['pdf_sha256'],'forbidden warnings',len(bm['forbidden_warnings']))
else:print('STRICT final build-manifest crosscheck deferred until final source receipt exists')
print('FINAL STRUCTURAL PASS',T,'base',BASE,'no science/repo writes; no independent rerun of already logged heavy finite gates')
