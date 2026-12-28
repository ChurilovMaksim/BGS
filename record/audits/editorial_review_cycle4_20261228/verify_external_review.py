#!/usr/bin/env python3
"""Verify frozen project-source anchors for the fourth external review."""
import hashlib,json,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
REV='e64aee05132ff07b22a37e147d5c731850d3122d'
TREE='610b03216deae8167e93b95b10e27da67d2d608f'
def git(*a):return subprocess.check_output(['git','-C',str(ROOT),*a])
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    if git('rev-parse',REV+'^{tree}').decode().strip()!=TREE:raise ValueError('reviewed tree identity')
    count=0
    for sub in ('external','external_remaining'):
        d=json.loads((HERE/sub/'snapshot.json').read_text())
        expected={**d['source_sha256'],'record/claims.json':d['registry_sha256'],'literature/external_dependencies.json':d['external_registry_sha256']}
        for p,want in expected.items():
            if sha(git('show',REV+':'+p))!=want:raise ValueError('reviewed project source mismatch: '+p)
        count+=len(expected)
    old=json.loads(git('show',REV+':literature/metadata_audit.json'))
    rows=json.loads(git('show',REV+':'+old['cache']))['records']
    statuses={'unverified_application','unverified_exact_theorem','partial_theorem_review','verification_pending_in_project'}
    expected={r['id']:r['application_status'] for r in rows if r['application_status'] in statuses}
    census=json.loads((HERE/'external_remaining/census.json').read_text())
    observed={r['id']:r['original_status'] for r in census}
    if expected!=observed or len(census)!=19:raise ValueError('original application-gap census mismatch')
    print('PASS',count,'project source hashes and 19 original application-gap entries; external theorem application review remains separate.')
if __name__=='__main__':main()
