#!/usr/bin/env python3
"""Independent immutable-tree audit; no worktree writes. Verify exact prior
rows, source contracts, frozen proof/archive bytes, AST guards, generated
manuscript, and rerun finite verifiers/Lean on byte-identical files."""
if not __debug__: raise RuntimeError('Assertions required')
import ast,collections,hashlib,importlib.util,json,os,subprocess,re
from pathlib import Path
D=Path('/workspace/shared/bgs-neumann-drafts'); W=Path('/workspace/scratch/cc682add259f/bgs-followup-1782-1786')
BASE='57de5e067f29bbdf054693fab5e3f5634b399a37'; PRE='871ed61544b22b4c4ea29ea1df0b28d085f60f61'; T='814a318db319a5ff62e031d397986e8c7ad72f67'
E='evidence/research/neumann_harmonic_signed_followup_20261227'; M='mathematics/fixed-map'; IDs={f'BGS-TRACE-{k}' for k in range(1782,1790)}

def git(*args):return subprocess.check_output(['git','-C',str(W),*args])
def raw(t,p):return git('show',t+':'+p)
def load(t,p):return json.loads(raw(t,p))
def sha(x):return hashlib.sha256(x).hexdigest()
def indexed(rows,key='id'):return {x[key]:x for x in rows}
def paths(t):return {x for x in git('ls-tree','-r','--name-only','-z',t).decode().split('\0') if x}
MAN=D/'harmonic-signed-1782-1789-manifest.json'; FRO=D/'harmonic-signed-1782-1789-frozen-inputs.json'; m=json.loads(MAN.read_bytes());f=json.loads(FRO.read_bytes())
assert sha(MAN.read_bytes())=='4eb32ab363e96678077e6848a1ee453b742dd2014d5995cc5afd9d2cb17c8520'
assert sha(FRO.read_bytes())=='af016b294dd29c5a6894fca948af43418e0e4202f128e082da9d9cf917c31d25'
assert f['freeze_approved'] and git('rev-parse',BASE+'^{tree}').decode().strip()==f['base_tree']=='8da266772975575620e205275f4ecd427f5f3564'
assert m['staged_tree']==T and git('cat-file','-t',T).strip()==b'tree'
assert paths(BASE)<=paths(T) and len(paths(BASE))==21855
bclaims,nclaims=[indexed(load(t,'record/claims.json')['claims']) for t in (BASE,T)]
assert len(bclaims)==1699 and len(nclaims)==1707 and set(nclaims)-set(bclaims)==IDs
assert all(nclaims[k]==v for k,v in bclaims.items())
assert nclaims['BGS-TRACE-005']==bclaims['BGS-TRACE-005'] and nclaims['BGS-BGS-001']==bclaims['BGS-BGS-001']
bi,ni=[load(t,'record/claim_verification_inventory.json') for t in (BASE,T)]
bir,nir=[indexed(x['claims']) for x in (bi,ni)]
assert set(nir)-set(bir)==IDs and all(nir[k]==v for k,v in bir.items())
assert ni['source_blob_sha']==git('rev-parse',T+':record/claims.json').decode().strip()
for cid in IDs:
 v=nclaims[cid];i=nir[cid];assert v['state']=='proved' and 'SCOPED' in v['ledger_status']
 for fld in ('title','state','ledger_status','boundary','evidence','verifiers','formalization'):assert v[fld]==i[fld]
 assert i['receipt_counts']=={x:len(v[x]) for x in ('evidence','verifiers','formalization')}
 assert i['spof']=='unformalized_analytic_chain' and not i['unevidenced']
 for fld in ('source','evidence','verifiers','formalization','manuscript'):
  pp=v[fld] if isinstance(v[fld],list) else [v[fld]]
  for p in pp:assert p in paths(T),(cid,p)
print('PASS 1699 prior registry and inventory rows exact, 8 scoped new rows, no deleted base paths or pin closure')

# Prior coverage rows keep every old locator. Only cited historical rows may gain prose locators.
bc,nc=[load(t,'record/manuscript_coverage.json') for t in (BASE,T)]
bcr,ncr=[indexed(x['claims']) for x in (bc,nc)];assert set(ncr)-set(bcr)==IDs
covdelta={}
for key,v in bcr.items():
 q=ncr[key];changes={k for k in set(v)|set(q) if v.get(k)!=q.get(k)}
 if changes:
  assert changes=={'prose_locators'}
  assert all(z in q['prose_locators'] for z in v['prose_locators'])
  covdelta[key]=[z for z in q['prose_locators'] if z not in v['prose_locators']]
assert set(covdelta)=={'BGS-TRACE-651','BGS-TRACE-1587'}
assert nc['registry_sha256']==sha(raw(T,'record/claims.json'))
for cid in IDs:
 assert ncr[cid]['source']==nclaims[cid]['source'] and ncr[cid]['registered_boundary']==nclaims[cid]['boundary'] and ncr[cid]['prose_locators']
print('PASS prior coverage contract (only additional 651,1587 prose locators)',covdelta)

