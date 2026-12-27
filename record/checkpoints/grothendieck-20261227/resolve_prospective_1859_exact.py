#!/usr/bin/env python3
"""Local-only repeatable reconciliation after exact Grothendieck 1815–1821 source publication.
Args exact actual main, verified virtual merge log, staged detached worktree.
No commits/push/remote writes. Fail closed on new unreviewed conflict classes.
"""
import argparse,ast,copy,hashlib,json,os,re,runpy,subprocess,sys
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--repo',required=True);ap.add_argument('--planner',required=True);ap.add_argument('--main',required=True);ap.add_argument('--worktree',required=True);ap.add_argument('--virtual-log',required=True);ap.add_argument('--plan',required=True);ap.add_argument('--output',required=True);ap.add_argument('--ancestor-note',action='append',default=[]);ap.add_argument('--prospective-only',action='store_true');args=ap.parse_args()
D=Path('/tmp');ROOT=Path(args.worktree);BASE='3a9ac01891cbd500fd725f9ccdf5798b7b77f1fb';MAIN=args.main;RESEARCH='e8f52f66e56be2107ebc65fb9fef63ac97a508f0';PRIOR='e300c5f2ee04272362ef02bffb8e651c0ec26577';log=Path(args.virtual_log).read_text();VIRTUAL=log.splitlines()[0];CONF=set(re.findall(r'^CONFLICT \(content\): Merge conflict in (.+)$',log,re.M));allowed={'ERRATA.md','RESULTS.md','STATUS.md','README.md','README.ru.md','docs/corpus_atlas.md','formalization/Bgs.lean','formalization/README.md','literature/metadata_audit.json','literature/external_dependencies.json','computations/maintenance/tests/test_external_epoch_preservation.py','computations/verification/wave2_integration_audit.py','record/claim_integration_epochs.json','record/claim_verification_inventory.json','record/errata.json','record/manuscript_coverage.json','record/scientific_dependency_graph.md','record/scientific_dependencies.json','record/claim_registry.md','record/claim_ledger.md','record/claims.json','manuscript/README.md','manuscript/appendix_c_scope_concordance.tex','manuscript/BGS_unified.pdf','manuscript/current_snapshot.json','record/audits/legacy_review_source_snapshots.json','literature/bibliography.md','literature/references.bib','manuscript/appendix_a_claim_index.tex','manuscript/registry_snapshot.tex','manuscript/unified_bibliography.tex','mathematics/results.md','record/mathematics_topics.json','manuscript/unified_sections/fixed_map_frontier.tex'};assert CONF<=allowed,CONF-allowed
os.chdir(ROOT)
def git(*a):return subprocess.check_output(['git',*a])
def read(ref,p):return git('show',ref+':'+p)
def load(ref,p):return json.loads(read(ref,p))
def file(p):return json.loads(Path(p).read_text())
def dump(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sha(x):return hashlib.sha256(x).hexdigest()
def idx(x):z={v['id']:v for v in x};assert len(z)==len(x);return z
assert git('rev-parse','HEAD').decode().strip()==MAIN and git('write-tree').decode().strip()==VIRTUAL
assert not git('diff','--name-only').strip()and not git('ls-files','--others','--exclude-standard').strip()
for p in CONF-{'manuscript/BGS_unified.pdf'}:assert b'<<<<<<< 'in Path(p).read_bytes(),p
planfile=Path(args.plan);saved=planfile.read_bytes();prior=json.loads(saved);assert bool(prior.get('prospective_only',False))==bool(args.prospective_only)
# Prospective plans have explicit scope label; re-run into separate scratch file
# and compare every semantic field except that label. Never overwrite original.
replan=planfile.with_name(planfile.stem+'-resolver-replay.json') if args.prospective_only else planfile
sys.argv=['plan','--repo',args.repo,'--base',BASE,'--main',MAIN,'--research',RESEARCH,'--prior-canonical',PRIOR,'--output',str(replan)];g=runpy.run_path(args.planner,run_name='__main__');plan=g['ans']
if args.prospective_only:assert {k:v for k,v in prior.items()if k not in ('scope','prospective_only')}=={k:v for k,v in plan.items()if k!='scope'}
else:assert saved==planfile.read_bytes()
assert not plan['hard_stop_issues'];f=g['f'];m=g['m'];q=g['q'];newq=g['newq'];ext=g['ext'];epochs=g['epochs'];ext_epoch=g['ext_epoch'];inv=g['inv'];records=g['records'];assert len(f)==len(m)+len(newq) and len(newq)==plan['counts']['research_additions']
# Existing exact e64 source remains immutable, no scientific new additions.
p='record/claims.json'
if p in CONF:
 c=copy.deepcopy(load(MAIN,p));c['claims']=[f[i]for i in list(m)+[i for i in q if i in newq]];dump(p,c)
assert idx(file(p)['claims'])==f
# Preserve current main errata and already reviewed e64 doc correction; the
# latter's branch-local ERR ID is renumbered only if occupied by actual main.
p='record/errata.json';em=load(MAIN,p);er=load(RESEARCH,p);err=copy.deepcopy(em);ernew=g['err'];err['entries']=[ernew[i]for i in list(idx(em['entries']))+[i for i in ernew if i not in idx(em['entries'])]];assert idx(err['entries'])==ernew
for p in ('record/retractions.md','record/wave2_promoted_claim_review_amendments.json','record/external_epoch_amendments.json'):
 b,mv,qv=[load(s,p)if p.endswith('.json')else read(s,p)for s in (BASE,MAIN,RESEARCH)];expect=g['merge3'](b,mv,qv,p);assert (file(p)if p.endswith('.json')else Path(p).read_bytes())==expect,p
# Exact source contract and reviewed epoch model. Prefer virtual bytes when
# semantic row union already exact. For only explicit known conflicts rebuild.
p='literature/external_dependencies.json';em=load(MAIN,p);er=load(RESEARCH,p);ex=copy.deepcopy(em);ex['dependencies']=[ext[i]for i in list(idx(em['dependencies']))+[i for i in idx(er['dependencies'])if i not in idx(em['dependencies'])]];ex['updated']=max(em['updated'],er['updated'])
if p in CONF:dump(p,ex)
assert idx(file(p)['dependencies'])==ext
p='record/claim_integration_epochs.json';eb,em,er=[load(s,p)for s in (BASE,MAIN,RESEARCH)];e=copy.deepcopy(em);e['after_wave3']=[epochs[i]for i in list(idx(em['after_wave3']))+[i for i in idx(er['after_wave3'])if i not in idx(em['after_wave3'])]]
for k in e:
 if k not in ('after_wave3','external_dependency_extension'):e[k]=g['merge3'](eb.get(k),em.get(k),er.get(k),'epoch.'+k)
e['external_dependency_extension']=ext_epoch
if p in CONF:dump(p,e)
assert idx(file(p)['after_wave3'])==epochs and file(p)['external_dependency_extension']==ext_epoch
assert not g['issues']
# Guard source AST checks explicitly compare only identity and test count
# literals. Resolve only if virtual auto merge doesn't already match union.
p='computations/verification/wave2_integration_audit.py';p2='computations/maintenance/tests/test_external_epoch_preservation.py'
if p in CONF:
 guard=read(RESEARCH,p).decode();newids=sorted(set(ext_epoch['added_ids'])-g['ag'][2][0]);node=[n for n in ast.walk(ast.parse(guard))if isinstance(n,ast.Assign)and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)and n.targets[0].id=='allowed'and isinstance(n.value,ast.Set)][0];lines=guard.splitlines(keepends=True);j=node.end_lineno-1;assert lines[j].rstrip().endswith('}')and newids;lines[j]=lines[j].rstrip()[:-1]+',\n'+''.join('             '+repr(i)+(',\n'if n<len(newids)-1 else '}\n')for n,i in enumerate(newids));Path(p).write_text(''.join(lines))
