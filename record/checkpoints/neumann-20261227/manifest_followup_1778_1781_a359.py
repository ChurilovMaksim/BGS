#!/usr/bin/env python3
"""Read-only exact Git-tree followup packet verification. Stdlib only."""
import collections, hashlib, importlib.util, json, os, re, subprocess
from pathlib import Path
D=Path('/workspace/shared/bgs-neumann-drafts')
W='/tmp/bgs-followup-a359fdf6'
BASE='35a21bc62bdc838f5c78f69eb963d498045ffe56'
OLD='42797dc936dbde6fb45293d2abbe2cadd3bf74a5'
NEW='8da266772975575620e205275f4ecd427f5f3564'
MAIN='a359fdf6e9a882bb3f2b9891f8c438ad1ff5874d'
RESEARCH='29f0d37718410631667795d46313f33066760dbe'
IDS={f'BGS-TRACE-{k}' for k in range(1778,1782)}
def git(*args):return subprocess.check_output(['git','-C',W,*args])
def raw(t,p):return git('show',t+':'+str(p))
def sha(x):return hashlib.sha256(x).hexdigest()
def get(t,p):return json.loads(raw(t,p))
def rows(t):return {x['id']:x for x in get(t,'record/claims.json')['claims']}
def files(t):return set(git('ls-tree','-r','--name-only','-z',t).decode().split('\0'))-{''}
def changed(a,b):return [dict(zip(('status','path'),l.split('\t',1))) for l in git('diff','--name-status',a,b).decode().splitlines()]
def exact(t,p,x):
 bytes_=raw(t,p);assert bytes_==x,p;return sha(bytes_)
assert git('rev-parse',BASE+'^{tree}').decode().strip()=='fe69229d0255b69e9b312ffe0d7bbb1dc3dd43de'
assert git('rev-parse','HEAD').decode().strip()==BASE
oldmain,oldresearch,before,after=map(rows,(MAIN,RESEARCH,BASE,NEW))
assert len(oldmain)==1589 and len(before)==1695 and len(after)==1699
assert set(after)-set(before)==IDS and all(after[k]==v for k,v in before.items())
assert all(after[k]==v for k,v in oldmain.items())
added_research=set(oldresearch)-set(oldmain)
assert len(added_research)==106 and all(after[k]==oldresearch[k] for k in added_research)
assert files(BASE)<=files(NEW)
assert changed(OLD,NEW)==[{'status':'M','path':p} for p in ['manuscript/appendix_a_claim_index.tex','manuscript/unified_sections/fixed_map_frontier.tex','record/manuscript_coverage.json']]
assert raw(BASE,'literature/external_dependencies.json')==raw(NEW,'literature/external_dependencies.json')
for p in ['ERRATA.md','manuscript/BGS_unified.pdf','manuscript/current_snapshot.json']:
 assert raw(BASE,p)==raw(NEW,p),p
