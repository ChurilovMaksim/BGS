#!/usr/bin/env python3
"""Read-only exact final tree manifest; no repo writes or publication."""
import argparse,subprocess,json,hashlib,collections,re
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--tree',required=True);a=p.parse_args();R=a.root.resolve();D=a.out.parent.resolve()
main='2730f79783de8e573d14135bdd76330615722480';research='c183bd78a2b9ef9fb19e733e2fb3ef71e1d25162';base='91d25a6b39052faefd2650cfec09c28cf475b730';tree=a.tree
g=lambda *x:subprocess.check_output(['git','-C',str(R),*x]);load=lambda r,p:json.loads(g('show',r+':'+p));rows=lambda r:{x['id']:x for x in load(r,'record/claims.json')['claims']}
assert not g('diff','--name-only').strip() and not g('ls-files','--others','--exclude-standard').strip();assert g('rev-parse','HEAD').decode().strip()==main
M,H,B,T=map(rows,[main,research,base,tree]);new=set(H)-set(B);follow=set(T)-set(M)-new
assert len(M)==1589 and len(new)==98 and len(T)==1695 and follow=={f'BGS-TRACE-{k}' for k in range(1770,1778)}
assert all(T[k]==v for k,v in M.items()) and all(T[k]==H[k] for k in new)
assert new.isdisjoint(M)
def blobs(ref):
 return {path:(mode,typ,sha) for row in g('ls-tree','-r',ref).decode().splitlines() for meta,path in [row.split('\t',1)] for mode,typ,sha in [meta.split()]}
m,h,b,t=map(blobs,[main,research,base,tree]);upM={x for x,v in m.items() if b.get(x)!=v};upH={x for x,v in h.items() if b.get(x)!=v}
paths={H[i]['source'] for i in new}
for i in new:
 for k in ('evidence','verifiers','formalization'):paths.update(H[i].get(k,[]))
oldtree='2ea76bf68d2eb89aa9da3b7aba006f82e319f621'
allowed_changes={'computations/verification/verify_neumann_critical_rankone.py','mathematics/fixed-map/native_literal_heisenberg_uniform_deck_conditional_energy.md'}
changed_source_assets={x for x in paths if h.get(x)!=t.get(x)}
assert changed_source_assets<=allowed_changes
guardpath='computations/verification/verify_neumann_critical_rankone.py'
olddoc='mathematics/fixed-map/native_literal_heisenberg_uniform_deck_conditional_energy.md'
oldguard=b'if not __debug__:\n raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")\n'
newguard=b"if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n\n"
prior=g('show',oldtree+':'+guardpath);current=g('show',tree+':'+guardpath)
assert prior.count(oldguard)==1 and current==newguard+prior.replace(oldguard,b'',1)
prior=g('show',oldtree+':'+olddoc);current=g('show',tree+':'+olddoc)
oldurl=b'https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_sharp_one_copy_joint_holonomy_gap_and_bridge_coercivity.md'
newurl=oldurl.replace(b'91d25a6b39052faefd2650cfec09c28cf475b730',b'c69afca35684ba1fa7e8fe7f43104f14d7f8f7ed')
assert prior.count(oldurl)==1 and current==prior.replace(oldurl,newurl,1)
correction_paths=g('diff','--name-status',oldtree,tree).decode().splitlines()
allowed_correction_paths={'computations/verification/verify_neumann_critical_rankone.py','manuscript/appendix_a_claim_index.tex','manuscript/unified_sections/fixed_map_frontier.tex','mathematics/fixed-map/native_literal_heisenberg_uniform_deck_conditional_energy.md','record/audits/final_consolidation_20261227_link_guard_layout_corrections.md','record/manuscript_coverage.json'}
evidence_base='evidence/research/final_consolidation_20261227_predecessor_review/'
receipt_names={
 'README.md', 'audit-1590-1592-1594-independent.py', 'audit-consolidation-f8ceab94-incremental-dense.md',
 'audit-consolidation-predecessor66-dense.md', 'audit-consolidation-tree-independent.py',
 'audit-deposited-1590-1592-1594-neumann.md', 'audit-deposited-519-trace1600-1601-1605-alt.md',
 'audit-main-519-trace1584-1586-1589.md', 'audit-main-trace1596-1598-deck.md',
 'audit-trace1550-phase-lattice-replay.py', 'final-consolidation-1777-manifest.json',
 'audit-final-consolidation-1700-1703-deck.md',
 'audit-predecessor1587-1607-dense.md','audit-trace1566-distinct-neumann.md',
 'audit-trace1566-distinct-replay.py','audit-trace1587-sparse-refresh-replay.py',
 'audit-trace1607-one-step-replay.py','PredecessorSparseOneStepFinite.lean'}