t=ast.parse(Path(p).read_bytes());nd=[n for n in ast.walk(t)if isinstance(n,ast.Assign)and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)and n.targets[0].id=='allowed'and isinstance(n.value,ast.Set)][0];assert {ast.literal_eval(z)for z in nd.value.elts}==set(ext_epoch['added_ids']);nd.value.elts=[];assert ast.dump(t,include_attributes=False)==g['ag'][0][1]
if p2 in CONF:
 s=read(RESEARCH,p2).decode();old=g['cg'][2][0][1];needle=f'(39,{old})';assert s.count(needle)==2;s=s.replace(needle,f'(39,{len(ext_epoch["added_ids"])})');Path(p2).write_text(s)
assert Path(p2).read_text().count(f'(39,{len(ext_epoch["added_ids"])})')==2
# Lean import union and main-authoritative historical status in README conflicts.
p='formalization/Bgs.lean';im=re.findall(rb'^import Bgs\.(\w+)$',read(MAIN,p),re.M);ir=re.findall(rb'^import Bgs\.(\w+)$',read(RESEARCH,p),re.M)
if p in CONF:
 s=read(RESEARCH,p);assert all(x.startswith(b'import Bgs.')or not x.strip()for x in s.splitlines());Path(p).write_bytes(s+b'\n'+b''.join(b'import Bgs.'+i+b'\n\n'for i in im if i not in ir))