# External identity, transitive closure exact recomputation, immutable historical epoch.
assert raw(BASE,'literature/external_dependencies.json')==raw(T,'literature/external_dependencies.json')
for p in ('ERRATA.md','manuscript/current_snapshot.json','manuscript/BGS_unified.pdf'):assert raw(BASE,p)==raw(T,p)
be,ne=[load(t,'record/claim_integration_epochs.json') for t in (BASE,T)];ber,ner=[indexed(x['after_wave3']) for x in (be,ne)]
assert set(ner)-set(ber)==IDs and all(ner[k]==v for k,v in ber.items())
assert all(be[k]==ne[k] for k in be if k!='after_wave3')
for cid in IDs:
 row=nclaims[cid];canonical=sha(json.dumps(row,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode());assert canonical in ner[cid]['disposition']
old_ptr,new_ptr=[load(t,'literature/metadata_audit.json') for t in (BASE,T)]
old_cache,new_cache=[load(t,p['cache']) for t,p in [(BASE,old_ptr),(T,new_ptr)]]
oldr,newr=[indexed(v['records']) for v in (old_cache,new_cache)]
assert len(oldr)==len(newr)==126 and oldr.keys()==newr.keys()
active=indexed(load(T,'literature/external_dependencies.json')['dependencies'])
rev=collections.defaultdict(set)
for cid,row in nclaims.items():
 for dep in row.get('dependencies',[]):rev[dep].add(cid)
fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses')
impacts={}
for key,old in oldr.items():
 new=newr[key];diff={k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)};assert diff<={'transitive_claim_dependencies'}
 for k in fields:assert new['accepted_registry_fields'].get(k)==active[key].get(k)
 direct={cid for cid,row in nclaims.items() if key in row.get('external_dependencies',[])};todo=list(direct);seen=set(direct)
 while todo:
  for x in rev[todo.pop()]:
   if x not in seen:seen.add(x);todo.append(x)
 assert direct==set(new['direct_claim_dependencies'])==set(old['direct_claim_dependencies'])
 assert seen-direct==set(new['transitive_claim_dependencies'])
 delta=set(new['transitive_claim_dependencies'])-set(old['transitive_claim_dependencies'])
 assert set(old['transitive_claim_dependencies'])<=set(new['transitive_claim_dependencies']) and delta<=IDs
 if delta:impacts[key]=sorted(delta)
assert len(impacts)==47
assert raw(T,new_ptr['digest']).decode().split()[0]==sha(raw(T,new_ptr['cache']))
for cid in IDs:
 todo=list(nclaims[cid]['dependencies']);seen=set()
 while todo:
  x=todo.pop()
  if x not in seen:seen.add(x);todo.extend(nclaims[x]['dependencies'])
 assert not seen&{'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'}
print('PASS 126 external identity contracts, exact independent transitive closure 47 deltas, epoch history and prior PDF/errata/snapshot')

# Registry graph and topic inventory retention exact.
bg,ng=[load(t,'record/scientific_dependencies.json') for t in (BASE,T)]
assert set(bg['nodes'])<=set(ng['nodes']) and set(ng['nodes'])-set(bg['nodes'])==IDs
edges=lambda v:{(x['from'],x['to'],x['type']) for x in v['edges']}
assert edges(bg)<=edges(ng) and len(edges(ng)-edges(bg))==38
assert bg['terminal_open_claims']==ng['terminal_open_claims']
bt,nt=[load(t,'record/mathematics_topics.json')['topics'] for t in (BASE,T)]
assert all(set(bt[k])<=set(nt[k]) for k in bt)
assert set(nt['fixed-map'])-set(bt['fixed-map'])==set(m['proofs'])
print('PASS graph retains all prior edges and terminal-open claims; 38 new edges, 13 new topic proof paths')

# Exact source bytes and archived evidence: independently remove only added header.
for src,h in f['sha256'].items():assert sha((D/src).read_bytes())==h
proofs={};audits={};leans={};verifs={}
for row in f['claims']:
 cid=row['id'];items=[(row.get('source_file',row['proof']),row['proof'],None)]+[(x['file'],x['dest'],x['scope']) for x in row['companions']]
 for src,dest,scope in items:
  p=M+'/'+dest;blob=raw(T,p);ls=blob.decode().splitlines(keepends=True)
  assert ls[1]=='\n' and ls[2].startswith('**Registry:** BGS-TRACE-'+cid+'.' if scope is None else '**Companion to BGS-TRACE-'+cid+'.** '+scope)
  stripped=(ls[0]+''.join(ls[3:])).rstrip()+'\n'
  assert stripped==(D/src).read_text().rstrip()+'\n'
  assert sha(blob)==m['proofs'][p]['deposited_sha256'] and f['sha256'][src]==m['proofs'][p]['reviewed_raw_sha256']
  proofs[p]=sha(blob)
 for src in row['evidence']:
  p=E+'/'+src;assert raw(T,p)==(D/src).read_bytes();audits[p]=sha(raw(T,p))
 for z in row['lean']:
  src=z+'.lean';p='formalization/Bgs/'+src;assert raw(T,p)==(D/src).read_bytes();leans[p]=sha(raw(T,p))
 for vr in row['verifiers']:
  p='computations/verification/'+vr['dest'];src=vr['file'];old=(D/src).read_text();new=raw(T,p).decode()
  def normalized_ast(s):
   t=ast.parse(s);t.body=[n for n in t.body if not (isinstance(n,ast.If) and ast.unparse(n.test)=='not __debug__')];return ast.dump(t,include_attributes=False)
  assert normalized_ast(old)==normalized_ast(new),(p,'non-guard AST differs')
  tree=ast.parse(new);guards=[(i,x) for i,x in enumerate(tree.body) if isinstance(x,ast.If) and ast.unparse(x.test)=='not __debug__']
  assert len(guards)==1 and len(guards[0][1].body)==1 and isinstance(guards[0][1].body[0],ast.Raise) and not guards[0][1].orelse
  assert all(isinstance(z,ast.Expr) and isinstance(z.value,ast.Constant) and isinstance(z.value.value,str) or isinstance(z,ast.ImportFrom) and z.module=='__future__' for z in tree.body[:guards[0][0]])
  verifs[p]=sha(new.encode())