expected_final_evidence_paths={evidence_base+x for x in receipt_names}
renderer='computations/maintenance/render_manuscript_scope.py'
concordance='manuscript/appendix_c_scope_concordance.tex'
assert {x.split('\t',1)[1] for x in correction_paths}==allowed_correction_paths|expected_final_evidence_paths|{renderer,concordance}
f8='f8ceab94ba7431aaf25dc4b249848df1e801a2ff'
prior_render=g('show',f8+':'+renderer);final_render=g('show',tree+':'+renderer)
insert=b'    "\xc5\x9a": r"\\\'{S}", "\xc5\xa1": r"\\v{s}", "\xe2\x80\xb2": r"\\ensuremath{\\prime}",\n'
assert final_render.count(insert)==1 and final_render.replace(insert,b'',1)==prior_render
receipt_hashes={x:hashlib.sha256(g('show',tree+':'+evidence_base+x)).hexdigest() for x in sorted(receipt_names)}
for x in receipt_names-{'README.md'}:
 assert (D/x).is_file() and hashlib.sha256((D/x).read_bytes()).hexdigest()==receipt_hashes[x],x

assert all(x in t for x in m) and all(x in t for x in h)
# Preserve both independently reviewed historical statuses; all exact research
# source/verification blobs are unchanged. Only derived views/explicit TeX
# append and one previously audited H209 conflict differ in overlapping sets.
for x in ('literature/external_dependencies.json','record/external_epoch_amendments.json'):assert h[x]==t[x]
for x in ('manuscript/BGS_unified.pdf','manuscript/current_snapshot.json'):assert m[x]==t[x]
assert 'historical snapshot until rebuilt' in g('show',tree+':manuscript/README.md').decode()
def stat(ref):return {'shortstat':g('diff','--shortstat',ref,tree).decode().strip(),'paths':g('diff','--name-status',ref,tree).decode().splitlines()}
review=load(tree,'literature/metadata_audit.json');cache=load(tree,review['cache']);assert len(cache['records'])==125
log=D/'consolidation-final-1777-gates.log';logtext=log.read_text() if log.exists() else '';gates=[]
for cmd,body in re.findall(r'^=== (.*?) ===\n(.*?)(?=^=== |\Z)',logtext,re.M|re.S):
 status=re.findall(r'^status=(\d+)$',body,re.M);gates.append(dict(command=cmd,status=int(status[-1]) if status else None))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files={name:sha(D/name) for name in ['consolidation-2730f79-c183bd78-manifest.json','neumann_integrate_inverse_winding.py','temporary-proof-branch-pdf-three-artifacts.workflow-draft.yml','resolve_bgs_consolidation_dryrun.py']}
if log.exists():files[log.name]=sha(log)
postlog=D/'consolidation-final-1777-post-layout-gates.log'
if postlog.exists():
 files[postlog.name]=sha(postlog)
 for cmd,body in re.findall(r'^=== (.*?) ===\n(.*?)(?=^=== |\Z)',postlog.read_text(),re.M|re.S):
  status=re.findall(r'^status=(\d+)$',body,re.M);gates.append(dict(command=cmd,status=int(status[-1]) if status else None,phase='post-correction'))
layoutlog=D/'consolidation-final-1777-typeset-layout5.log'
if layoutlog.exists():files[layoutlog.name]=sha(layoutlog)
quick=D/'consolidation-final-1777-exact-final-quick-gates.log'
if quick.exists():
 files[quick.name]=sha(quick)
 for cmd,body in re.findall(r'^=== (.*?) ===\n(.*?)(?=^=== |\Z)',quick.read_text(),re.M|re.S):
  status=re.findall(r'^status=(\d+)$',body,re.M);gates.append(dict(command=cmd,status=int(status[-1]) if status else None,phase='evidence-complete-final'))