imports=re.findall(rb'^import Bgs\.(\w+)$',Path(p).read_bytes(),re.M);assert set(imports)==set(im)|set(ir)and len(imports)==len(set(imports))
p='formalization/README.md'
if p in CONF:
 v=Path(p).read_bytes();pattern=rb'<<<<<<< '+MAIN.encode()+rb'\n(.*?)=======\n(.*?)>>>>>>> '+RESEARCH.encode()+rb'\n';mt=list(re.finditer(pattern,v,re.S));assert len(mt)==1;h=mt[0];mc,rc=h.group(1),h.group(2);old=read(BASE,p);best=b''
 for n in range(1,len(old.splitlines(keepends=True))+1):
  tail=b''.join(old.splitlines(keepends=True)[-n:]);
  if rc.startswith(tail)and len(tail)>len(best):best=tail
 assert best and b'Legacy' in best;assert rc[len(best):].strip().startswith(b'###')
 Path(p).write_bytes(v[:h.start()]+mc+b'\n'+rc[len(best):]+v[h.end():])
# Snapshot union: keep all old latest-main rows, same exact e64 SOURCE correction
# (only TRACE808 direct-source hash/supplement receipt changed), no broad stale grade.
p='record/audits/legacy_review_source_snapshots.json';base=load(BASE,p);sm=load(MAIN,p);sq=load(RESEARCH,p);smerged=copy.deepcopy(sm);smerged['claims']={}
for i in set(sm['claims'])|set(sq['claims']):
 a=base['claims'].get(i);b=sm['claims'].get(i);c=sq['claims'].get(i);z=g['merge3'](a,b,c,'legacy_snapshot.'+i);assert z is not None;smerged['claims'][i]=z
assert not g['issues']
if p in CONF:dump(p,smerged)
else:assert file(p)['claims']==smerged['claims']
# Inventory and selected source metadata exact dynamic parent union.
p='record/claim_verification_inventory.json';im=load(MAIN,p);irv=load(RESEARCH,p);iv=copy.deepcopy(im);iv['claims']=[inv[i]for i in idx(file('record/claims.json')['claims'])];raw=Path('record/claims.json').read_bytes();iv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();iv['last_reconciled']=max(im['last_reconciled'],irv['last_reconciled']);dump(p,iv)
pm=g['pm'];pr=g['pq'];cache=copy.deepcopy(g['qc']);cache['records']=[records[i]for i in sorted(records)];cache['supplemental_review_provenance']=copy.deepcopy(g['provenance']);tag='local_refresh_'+MAIN[:8]+'_groth574';report=Path('record/audits/metadata_cache_refresh_20261227_'+tag+'/report.md');cachepath=Path('evidence/source_metadata/registry_metadata_20261227_'+tag+'.json');digest=cachepath.with_suffix('.sha256');cache['supplemental_review_provenance'][tag]={'main_commit':MAIN,'research_commit':RESEARCH,'main_prior_review':pm['review'],'research_prior_review':pr['review'],'main_prior_cache':pm['cache'],'research_prior_cache':pr['cache'],'scope':'Mechanical exact reviewed parent source-field union and reachability; no new applicability or source observation.'};cache['previous_review']=pr['review'];cache['current_review']=str(report);cache['checked_on']='2026-12-27';cache['scope']='Exact local parent identity and source-field union; no new applicability grade, graph recomputation only.';pointer=copy.deepcopy(pm);pointer.update(cache=str(cachepath),digest=str(digest),review=str(report));report.parent.mkdir(parents=True)
lines=['# Explicit reviewed-source graph refresh','','Exact actual main '+MAIN+'; frozen source '+RESEARCH+'; common base '+BASE+'.','Preserve both immutable reviewed source caches '+pm['cache']+' and '+pr['cache']+'.','No new source observations or application grade. Exact graph recomputation and monotonic preservation of all reviewed parent fields.','']
for x in plan['metadata_graph_deltas']:lines.append('- '+json.dumps(x,ensure_ascii=False,sort_keys=True))
report.write_text('\n'.join(lines)+'\n');dump(cachepath,cache);digest.write_text(sha(cachepath.read_bytes())+'  '+cachepath.name+'\n');dump('literature/metadata_audit.json',pointer);dump('record/errata.json',err)
# Actual latest-main PDF historical; preserve original e64 evidence exactly.
for p in ('manuscript/BGS_unified.pdf','manuscript/current_snapshot.json','manuscript/README.md'):Path(p).write_bytes(read(MAIN,p))
assert sha(Path('manuscript/BGS_unified.pdf').read_bytes())==file('manuscript/current_snapshot.json')['pdf_sha256']
# Previous local source correction remains exact, including prior-main archive.
p='mathematics/fixed-map/physical_native_41_n33_quartic_chronology_defect.md';assert Path(p).read_bytes()==read(RESEARCH,p)
# The three bibliography surfaces are independently maintained source records,
# not generated from the external registry. Resolve exact append-only source
# additions from both parents BEFORE canonical .bib formatting. Refuse any
# nonappend dual source changes until independently assessed.
for p in ('literature/references.bib','literature/bibliography.md','manuscript/unified_bibliography.tex'):
 if p not in CONF:continue
 bb,mm,rr=[read(z,p)for z in (BASE,MAIN,RESEARCH)]
 if p.endswith('.tex'):
  end=b'\\end{thebibliography}';assert bb.count(end)==mm.count(end)==rr.count(end)==1
  baseprefix,basetail=bb.split(end);mp,mt=mm.split(end);rp,rt=rr.split(end)
  assert mt==rt==basetail and mp.startswith(baseprefix)and rp.startswith(baseprefix)
  Path(p).write_bytes(baseprefix+mp[len(baseprefix):]+rp[len(baseprefix):]+end+basetail)
 else:
  assert mm.startswith(bb)and rr.startswith(bb),(p,'nonappend bibliography conflict')
  Path(p).write_bytes(bb+mm[len(bb):]+rr[len(bb):])
