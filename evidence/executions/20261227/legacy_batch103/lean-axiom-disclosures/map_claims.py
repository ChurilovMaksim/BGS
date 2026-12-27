#!/usr/bin/env python3
"""Map native-decision source hits to historical scoped independent receipts."""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse, json, pathlib, subprocess, collections
p=argparse.ArgumentParser();p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--ref',default='8561e09137fc5021a2e8b57e95daf2eb669b8652');p.add_argument('--census',type=pathlib.Path,default=pathlib.Path(__file__).with_name('census.json'));a=p.parse_args()
def git(*args):return subprocess.check_output(['git','-C',str(a.repo),*args],text=True)
assert git('rev-parse',a.ref+'^{tree}').strip()=='7b011f85337a1b51507e927d28080f5e7e7bf475'
def get(f):return json.loads(git('show',a.ref+':'+f))
D=get('record/claims.json')['claims'];S=get('record/audits/legacy_review_source_snapshots.json')['claims'];J=json.loads(a.census.read_text());files=sorted({z['file'] for z in J['static_source']['token_hits'] if z['token']=='native_decide'});m={f:sorted(r['id'] for r in D if f in r['formalization']) for f in files};assert all(m.values());ids=sorted({i for v in m.values() for i in v});cache={};out=[]
for i in ids:
 f=S[i]['receipt']
 if f not in cache:cache[f]=get(f)
 r=next(x for x in cache[f]['claims'] if x['id']==i)
 out.append({'id':i,'receipt':f,**{k:r.get(k) for k in ('independent_analytic_review','finite_replay','finite_replay_status','audit')}})
assert len(files)==41 and len(ids)==51 and all(x['finite_replay'] and x['finite_replay_status']=='PASS' and x['independent_analytic_review']=='PASS_WITH_REGISTERED_SCOPE' for x in out)
print(json.dumps({'native_lexical_files':len(files),'direct_linked_claims':len(ids),'fresh_scoped_independent_proof_and_replay_pass':len(out),'map':m,'receipts':out,'boundary':'Direct links to modules containing lexical native_decide, not a proof-specific dependency map. Independent recorded scoped audits and finite controls are distinct from pure kernel proof.'},ensure_ascii=False,indent=2))