finalbuild=Path('/tmp/bgs-consolidation-full-build-final/build_manifest.json')
typeset_receipt=json.loads(finalbuild.read_text()) if finalbuild.exists() else None
assert typeset_receipt and typeset_receipt['status']=='PASS'
assert typeset_receipt['sources_unchanged'] is True and typeset_receipt['forbidden_warnings']==[]
assert typeset_receipt['engine_kind']=='tectonic'
assert typeset_receipt['page_count']==2566
assert sha(finalbuild.parent/'BGS_unified.pdf')==typeset_receipt['pdf_sha256']
assert (finalbuild.parent/'BGS_unified.pdf').stat().st_size==typeset_receipt['pdf_bytes']
for rel,digest in typeset_receipt['source_sha256'].items():
 assert hashlib.sha256(g('show',tree+':'+rel)).hexdigest()==digest,('typeset source mismatch',rel)
files['final_nonpublish_build_manifest']=sha(finalbuild)
files['final_nonpublish_pdf']=typeset_receipt['pdf_sha256']
final_log=D/'consolidation-final-1777-typeset-final.log'
files[final_log.name]=sha(final_log)
freeze=D/'consolidation-final-1777-evidence-freeze-gates.log'
assert freeze.exists() and 'FINAL_GATE_FAILURE=0' in freeze.read_text()
files[freeze.name]=sha(freeze)
for cmd,body in re.findall(r'^=== (.*?) ===\n(.*?)(?=^=== |\Z)',freeze.read_text(),re.M|re.S):
 status=re.findall(r'^status=(\d+)$',body,re.M);gates.append(dict(command=cmd,status=int(status[-1]) if status else None,phase='permanent-evidence-freeze'))


if (D/'consolidation-final-1777-typeset.log').exists():files['consolidation-final-1777-typeset.log']=sha(D/'consolidation-final-1777-typeset.log')
out=dict(local_only=True,main=main,research_head_540=research,common_base=base,pre_inverse_resolved_tree='a5cf9c91a9248e241936aa1f7c54c93083ecc319',final_tree=tree,claim_count=len(T),main_preserved=len(M),research_added=len(new),final_followon_added=sorted(follow),all_research_ids=sorted(new),exact_research_source_evidence_verifier_lean_paths=sorted(paths),all_other_research_source_assets_unchanged=True,explicit_nonmathematical_correction_assets=sorted(changed_source_assets),exact_correction_paths_from_prior_review_tree=correction_paths,prior_review_tree=oldtree,pre_evidence_tree=f8,exact_evidence_receipt_hashes=receipt_hashes,final_nonpublish_typeset=typeset_receipt,main_upstream_changed_or_new=len(upM),main_upstream_identically_preserved=sum(m[x]==t[x] for x in upM),main_upstream_changed_only=sorted(x for x in upM if m[x]!=t[x]),research_upstream_changed_or_new=len(upH),research_upstream_identically_preserved=sum(h[x]==t[x] for x in upH),research_upstream_changed_only=sorted(x for x in upH if h[x]!=t[x]),no_deleted_paths_relative_to_either_head=True,external_registry_and_sealed_amendments_exact_research=True,pdf_and_receipt_exact_main=True,manuscript_readme_historical=True,metadata_identities=125,intermediate_graph_review='record/audits/metadata_cache_refresh_20261227_local_consolidation_2730f797_c183bd78/report.md',final_graph_review=review['review'],relative_main=stat(main),relative_research=stat(research),input_and_recent_log_hashes=files,gates=gates,full_repository_CI_run=False,canonical_PDF_published=False,resolved_specific_finite_controls=['TRACE1566','TRACE1587','TRACE1607'],outstanding_specific_finite_controls=[],final_signoff='Final exact-head mandatory independent GitHub scientific computation/logic/factual/content/layout/Lean checks, canonical pdfLaTeX publication and any protected-branch approvals remain required. Local nonpublish Tectonic pass and evidence-source review do not substitute for those checks. No remote writes conducted.')
a.out.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n');print('WROTE',a.out,len(gates),'gate receipts')
