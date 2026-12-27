#!/usr/bin/env python3
"""Local-only, narrowly authorized supplement for EXACT ACTUAL merged source.
Do not run on a prospective checkout. No claim status, contract, proof grade,
Lean code, TeX, old receipt, or remote mutation. Independent review receipt
must identify the *post-correction* doc SHA hashes if TRACE639 restored.
The earlier snapshot rows and pre-edit README are copied into new evidence.
"""
import argparse,copy,hashlib,json,os,subprocess
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--worktree',required=True);ap.add_argument('--main',required=True);ap.add_argument('--expected-tree',required=True);ap.add_argument('--independent-review',required=True);ap.add_argument('--independent-review-sha',required=True);ap.add_argument('--apply',action='store_true');a=ap.parse_args()
root=Path(a.worktree).resolve();assert 'prospective' not in str(root).lower(),'never use on unmerged prospective checkout';os.chdir(root)
def git(*args):return subprocess.check_output(['git',*args])
def sha(x):return hashlib.sha256(x).hexdigest()
def read(ref,p):return git('show',ref+':'+p)
def load(p):return json.loads(Path(p).read_text())
def dump(p,v):Path(p).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
assert git('rev-parse','HEAD').decode().strip()==a.main
assert git('write-tree').decode().strip()==a.expected_tree
assert not git('diff','--name-only').strip() and not git('ls-files','--others','--exclude-standard').strip()
expected={'BGS-FORMAL-001':'formalization/README.md','BGS-CAYLEY-005':'mathematics/open_questions.md','BGS-INFO-001':'mathematics/open_questions.md','BGS-RES-003':'mathematics/open_questions.md','BGS-TRACE-005':'mathematics/open_questions.md'}
coverage=json.loads(subprocess.check_output(['python3','computations/verification/legacy_audit_coverage.py']))
assert not coverage['changed_state_requires_review'] and not coverage['missing_current_source_snapshot']
assert coverage['changed_direct_source_or_contract_requires_review']=={i:[p]for i,p in expected.items()},coverage['changed_direct_source_or_contract_requires_review']
cur={x['id']:x for x in load('record/claims.json')['claims']};main={x['id']:x for x in json.loads(read(a.main,'record/claims.json'))['claims']}
for i in expected:assert cur[i]==main[i]
for i in set(expected)-{'BGS-FORMAL-001'}:assert cur[i]['state']=='open'
oldnote=Path(expected['BGS-FORMAL-001']).read_bytes();openq=Path('mathematics/open_questions.md').read_bytes();newnote=oldnote
needle=b'This does **not** prove the missing physical phase-shifter and matching-relay inputs, so TRACE-639 remains verification-pending.'
replacement=b'This finite lemma does **not** prove the physical phase-shifter and matching-relay inputs. TRACE-639\'s restored analytic reconstruction is separately reviewed in [the source-bound second review](../record/audits/legacy_batch95_20261227/trace639-second-review.md); its current registry state is proved within that exact scope.'
review639='record/audits/legacy_batch95_20261227/trace639-second-review.md'
restored=cur['BGS-TRACE-639']['state']=='proved' and main['BGS-TRACE-639']['state']=='proved'
if restored and needle in oldnote:
 assert oldnote.count(needle)==1 and Path(review639).is_file();assert Path(cur['BGS-TRACE-639']['source']).is_file()
 assert Path(review639).read_bytes()==read(a.main,review639) and Path(cur['BGS-TRACE-639']['source']).read_bytes()==read(a.main,cur['BGS-TRACE-639']['source'])
 newnote=oldnote.replace(needle,replacement)
report={'main':a.main,'pre_refresh_tree':a.expected_tree,'pre_formalization_readme_sha256':sha(oldnote),'post_formalization_readme_sha256':sha(newnote),'open_questions_sha256':sha(openq),'trace639_documentation_only':newnote!=oldnote,'trace639_current_state':cur['BGS-TRACE-639']['state'],'snapshot_ids':sorted(expected),'status_or_proof_contract_changed':False}
print(json.dumps(report,indent=2))
if not a.apply:raise SystemExit(0)
note=Path(a.independent_review);data=note.read_bytes();assert sha(data)==a.independent_review_sha
# Independent semantic review, not merely a hash acknowledgment, is required
# upstream. The script only verifies the receipt binds current exact bytes.
for s in (a.main,a.expected_tree,sha(newnote),sha(openq),*expected):assert s.encode()in data,s
folder=Path('evidence/research/final_consolidation_20261227_predecessor_review/reconciliation-'+a.main[:8]+'-e64aa744/documentation-source-freshness');assert not folder.exists();folder.mkdir(parents=True)
(folder/note.name).write_bytes(data);(folder/'formalization_README_before.md').write_bytes(oldnote);(folder/'formalization_README_actual_main.md').write_bytes(read(a.main,'formalization/README.md'));(folder/'open_questions_actual_main.md').write_bytes(read(a.main,'mathematics/open_questions.md'));(folder/'open_questions_reviewed.md').write_bytes(openq)
if newnote!=oldnote:Path('formalization/README.md').write_bytes(newnote)
snap='record/audits/legacy_review_source_snapshots.json';j=load(snap);oldj=copy.deepcopy(j);oldrows={i:copy.deepcopy(j['claims'][i])for i in expected};dump(folder/'prior_snapshot_rows.json',oldrows)
for i,p in expected.items():
 row=j['claims'][i];assert set(row['direct_source_sha256'])=={p};row['direct_source_sha256'][p]=sha(Path(p).read_bytes());row['supplemental_source_documentation_review']=str(folder/note.name)
 for k in ('receipt','contract_sha256'):assert row[k]==oldrows[i][k]
assert all(j['claims'][i]==oldj['claims'][i]for i in oldj['claims']if i not in expected)
dump(snap,j);dump(folder/'scope_manifest.json',report)
(folder/'README.md').write_text('# Exact documentation-only source freshness supplement\n\nIndependent receipt '+note.name+' SHA256 '+sha(data)+'. Prior snapshot rows and pre-correction documentation retained verbatim/raw where applicable. Exact source-only freshness for five listed documentation claims, no changed closure condition, state, proof contract, Lean census, or historical analytic proof grade. The optional restored TRACE639 wording is documentary, not a new analytic or full formal proof.\n')
post=json.loads(subprocess.check_output(['python3','computations/verification/legacy_audit_coverage.py']));assert not post['changed_direct_source_or_contract_requires_review'] and not post['changed_state_requires_review'] and not post['missing_current_source_snapshot']
git('add','--',snap,'formalization/README.md',str(folder));assert not git('diff','--name-only').strip()and not git('ls-files','--others','--exclude-standard').strip()
print('LOCAL exact source freshness tree',git('write-tree').decode().strip(),'five doc snapshots only, original receipt/contract preserved, no remote writes')
