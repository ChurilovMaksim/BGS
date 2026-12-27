#!/usr/bin/env python3
"""Exact local-only three-way refresh for PR543 after merged historical PR537.
No remote writes, no commit, no branch merge. Input explicit virtual tree.
"""
import collections,copy,hashlib,json,os,re,subprocess
from pathlib import Path
BASE='a359fdf6e9a882bb3f2b9891f8c438ad1ff5874d'
MAIN='6b0447afa38c3be0148f72fdd676a2a1858852fc'
RESEARCH='2d55a7a60c0b6f93185ef35712533dda71827972'
VIRTUAL='e0dd2be4f52a70f277d466ada02a56e79660e195'
ROOT=Path('/workspace/scratch/cc682add259f/bgs-consolidation-6b0447af')
D=Path('/workspace/shared/bgs-neumann-drafts')
CONFLICTS={'manuscript/BGS_unified.pdf','manuscript/README.md','manuscript/current_snapshot.json','record/claim_verification_inventory.json','record/manuscript_coverage.json','record/scientific_dependency_graph.md'}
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
log=(D/'merge-6b0447af-2d55-virtual.txt').read_text();assert log.splitlines()[0]==VIRTUAL
conf=set(re.findall(r'^CONFLICT \(content\): Merge conflict in (.+)$',log,re.M));assert conf==CONFLICTS
for p in conf-{'manuscript/BGS_unified.pdf'}:assert b'<<<<<<< ' in Path(p).read_bytes(),p
p='record/claims.json';B,M,R=map(index,[load(q,p)['claims']for q in (BASE,MAIN,RESEARCH)]);F=index(file(p)['claims'])
added=set(R)-set(B);assert len(M)==1589 and len(added)==106 and added.isdisjoint(M)
assert all(R[k]==v for k,v in B.items()) and set(F)==set(M)|added
assert all(F[k]==v for k,v in M.items()) and all(F[k]==R[k]for k in added)
changed=[k for k in M if M[k]!=B[k]];assert len(changed)==63 and all(M[k]['state']==B[k]['state']for k in changed)
assert all(F[f'BGS-TRACE-{k}']['state']=='verification-pending'for k in (639,641,658))
# Main historical audit and all prior protected status notices remain exact.
for p in ('ERRATA.md','record/errata.json','record/retractions.md','record/wave2_promoted_claim_review_amendments.json'):
 assert Path(p).read_bytes()==read(MAIN,p)==read(RESEARCH,p)
assert len(file('record/errata.json')['entries'])==109
# Main has no new source contract/epoch change; research's prior explicit union preserved exactly.
for p in ('literature/external_dependencies.json','record/external_epoch_amendments.json','record/claim_integration_epochs.json','literature/metadata_audit.json','formalization/Bgs.lean','formalization/README.md'):
 assert read(MAIN,p)==read(BASE,p),p
 assert Path(p).read_bytes()==read(RESEARCH,p),p
assert len(file('literature/external_dependencies.json')['dependencies'])==126
assert len(file('record/claim_integration_epochs.json')['external_dependency_extension']['added_ids'])==87
# Independently verify latest-main, research, and combined external closure/cache.
def cache_graph(rows,meta,get):
 data=get(meta['cache']);assert hashlib.sha256(data).hexdigest()==get(meta['digest']).decode().split()[0]
 cache=index(json.loads(data)['records']);out=collections.defaultdict(set)
 for i,v in rows.items():
  for d in v['dependencies']:out[d].add(i)
 direct={};trans={}
 for i,rec in cache.items():
  d={k for k,v in rows.items()if i in v['external_dependencies']};s=set(d);q=collections.deque(d)
  while q:
   x=q.popleft()
   for y in out[x]-s:s.add(y);q.append(y)
  direct[i]=d;trans[i]=s-d
  assert set(rec['direct_claim_dependencies'])==d and set(rec['transitive_claim_dependencies'])==s-d,i
 return cache,direct,trans
