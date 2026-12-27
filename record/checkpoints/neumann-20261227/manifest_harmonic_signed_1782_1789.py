#!/usr/bin/env python3
"""Read-only exact immutable tree preservation and packet verification."""
from pathlib import Path
import collections,hashlib,importlib.util,json,re,subprocess
D=Path('/workspace/shared/bgs-neumann-drafts');W='/workspace/scratch/cc682add259f/bgs-followup-1782-1786'
BASE='57de5e067f29bbdf054693fab5e3f5634b399a37';B_TREE='8da266772975575620e205275f4ecd427f5f3564';OLD='871ed61544b22b4c4ea29ea1df0b28d085f60f61';NEW='814a318db319a5ff62e031d397986e8c7ad72f67'
E='evidence/research/neumann_harmonic_signed_followup_20261227';M='mathematics/fixed-map';IDS={f'BGS-TRACE-{k}' for k in range(1782,1790)}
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
before,after=map(rows,(BASE,NEW));assert len(before)==1699 and len(after)==1707 and set(after)-set(before)==IDS and all(after[k]==v for k,v in before.items())
assert files(BASE)<=files(NEW)
assert changed(OLD,NEW)==[{'status':'M','path':p} for p in ['manuscript/appendix_a_claim_index.tex','manuscript/unified_sections/fixed_map_frontier.tex','record/manuscript_coverage.json']]
assert raw(BASE,'literature/external_dependencies.json')==raw(NEW,'literature/external_dependencies.json')
for p in ['ERRATA.md','manuscript/BGS_unified.pdf','manuscript/current_snapshot.json']:
 assert raw(BASE,p)==raw(NEW,p),p
oldp=get(BASE,'literature/metadata_audit.json')['cache'];newp=get(NEW,'literature/metadata_audit.json')['cache'];oldm,newm=get(BASE,oldp),get(NEW,newp)
oldr,newr=({x['id']:x for x in d['records']} for d in (oldm,newm));assert oldr.keys()==newr.keys() and len(newr)==126
changes=[]
for key in sorted(newr):
 a,b=oldr[key],newr[key];fields={k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)};assert fields<={'transitive_claim_dependencies'},(key,fields)
 if fields:
  x,y=(set(r['transitive_claim_dependencies']) for r in (a,b));assert not x-y and y-x<=IDS
  changes.append(dict(id=key,transitive_added=sorted(y-x)))
assert len(changes)==47
x,y=(get(t,'record/claim_integration_epochs.json') for t in (BASE,NEW));assert all(x[k]==v for k,v in y.items() if k!='after_wave3');xr,yr=({r['id']:r for r in z['after_wave3']} for z in (x,y));assert set(yr)-set(xr)==IDS and all(yr[k]==v for k,v in xr.items())
manifest=D/'harmonic-signed-1782-1789-frozen-inputs.json';v=json.loads(manifest.read_bytes());assert v['freeze_approved'] and len(v['sha256'])==59 and sha(manifest.read_bytes())=='af016b294dd29c5a6894fca948af43418e0e4202f128e082da9d9cf917c31d25'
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
assert len(proofs)==13 and len(lean)==9 and len(verifiers)==11
for cid in IDS:
 q=list(after[cid]['dependencies']);seen=set()
 while q:
  k=q.pop()
  if k not in seen:seen.add(k);q.extend(after[k]['dependencies'])
 assert not seen.intersection({'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'})
log=(D/'harmonic-signed-1782-1789-gates.log').read_text();gates=re.findall(r'^=== ([^\n]+) ===\n.*?^status=(\d+)$',log,re.M|re.S);assert len(gates)==44 and set(k for _,k in gates)=={'0'} and 'FINAL_GATE_FAILURE=0' in log
layoutfiles=['harmonic-signed-1782-1789-layout-v1.diff','harmonic-signed-1782-1789-layout-v2.diff','harmonic-signed-1782-1789-layout-v3.diff','fix_harmonic_signed_layout.py','fix_harmonic_signed_layout_v2.py','fix_harmonic_signed_layout_v3.py']
result={'scope':'TRACE1782–1789 independent scoped harmonic, first-clock, signed phase, fixed Laplace followup; no remote writes; no actual pinned BGS conclusion','status':'exact staged tree checkpoint, 44 prelayout gates PASS, suffix strict typeset PASS; full strict Tectonic and exact remote CI separate','base_commit':BASE,'base_tree':B_TREE,'provisional_tree':OLD,'staged_tree':NEW,'base_claim_count':len(before),'base_rows_preserved_exact':len(before),'claims_count':len(after),'state_counts':dict(collections.Counter(z['state'] for z in after.values())),'new_rows':[after[k] for k in sorted(IDS)],'all_base_paths_retained':len(files(BASE)),'external_identity_contracts_byte_exact':126,'external_graph_changes':changes,'new_epoch_admissions_only':sorted(IDS),'prior_errata_pdf_and_snapshot_byte_exact':True,'changes':[dict(z,sha256=sha(raw(NEW,z['path']))) for z in changed(BASE,NEW)],'layout_only_increment':changed(OLD,NEW),'generated_layout_artifact_hashes':{f:sha((D/f).read_bytes()) for f in layoutfiles},'exact_frozen_input_manifest_sha256':sha(manifest.read_bytes()),'exact_reviewed_original_source_sha256':v['sha256'],'proofs':proofs,'audit_and_archival_evidence':audits,'lean_finite_kernels':lean,'verifiers':verifiers,'local_gates':dict(gates),'gate_log_sha256':sha((D/'harmonic-signed-1782-1789-gates.log').read_bytes())}
print(json.dumps(result,ensure_ascii=False,indent=2))
