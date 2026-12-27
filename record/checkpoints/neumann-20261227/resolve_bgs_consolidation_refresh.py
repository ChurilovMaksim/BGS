#!/usr/bin/env python3
"""Resolve exact pinned latest-main refresh; no remote writes/commit/merge.
Requires detached latest-main checkout with explicit-base virtual merge tree
already staged. Independent reviewed gate and final source/PDF CI remain separate.
"""
import argparse,copy,hashlib,json,os,re,subprocess
from pathlib import Path
BASE='2730f79783de8e573d14135bdd76330615722480'
MAIN='a359fdf6e9a882bb3f2b9891f8c438ad1ff5874d'
RESEARCH='29f0d37718410631667795d46313f33066760dbe'
VIRTUAL='7d7aa53a7116e05deb34470783c4ea8c761ffbb6'
CONFLICTS={'README.md','README.ru.md','RESULTS.md','STATUS.md',
 'computations/maintenance/tests/test_external_epoch_preservation.py',
 'computations/verification/wave2_integration_audit.py','docs/corpus_atlas.md',
 'formalization/Bgs.lean','formalization/README.md','literature/external_dependencies.json','literature/metadata_audit.json',
 'manuscript/appendix_a_claim_index.tex','manuscript/registry_snapshot.tex','mathematics/results.md',
 'record/claim_integration_epochs.json','record/claim_verification_inventory.json','record/manuscript_coverage.json','record/scientific_dependency_graph.md'}
