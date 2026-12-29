from pathlib import Path
import hashlib,json,subprocess as s,collections
B='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6';M='2f1a41217ee7909469028b35c7749d225d13de2a';S='a49b28d16818bf8181c29a383126daa0d7007a81';C='71469155eb44a049ea677bf0cdce25163672184a';D=Path('/workspace/shared/hilbert/dec29/handoff/reconcile')
g=lambda *args:s.check_output(['git',*args]);j=lambda c,p:json.loads(g('show',c+':'+p))
def ls(c):return {r.split('\t',1)[1]:r.split('\t',1)[0] for r in g('ls-tree','-r',c).decode().splitlines()}
b,m,x,u=map(ls,[B,M,S,C]);srcs=set(b)|set(m)|set(x);main={p for p in srcs if b.get(p)!=m.get(p)};stage={p for p in srcs if b.get(p)!=x.get(p)};inter=main&stage
dmain={p for p in main-stage if m.get(p)!=u.get(p)};dstage={p for p in stage-main if x.get(p)!=u.get(p)}
print('diffparent',dmain,dstage,flush=True)
sharedreadmes={'README.md','README.ru.md','manuscript/README.md','mathematics/results.md'} # Generated science-updated views may also need current-main numerical state.
assert dmain=={'manuscript/README.md'} and dstage<=sharedreadmes
readme=g('show',M+':manuscript/README.md')
assert readme.count(b'The recorded TeX input hashes match the checked-in source.')==1
assert g('show',C+':manuscript/README.md')==readme.replace(b'The recorded TeX input hashes match the checked-in source.',b'**The TeX inputs have changed since this build.** The PDF is a historical snapshot until rebuilt.')
assert {p for p in set(u)|set(b) if p not in main|stage and b.get(p)!=u.get(p)}=={'evidence/source_metadata/registry_metadata_20261229_editorial_science_2208.json','evidence/source_metadata/registry_metadata_20261229_editorial_science_2208.sha256','record/audits/editorial_science_union_2208_20261229/bibliographic_union.md'}
p='record/claims.json';rb,rm,rs,ru=[j(c,p)['claims'] for c in [B,M,S,C]]
assert ru==rm+rs[len(rb):] and rs[:len(rb)]==rb and len(ru)==2145;am=[(v['id'],[k for k in v.keys()|w.keys() if v.get(k)!=w.get(k)]) for v,w in zip(rm,rb) if v!=w]
p='literature/external_dependencies.json';eb,em,es,eu=[j(c,p)['dependencies'] for c in [B,M,S,C]];assert eu==em+es[len(eb):] and len(eu)==168
meta='literature/metadata_audit.json';cache=lambda c:{x['id']:x for x in j(c,j(c,meta)['cache'])['records']};mb,mm,ms,mu=map(cache,[B,M,S,C]);nonimpact=lambda row:{k:v for k,v in row.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')}
for i,rec in mu.items():assert nonimpact(rec)==nonimpact(mm.get(i,ms.get(i)))
p='formalization/Bgs.lean';get=lambda c,p:g('show',c+':'+p).decode().splitlines(); b0,m0,s0,u0=(get(c,p) for c in [B,M,S,C]);assert collections.Counter(u0)==collections.Counter(s0)+collections.Counter(set(m0)-set(b0))
# Reproduce automatic text merge for scientific current chapters/ledger; merge-file stdout only, no file mutation.
from tempfile import TemporaryDirectory
clean=['manuscript/unified_sections/fixed_map_frontier.tex','record/claim_ledger.md','computations/maintenance/verify_workspace.py','computations/verification/scientific_registry_audit.py']
with TemporaryDirectory() as td:
 for path in clean:
  fs=[]
  for n,c in enumerate([S,B,M]):
   f=Path(td)/str(n);f.write_bytes(g('show',c+':'+path));fs.append(str(f))
  assert s.check_output(['git','merge-file','-p',*fs])==g('show',C+':'+path),path
flint=['computations/verification/cayley_frobenius_extension.py','computations/verification/verify_marked_aperture_clark_transport.py']
for f in flint:assert m[f]==u[f] and x.get(f)==b.get(f)
report={'scope':'separate local exact-tree reconciliation; not hosted CI, not a new strict PDF','common_ancestor':B,'editorial_parent':M,'science_parent':S,'merged_tree':C,'main_paths_changed':len(main),'science_paths_changed':len(stage),'shared_paths':sorted(inter),'editorial_exclusive':len(main-stage),'science_exclusive':len(stage-main),'editorial_exclusive_changed':sorted(dmain),'science_exclusive_regenerated_views':sorted(dstage),'main_claim_rows_kept':len(rm),'original_rows_modified_by_merged_editorial':am,'new_science_rows_appended':len(ru)-len(rm),'claim_count':len(ru),'external_count':len(eu),'editorial_only_flint_modules':{k:m[k].split()[-1] for k in flint},'clean_three_way_files':clean,'prior_imports':len(b0),'editorial_new_imports':len(set(m0)-set(b0)),'scientific_new_imports':len(set(s0)-set(b0)),'published_merges':0}
(D/'union_provenance.json').write_text(json.dumps(report,indent=2)+'\n');print({k:v for k,v in report.items() if k not in ['shared_paths','original_rows_modified_by_merged_editorial','editorial_only_flint_modules','clean_three_way_files']})
