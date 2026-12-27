#!/usr/bin/env python3
"""Final frozen main/research local-only reconciliation, no commit/push/merge.
Uses exact read-only v2 planner for all dynamic semantic unions and assertions.
"""
import ast,copy,difflib,hashlib,json,os,re,runpy,subprocess,sys
from pathlib import Path
D=Path('/workspace/shared/bgs-neumann-drafts');ROOT=Path('/workspace/scratch/cc682add259f/bgs-consolidation-1d44a612');BASE='a359fdf6e9a882bb3f2b9891f8c438ad1ff5874d';MAIN='1d44a61214b7a75b09450c1dc75618d64c90e430';RESEARCH='bb4d68e44ecd048b84987a1573ec7f758131a910';PRIOR='2d55a7a60c0b6f93185ef35712533dda71827972';VIRTUAL='3367fbf4201eff510dfe7812044542a9d923d450'
CONF={'RESULTS.md','STATUS.md','computations/maintenance/tests/test_external_epoch_preservation.py','computations/verification/wave2_integration_audit.py','formalization/Bgs.lean','formalization/README.md','literature/external_dependencies.json','literature/metadata_audit.json','record/claim_integration_epochs.json','record/claim_verification_inventory.json','record/manuscript_coverage.json','record/scientific_dependency_graph.md'}
assert ROOT.is_dir();os.chdir(ROOT)
def git(*a):return subprocess.check_output(['git',*a])
def read(ref,p):return git('show',ref+':'+p)
def load(ref,p):return json.loads(read(ref,p))
def file(p):return json.loads(Path(p).read_text())
def dump(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sha(x):return hashlib.sha256(x).hexdigest()
def idx(x):z={v['id']:v for v in x};assert len(z)==len(x);return z
assert git('rev-parse','HEAD').decode().strip()==MAIN and git('write-tree').decode().strip()==VIRTUAL
assert not git('diff','--name-only').strip() and not git('ls-files','--others','--exclude-standard').strip()
log=(D/'merge-1d44a612-bb4d68-virtual.txt').read_text();assert log.splitlines()[0]==VIRTUAL;assert set(re.findall(r'^CONFLICT \(content\): Merge conflict in (.+)$',log,re.M))==CONF
for p in CONF:assert b'<<<<<<< 'in Path(p).read_bytes(),p
# Re-run exact dynamic plan in-process, obtain expected nodes/semantic unions.
planfile=D/'dynamic-plan-1d44a612-bb4d68-readonly.json';saved=planfile.read_bytes();sys.argv=['plan','--repo','/workspace/scratch/cc682add259f/audit-merge.JwxGjI','--base',BASE,'--main',MAIN,'--research',RESEARCH,'--prior-canonical',PRIOR,'--output',str(planfile)]
g=runpy.run_path(str(D/'plan_bgs_dynamic_exact_reconciliation_v2.py'),run_name='__main__');assert saved==planfile.read_bytes();plan=g['ans'];assert not plan['hard_stop_issues'];f=g['f'];m=g['m'];q=g['q'];newq=g['newq'];ext=g['ext'];epochs=g['epochs'];ext_epoch=g['ext_epoch'];inv=g['inv'];records=g['records'];assert len(f)==1717 and len(newq)==128 and len(ext)==128
# Virtual claim JSON must already be exact, keep its original bytes (no row rewrite).
assert idx(file('record/claims.json')['claims'])==f
# Actual main errata and amendment contracts exactly retained at this point.
for p in ('ERRATA.md','record/errata.json','record/retractions.md','record/wave2_promoted_claim_review_amendments.json'):
 assert Path(p).read_bytes()==read(MAIN,p),p
p='record/external_epoch_amendments.json';assert read(MAIN,p)==read(BASE,p) and Path(p).read_bytes()==read(RESEARCH,p) # exact reviewed Roy/Sosh additions
assert len(file('record/errata.json')['entries'])==117
# External registry explicit exact parent union. Main order then research extras.
p='literature/external_dependencies.json';em=load(MAIN,p);er=load(RESEARCH,p);ex=copy.deepcopy(em);ex['dependencies']=[copy.deepcopy(ext[i])for i in list(idx(em['dependencies']))+[i for i in idx(er['dependencies']) if i not in idx(em['dependencies'])]];ex['updated']=max(em['updated'],er['updated']);assert idx(ex['dependencies'])==ext
# Explicit epoch row union main exact revisions plus reviewed research additions.
p='record/claim_integration_epochs.json';eb,em,er=[load(s,p)for s in (BASE,MAIN,RESEARCH)];e=copy.deepcopy(em);e['after_wave3']=[epochs[i]for i in list(idx(em['after_wave3']))+[i for i in idx(er['after_wave3'])if i not in idx(em['after_wave3'])]];assert idx(e['after_wave3'])==epochs
for k in e:
 if k not in ('after_wave3','external_dependency_extension'):e[k]=g['merge3'](eb.get(k),em.get(k),er.get(k),'epoch.'+k)
e['external_dependency_extension']=ext_epoch;assert len(ext_epoch['added_ids'])==89 and all(x in ext_epoch['source_reviews']for s in (em,er)for x in s['external_dependency_extension']['source_reviews'])
assert not g['issues']
# Preserve both parent guard exact AST except explicit allowed ID union and the
# two test count literals, already independently verified by plan.
p='computations/verification/wave2_integration_audit.py';guard=read(RESEARCH,p).decode();newids=sorted(set(ext_epoch['added_ids'])-g['ag'][2][0]);node=[n for n in ast.walk(ast.parse(guard))if isinstance(n,ast.Assign)and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)and n.targets[0].id=='allowed'and isinstance(n.value,ast.Set)][0];lines=guard.splitlines(keepends=True);j=node.end_lineno-1;assert lines[j].rstrip().endswith('}')
a=lines[j].rstrip();lines[j]=a[:-1]+',\n'+''.join('             '+repr(i)+(',\n'if n<len(newids)-1 else '}\n')for n,i in enumerate(newids));assert newids;guard=''.join(lines)
t=ast.parse(guard);nd=[n for n in ast.walk(t)if isinstance(n,ast.Assign)and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)and n.targets[0].id=='allowed'and isinstance(n.value,ast.Set)][0];assert {ast.literal_eval(z)for z in nd.value.elts}==set(ext_epoch['added_ids']);nd.value.elts=[];assert ast.dump(t,include_attributes=False)==g['ag'][0][1]
p2='computations/maintenance/tests/test_external_epoch_preservation.py';test=read(RESEARCH,p2).decode();oldcount=g['cg'][2][0][1];needle=f'(39,{oldcount})';assert test.count(needle)==2;test=test.replace(needle,'(39,89)')
# Lean import union and exact main status documentation in conflict. Main
# changed old final Dyadic paragraph, research appended after that same base
# paragraph. Retain main exact updated line and all research section bytes.
lean={}
p='formalization/Bgs.lean';bb,mm,rr=[read(s,p)for s in (BASE,MAIN,RESEARCH)];assert mm.startswith(bb)and rr.startswith(bb);lean[p]=rr+mm[len(bb):];imports=re.findall(rb'^import Bgs\.(\w+)$',lean[p],re.M);assert len(imports)==len(set(imports))
p='formalization/README.md';v=Path(p).read_bytes();pattern=rb'<<<<<<< '+MAIN.encode()+rb'\n(.*?)=======\n(.*?)>>>>>>> '+RESEARCH.encode()+rb'\n';mt=list(re.finditer(pattern,v,re.S));assert len(mt)==1;h=mt[0];mainchunk,rschunk=h.group(1),h.group(2);oldlast=read(BASE,p).splitlines(keepends=True)[-1];assert b'LegacyAuditDyadicGuard' in oldlast and rschunk.startswith(oldlast);assert mainchunk.startswith(b'`Bgs/LegacyAuditDyadicGuard.lean`')and b'Exact-head compilation passed on 05fc3a42' in mainchunk;assert b'LegacyDifferenceCover.lean' in mainchunk and b'LegacyAuditRareClockArithmetic.lean' in mainchunk;lean[p]=v[:h.start()]+mainchunk+b'\n'+rschunk[len(oldlast):]+v[h.end():];assert b'<<<<<<< 'not in lean[p]
# Verification inventory exact parent row union and actual source blob.
p='record/claim_verification_inventory.json';im=load(MAIN,p);ir=load(RESEARCH,p);iv=copy.deepcopy(im);iv['claims']=[inv[i]for i in idx(file('record/claims.json')['claims'])];raw=Path('record/claims.json').read_bytes();iv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();iv['last_reconciled']=max(im['last_reconciled'],ir['last_reconciled'])
# Metadata exact full parent records monotonic union, graph recomputed by plan.
# Parent observations remain unaltered; all ancillary reviewed HSW/Popescu
# fields included. Carry both prior report links in new explicit provenance.
pm=g['pm'];pr=g['pq'];cache=copy.deepcopy(g['qc']);cache['records']=[records[i]for i in sorted(records)];cache['supplemental_review_provenance']=copy.deepcopy(g['provenance']);tag='local_refresh_1d44a612_bb4d68e4';report=Path('record/audits/metadata_cache_refresh_20261227_'+tag+'/report.md');cachepath=Path('evidence/source_metadata/registry_metadata_20261227_'+tag+'.json');digest=cachepath.with_suffix('.sha256');cache['supplemental_review_provenance'][tag]={'main_commit':MAIN,'research_commit':RESEARCH,'main_prior_review':pm['review'],'research_prior_review':pr['review'],'main_prior_cache':pm['cache'],'research_prior_cache':pr['cache'],'scope':'Mechanically reconciled exact reviewed parent fields and scientific reachability, no new applicability review.'};cache['previous_review']=pr['review'];cache['current_review']=str(report);cache['checked_on']='2026-12-27';cache['scope']='Exact local final parent identity and source-field union; no new applicability or source observation, graph recomputation only.';pointer=copy.deepcopy(pm);pointer.update(cache=str(cachepath),digest=str(digest),review=str(report))
# Preserve actual latest-main PDF and receipt, historical in merged source.
for p in ('manuscript/BGS_unified.pdf','manuscript/current_snapshot.json','manuscript/README.md'):Path(p).write_bytes(read(MAIN,p))
assert sha(Path('manuscript/BGS_unified.pdf').read_bytes())==file('manuscript/current_snapshot.json')['pdf_sha256']
receipt=Path('evidence/research/final_consolidation_20261227_predecessor_review/reconciliation-1d44a612-bb4d68e4');assert not receipt.exists();receipt.mkdir(parents=True)
oldreceipt=read(PRIOR,'manuscript/current_snapshot.json');(receipt/'prior-canonical-2d55a7a6-receipt.json').write_bytes(oldreceipt);oldmeta=json.loads(oldreceipt);assert sha(read(PRIOR,'manuscript/BGS_unified.pdf'))==oldmeta['pdf_sha256']
# Exact parent-reviewed narrow TRACE808 documentation correction. Preserve raw
# actual-main source, unified diff, exact old source snapshot rows and note.
source='mathematics/fixed-map/physical_native_41_n33_quartic_chronology_defect.md';verifier='computations/verification/replay_native_41_n33_quartic_chronology.py';orig=read(MAIN,source);assert Path(source).read_bytes()==orig;assert sha(orig)=='e75fa99d588aafe599cd7f58934481bc41a849e895bca732bb5ba3e7999d27b6';vs=read(MAIN,verifier);assert sha(vs)=='b2a7f8f06e1be4016fa5c52e84033fb071c7e85c90f1fcd4593c32608afc1dd7';assert not any(isinstance(n,ast.Assert)for n in ast.walk(ast.parse(vs)))and not re.search(rb'__debug__|sys\.flags|optimize',vs)
oldsentence=b'The current verifier rejects optimized Python; an old standalone filename and optimized-run comparison are historical, not current reproduction instructions.';newsentence=b'The maintained verifier uses explicit `check`/`req` exceptions rather than optimization-sensitive assertions; execute the recommended ordinary Python command. The old standalone filename and optimized-run comparison are historical, not current reproduction instructions.';assert orig.count(oldsentence)==1;revised=orig.replace(oldsentence,newsentence);assert revised.replace(newsentence,oldsentence)==orig
corr=receipt/'TRACE808-documentation-erratum';corr.mkdir();(corr/'prior-main-source.md').write_bytes(orig);(corr/'minimal.diff').write_text(''.join(difflib.unified_diff(orig.decode().splitlines(True),revised.decode().splitlines(True),fromfile='actual-main/'+source,tofile='corrected/'+source)))
sp='record/audits/legacy_review_source_snapshots.json';snap=file(sp);assert Path(sp).read_bytes()==read(MAIN,sp);rows={i:copy.deepcopy(v)for i,v in snap['claims'].items()if source in v.get('direct_source_sha256',{})};assert rows and 'BGS-TRACE-808'in rows;dump(corr/'prior-main-snapshot-rows.json',rows)
reviewpath=corr/'review.md';reviewpath.write_bytes((D/'audit-005fa-main-changed-research-ancestors-dense.md').read_bytes());(corr/'README.md').write_text('# Exact documentation-only correction TRACE808\n\n'+f'Actual final main {MAIN}, source prior SHA256 {sha(orig)}, corrected SHA256 {sha(revised)}, maintained verifier SHA256 {sha(vs)}. All math and claim contract unchanged. [Original exact main source](prior-main-source.md), [minimal diff](minimal.diff), [prior main snapshot rows](prior-main-snapshot-rows.json), [independent review](review.md). Safe ordinary and optimized import both preserved explicit check exceptions; no assertion-sensitive guards in exact maintained script. This is not a new proof claim or application upgrade.\n')
for i in rows:
 assert snap['claims'][i]['direct_source_sha256'][source]==sha(orig);snap['claims'][i]['direct_source_sha256'][source]=sha(revised);snap['claims'][i]['supplemental_source_documentation_review']=str(corr/'README.md')