# Concurrent manuscript suffixes from disjoint claim sets (the PR554-type
# conflict). Actual-main prior edits are retained, actual-main suffix comes
# first in claim order, followed by the byte-exact frozen research suffix.
# Require one trailing append conflict, exact main reconstruction and exact
# base-tail/research ancestry, no label overlap in the added suffixes.
p='manuscript/unified_sections/fixed_map_frontier.tex'
if p in CONF:
 v=Path(p).read_bytes();bb,mm,rr=[read(z,p)for z in (BASE,MAIN,RESEARCH)]
 pat=rb'^<<<<<<< '+MAIN.encode()+rb'\n(.*?)^=======\n(.*?)^>>>>>>> '+RESEARCH.encode()+rb'\n'
 hs=list(re.finditer(pat,v,re.M|re.S));assert len(hs)==1;h=hs[0];assert h.end()==len(v)
 prefix=v[:h.start()];ma,ra=h.group(1),h.group(2)
 assert mm==prefix+ma and rr.startswith(bb) and rr.endswith(ra) and ma.strip() and ra.strip()
 sep=rr[len(bb):len(rr)-len(ra)];assert not sep.strip()
 labels=lambda x:set(re.findall(rb'\\label\{([^}]+)\}',x))
 assert not(labels(ma)&labels(ra)) and not(labels(ma)&labels(prefix))
 Path(p).write_bytes(mm+sep+ra)
# Topic map is navigation, preserve all reviewed actual and research topical
# memberships. If conflicting, explicit ordered set union after base retention.
p='record/mathematics_topics.json';tb,tm,tq=[load(z,p)for z in (BASE,MAIN,RESEARCH)]
if p in CONF:
 tt=copy.deepcopy(tm);assert set(tb['topics'])<=set(tm['topics'])and set(tb['topics'])<=set(tq['topics'])
 for k in set(tm['topics'])|set(tq['topics']):
  a=tm['topics'].get(k,[]);b=tq['topics'].get(k,[]);old=tb['topics'].get(k,[]);assert set(old)<=set(a)and set(old)<=set(b)
  tt['topics'][k]=a+[x for x in b if x not in a]
 tt['updated']=max(tm['updated'],tq['updated']);dump(p,tt)
