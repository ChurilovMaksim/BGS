#!/usr/bin/env python3
"""Read-only exact immutable tree preservation and packet verification."""
from pathlib import Path
import collections,hashlib,importlib.util,json,re,subprocess
D=Path('/workspace/shared/bgs-neumann-drafts');W='/workspace/scratch/cc682add259f/bgs-followup-1790-1799'
BASE='8225ba9ffd8fbde181e066c29ede45aa940192b8';B_TREE='e9ef2cbb7753c296bab25365c4ae7158ec9883f6';OLD='97673684021e295b347ad27d31840bb358e3e221';NEW='69267514da0fac331be8f678e383ff3c0d4c8810'
E='evidence/research/neumann_native_radial_arithmetic_followup_20261227';M='mathematics/fixed-map';IDS={f'BGS-TRACE-{k}' for k in range(1790,1800)};LEAF='EXT-SCHENSTED-1961-LDS';POP='EXT-POPESCU-2023'
def git(*args):return subprocess.check_output(['git','-C',W,*args])
def raw(t,p):return git('show',t+':'+p)
def sha(x):return hashlib.sha256(x).hexdigest()
def get(t,p):return json.loads(raw(t,p))
def rows(t):return {x['id']:x for x in get(t,'record/claims.json')['claims']}
def files(t):return set(git('ls-tree','-r','--name-only','-z',t).decode().split('\0'))-{''}
def changed(a,b):return [dict(zip(('status','path'),l.split('\t',1))) for l in git('diff','--name-status',a,b).decode().splitlines()]
def exact(t,p,x):
 bytes_=raw(t,p);assert bytes_==x,p;return sha(bytes_)
assert git('rev-parse',BASE+'^{tree}').decode().strip()==B_TREE and git('rev-parse','HEAD').decode().strip()==BASE
before,after=map(rows,(BASE,NEW));assert len(before)==1707 and len(after)==1717 and set(after)-set(before)==IDS and all(after[k]==v for k,v in before.items())
a,b=({x['id']:x for x in get(t,'record/claim_verification_inventory.json')['claims']} for t in (BASE,NEW));assert len(a)==1707 and len(b)==1717 and all(a[k]==b[k] for k in a)
assert files(BASE)<=files(NEW)
assert changed(OLD,NEW)==[{'status':'M','path':p} for p in ['manuscript/appendix_a_claim_index.tex','manuscript/unified_sections/fixed_map_frontier.tex','record/manuscript_coverage.json']]
for p in ['ERRATA.md','manuscript/BGS_unified.pdf','manuscript/current_snapshot.json']:assert raw(BASE,p)==raw(NEW,p),p
ex0,ex1=(get(t,'literature/external_dependencies.json') for t in (BASE,NEW));oldex,newex=({z['id']:z for z in d['dependencies']} for d in (ex0,ex1));assert len(oldex)==126 and len(newex)==127 and set(newex)-set(oldex)=={LEAF} and all(newex[k]==v for k,v in oldex.items())
oldp=get(BASE,'literature/metadata_audit.json')['cache'];newp=get(NEW,'literature/metadata_audit.json')['cache'];oldm,newm=get(BASE,oldp),get(NEW,newp)
oldr,newr=({x['id']:x for x in d['records']} for d in (oldm,newm));assert set(newr)-set(oldr)=={LEAF} and len(newr)==127
changes=[];expected_direct={POP:{'BGS-TRACE-1792','BGS-TRACE-1793','BGS-TRACE-1794'},LEAF:{'BGS-TRACE-1796'}}
fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses');
for key in sorted(newr):
 b=newr[key];a=oldr.get(key,{})
 for f in fields:assert b['accepted_registry_fields'].get(f)==newex[key].get(f),(key,f)
 if key!=LEAF:
  changed_fields={k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)};assert changed_fields<={'direct_claim_dependencies','transitive_claim_dependencies','application_review'},(key,changed_fields)
  if 'application_review' in changed_fields:assert key==POP and b['application_review'].startswith(a['application_review'])
 else:changed_fields={'new reviewed identity'}
 direct={z['id'] for z in after.values() if key in z.get('external_dependencies',[])};closure=set(direct)
 while True:
  delta={z['id'] for z in after.values() if closure.intersection(z.get('dependencies',[]))}-closure
  if not delta:break
  closure.update(delta)
 tr=closure-direct;assert direct==set(b['direct_claim_dependencies']) and tr==set(b['transitive_claim_dependencies'])
 od=set(a.get('direct_claim_dependencies',[]));ot=set(a.get('transitive_claim_dependencies',[]));assert direct-od==expected_direct.get(key,set()) and not od-direct and not ot-tr and tr-ot<=IDS
 if direct!=od or tr!=ot:changes.append(dict(id=key,direct_added=sorted(direct-od),transitive_added=sorted(tr-ot),changed_fields=sorted(changed_fields)))