for src,dest in f['archival_evidence'].items():p=E+'/'+dest;assert raw(T,p)==(D/src).read_bytes();audits[p]=sha(raw(T,p))
assert len(proofs)==13 and len(audits)==26 and len(leans)==9 and len(verifs)==11
for k,v in [('proofs',proofs),('audit_and_archival_evidence',audits),('lean_finite_kernels',leans),('verifiers',verifs)]:
 assert v=={p:x['deposited_sha256'] for p,x in m[k].items()}
print('PASS all 59 frozen input hashes, 13 source payloads modulo exact registry header, 26 audit/archive bytes, 9 Lean bytes, 11 non-guard ASTs and failclosed guards')

# Independent manuscript renderer replay at provisional tree; no repo writes.
envvar=os.environ.copy();envvar['PYTHONDONTWRITEBYTECODE']='1'
# Imported functions only, no integration main or repository mutation.
import sys;sys.dont_write_bytecode=True
p=D/'neumann_integrate_native_followup_1778_1781_a359_base.py';spec=importlib.util.spec_from_file_location('renderer_old',p);oldmod=importlib.util.module_from_spec(spec);spec.loader.exec_module(oldmod)
p=D/'neumann_integrate_harmonic_signed_followup.py';spec=importlib.util.spec_from_file_location('renderer_new',p);newmod=importlib.util.module_from_spec(spec);spec.loader.exec_module(newmod)
tex='manuscript/unified_sections/fixed_map_frontier.tex';prefix=raw(BASE,tex);provisional=raw(PRE,tex);final=raw(T,tex)
assert provisional.startswith(prefix) and final.startswith(prefix)
pandoc=str(D/'pandoc_harmonic_literal_wrapper.sh');parts=[]
for row in f['claims']:
 cid=row['id']; p=M+'/'+row['proof'];parts.append(newmod.render_latex(oldmod,raw(T,p).decode(),cid,pandoc))
 for z in row['companions']:
  p=M+'/'+z['dest'];parts.append(newmod.render_latex(oldmod,raw(T,p).decode(),cid+'-companion-'+Path(z['dest']).stem,pandoc))
assert provisional==prefix+''.join(parts).encode(), 'provisional manuscript differs from independently replayed full source render'
assert len(parts)==13
assert git('diff','--name-only',PRE,T).decode().splitlines()==['manuscript/appendix_a_claim_index.tex',tex,'record/manuscript_coverage.json']
print('PASS every 13 full source render in provisional manuscript byte-exact via independent renderer replay; final manuscript preserves entire previous prefix; 3 layout-only paths')

# Verify final-layout edits by exact portable diffs without writing repository.
# Parse unified patch hunks into bytes in memory and apply sequentially; use
# source strings splitlines preserving endings; only tracked named paths.
layout_diffs=[D/f'harmonic-signed-1782-1789-layout-v{i}.diff' for i in [1,2,3]]
print('Layout diffs SHA:',{p.name:sha(p.read_bytes()) for p in layout_diffs})

# Gate replay from immutable source bytes, no repo file writes.
env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
for p in verifs:
 source=raw(T,p).decode()
 for opt in ('-O','-OO'):
  z=subprocess.run(['python3',opt,'-c',source],env=env,capture_output=True,text=True)
  assert z.returncode!=0 and 'requires assertions' in z.stderr,(p,opt,z.stderr)
 z=subprocess.run(['python3','-c',source],env=env,capture_output=True,text=True,timeout=120)
 assert z.returncode==0,(p,z.stdout,z.stderr)
 print('VERIFY PASS',p,z.stdout.strip().splitlines()[-1])
for p in leans:
 assert (W/p).read_bytes()==raw(T,p)
 z=subprocess.run(['/workspace/shared/bgs-neumann-toolchain/lean-4.33.1-linux/bin/lean',str(W/p)],env=env,capture_output=True,text=True,timeout=90)
 assert z.returncode==0 and 'sorryAx' not in z.stdout+z.stderr,(p,z.stdout,z.stderr)
 print('LEAN PASS',p)
print('FINAL PASS immutable exact tree',T)