oldp=get(BASE,'literature/metadata_audit.json')['cache'];newp=get(NEW,'literature/metadata_audit.json')['cache']
oldm,newm=get(BASE,oldp),get(NEW,newp)
oldr,newr=({x['id']:x for x in d['records']} for d in (oldm,newm))
assert oldr.keys()==newr.keys() and len(newr)==126
changes=[]
allowed={'direct_claim_dependencies','transitive_claim_dependencies','application_review','applicability_boundary'}
for key in sorted(newr):
 a,b=oldr[key],newr[key]; fields={k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
 assert fields<=allowed
 if fields & {'application_review','applicability_boundary'}:assert key=='EXT-POPESCU-2023'
 if not fields:continue
 delta={}
 for f in ('direct','transitive'):
  x,y=(set(r[f+'_claim_dependencies']) for r in (a,b));assert not x-y and y-x<=IDS
  assert (f!='direct' or not y-x or (key=='EXT-POPESCU-2023' and y-x=={'BGS-TRACE-1778','BGS-TRACE-1781'}))
  delta[f]=sorted(y-x)
 changes.append(dict(id=key,changed_fields=sorted(fields),**delta))
assert len(changes)==37
x,y=(get(t,'record/claim_integration_epochs.json') for t in (BASE,NEW))
assert all(x[k]==v for k,v in y.items() if k!='after_wave3')
xr,yr=({r['id']:r for r in z['after_wave3']} for z in (x,y));assert set(yr)-set(xr)==IDS and all(yr[k]==v for k,v in xr.items())
orig=D/'neumann_integrate_native_followup_1778_1781.py';adapt=D/'neumann_integrate_native_followup_1778_1781_a359_base.py'
assert orig.read_text().count('registry_metadata_20261227_trace1777.json')==2
assert orig.read_text().replace('registry_metadata_20261227_trace1777.json','registry_metadata_20261227_local_refresh_a359fdf6_29f0d377.json')==adapt.read_text()
spec=importlib.util.spec_from_file_location('integration',adapt);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
for p,h in mod.PRIMARY_SHAS.items():assert sha((D/p).read_bytes())==h,p
proofs={}
for cid,f,filename,*rest in mod.SPEC:
 p=mod.M/filename;proofs[str(p)]={'deposited_sha256':exact(NEW,p,mod.header((D/f).read_text(),cid).encode()),'reviewed_raw_sha256':mod.PRIMARY_SHAS[f],'only_transform':'exact registry banner insertion'}
for cid,f,filename,comp in mod.COMPANIONS:
 p=mod.M/filename;proofs[str(p)]={'deposited_sha256':exact(NEW,p,mod.header((D/f).read_text(),cid,comp).encode()),'reviewed_raw_sha256':mod.PRIMARY_SHAS[f],'only_transform':'exact companion banner insertion'}
evidence={str(mod.E/f):exact(NEW,mod.E/f,(D/f).read_bytes()) for f in mod.AUDITS}
lean={f'formalization/Bgs/{f}.lean':exact(NEW,f'formalization/Bgs/{f}.lean',(D/(f+'.lean')).read_bytes()) for f in mod.LEAN}
verifiers={}
for f,v in mod.VERIFIERS:
 p='computations/verification/'+v;verifiers[p]={'deposited_sha256':exact(NEW,p,mod.canonical_guard((D/f).read_text()).encode()),'reviewed_raw_sha256':mod.PRIMARY_SHAS[f],'only_transform':'canonical early fail-closed -O guard'}
keys=['Domokos2017','Domokos2023','BandeiraEtAl2023','CahillIversonMixon2024']
for p in ['literature/references.bib','manuscript/unified_bibliography.tex']:
 text=raw(NEW,p).decode();assert all(k in text for k in keys),p
log=(D/'followup-1778-1781-a359-gates.log').read_text();gates=re.findall(r'^=== ([^\n]+) ===\n.*?^status=(\d+)$',log,re.M|re.S); assert len(gates)==36 and set(v for _,v in gates)=={'0'} and 'FINAL_GATE_FAILURE=0' in log
layoutfiles=['followup-1778-1781-formatting.diff','followup-1778-1781-formatting-v2.diff','fix_followup_1778_1781_layout.py']
result={'scope':'TRACE1778–1781 independent reviewed follow-up; no external write, merge, or BGS universality conclusion', 'status':'source checkpoint; strict full typeset pending; exact remote CI not performed', 'base_commit':BASE,'base_tree':'fe69229d0255b69e9b312ffe0d7bbb1dc3dd43de','latest_main_lineage':MAIN,'prior_research_lineage':RESEARCH,'provisional_audited_tree':OLD,'staged_tree':NEW,'base_claim_count':len(before),'main_rows_exact':len(oldmain),'prior_research_additions_exact':len(added_research),'claim_count':len(after),'state_counts':dict(collections.Counter(v['state'] for v in after.values())),'new_rows':[after[k] for k in sorted(IDS)],'all_base_paths_retained':len(files(BASE)),'external_identity_contracts_byte_exact':126,'external_graph_changes':changes,'new_epoch_admissions_only':sorted(IDS),'contextual_bibliographic_keys_not_external_proof_identities':keys,'prior_errata_pdf_and_snapshot_byte_exact':True,'changes':[dict(z,sha256=sha(raw(NEW,z['path']))) for z in changed(BASE,NEW)],'layout_only_increment':changed(OLD,NEW),'generated_layout_artifact_hashes':{f:sha((D/f).read_bytes()) for f in layoutfiles},'exact_reviewed_original_source_sha256':mod.PRIMARY_SHAS,'proofs':proofs,'evidence':evidence,'lean_finite_kernels':lean,'verifiers':verifiers,'original_integration_script_sha256':sha(orig.read_bytes()),'adapted_script_sha256':sha(adapt.read_bytes()),'adaptation':'exactly two cache-pointer literal replacements; all proof/product logic unchanged','local_gates':dict(gates),'gate_log_sha256':sha((D/'followup-1778-1781-a359-gates.log').read_bytes())}
print(json.dumps(result,ensure_ascii=False,indent=2))