mc,md,mt=cache_graph(M,load(MAIN,'literature/metadata_audit.json'),lambda p:read(MAIN,p))
rc,rd,rt=cache_graph(R,load(RESEARCH,'literature/metadata_audit.json'),lambda p:read(RESEARCH,p))
fc,fd,ft=cache_graph(F,file('literature/metadata_audit.json'),lambda p:Path(p).read_bytes())
assert len(fc)==126 and fc==rc and fd==rd and ft==rt
assert set(fc)==set(mc)|set(rc)
for i in mc:
 for k in ('identity_status','application_status','source_observations','field_coverage'):assert fc[i].get(k)==mc[i].get(k),(i,k)
 if mc[i].get('application_review')!=fc[i].get('application_review'):
  assert (not mc[i].get('application_review')) or mc[i]['application_review'] in fc[i]['application_review'],i
 assert md[i]<=fd[i] and mt[i]<=ft[i],i
# All research external graph records already exact for combined claim graph.
# No new source-review cache is necessary or fabricated. Record exact current-main
# difference in local manifest and new reconciliation receipt.
delta=[]
for i in sorted(fc):
 if i not in mc:delta.append({'id':i,'identity_added':True,'direct_adds':sorted(fd[i]),'transitive_adds':sorted(ft[i])})
 else:
  d=fd[i]-md[i];t=ft[i]-mt[i]
  if d or t:delta.append({'id':i,'direct_adds':sorted(d),'transitive_adds':sorted(t)})
assert all(set(x['direct_adds']+x['transitive_adds'])<=added for x in delta)
# Actual dependency graph includes all latest main 17 revised prerequisite rows.
G=file('record/scientific_dependencies.json');edges={(d,i,'scientific-prerequisite')for i,v in F.items()for d in v['dependencies']}
assert set(G['nodes'])==set(F) and {(e['from'],e['to'],e['type'])for e in G['edges']}==edges and len(G['edges'])==len(edges)
assert not any(d in ('BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658') for d,i,t in edges)
# Exact main+research verification inventory, repair only source blob/date.
p='record/claim_verification_inventory.json';im,ir=load(MAIN,p),load(RESEARCH,p);I,J=index(im['claims']),index(ir['claims'])
assert set(I)==set(M) and set(J)==set(R)
inv=copy.deepcopy(im);inv['claims']=[copy.deepcopy(I[k]if k in I else J[k])for k in F]
raw=Path('record/claims.json').read_bytes();inv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();inv['last_reconciled']=max(im['last_reconciled'],ir['last_reconciled'])
# Preserve both publication provenances: current latest-main binary and snapshot
# stay exact, research's independently published prior receipt is kept as an
# immutable supplemental historical receipt. No duplicate multi-MB PDF stored.
for p in ('manuscript/BGS_unified.pdf','manuscript/current_snapshot.json','manuscript/README.md'):
 Path(p).write_bytes(read(MAIN,p))
assert hashlib.sha256(Path('manuscript/BGS_unified.pdf').read_bytes()).hexdigest()==file('manuscript/current_snapshot.json')['pdf_sha256']
receipt=Path('evidence/research/final_consolidation_20261227_predecessor_review/reconciliation-6b0447af')
assert not receipt.exists();receipt.mkdir(parents=True)
oldreceipt=read(RESEARCH,'manuscript/current_snapshot.json');(receipt/'prior-canonical-2d55a7a6-receipt.json').write_bytes(oldreceipt)
oldmeta=json.loads(oldreceipt);assert hashlib.sha256(read(RESEARCH,'manuscript/BGS_unified.pdf')).hexdigest()==oldmeta['pdf_sha256']
# Regenerate generated status and coverage surfaces via repository's own tools.
dump('record/claim_verification_inventory.json',inv)
for script in ('render_bibliography.py','render_claim_registry.py','render_errata.py','render_research_views.py','render_status.py','render_results.py','render_manuscript_scope.py','render_appendix_a.py'):
 subprocess.run(['python3',str(Path('computations/maintenance')/script)],check=True)
