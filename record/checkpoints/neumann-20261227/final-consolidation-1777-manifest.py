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
assert all(h.get(x)==t.get(x) for x in paths)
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
if (D/'consolidation-final-1777-typeset.log').exists():files['consolidation-final-1777-typeset.log']=sha(D/'consolidation-final-1777-typeset.log')
out=dict(local_only=True,main=main,research_head_540=research,common_base=base,pre_inverse_resolved_tree='a5cf9c91a9248e241936aa1f7c54c93083ecc319',final_tree=tree,claim_count=len(T),main_preserved=len(M),research_added=len(new),final_followon_added=sorted(follow),all_research_ids=sorted(new),exact_research_source_evidence_verifier_lean_paths=sorted(paths),all_research_source_assets_unchanged=True,main_upstream_changed_or_new=len(upM),main_upstream_identically_preserved=sum(m[x]==t[x] for x in upM),main_upstream_changed_only=sorted(x for x in upM if m[x]!=t[x]),research_upstream_changed_or_new=len(upH),research_upstream_identically_preserved=sum(h[x]==t[x] for x in upH),research_upstream_changed_only=sorted(x for x in upH if h[x]!=t[x]),no_deleted_paths_relative_to_either_head=True,external_registry_and_sealed_amendments_exact_research=True,pdf_and_receipt_exact_main=True,manuscript_readme_historical=True,metadata_identities=125,intermediate_graph_review='record/audits/metadata_cache_refresh_20261227_local_consolidation_2730f797_c183bd78/report.md',final_graph_review=review['review'],relative_main=stat(main),relative_research=stat(research),input_and_recent_log_hashes=files,gates=gates,full_repository_CI_run=False,canonical_PDF_published=False,final_signoff='Independent exact final tree audit and required exact-head GitHub checks remain mandatory. No remote writes conducted.')
a.out.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n');print('WROTE',a.out,len(gates),'gate receipts')