assert len(changes)==40
x,y=(get(t,'record/claim_integration_epochs.json') for t in (BASE,NEW));assert all(x[k]==v for k,v in y.items() if k not in ('after_wave3','external_dependency_extension'));xr,yr=({r['id']:r for r in z['after_wave3']} for z in (x,y));assert set(yr)-set(xr)==IDS and all(yr[k]==v for k,v in xr.items())
ea,eb=x['external_dependency_extension'],y['external_dependency_extension'];assert eb['added_ids']==ea['added_ids']+[LEAF] and len(eb['added_ids'])==88 and eb['historical_registry']==ea['historical_registry'] and eb['scope'].startswith(ea['scope']) and eb['source_reviews'][:len(ea['source_reviews'])]==ea['source_reviews']
# Exact narrow allowlist and test count changes, all other old code unchanged.
p='computations/verification/wave2_integration_audit.py';a=raw(BASE,p).decode();b=raw(NEW,p).decode();assert a.count("'EXT-NISSIM-2026-WEINGARTEN'}")==1 and a.replace("'EXT-NISSIM-2026-WEINGARTEN'}","'EXT-NISSIM-2026-WEINGARTEN',\n             'EXT-SCHENSTED-1961-LDS'}")==b
p='computations/maintenance/tests/test_external_epoch_preservation.py';a=raw(BASE,p).decode();b=raw(NEW,p).decode();assert a.count('(39,87)')==2 and a.replace('(39,87)','(39,88)')==b
vpath=D/'native-radial-arithmetic-1790-1799-frozen-inputs.json';v=json.loads(vpath.read_bytes());assert v['freeze_approved'] and len(v['sha256'])==68 and sha(vpath.read_bytes())=='fd2b39497a124dd3677b1eece574452c5461518618270da5317400263b3d3b51'
p=D/'neumann_integrate_native_followup_1778_1781_a359_base.py';spec=importlib.util.spec_from_file_location('preserved_integration_renderer',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);assert sha(p.read_bytes())=='0119fa0feaadf68138363bb0b2c838cb37cef21fa9ee76cbc310a9be1d9a91c3'
for p,h in v['sha256'].items():assert sha((D/p).read_bytes())==h,p
proofs={};audits={};lean={};verifiers={}
def archive(dest,src,transform=None):return {'deposited_sha256':exact(NEW,dest,transform((D/src).read_text()).encode() if transform else (D/src).read_bytes()),'reviewed_raw_sha256':v['sha256'][src]}
for x in v['claims']:
 cid=x['id'];p=M+'/'+x['proof'];src=x.get('source_file',x['proof']);proofs[p]=archive(p,src,lambda text:m.header(text,cid))
 for z in x['companions']:
  p=M+'/'+z['dest'];proofs[p]=archive(p,z['file'],lambda text:m.header(text,cid,z['scope']))
 for f in x['evidence']:p=E+'/'+f;audits[p]=archive(p,f)
 for z in x['lean']:f=z+'.lean';p='formalization/Bgs/'+f;lean[p]=archive(p,f)
 for z in x['verifiers']:p='computations/verification/'+z['dest'];verifiers[p]=archive(p,z['file'],m.canonical_guard)