for p in conf-{'manuscript/BGS_unified.pdf'}:assert not any(x.startswith('<<<<<<< ')for x in Path(p).read_text().splitlines()),p
for p in ('manuscript/BGS_unified.pdf','manuscript/current_snapshot.json'):assert Path(p).read_bytes()==read(MAIN,p)
assert 'historical snapshot until rebuilt' in Path('manuscript/README.md').read_text()
# Compute changed source paths against the prior canonical publication, using
# its own recorded input list; no published hash falsely claimed current.
sourcehashes=oldmeta['source_sha256'];source_delta=[p for p,h in sourcehashes.items()if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h]
assert source_delta,'expected historical review changed manuscript source'
( receipt/'README.md').write_text('# Latest main historical audit reconciliation, 27 December 2026\n\n'
 f'Exact latest main {MAIN}; earlier research canonical commit {RESEARCH}; common base {BASE}; virtual tree {VIRTUAL}.\n\n'
 'All 1589 latest-main claim/inventory rows, including 63 newly reviewed historical rows and their exact status/dependency amendments, are preserved. All 106 research additions retained unchanged. Six virtual conflict locations resolved, with independently recomputed 1695-node graph and 126 external records. Previous research metadata cache already matches the exact combined graph, so no artificial new source observation or cache update is made. Main historical ERRATA 109, retractions, all reviewed external source contracts and 39+87 extension kept byte-exact.\n\n'
 'The latest main checked-in PDF and its verified receipt are retained as a historical snapshot because the TeX inputs changed. The previous research canonical PDF was independently published at the exact research parent, and its original receipt is preserved verbatim here instead of duplicating a multi-megabyte binary.\n\n'
 f'- Prior research canonical PDF: https://github.com/ChurilovMaksim/BGS/blob/{RESEARCH}/manuscript/BGS_unified.pdf\n'
 f'- SHA256 {oldmeta["pdf_sha256"]}; {oldmeta["page_count"]} pages. [Exact original receipt](prior-canonical-2d55a7a6-receipt.json), receipt SHA256 {hashlib.sha256(oldreceipt).hexdigest()}.\n'
 f'- Source hashes changed relative to that publication: {", ".join(source_delta)}. A new canonical build via the normal independent workflow remains mandatory; neither historical PDF is falsely called rebuilt.\n\n'
 'This receipt is purely mechanical source preservation and exact dependency reconciliation, not independent mathematical proof review, remote CI success, or a claim that literal BGS is solved. Final independent exact-tree review and branch protection remain mandatory.\n')
git('add','-u');git('add','--',str(receipt))
assert not git('diff','--name-only').strip() and not git('ls-files','--others','--exclude-standard').strip()
TREE=git('write-tree').decode().strip()
def tree(r):return {z.split(b'\t')[1].decode():tuple(z.split(b'\t')[0].decode().split()[::2])for z in git('ls-tree','-rz',r).split(b'\0')if z}
TM,TR,TF=map(tree,(MAIN,RESEARCH,TREE));assert set(TM)<=set(TF) and set(TR)<=set(TF)
for parent in (TM,TR):assert all(TF[p]==v for p,v in parent.items()if p.startswith(('evidence/','archive/evidence/')))
# New registered proof and evidence/verifier/Lean version exact.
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
ans=dict(local_only=True,main=MAIN,research=RESEARCH,base=BASE,virtual_tree=VIRTUAL,resolved_tree=TREE,conflicts_resolved=sorted(conf),claim_count=len(F),main_claims_preserved=len(M),main_changed_from_old_base=len(changed),exact_status_transitions={},research_claims_added=len(added),added_ids=sorted(added),errata_count=109,external_identities=126,epoch_partition=[39,87],scientific_edges=len(edges),metadata_graph_changes=delta,research_cache_unchanged_exact=True,research_attachments_preserved=len(paths),parent_evidence_preserved=True,prior_research_canonical_receipt=str(receipt/'prior-canonical-2d55a7a6-receipt.json'),main_pdf_and_receipt_historical=True,old_research_PDF_sha=oldmeta['pdf_sha256'],old_research_TeX_input_changes=source_delta,mandatory_exact_head_CI_run=False,pdf_published=False)
for side,ref in [('relative_main',MAIN),('relative_research',RESEARCH)]:ans[side]={'shortstat':git('diff','--shortstat',ref,TREE).decode().strip(),'paths':git('diff','--name-status',ref,TREE).decode().splitlines()}
(D/'consolidation-6b0447af-2d55-manifest.json').write_text(json.dumps(ans,ensure_ascii=False,indent=2)+'\n')
print('LOCAL exact refreshed tree',TREE,'claims',len(F),'graph edges',len(edges),'metadata changes',len(delta),'research attachments',len(paths),'manuscript source changes:',source_delta)
