#!/usr/bin/env python3
"""Independent exact immutable-tree audit; no worktree writes. Prior rows,
external identity/closure, frozen proof/archive bytes, AST guards and full
manuscript render; rerun finite verifiers and scoped Lean from exact bytes."""
if not __debug__: raise RuntimeError('Assertions required')
import ast,hashlib,importlib.util,json,os,subprocess,collections,sys
from pathlib import Path
D=Path('/workspace/shared/bgs-neumann-drafts');W=Path('/workspace/scratch/cc682add259f/bgs-followup-1790-1799')
BASE='8225ba9ffd8fbde181e066c29ede45aa940192b8';PRE='97673684021e295b347ad27d31840bb358e3e221';T='69267514da0fac331be8f678e383ff3c0d4c8810';E='evidence/research/neumann_native_radial_arithmetic_followup_20261227';M='mathematics/fixed-map';IDS={f'BGS-TRACE-{k}' for k in range(1790,1800)}
def git(*args):return subprocess.check_output(['git','-C',str(W),*args])
def raw(t,p):return git('show',t+':'+p)
def load(t,p):return json.loads(raw(t,p))
def sha(x):return hashlib.sha256(x).hexdigest()
def index(rows,key='id'):return {x[key]:x for x in rows}
def paths(t):return {x for x in git('ls-tree','-r','--name-only','-z',t).decode().split('\0') if x}
FRO=D/'native-radial-arithmetic-1790-1799-frozen-inputs.json';f=json.loads(FRO.read_bytes());assert sha(FRO.read_bytes())=='fd2b39497a124dd3677b1eece574452c5461518618270da5317400263b3d3b51'
assert f['freeze_approved'] and f['base_commit']==BASE and git('rev-parse',BASE+'^{tree}').decode().strip()==f['base_tree']=='e9ef2cbb7753c296bab25365c4ae7158ec9883f6'
assert git('cat-file','-t',T).strip()==b'tree';bp,tp=map(paths,(BASE,T));assert bp<=tp and len(bp)==21926
bclaims,nclaims=[index(load(t,'record/claims.json')['claims']) for t in (BASE,T)];assert len(bclaims)==1707 and len(nclaims)==1717 and set(nclaims)-set(bclaims)==IDS and all(nclaims[k]==v for k,v in bclaims.items())
for cid in ('BGS-TRACE-005','BGS-BGS-001'):assert bclaims[cid]==nclaims[cid]
bi,ni=[load(t,'record/claim_verification_inventory.json') for t in (BASE,T)];bir,nir=[index(x['claims']) for x in (bi,ni)];assert set(nir)-set(bir)==IDS and all(nir[k]==v for k,v in bir.items());assert ni['source_blob_sha']==git('rev-parse',T+':record/claims.json').decode().strip()
for cid in IDS:
 v=nclaims[cid];i=nir[cid];assert v['state']=='proved' and 'SCOPED' in v['ledger_status']
 for fld in ('title','state','ledger_status','boundary','evidence','verifiers','formalization'):assert v[fld]==i[fld]
 assert i['receipt_counts']=={x:len(v[x]) for x in ('evidence','verifiers','formalization')} and i['spof']=='unformalized_analytic_chain' and not i['unevidenced']
 for fld in ('source','evidence','verifiers','formalization','manuscript'):
  pp=v[fld] if isinstance(v[fld],list) else [v[fld]];assert all(p in tp for p in pp),(cid,fld)
print('PASS 1707 old registry and inventory rows exact, 10 new scoped, 21926 prior paths retained, target open rows unchanged')

bc,nc=[load(t,'record/manuscript_coverage.json') for t in (BASE,T)];bcr,ncr=[index(x['claims']) for x in (bc,nc)];assert set(ncr)-set(bcr)==IDS;covdelta={}
for key,v in bcr.items():
 q=ncr[key];changes={k for k in set(v)|set(q) if v.get(k)!=q.get(k)}
 if changes:
  assert changes=={'prose_locators'} and all(z in q['prose_locators'] for z in v['prose_locators']);covdelta[key]=[z for z in q['prose_locators'] if z not in v['prose_locators']]