Path(source).write_bytes(revised);dump(sp,snap)
err=file('record/errata.json');assert len(err['entries'])==117 and 'ERR-118'not in idx(err['entries']);err['entries'].append({'id':'ERR-118','title':'TRACE808 maintained verifier uses explicit exception guards','disposition':'Correct documentation-only claim of optimized Python rejection. Exact maintained check/req exceptions are optimization-independent; recommended reproduction remains ordinary Python. All proof numbers, predicates and verifier unchanged.','downstream':'No scientific dependency or status changes.','authority':str(corr/'README.md')});dump('record/errata.json',err)
# Write explicitly validated resolution surfaces.
dump('literature/external_dependencies.json',ex);dump('record/claim_integration_epochs.json',e);Path('computations/verification/wave2_integration_audit.py').write_text(guard);Path('computations/maintenance/tests/test_external_epoch_preservation.py').write_text(test)
for p,s in lean.items():Path(p).write_bytes(s)
dump('record/claim_verification_inventory.json',iv);report.parent.mkdir(parents=True);lines=['# Explicit final actual-main reviewed-source graph refresh','','Exact main '+MAIN+'; final reviewed research '+RESEARCH+'; common base '+BASE+'.','Preserve both immutable reviewed source caches '+pm['cache']+' and '+pr['cache']+'.','No new source observations, no application grade invented. Includes actual main Zehnder leaf, research Schensted leaf, all existing source contracts, explicit Roy/Sosh reviewed additional uses, and historical HSW/Popescu ancillary audit fields. 39 sealed +89 reviewed added identities. Exact graph recomputation follows.', '']
for x in plan['metadata_graph_deltas']:lines.append('- '+json.dumps(x,ensure_ascii=False,sort_keys=True))
report.write_text('\n'.join(lines)+'\n');dump(cachepath,cache);digest.write_text(sha(cachepath.read_bytes())+'  '+cachepath.name+'\n');dump('literature/metadata_audit.json',pointer)
# Preserve external epoch amendment/review actual bytes; generated surfaces from
# repository-authoritative renderers. No direct proof files other than scoped
# TRACE808 change above.
for script in ('render_bibliography.py','render_claim_registry.py','render_errata.py','render_research_views.py','render_status.py','render_results.py','render_manuscript_scope.py','render_appendix_a.py'):subprocess.run(['python3',str(Path('computations/maintenance')/script)],check=True)
for p in CONF:assert not any(x.startswith('<<<<<<< ')for x in Path(p).read_text().splitlines()),p
assert idx(file('record/claims.json')['claims'])==f;assert idx(file('record/errata.json')['entries'])|{} # all actual rows exact
assert all(idx(file('record/errata.json')['entries'])[x['id']]==x for x in load(MAIN,'record/errata.json')['entries'])
G=file('record/scientific_dependencies.json');edges={(d,i,'scientific-prerequisite')for i,v in f.items()for d in v['dependencies']};assert set(G['nodes'])==set(f)and {(z['from'],z['to'],z['type'])for z in G['edges']}==edges and len(G['edges'])==plan['counts']['combined_scientific_edges']
assert 'historical snapshot until rebuilt' in Path('manuscript/README.md').read_text()
for p in ('manuscript/BGS_unified.pdf','manuscript/current_snapshot.json'):assert Path(p).read_bytes()==read(MAIN,p)
# Exact prior canonical source delta, including new TeX inputs not present then.
old_delta=[p for p,h in oldmeta['source_sha256'].items()if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h];assert old_delta
for name in ('audit-005fa-main-changed-research-ancestors-dense.md','audit-feea-main-changed-research-ancestors-dense.md'):(receipt/name).write_bytes((D/name).read_bytes())
(receipt/'README.md').write_text(f'# Final exact actual-main and reviewed research reconciliation\n\nMain {MAIN}, reviewed research {RESEARCH}, base {BASE}, virtual tree {VIRTUAL}.\n\nAll 1589 latest-main claim/inventory rows and 128 research additions, exact proof and historical evidence, 117 actual main errata plus one authorized TRACE808 documentation-only ERR-118, 128 external identities (39+89), exact scientific graph and source review records preserved. No proof promotion or new research beyond frozen TRACE1790–1799. The source correction archives actual main prior bytes, diff, source-bound old snapshot row and exact independent review.\n\nLatest actual main PDF and receipt retained as historical after manuscript input changes. Prior independently published research canonical snapshot at https://github.com/ChurilovMaksim/BGS/blob/{PRIOR}/manuscript/BGS_unified.pdf has SHA {oldmeta["pdf_sha256"]}, {oldmeta["page_count"]} pages and [original receipt](prior-canonical-2d55a7a6-receipt.json). Changed recorded prior TeX inputs: {", ".join(old_delta)}. Normal exact-head canonical workflow remains mandatory. This local reconciliation is not remote CI or full Lean proof.\n')
git('add','-u');git('add','--',str(receipt),str(report),str(cachepath),str(digest));assert not git('diff','--name-only').strip()and not git('ls-files','--others','--exclude-standard').strip();TREE=git('write-tree').decode().strip()
def tree(r):return {z.split(b'\t')[1].decode():tuple(z.split(b'\t')[0].decode().split()[::2])for z in git('ls-tree','-rz',r).split(b'\0')if z}
TM,TQ,TF=map(tree,(MAIN,RESEARCH,TREE));assert set(TM)<=set(TF)and set(TQ)<=set(TF)
for tt in (TM,TQ):assert all(TF[p]==v for p,v in tt.items()if p.startswith(('evidence/','archive/evidence/')))
assets=g['assets'];assert all(TF[p]==TQ[p]for p in assets),[p for p in assets if TF[p]!=TQ[p]]
# Every actual main changed historical source path exact except authorized
# documentation correction; all other historical source and evidence untouched.
mc=g['mainchanges'];main_source_exceptions=[p for p in mc if p.startswith('mathematics/')and TF.get(p)!=TM.get(p)];assert set(main_source_exceptions)<={source},main_source_exceptions
ans=dict(local_only=True,main=MAIN,research=RESEARCH,base=BASE,virtual_tree=VIRTUAL,resolved_tree=TREE,conflicts_resolved=sorted(CONF),plan_sha256=sha(planfile.read_bytes()),counts=plan['counts']|{'combined_errata_with_documentation_correction':118},source_ancestry_review_status='four+four exact audits copied; final six source changes independently reviewed separately before publication',research_claims_added=len(newq),research_attachment_paths_exact=len(assets),parent_evidence_preserved=True,actual_main_errata_preserved=117,documentation_erratum='ERR-118',documentation_source_hashes={'prior':sha(orig),'corrected':sha(revised),'verifier':sha(vs)},documentation_snapshot_rows=sorted(rows),metadata_graph_changes=plan['metadata_graph_deltas'],metadata_ancillary_restored=plan['metadata_fields_restore'],epoch_partition=[39,89],prior_canonical_receipt=str(receipt/'prior-canonical-2d55a7a6-receipt.json'),main_pdf_and_receipt_historical=True,old_research_TeX_input_changes=old_delta,mandatory_exact_head_CI_run=False,pdf_published=False)
for side,ref in [('relative_main',MAIN),('relative_research',RESEARCH)]:ans[side]={'shortstat':git('diff','--shortstat',ref,TREE).decode().strip(),'paths':git('diff','--name-status',ref,TREE).decode().splitlines()}
dump(D/'consolidation-final-1d44a612-bb4d68-manifest.json',ans);print('FINAL LOCAL SOURCE TREE',TREE,'claims',len(f),'errata',118,'edges',len(edges),'external',len(ext),'assets',len(assets))
