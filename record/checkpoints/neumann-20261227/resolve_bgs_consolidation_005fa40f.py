#!/usr/bin/env python3
"""Local-only, exact latest-main 005fa reconciliation with previously canonical research 2d55.
All resolutions are mechanical. Never invokes a remote write, branch merge, commit,
or PDF publication. Later main states require fresh virtual conflict audit.
"""
import collections,copy,hashlib,json,os,re,subprocess
from pathlib import Path
BASE='a359fdf6e9a882bb3f2b9891f8c438ad1ff5874d'
MAIN='005fa40f5ebc7ec3033e705c25494719235fa1fb'
INTERMEDIATE='6b0447afa38c3be0148f72fdd676a2a1858852fc'
RESEARCH='2d55a7a60c0b6f93185ef35712533dda71827972'
VIRTUAL='06b64fb691ff665508b546121367af631bcff4e6'
ROOT=Path('/workspace/scratch/cc682add259f/bgs-consolidation-005fa40f')
D=Path('/workspace/shared/bgs-neumann-drafts')
CONFLICTS={'RESULTS.md','formalization/Bgs.lean','formalization/README.md','literature/metadata_audit.json','manuscript/BGS_unified.pdf','manuscript/README.md','manuscript/current_snapshot.json','record/claim_verification_inventory.json','record/manuscript_coverage.json','record/scientific_dependency_graph.md'}
assert ROOT.is_dir();os.chdir(ROOT)
def git(*args):return subprocess.check_output(['git',*args])
def read(ref,p):return git('show',ref+':'+p)
def load(ref,p):return json.loads(read(ref,p))
def file(p):return json.loads(Path(p).read_text())
def dump(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def index(rows):d={x['id']:x for x in rows};assert len(d)==len(rows);return d
assert git('rev-parse','HEAD').decode().strip()==MAIN
assert git('write-tree').decode().strip()==VIRTUAL
assert not git('diff','--name-only').strip() and not git('ls-files','--others','--exclude-standard').strip()
log=(D/'merge-005fa40f-2d55-virtual.txt').read_text();assert log.splitlines()[0]==VIRTUAL
conf=set(re.findall(r'^CONFLICT \(content\): Merge conflict in (.+)$',log,re.M));assert conf==CONFLICTS
for p in conf-{'manuscript/BGS_unified.pdf'}:assert b'<<<<<<< ' in Path(p).read_bytes(),p
p='record/claims.json';B,M,R,P=map(index,[load(q,p)['claims']for q in (BASE,MAIN,RESEARCH,INTERMEDIATE)]);F=index(file(p)['claims'])
added=set(R)-set(B);assert len(M)==1589 and len(added)==106 and added.isdisjoint(M)
assert all(R[k]==v for k,v in B.items()) and F=={**R,**M}
changed=[k for k in M if M[k]!=B[k]];changed2=[k for k in M if M[k]!=P[k]]
assert len(changed)==198 and len(changed2)==135 and all(M[k]['state']==B[k]['state']for k in changed)
assert sum(M[k]['dependencies']!=P[k]['dependencies'] for k in P)==6
assert all(F[f'BGS-TRACE-{k}']['state']=='verification-pending'for k in (639,641,658))
for p in ('ERRATA.md','record/errata.json','record/retractions.md','record/wave2_promoted_claim_review_amendments.json'):
 assert Path(p).read_bytes()==read(MAIN,p),p
assert len(file('record/errata.json')['entries'])==113
assert set(index(load(INTERMEDIATE,'record/errata.json')['entries'])) <= set(index(file('record/errata.json')['entries']))
# Main source contracts are unchanged; research's prior explicit union preserved exactly.
for p in ('literature/external_dependencies.json','record/external_epoch_amendments.json'):
 assert read(MAIN,p)==read(BASE,p),p
 assert Path(p).read_bytes()==read(RESEARCH,p),p
assert len(file('literature/external_dependencies.json')['dependencies'])==126
# The epoch ledger itself was revised in main. Preserve its exact row union, plus
# research's prior reviewed 39+87 extension and historical amendment arrays.
p='record/claim_integration_epochs.json';em,er,ef=load(MAIN,p),load(RESEARCH,p),file(p)
assert index(ef['after_wave3'])=={**index(er['after_wave3']),**index(em['after_wave3'])}
assert len(em['after_wave3'])==1486 and len(ef['after_wave3'])==1592
for k,v in ef.items():
 if k!='after_wave3':assert v==er[k],k
assert len(ef['external_dependency_extension']['added_ids'])==87
# Verify exact scientific graph and no pending-claim dependencies.
G=file('record/scientific_dependencies.json');edges={(d,i,'scientific-prerequisite')for i,v in F.items()for d in v['dependencies']}
assert set(G['nodes'])==set(F) and {(e['from'],e['to'],e['type'])for e in G['edges']}==edges and len(G['edges'])==len(edges)
assert not any(d in ('BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658') for d,i,t in edges)
# Existing README/import additions proven append-only on latest main, and conflict
# marker consists only of those suffixes. Retain all original research bytes.
lean={}
for p in ('formalization/Bgs.lean','formalization/README.md'):
 b,m,r=map(lambda q:read(q,p),(BASE,MAIN,RESEARCH));assert m.startswith(b);suffix=m[len(b):];assert suffix.strip()
 s=Path(p).read_bytes();assert s.count(b'<<<<<<< ')==1 and s.count(b'>>>>>>> ')==1
 assert all(x in s for x in (b'LegacyDifferenceCover',b'LegacyAuditRareClockArithmetic'))
 assert suffix not in r;lean[p]=r+suffix
assert len(set(re.findall(rb'^import Bgs\.(\w+)$',lean['formalization/Bgs.lean'],re.M)))==len(re.findall(rb'^import Bgs\.(\w+)$',lean['formalization/Bgs.lean'],re.M))
# Verify source cache pointers, exact closure, non-graph source fields.
no={'direct_claim_dependencies','transitive_claim_dependencies'}
def getcache(ref,rows):
 ptr=load(ref,'literature/metadata_audit.json');data=read(ref,ptr['cache']);assert hashlib.sha256(data).hexdigest()==read(ref,ptr['digest']).decode().split()[0]
 cache=json.loads(data);cs=index(cache['records']);out=collections.defaultdict(set)
 for i,v in rows.items():
  for d in v['dependencies']:out[d].add(i)
 for i,z in cs.items():
  d={k for k,v in rows.items()if i in v['external_dependencies']};s=set(d);q=collections.deque(d)
  while q:
   x=q.popleft()
   for y in out[x]-s:s.add(y);q.append(y)
  assert set(z['direct_claim_dependencies'])==d and set(z['transitive_claim_dependencies'])==s-d,i
 return ptr,cache,cs
pb,bc,bcs=getcache(BASE,B);pm,mc,mcs=getcache(MAIN,M);pr,rc,rcs=getcache(RESEARCH,R)
assert set(mcs)==set(bcs) and len(mcs)==117 and len(rcs)==126
assert set(mcs)<=set(rcs)
# Independently verify latest historical source review never changed a source
# observation, application mapping, identity, or other non-graph field.
for i in mcs:
 assert {k:v for k,v in mcs[i].items()if k not in no}=={k:v for k,v in bcs[i].items()if k not in no},i
# All prior research-reviewed identities and additional uses remain exact.
active=index(file('literature/external_dependencies.json')['dependencies']);assert set(active)==set(rcs)
out=collections.defaultdict(set)
for i,v in F.items():
 for d in v['dependencies']:out[d].add(i)
fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses')
cache=copy.deepcopy(rc);cache['records']=[];delta=[];count=collections.Counter();report=Path('record/audits/metadata_cache_refresh_20261227_local_refresh_005fa40f_2d55a7a6/report.md');cachepath=Path('evidence/source_metadata/registry_metadata_20261227_local_refresh_005fa40f_2d55a7a6.json');digestpath=cachepath.with_suffix('.sha256')
for i in sorted(active):
 rec=copy.deepcopy(rcs[i]);assert all(active[i].get(k)==rec['accepted_registry_fields'].get(k)for k in fields),i
 d={k for k,v in F.items()if i in v['external_dependencies']};s=set(d);q=collections.deque(d)
 while q:
  x=q.popleft()
  for y in out[x]-s:s.add(y);q.append(y)
 t=s-d;changes={}
 for side,prior in [('main',mcs.get(i)),('research',rcs[i])]:
  if prior is None:changes[side]={'identity_added':True,'direct_adds':sorted(d),'transitive_adds':sorted(t)};count[side]+=1;continue
  od=set(prior['direct_claim_dependencies']);ot=set(prior['transitive_claim_dependencies']);dd={'direct_adds':sorted(d-od),'direct_removals':sorted(od-d),'transitive_adds':sorted(t-ot),'transitive_removals':sorted(ot-t)}
  assert not dd['direct_removals'] and not dd['transitive_removals'],(i,dd)
  if side=='main':assert set(dd['direct_adds']+dd['transitive_adds'])<=added,(i,dd)
  if side=='research':assert not dd['direct_adds'] and not set(dd['transitive_adds'])&added,(i,dd)
  if any(dd.values()):changes[side]=dd;count[side]+=1
 if changes:delta.append({'id':i,'changes':changes})
 rec['direct_claim_dependencies']=sorted(d);rec['transitive_claim_dependencies']=sorted(t);cache['records'].append(rec)
assert count=={'main':60,'research':11},count
cache['previous_review']=pr['review'];cache['current_review']=str(report);cache['checked_on']='2026-12-27';cache['scope']='LOCAL-ONLY explicit reviewed latest-main and research source union; existing observations and applicability boundaries unchanged; exact graph impact only, independent combined review required.'
pointer=copy.deepcopy(pm);pointer.update(cache=str(cachepath),digest=str(digestpath),review=str(report))
# Exact main+research claim verification inventory rows, repair only source blob/date.
p='record/claim_verification_inventory.json';im,ir=load(MAIN,p),load(RESEARCH,p);I,J=index(im['claims']),index(ir['claims'])
assert set(I)==set(M) and set(J)==set(R)
inv=copy.deepcopy(im);inv['claims']=[copy.deepcopy(I[k]if k in I else J[k])for k in F]
raw=Path('record/claims.json').read_bytes();inv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();inv['last_reconciled']=max(im['last_reconciled'],ir['last_reconciled'])
# All checks before local writes. Preserve latest main published PDF+receipt
# historical; independently checked research prior exact publication receipt.
for p in ('manuscript/BGS_unified.pdf','manuscript/current_snapshot.json','manuscript/README.md'):Path(p).write_bytes(read(MAIN,p))
assert hashlib.sha256(Path('manuscript/BGS_unified.pdf').read_bytes()).hexdigest()==file('manuscript/current_snapshot.json')['pdf_sha256']
receipt=Path('evidence/research/final_consolidation_20261227_predecessor_review/reconciliation-005fa40f');assert not receipt.exists();receipt.mkdir(parents=True)
oldreceipt=read(RESEARCH,'manuscript/current_snapshot.json');(receipt/'prior-canonical-2d55a7a6-receipt.json').write_bytes(oldreceipt);oldmeta=json.loads(oldreceipt)
assert hashlib.sha256(read(RESEARCH,'manuscript/BGS_unified.pdf')).hexdigest()==oldmeta['pdf_sha256']
report.parent.mkdir(parents=True,exist_ok=True)
lines=['# Explicit latest-main reviewed-source graph refresh (local-only candidate)','',f'Exact actual main {MAIN}, canonical research {RESEARCH}, base {BASE}. Immutable prior caches {pm["cache"]} and {pr["cache"]}.','', 'Mechanical graph recomputation only; all 117 prior main identities match the base non-graph fields exactly. All 126 previously reviewed research records preserve every source observation and application boundary, including the reviewed sealed Roy/Sosh additions. No additional applicability or bibliographic certification. Exact 60 main-side and 11 research-side changes, exclusively additions; no withdrawals or removals.','', '## Exact external graph delta']
for x in delta:lines.append('- '+json.dumps(x,ensure_ascii=False,sort_keys=True))
report.write_text('\n'.join(lines)+'\n');dump(cachepath,cache);digestpath.write_text(hashlib.sha256(cachepath.read_bytes()).hexdigest()+'  '+cachepath.name+'\n');dump('literature/metadata_audit.json',pointer);dump('record/claim_verification_inventory.json',inv)
for p,s in lean.items():Path(p).write_bytes(s)
for script in ('render_bibliography.py','render_claim_registry.py','render_errata.py','render_research_views.py','render_status.py','render_results.py','render_manuscript_scope.py','render_appendix_a.py'):subprocess.run(['python3',str(Path('computations/maintenance')/script)],check=True)
for p in conf-{'manuscript/BGS_unified.pdf'}:assert not any(x.startswith('<<<<<<< ')for x in Path(p).read_text().splitlines()),p
for p in ('ERRATA.md','record/errata.json','manuscript/BGS_unified.pdf','manuscript/current_snapshot.json'):assert Path(p).read_bytes()==read(MAIN,p),p
assert 'historical snapshot until rebuilt' in Path('manuscript/README.md').read_text()
source_delta=[p for p,h in oldmeta['source_sha256'].items()if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h];assert source_delta
(receipt/'README.md').write_text('# Latest actual main historical audit reconciliation, 27 December 2026\n\n'+f'Exact latest actual main {MAIN}; earlier research canonical commit {RESEARCH}; common base {BASE}; virtual tree {VIRTUAL}.\n\n'+ 'All 1589 latest-main claim/inventory rows, including 198 historical revisions since base; all 106 independent research additions and their exact attachments preserved. Latest 113 ERRATA entries, two new main Lean modules and original documentation, actual epoch ledger revisions, reviewed source identities and existing 39+87 extension remain intact. Ten virtual conflicts mechanically resolved. Metadata recomputed from exact combined scientific graph, 60 main-side and 11 research-side changes; no new bibliographic or application grade.\n\n'+ 'Latest main checked-in PDF and receipt retained as historical because TeX inputs changed. Independently published previous research canonical PDF preserved by exact immutable source parent link and original receipt rather than duplicate binary.\n\n'+f'- Prior research PDF: https://github.com/ChurilovMaksim/BGS/blob/{RESEARCH}/manuscript/BGS_unified.pdf\n- SHA256 {oldmeta["pdf_sha256"]}; {oldmeta["page_count"]} pages. [Exact original receipt](prior-canonical-2d55a7a6-receipt.json), receipt SHA256 {hashlib.sha256(oldreceipt).hexdigest()}.\n- Changed TeX inputs versus that publication: {", ".join(source_delta)}. Normal exact-head canonical rebuild is still mandatory.\n\nThis mechanical receipt does not constitute fresh independent mathematical review or actual-head remote CI.\n')
git('add','-u');git('add','--',str(receipt),str(report),str(cachepath),str(digestpath));assert not git('diff','--name-only').strip() and not git('ls-files','--others','--exclude-standard').strip();TREE=git('write-tree').decode().strip()
def tree(r):return {z.split(b'\t')[1].decode():tuple(z.split(b'\t')[0].decode().split()[::2])for z in git('ls-tree','-rz',r).split(b'\0')if z}
TM,TR,TF=map(tree,(MAIN,RESEARCH,TREE));assert set(TM)<=set(TF) and set(TR)<=set(TF)
for parent in (TM,TR):assert all(TF[p]==v for p,v in parent.items()if p.startswith(('evidence/','archive/evidence/')))
paths=set()
for i in added:
 c=R[i]
 for fld in ('source','evidence','proof_dependencies','verifiers','formalization'):
  vals=c.get(fld,[]);vals=[vals]if isinstance(vals,str)else vals
  for v in vals:
   p=v.split('#')[0]
   if p in TR:paths.add(p)
   else:paths.update(x for x in TR if x.startswith(p.rstrip('/')+'/'))
assert all(TF[p]==TR[p]for p in paths),[p for p in paths if TF[p]!=TR[p]]
# Every newly changed main path preserved except explicit merge infrastructure
# and generated status views; point this exact audit delta to peer reviewers.
TP=tree(INTERMEDIATE);main_changed={p for p in TM if TM[p]!=TP.get(p)};main_not_exact=sorted(p for p in main_changed if TF[p]!=TM[p]);allowed={'RESULTS.md','STATUS.md','formalization/Bgs.lean','formalization/README.md','literature/metadata_audit.json','manuscript/README.md','manuscript/appendix_c_scope_concordance.tex','record/claim_integration_epochs.json','record/claim_ledger.md','record/claim_registry.md','record/claim_verification_inventory.json','record/claims.json','record/manuscript_coverage.json','record/scientific_dependencies.json','record/scientific_dependency_graph.md'};assert set(main_not_exact)<=allowed,main_not_exact
ans=dict(local_only=True,main=MAIN,research=RESEARCH,base=BASE,virtual_tree=VIRTUAL,resolved_tree=TREE,conflicts_resolved=sorted(conf),claim_count=len(F),main_claims_preserved=len(M),main_changed_from_old_base=len(changed),main_changed_from_intermediate=len(changed2),exact_status_transitions={},research_claims_added=len(added),added_ids=sorted(added),errata_count=113,external_identities=126,epoch_partition=[39,87],scientific_edges=len(edges),metadata_graph_changes=delta,metadata_changes_by_side=count,metadata_graph_review=str(report),research_attachments_preserved=len(paths),parent_evidence_preserved=True,main_changed_paths=len(main_changed),main_changed_paths_not_exact_because_combined=main_not_exact,prior_research_canonical_receipt=str(receipt/'prior-canonical-2d55a7a6-receipt.json'),main_pdf_and_receipt_historical=True,old_research_PDF_sha=oldmeta['pdf_sha256'],old_research_TeX_input_changes=source_delta,mandatory_exact_head_CI_run=False,pdf_published=False)
for side,ref in [('relative_main',MAIN),('relative_research',RESEARCH)]:ans[side]={'shortstat':git('diff','--shortstat',ref,TREE).decode().strip(),'paths':git('diff','--name-status',ref,TREE).decode().splitlines()}
(D/'consolidation-005fa40f-2d55-manifest.json').write_text(json.dumps(ans,ensure_ascii=False,indent=2)+'\n')
print('LOCAL exact refreshed tree',TREE,'claims',len(F),'graph edges',len(edges),'metadata changes',count,'research attachments',len(paths),'manuscript source changes:',source_delta)