assert set(covdelta)=={'BGS-FM-005'} and nc['registry_sha256']==sha(raw(T,'record/claims.json'))
for cid in IDS:assert ncr[cid]['source']==nclaims[cid]['source'] and ncr[cid]['registered_boundary']==nclaims[cid]['boundary'] and ncr[cid]['prose_locators']
print('PASS coverage prior locators retained; only BGS-FM-005 new citations',covdelta)

# Exact source-leaf admission plus specific existing source direct applications.
A=json.loads((D/'schensted-1796-external-admission.json').read_text());aid='EXT-SCHENSTED-1961-LDS';pid='EXT-POPESCU-2023'
be,ne=[load(t,'literature/external_dependencies.json') for t in (BASE,T)];ber,ner=[index(v['dependencies']) for v in (be,ne)];assert len(ber)==126 and len(ner)==127 and set(ner)-set(ber)=={aid};assert all(ner[k]==v for k,v in ber.items());assert ner[aid]==A['row']
assert raw(T,A['source_attribution_path'])==(D/A['source_attribution_file']).read_bytes()
assert A['bibtex'] in raw(T,'literature/references.bib').decode() and A['tex_bibitem'] in raw(T,'manuscript/unified_bibliography.tex').decode() and A['bibliography_md'] in raw(T,'literature/bibliography.md').decode()
for p in ('ERRATA.md','manuscript/current_snapshot.json','manuscript/BGS_unified.pdf'):assert raw(BASE,p)==raw(T,p)
b_ep,n_ep=[load(t,'record/claim_integration_epochs.json') for t in (BASE,T)];br,nr=[index(x['after_wave3']) for x in (b_ep,n_ep)];assert set(nr)-set(br)==IDS and all(nr[k]==v for k,v in br.items());assert all(b_ep[k]==n_ep[k] for k in b_ep if k not in ('after_wave3','external_dependency_extension'))
x,y=[v['external_dependency_extension'] for v in (b_ep,n_ep)];assert y['added_ids']==x['added_ids']+[aid] and y['scope']==x['scope']+' '+A['epoch_scope_append'] and y['source_reviews']==x['source_reviews']+[A['source_attribution_path'],'record/audits/metadata_cache_refresh_20261227_trace1799/report.md',E+'/'+A['independent_review']]
for cid in IDS:assert sha(json.dumps(nclaims[cid],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()) in nr[cid]['disposition']
for p,old,new in [('computations/verification/wave2_integration_audit.py',"'EXT-NISSIM-2026-WEINGARTEN'}","'EXT-NISSIM-2026-WEINGARTEN',\n             'EXT-SCHENSTED-1961-LDS'}"),('computations/maintenance/tests/test_external_epoch_preservation.py','(39,87)','(39,88)')]:assert raw(T,p).decode()==raw(BASE,p).decode().replace(old,new)
oldptr,newptr=[load(t,'literature/metadata_audit.json') for t in (BASE,T)];oldcache,newcache=[load(t,p['cache']) for t,p in [(BASE,oldptr),(T,newptr)]];oldr,newr=[index(v['records']) for v in (oldcache,newcache)];assert len(oldr)==126 and len(newr)==127 and set(newr)-set(oldr)=={aid}
rev=collections.defaultdict(set)
for cid,row in nclaims.items():
 for dep in row.get('dependencies',[]):rev[dep].add(cid)
fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses');deltas={}
for key,new in newr.items():
 old=oldr.get(key,A['record']);diff={k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
 assert diff<={'transitive_claim_dependencies','direct_claim_dependencies','application_review'}
 if key not in (pid,aid):assert diff<={'transitive_claim_dependencies'}
 if key==pid:assert new['application_review']==old['application_review']+' 2026-12-27 scoped following applications (no historical contract change): '+f['direct_application_reviews'][pid]
 if key==aid:assert 'application_review' not in diff
 for k in fields:assert new['accepted_registry_fields'].get(k)==ner[key].get(k)
 direct={cid for cid,row in nclaims.items() if key in row.get('external_dependencies',[])};todo=list(direct);seen=set(direct)
 while todo:
  for z in rev[todo.pop()]:
   if z not in seen:seen.add(z);todo.append(z)
 assert direct==set(new['direct_claim_dependencies']) and seen-direct==set(new['transitive_claim_dependencies'])
 od=set(old['direct_claim_dependencies']) if key!=aid else set();ot=set(old['transitive_claim_dependencies'])
 expected={pid:{'BGS-TRACE-1792','BGS-TRACE-1793','BGS-TRACE-1794'},aid:{'BGS-TRACE-1796'}}.get(key,set());assert direct-od==expected and od<=direct and ot<=seen-direct and (seen-direct)-ot<=IDS
 if direct!=od or seen-direct!=ot:deltas[key]=(sorted(direct-od),sorted((seen-direct)-ot))
assert len(deltas)==40 and raw(T,newptr['digest']).decode().split()[0]==sha(raw(T,newptr['cache']))
for cid in IDS:
 todo=list(nclaims[cid]['dependencies']);seen=set()
 while todo:
  z=todo.pop()
  if z not in seen:seen.add(z);todo.extend(nclaims[z]['dependencies'])
 assert not seen&{'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'}
print('PASS 126 external rows exact, exact approved Schensted new row/cache/epoch/bib, only 3 scoped Popescu direct and one Schensted direct; independently recomputed 40 attachment deltas; exact allowlist/39-88 only')

bg,ng=[load(t,'record/scientific_dependencies.json') for t in (BASE,T)];assert set(bg['nodes'])<=set(ng['nodes']) and set(ng['nodes'])-set(bg['nodes'])==IDS;edges=lambda v:{(x['from'],x['to'],x['type']) for x in v['edges']};assert edges(bg)<=edges(ng) and len(edges(ng)-edges(bg))==34 and bg['terminal_open_claims']==ng['terminal_open_claims'];bt,nt=[load(t,'record/mathematics_topics.json')['topics'] for t in (BASE,T)];assert all(set(bt[k])<=set(nt[k]) for k in bt)

# Exact raw payload and non-guard AST equality.
for src,h in f['sha256'].items():assert sha((D/src).read_bytes())==h
for src,h in f['source_fragment_sha256'].items():assert sha((D/src).read_bytes())==h
proofs={};audits={};leans={};verifs={}
for row in f['claims']:
 cid=row['id'];items=[(row.get('source_file',row['proof']),row['proof'],None)]+[(x['file'],x['dest'],x['scope']) for x in row['companions']]
 for src,dest,scope in items:
  p=M+'/'+dest;blob=raw(T,p);ls=blob.decode().splitlines(keepends=True);assert ls[1]=='\n' and ls[2].startswith('**Registry:** BGS-TRACE-'+cid+'.' if scope is None else '**Companion to BGS-TRACE-'+cid+'.** '+scope);assert (ls[0]+''.join(ls[3:])).rstrip()+'\n'==(D/src).read_text().rstrip()+'\n';proofs[p]=sha(blob)
 for src in row['evidence']:
  p=E+'/'+src;assert raw(T,p)==(D/src).read_bytes();audits[p]=sha(raw(T,p))
 for z in row['lean']:
  src=z+'.lean';p='formalization/Bgs/'+src;assert raw(T,p)==(D/src).read_bytes();leans[p]=sha(raw(T,p))
 for vr in row['verifiers']:
  p='computations/verification/'+vr['dest'];src=vr['file'];old=(D/src).read_text();new=raw(T,p).decode()
  def normalized_ast(s):
   t=ast.parse(s);t.body=[z for z in t.body if not (isinstance(z,ast.If) and ast.unparse(z.test)=='not __debug__')];return ast.dump(t,include_attributes=False)
  assert normalized_ast(old)==normalized_ast(new),(p,'non-guard AST differs');tree=ast.parse(new);guards=[(i,x) for i,x in enumerate(tree.body) if isinstance(x,ast.If) and ast.unparse(x.test)=='not __debug__'];assert len(guards)==1 and len(guards[0][1].body)==1 and isinstance(guards[0][1].body[0],ast.Raise) and not guards[0][1].orelse;assert all(isinstance(z,ast.Expr) and isinstance(z.value,ast.Constant) and isinstance(z.value.value,str) or isinstance(z,ast.ImportFrom) and z.module=='__future__' for z in tree.body[:guards[0][0]]);verifs[p]=sha(new.encode())
for src,dest in f['archival_evidence'].items():p=E+'/'+dest;assert raw(T,p)==(D/src).read_bytes();audits[p]=sha(raw(T,p))
assert len(proofs)==14 and len(leans)==10 and len(verifs)==16;assert set(nt['fixed-map'])-set(bt['fixed-map'])==set(proofs)
print(f'PASS all 68 frozen hashes +3 fragments; {len(proofs)} proof payloads/header only, {len(audits)} audit/archive bytes, {len(leans)} Lean, {len(verifs)} non-guard AST+true guards; 34 new edges,14 topical notes')

# Full actual manuscript replay before accepted typography, preserve old prefix.
sys.dont_write_bytecode=True
p=D/'neumann_integrate_native_followup_1778_1781_a359_base.py';spec=importlib.util.spec_from_file_location('renderer_old',p);oldmod=importlib.util.module_from_spec(spec);spec.loader.exec_module(oldmod)
p=D/'neumann_integrate_native_radial_arithmetic_followup.py';spec=importlib.util.spec_from_file_location('renderer_new',p);newmod=importlib.util.module_from_spec(spec);spec.loader.exec_module(newmod)
tex='manuscript/unified_sections/fixed_map_frontier.tex';prefix=raw(BASE,tex);provisional=raw(PRE,tex);final=raw(T,tex);assert provisional.startswith(prefix) and final.startswith(prefix)
pandoc=str(D/'pandoc_harmonic_literal_wrapper.sh');parts=[]
for row in f['claims']:
 cid=row['id'];p=M+'/'+row['proof'];parts.append(newmod.render_latex(oldmod,raw(T,p).decode(),cid,pandoc))
 for z in row['companions']:p=M+'/'+z['dest'];parts.append(newmod.render_latex(oldmod,raw(T,p).decode(),cid+'-companion-'+Path(z['dest']).stem,pandoc))
assert provisional==prefix+''.join(parts).encode() and len(parts)==14
assert git('diff','--name-only',PRE,T).decode().splitlines()==['manuscript/appendix_a_claim_index.tex',tex,'record/manuscript_coverage.json']
layout=(D/'native-radial-arithmetic-1790-1799-layout-v4.diff').read_bytes();assert git('diff',PRE,T,'--',tex)==layout
print('PASS all 14 full proof renders byte exact in provisional; prior prefix retained in final, exact layout-v4 diff',sha(layout))

# Finite local reruns: immutable Python bytes, exact pre-import optimized failure.
env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
for p in verifs:
 s=raw(T,p).decode()
 for opt in ('-O','-OO'):
  z=subprocess.run(['python3',opt,'-c',s],env=env,capture_output=True,text=True);assert z.returncode!=0 and 'requires assertions' in z.stderr,(p,opt,z.stderr)
 z=subprocess.run(['python3','-c',s],env=env,capture_output=True,text=True,timeout=180);assert z.returncode==0,(p,z.stdout,z.stderr);print('VERIFY PASS',p,z.stdout.strip().splitlines()[-1])
for p in leans:
 assert (W/p).read_bytes()==raw(T,p)
 z=subprocess.run(['/workspace/shared/bgs-neumann-toolchain/lean-4.33.1-linux/bin/lean',str(W/p)],env=env,capture_output=True,text=True,timeout=90);assert z.returncode==0 and 'sorryAx' not in z.stdout+z.stderr,(p,z.stdout,z.stderr);print('LEAN PASS',p)
print('FINAL PASS immutable exact tree',T)
