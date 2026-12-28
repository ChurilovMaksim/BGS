#!/usr/bin/env python3
"""Check exact project-source anchors for the third editorial review cycle."""
import hashlib,json,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
REV='e64aee05132ff07b22a37e147d5c731850d3122d'
TREE='610b03216deae8167e93b95b10e27da67d2d608f'
def git(*a):return subprocess.check_output(['git','-C',str(ROOT),*a])
def read(p):return git('show',REV+':'+p)
def sha(b):return hashlib.sha256(b).hexdigest()
def need(c,m):
    if not c:raise ValueError(m)
def main():
    need(git('rev-parse',REV+'^{tree}').decode().strip()==TREE,'source tree')
    ext=json.loads((HERE/'external/snapshot.json').read_text())
    for p,want in {**ext['source_sha256'],'record/claims.json':ext['registry_sha256'],'literature/external_dependencies.json':ext['external_registry_sha256']}.items():
        need(sha(read(p))==want,'external review hash: '+p)
    m=json.loads((HERE/'lean_constituents/constituent_mapping.json').read_text())
    raw=read('record/claims.json');need(sha(raw)==m['registry_sha256'],'registry SHA')
    by_id={r['id']:r for r in json.loads(raw)['claims']}
    count=0
    for claim in m['claims']:
        row=by_id[claim['claim_id']]
        need(sha(json.dumps(row,sort_keys=True,ensure_ascii=False).encode())==claim['claim_contract_sha256'],claim['claim_id']+' contract')
        need(sha(read(claim['primary_source']))==claim['primary_source_sha256'],claim['claim_id']+' proof source')
        for d in claim['declarations']:
            source=read(d['source'])
            need(sha(source)==d['source_sha256'] and d['source'] in row['formalization'],d['declaration']+' source link')
            line=d['line'];text='\n'.join(source.decode().splitlines()[line-1:])
            need(text.startswith(d['statement']),d['declaration']+' statement locator')
            count+=1
    print('PASS',len(ext['source_sha256']),'external-review proof hashes;',len(m['claims']),'claim contracts;',count,'Lean declaration anchors. Semantic review is separate.')
if __name__=='__main__':main()