NEW_RESEARCH_EXT=['EXT-GRAF-VAGHI-2006','EXT-BISCIO-LAVANCIER-2016','EXT-GABRIELLI-2004','EXT-ASSIOTIS-2026','EXT-LEBLE-SERFATY-2017','EXT-KUIJLAARS-MINA-DIAZ-2019','EXT-COTLAR-COMEZ-2006','EXT-SIEMASZKO-WOJTKOWSKI-2011','EXT-NISSIM-2026-WEINGARTEN']
NEW_MAIN_EXT=['EXT-BOWEN-1970']
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,required=True);ap.add_argument('--manifest',type=Path,required=True);a=ap.parse_args()
 root=a.root.resolve();manifest=a.manifest.resolve()
 assert root.name=='bgs-consolidation-a359fdf6' and not manifest.is_relative_to(root)
 os.chdir(root)
 def git(*args):return subprocess.check_output(['git',*args])
 def read(ref,path):return git('show',ref+':'+path)
 def load(ref,path):return json.loads(read(ref,path))
 def file(p):return json.loads(Path(p).read_text())
 def dump(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 def index(rows):d={x['id']:x for x in rows};assert len(d)==len(rows);return d
 def ordered_plus(x,y):return list(x)+[v for v in y if v not in x]
 assert git('rev-parse','HEAD').decode().strip()==MAIN
 assert git('write-tree').decode().strip()==VIRTUAL
 assert not git('diff','--name-only').strip() and not git('ls-files','--others','--exclude-standard').strip()
 staged=set(git('diff','--cached','--name-only').decode().splitlines())
 conflict={p for p in staged if Path(p).is_file() and p.endswith(('.md','.py','.tex','.json','.lean')) and any(x.startswith('<<<<<<< ') for x in Path(p).read_text(encoding='utf-8').splitlines())}
 assert conflict==CONFLICTS,(conflict-CONFLICTS,CONFLICTS-conflict)
 # Exact claims: retain all latest-main statuses, not open PR proposals.
 p='record/claims.json';B,M,R=map(index,[load(BASE,p)['claims'],load(MAIN,p)['claims'],load(RESEARCH,p)['claims']]);F=index(file(p)['claims'])
 added=set(R)-set(B);assert len(M)==1589 and len(added)==106 and added.isdisjoint(M)
 assert all(R[k]==B[k] for k in B) and set(F)==set(M)|added
 assert all(F[k]==v for k,v in M.items()) and all(F[k]==R[k] for k in added)
 changed=[k for k in M if M[k]!=B[k]];assert len(changed)==329
 transitions={k:[B[k]['state'],M[k]['state']] for k in changed if B[k]['state']!=M[k]['state']}
 expected={f'BGS-TRACE-{k}':['verification-pending','proved'] for k in range(356,362)}|{f'BGS-TRACE-{k}':['proved','verification-pending'] for k in (639,641,658)}
 assert transitions==expected
 # Historical main artifacts and actual current_snapshot/PDF retained exactly.
 for q in ['record/errata.json','ERRATA.md','record/wave2_promoted_claim_review_amendments.json','manuscript/current_snapshot.json','manuscript/BGS_unified.pdf']:
  assert Path(q).read_bytes()==read(MAIN,q),q
 assert len(file('record/errata.json')['entries'])==109
 assert Path('record/external_epoch_amendments.json').read_bytes()==read(RESEARCH,'record/external_epoch_amendments.json')
 assert read(MAIN,'record/external_epoch_amendments.json')==read(BASE,'record/external_epoch_amendments.json')
 # Source contract union: newly mainstream Bowen leaf remains partially reviewed;
 # nine independent research leaves and exact sealed Roy/Sosh additional uses.
 p='literature/external_dependencies.json';b,m,r=[load(q,p) for q in (BASE,MAIN,RESEARCH)]
 bd,md,rd=map(index,[b['dependencies'],m['dependencies'],r['dependencies']])
 assert set(md)-set(bd)==set(NEW_MAIN_EXT) and set(rd)-set(bd)==set(NEW_RESEARCH_EXT)
 assert all(md[k]==v for k,v in bd.items())
 altered={k for k in bd if rd[k]!=bd[k]};assert altered=={'EXT-ROY-2016','EXT-SOSH-2000'}
 for k in altered:
  assert {x for x in set(rd[k])|set(bd[k]) if rd[k].get(x)!=bd[k].get(x)}=={'additional_uses'}
  assert rd[k]['additional_uses'][:len(bd[k]['additional_uses'])]==bd[k]['additional_uses']
 ex=copy.deepcopy(m);ex['updated']=max(m['updated'],r['updated'])
 ex['dependencies']=[copy.deepcopy(rd[x['id']] if x['id'] in altered else x) for x in m['dependencies']]+[copy.deepcopy(x) for x in r['dependencies'] if x['id'] in NEW_RESEARCH_EXT]
 active=index(ex['dependencies']);assert len(active)==126 and set(active)==set(md)|set(rd)
 # Preserve every main epoch row and explicit actual status amendment; append
 # only the research admissions with exact source-review provenance.
 p='record/claim_integration_epochs.json';bE,mE,rE=[load(q,p) for q in (BASE,MAIN,RESEARCH)]
 eb,em,er=map(index,[bE['after_wave3'],mE['after_wave3'],rE['after_wave3']])
 assert all(er[k]==v for k,v in eb.items())
 assert set(er)-set(eb)==added and set(em)==set(eb)
 assert {k for k in em if em[k]!=eb[k]}==set(transitions)
 e=copy.deepcopy(mE);e['reviewed_on']=max(mE['reviewed_on'],rE['reviewed_on'])
 e['after_wave3']+= [copy.deepcopy(x) for x in rE['after_wave3'] if x['id'] in added]
 xb,xm,xr=[z['external_dependency_extension'] for z in (bE,mE,rE)]
 assert xm['historical_registry']==xr['historical_registry']==xb['historical_registry']
 assert xm['added_ids'][:len(xb['added_ids'])]==xr['added_ids'][:len(xb['added_ids'])]==xb['added_ids']
 assert xm['added_ids'][len(xb['added_ids']):]==NEW_MAIN_EXT and xr['added_ids'][len(xb['added_ids']):]==NEW_RESEARCH_EXT
 assert xm['scope'].startswith(xb['scope']) and xr['scope'].startswith(xb['scope'])
 assert xm['source_reviews'][:len(xb['source_reviews'])]==xr['source_reviews'][:len(xb['source_reviews'])]==xb['source_reviews']
 x=copy.deepcopy(xm);x['reviewed_on']=max(xm['reviewed_on'],xr['reviewed_on'])
 x['added_ids']=ordered_plus(xm['added_ids'],xr['added_ids']);assert len(x['added_ids'])==87
 x['scope']=xm['scope']+xr['scope'][len(xb['scope']):];x['source_reviews']=ordered_plus(xm['source_reviews'],xr['source_reviews'])
 e['external_dependency_extension']=x
 # No guard broadening: exact union of two individually reviewed allow-list
 # extensions, and two expected count controls updated from 39+78/86 to 39+87.
 p='computations/verification/wave2_integration_audit.py'
 mb=read(MAIN,p).decode();rb=read(RESEARCH,p).decode();bb=read(BASE,p).decode()
 anchor="             'EXT-ERDOS-TURAN-1948-DISCREPANCY'}"
 assert bb.count(anchor)==1
 def expanded(ids):return "             'EXT-ERDOS-TURAN-1948-DISCREPANCY',\n"+''.join("             '"+v+"',\n" for v in ids[:-1])+"             '"+ids[-1]+"'}"
 assert mb==bb.replace(anchor,expanded(NEW_MAIN_EXT),1) and rb==bb.replace(anchor,expanded(NEW_RESEARCH_EXT),1)
 wave=bb.replace(anchor,expanded(NEW_MAIN_EXT+NEW_RESEARCH_EXT),1)
 ptest='computations/maintenance/tests/test_external_epoch_preservation.py'
 bb=read(BASE,ptest).decode();mb=read(MAIN,ptest).decode();rb=read(RESEARCH,ptest).decode()
 needle='self.assertEqual(check_external_epoch(ROOT,epoch),(39,77))'
 needle2='self.assertEqual(check_external_epoch(root,epoch),(39,77))'
 assert bb.count(needle)==bb.count(needle2)==1
 def counts(n):return bb.replace(needle,needle.replace('77',str(n)),1).replace(needle2,needle2.replace('77',str(n)),1)
 assert mb==counts(78) and rb==counts(86)
 test=counts(87)
 # Curated inventory exact union preserving all current mainstream evidence.
 p='record/claim_verification_inventory.json';im,ir=[load(q,p) for q in (MAIN,RESEARCH)]
 I,J=map(index,[im['claims'],ir['claims']])
 assert set(I)==set(M) and set(J)==set(R)
 inv=copy.deepcopy(im);inv['claims']=[copy.deepcopy(I[k] if k in I else J[k]) for k in F]
 raw=Path('record/claims.json').read_bytes();inv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();inv['last_reconciled']=max(im['last_reconciled'],ir['last_reconciled'])
 # Scoped Lean root import union and README: explicitly drop the stale
 # research-side LegacyAuditPositivePart "pending" paragraph from conflict.
 p='formalization/Bgs.lean';s=Path(p).read_text()
 pat=r'^<<<<<<< [^\n]+\n(.*?)^=======\n(.*?)^>>>>>>> [^\n]+\n'
 def combine(m):
  left,right=m.group(1),m.group(2)
  assert left.strip()=='import Bgs.LegacyAuditDyadicGuard'
  assert right.lstrip().startswith('import Bgs.NativeStaticPhaseAveragingFinite')
  return left.rstrip()+'\n\n'+right.lstrip()
 lean,n=re.subn(pat,combine,s,flags=re.M|re.S);assert n==1
 imports=re.findall(r'^import (.+)$',lean,re.M);assert len(imports)==len(set(imports))
 for q in (MAIN,RESEARCH):
  assert set(re.findall(r'^import (.+)$',read(q,p).decode(),re.M))<=set(imports)
 p='formalization/README.md';s=Path(p).read_text()
 def combine_doc(m):
  left,right=m.group(1),m.group(2)
  assert 'Exact-head Lean compilation passed' in left and 'LegacyAuditDyadicGuard.lean' in left
  stale,append=right.split('### Static carrier determinant, finite two-port and phase-lattice algebra (TRACE-1548–1550)',1)
  assert 'LegacyAuditPositivePart.lean' in stale and 'Exact CI build pending until verified.' in stale
  return left.rstrip()+'\n\n### Static carrier determinant, finite two-port and phase-lattice algebra (TRACE-1548–1550)'+append
 leanread,n=re.subn(pat,combine_doc,s,flags=re.M|re.S);assert n==1
 # Exact metadata cache: existing main records' non-graph observations are
 # identical to base; preserve latest mainstream Bowen record and independently
 # reviewed research records, recompute only graph attachments from exact claims.
 p='literature/metadata_audit.json';pb,pm,pr=[load(q,p) for q in (BASE,MAIN,RESEARCH)]
 cb,cm,cr=[load(q,v['cache']) for q,v in [(BASE,pb),(MAIN,pm),(RESEARCH,pr)]]
 rb,rm,rr=map(index,[cb['records'],cm['records'],cr['records']])
 assert set(rm)-set(rb)==set(NEW_MAIN_EXT) and set(rr)-set(rb)==set(NEW_RESEARCH_EXT)
 graph={'direct_claim_dependencies','transitive_claim_dependencies'}
 for k in rb:
  assert {f:v for f,v in rm[k].items() if f not in graph}=={f:v for f,v in rb[k].items() if f not in graph},k
 cache=copy.deepcopy(cm);cache['records']=[]
 tag='local_refresh_'+MAIN[:8]+'_'+RESEARCH[:8]
 report=Path('record/audits/metadata_cache_refresh_20261227_'+tag+'/report.md')
 cachepath=Path('evidence/source_metadata/registry_metadata_20261227_'+tag+'.json')
 digestpath=cachepath.with_suffix('.sha256')
 for q in (report,cachepath,digestpath):assert not q.exists()
 fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses')
 lines=['# Explicit latest-main independent-source cache refresh (local-only candidate)','',
  f'Exact main {MAIN}; research {RESEARCH}; common base {BASE}. Immutable reviewed caches preserved: {pm["cache"]}, {pr["cache"]}.',
  'This is a mechanical recomputation of the exact union claim graph and preservation of previously admitted source identities and application reviews; no new source observation or upgraded application status. Main-only Bowen 1970 retains the original partial-primary-applicability limitation (not a fresh theorem review). Nine research-only leaves and the precise reviewed sealed Roy/Sosh additional uses retain their existing reviews. No pending PR status is imported except updates actually merged into main. Independent review of the merged attachment delta remains required.','',
  '## Exact current-main versus research graph impact']
 changed_graph=[]
 for k in sorted(active):
  rec=copy.deepcopy(rm[k] if k in NEW_MAIN_EXT else rr[k])
  for f in fields:assert active[k].get(f)==rec['accepted_registry_fields'].get(f),(k,f)
  direct={c['id'] for c in F.values() if k in c.get('external_dependencies',[])}
  closure=set(direct)
  while True:
   extra={c['id'] for c in F.values() if closure.intersection(c.get('dependencies',[]))}-closure
   if not extra:break
   closure.update(extra)
  trans=closure-direct
  changes={}
  for side,prior in [('main',rm.get(k)),('research',rr.get(k))]:
   if prior is None:
    changes[side]={'identity_added':True,'direct_adds':sorted(direct),'transitive_adds':sorted(trans)}
    continue
   od=set(prior['direct_claim_dependencies']);ot=set(prior['transitive_claim_dependencies'])
   delta={'direct_adds':sorted(direct-od),'direct_removals':sorted(od-direct),'transitive_adds':sorted(trans-ot),'transitive_removals':sorted(ot-trans)}
   if side=='main':assert not delta['direct_removals'] and not delta['transitive_removals'] and set(delta['direct_adds']+delta['transitive_adds'])<=added,(k,delta)
   if any(delta.values()):changes[side]=delta
  if changes:
   changed_graph.append({'id':k,'changes':changes});lines.append(f'- {k}: '+json.dumps(changes,ensure_ascii=False,sort_keys=True))
  rec['direct_claim_dependencies']=sorted(direct);rec['transitive_claim_dependencies']=sorted(trans);cache['records'].append(rec)
 lines+=['',f'Graph records with exact attachment impact: {len(changed_graph)}. 126 identities total. Existing main and research source-review caches preserved as immutable historical evidence; final combined source review remains separate.']
 cache['previous_review']=cm.get('current_review');cache['current_review']=str(report);cache['checked_on']='2026-12-27'
 cache['scope']='LOCAL-ONLY explicit reviewed main/research identity union; source observations unchanged, no new applicability upgrade, exact graph impact reported; independent combined review required.'
 pointer=copy.deepcopy(pm);pointer.update(cache=str(cachepath),digest=str(digestpath),review=str(report))
 # All validations above occurred before local writes. Preserve main PDF/errata,
 # actual registry row content, historical main amendments and research source
 # files untouched. Derive only views, inventory, epoch union and graph cache.
 dump('literature/external_dependencies.json',ex);dump('record/claim_integration_epochs.json',e)
 Path('computations/verification/wave2_integration_audit.py').write_text(wave);Path(ptest).write_text(test)
 dump('record/claim_verification_inventory.json',inv)
 Path('formalization/Bgs.lean').write_text(lean);Path('formalization/README.md').write_text(leanread)
 report.parent.mkdir(parents=True,exist_ok=True);report.write_text('\n'.join(lines)+'\n')
 dump(cachepath,cache);digestpath.write_text(hashlib.sha256(cachepath.read_bytes()).hexdigest()+'  '+cachepath.name+'\n')
 dump('literature/metadata_audit.json',pointer)
 for script in ('render_bibliography.py','render_claim_registry.py','render_errata.py','render_research_views.py','render_status.py','render_results.py','render_manuscript_scope.py','render_appendix_a.py'):
  subprocess.run(['python3',str(Path('computations/maintenance')/script)],check=True)
 for q in CONFLICTS:assert not any(v.startswith('<<<<<<< ') for v in Path(q).read_text().splitlines()),q
 # Reconfirm latest-main actual ERRATA, snapshot/PDF; Markdown generated status
 # intentionally calls the preserved latest-main PDF historical after TeX merge.
 for q in ['record/errata.json','ERRATA.md','record/wave2_promoted_claim_review_amendments.json','manuscript/current_snapshot.json','manuscript/BGS_unified.pdf']:
  assert Path(q).read_bytes()==read(MAIN,q),q
 assert 'historical snapshot until rebuilt' in Path('manuscript/README.md').read_text()
 # topics union exact without losing any main path (historic duplicate paths retained)
 t='record/mathematics_topics.json';tm,tr,tf=[load(MAIN,t),load(RESEARCH,t),file(t)]
 for k in tm['topics']:assert set(tf['topics'][k])==set(tm['topics'][k])|set(tr['topics'][k]),k
 git('add','-u');git('add','--',str(report),str(cachepath),str(digestpath))
 assert not git('diff','--name-only').strip() and not git('ls-files','--others','--exclude-standard').strip()
 tree=git('write-tree').decode().strip()
 def status(ref):return git('diff','--name-status',ref,tree).decode().splitlines()
 sm,sr=status(MAIN),status(RESEARCH)
 # Current-main and research trees themselves contain no intentionally lost paths;
 # report any deletion (none expected).
 assert all(not q.startswith('D\t') for q in sm+sr)
 ans=dict(local_only=True,main=MAIN,research=RESEARCH,base=BASE,virtual_tree=VIRTUAL,resolved_tree=tree,claim_count=len(F),main_claims_preserved=len(M),main_changed_from_old_base=len(changed),exact_status_transitions=transitions,research_claims_added=len(added),added_ids=sorted(added),errata_count=109,external_identities=126,main_new_external=NEW_MAIN_EXT,research_new_external=NEW_RESEARCH_EXT,epoch_partition=[39,87],metadata_graph_review=str(report),metadata_graph_changes=changed_graph,conflicts_resolved=sorted(CONFLICTS),relative_main={ 'shortstat':git('diff','--shortstat',MAIN,tree).decode().strip(),'paths':sm},relative_research={ 'shortstat':git('diff','--shortstat',RESEARCH,tree).decode().strip(),'paths':sr},mandatory_exact_head_CI_run=False,pdf_published=False,independent_final_refresh_review_required=True)
 manifest.write_text(json.dumps(ans,ensure_ascii=False,indent=2)+'\n')
 print('LOCAL ONLY refreshed exact tree',tree,'claims',len(F),'main old',len(M),'research',len(added),'external',len(active),'graph deltas',len(changed_graph))
 print(ans['relative_main']['shortstat']);print(ans['relative_research']['shortstat'])
if __name__=='__main__':main()