for k in set(tm['topics'])|set(tq['topics']):assert set(file(p)['topics'].get(k,[]))==set(tm['topics'].get(k,[]))|set(tq['topics'].get(k,[])),k
# Regenerate all derived views. Source files unchanged except fixed parent doc correction.
for script in ('render_bibliography.py','render_claim_registry.py','render_errata.py','render_research_views.py','render_status.py','render_results.py','render_manuscript_scope.py','render_appendix_a.py'):subprocess.run(['python3',str(Path('computations/maintenance')/script)],check=True)
for p in CONF-{'manuscript/BGS_unified.pdf'}:assert not any(x.startswith('<<<<<<< ')for x in Path(p).read_text().splitlines()),p
assert idx(file('record/claims.json')['claims'])==f and idx(file('record/errata.json')['entries'])==ernew
G=file('record/scientific_dependencies.json');edges={(d,i,'scientific-prerequisite')for i,v in f.items()for d in v['dependencies']};assert set(G['nodes'])==set(f)and {(z['from'],z['to'],z['type'])for z in G['edges']}==edges and len(G['edges'])==plan['counts']['combined_scientific_edges']
assert 'historical snapshot until rebuilt'in Path('manuscript/README.md').read_text()
# Evidence checkpoint for this actual source refresh only; earlier e64 reports
# are immutable and may refer to old branch-local ERR118, explained here.
receipt=Path('evidence/research/final_consolidation_20261227_predecessor_review/'+('PROSPECTIVE-ONLY-' if args.prospective_only else '')+'reconciliation-'+MAIN[:8]+'-groth574');assert not receipt.exists();receipt.mkdir(parents=True)
for n in args.ancestor_note:
 src=Path(n);assert src.is_file();(receipt/src.name).write_bytes(src.read_bytes())
(receipt/'README.md').write_text(f'# {'+'"PROSPECTIVE UNMERGED tip, never publish" if args.prospective_only else "Actual latest-main source refresh, local checkpoint"'+'}\n\nMain {MAIN}, source {RESEARCH}, base {BASE}, virtual {VIRTUAL}.\n\nAll {len(m)} actual main rows and {len(newq)} same frozen research additions preserved. All {plan["counts"]["main_errata"]} actual main errata and independent e64 documentation correction retained; branch-local ID collision renumbering {plan["errata_renumber"]} only, no correction wording or proof changes. Earlier e64 exact evidence referring to its original ERR number remains immutable historical provenance. Reviewed source identities {len(ext)} and graph closure preserved, no new applications. Latest actual main PDF and receipt historical until normal canonical rebuild. Earlier e64 strict local receipt belongs to that immutable source, not this new tree. No remote writes or new research. Source/audit plan SHA256 {sha(saved)}.\n')
git('add','-u');git('add','--',str(receipt),str(report),str(cachepath),str(digest));assert not git('diff','--name-only').strip()and not git('ls-files','--others','--exclude-standard').strip();TREE=git('write-tree').decode().strip()
def tree(r):return {z.split(b'\t')[1].decode():tuple(z.split(b'\t')[0].decode().split()[::2])for z in git('ls-tree','-rz',r).split(b'\0')if z}
TM,TQ,TF=map(tree,(MAIN,RESEARCH,TREE));assert set(TM)<=set(TF)and set(TQ)<=set(TF)
for parent in (TM,TQ):assert all(TF[p]==v for p,v in parent.items()if p.startswith(('evidence/','archive/evidence/')))
assets=g['assets'];assert all(TF[p]==TQ[p]for p in assets),[p for p in assets if TF[p]!=TQ[p]]
main_new_assets=g['attachments']([m[i]for i in g['newm']],TM);assert all(TF[p]==TM[p]for p in main_new_assets),[p for p in main_new_assets if TF[p]!=TM[p]]
for p in g['mainchanges']:
 if p.startswith('mathematics/') and p not in ('mathematics/results.md','mathematics/open_questions.md'):assert TF.get(p)==TM.get(p),p
ans=dict(local_only=True,prospective_only=args.prospective_only,main=MAIN,research=RESEARCH,base=BASE,virtual_tree=VIRTUAL,resolved_tree=TREE,conflicts_resolved=sorted(CONF),plan_sha256=sha(saved),counts=plan['counts'],errata_renumber=plan['errata_renumber'],prior_frozen_science_source=RESEARCH,all_parent_evidence_preserved=True,research_attachments_exact=len(assets),new_actual_main_attachments_exact=len(main_new_assets),metadata_graph_deltas=plan['metadata_graph_deltas'],metadata_field_restore=plan['metadata_fields_restore'],epoch_partition=[39,len(ext_epoch['added_ids'])],prior_e64_strict_receipt_historical=True,main_pdf_historical=True,strict_typeset_done=False,mandatory_exact_head_CI_run=False,pdf_published=False)
for side,ref in [('relative_main',MAIN),('relative_research',RESEARCH)]:ans[side]={'shortstat':git('diff','--shortstat',ref,TREE).decode().strip(),'paths':git('diff','--name-status',ref,TREE).decode().splitlines()}
dump(args.output,ans);print('PROSPECTIVE ONLY NEVER PUBLISH'if args.prospective_only else 'LOCAL ACTUAL MAIN REFRESH',TREE,'claims',len(f),'errata',len(ernew),'edges',len(edges),'external',len(ext),'assets',len(assets))