for src,dest in v['archival_evidence'].items():p=E+'/'+dest;audits[p]=archive(p,src)
admission=json.loads((D/'schensted-1796-external-admission.json').read_bytes());assert newex[LEAF]==admission['row'];assert newr[LEAF]['application_review']==admission['record']['application_review'];assert exact(NEW,admission['source_attribution_path'],(D/admission['source_attribution_file']).read_bytes())==v['sha256'][admission['source_attribution_file']]
for p in ['literature/references.bib','literature/bibliography.md','manuscript/unified_bibliography.tex']:assert raw(NEW,p).decode().count('10.4153/CJM-1961-015-3')==1,p
assert len(proofs)==14 and len(lean)==10
for cid in IDS:
 q=list(after[cid]['dependencies']);seen=set()
 while q:
  k=q.pop()
  if k not in seen:seen.add(k);q.extend(after[k]['dependencies'])
 assert not seen.intersection({'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'})
log=(D/'native-radial-arithmetic-1790-1799-gates.log').read_text();gates=re.findall(r'^=== ([^\n]+) ===\n.*?^status=(\d+)$',log,re.M|re.S);assert set(k for _,k in gates)=={'0'} and 'FINAL_GATE_FAILURE=0' in log
layoutfiles=['native-radial-arithmetic-1790-1799-layout-v1.diff','native-radial-arithmetic-1790-1799-layout-v2.diff','native-radial-arithmetic-1790-1799-layout-v3.diff','native-radial-arithmetic-1790-1799-layout-v4.diff','fix_native_radial_layout_v1.py','fix_native_radial_layout_v2.py','fix_native_radial_layout_v3.py','fix_native_radial_layout_v4.py']
result={'scope':'TRACE1790–1799 independent scoped radial compatible trace, arithmetic phase, pin-information and fixed arithmetic cover followup; no remote writes; no actual pinned BGS conclusion','status':'exact staged tree checkpoint, local gates PASS, suffix strict typeset PASS; full strict Tectonic and exact remote CI separate','base_commit':BASE,'base_tree':B_TREE,'provisional_tree':OLD,'staged_tree':NEW,'base_claim_count':len(before),'base_rows_preserved_exact':len(before),'base_inventory_rows_preserved_exact':1707,'claims_count':len(after),'state_counts':dict(collections.Counter(z['state'] for z in after.values())),'new_rows':[after[k] for k in sorted(IDS)],'all_base_paths_retained':len(files(BASE)),'previous_external_identity_contracts_byte_equal_fields':126,'new_exact_source_identity':newex[LEAF],'new_external_epoch_admissions_only':[LEAF],'exact_allowlist_and_test_count_delta':'single explicit Schensted ID and exactly two 39/88 expected positive counts, no removed negative predicate','external_graph_changes':changes,'new_epoch_admissions_only':sorted(IDS),'prior_errata_pdf_and_snapshot_byte_exact':True,'changes':[dict(z,sha256=sha(raw(NEW,z['path']))) for z in changed(BASE,NEW)],'layout_only_increment':changed(OLD,NEW),'generated_layout_artifact_hashes':{f:sha((D/f).read_bytes()) for f in layoutfiles},'exact_frozen_input_manifest_sha256':sha(vpath.read_bytes()),'exact_reviewed_original_source_sha256':v['sha256'],'proofs':proofs,'audit_and_archival_evidence':audits,'lean_finite_kernels':lean,'verifiers':verifiers,'local_gates':dict(gates),'gate_log_sha256':sha((D/'native-radial-arithmetic-1790-1799-gates.log').read_bytes())}
print(json.dumps(result,ensure_ascii=False,indent=2))
