"""Read-only, stock-registry graph impact plan: no proof judgements or edits."""
import argparse,hashlib,json
from pathlib import Path
from collections import defaultdict,deque
def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--root',required=True,type=Path);x=a.parse_args();r=x.root.resolve()
    data=(r/'record/claims.json').read_bytes();claims=json.loads(data)['claims']
    ptr=json.loads((r/'literature/metadata_audit.json').read_bytes())
    cache=(r/ptr['cache']).read_bytes()
    if hashlib.sha256(cache).hexdigest()!=(r/ptr['digest']).read_text().split()[0]:raise ValueError('bad metadata cache digest')
    records=json.loads(cache)['records'];rev=defaultdict(set);direct=defaultdict(set)
    for c in claims:
        for i in c.get('dependencies',[]):rev[i].add(c['id'])
        for i in c.get('external_dependencies',[]):direct[i].add(c['id'])
    changed=[]
    for o in records:
        i=o['id'];d=direct[i];cl=set(d);q=deque(d)
        while q:
            for j in rev[q.popleft()]-cl:cl.add(j);q.append(j)
        trans=cl-d; od=set(o['direct_claim_dependencies']);ot=set(o['transitive_claim_dependencies'])
        if od!=d or ot!=trans:
            changed.append(dict(id=i,add_direct=sorted(d-od),add_transitive=sorted(trans-ot),remove_direct=sorted(od-d),remove_transitive=sorted(ot-trans)))
    print(json.dumps(dict(scope='read-only graph difference; prior identity/application status is NOT re-reviewed or promoted',
      registry_sha256=hashlib.sha256(data).hexdigest(),prior_cache_sha256=hashlib.sha256(cache).hexdigest(),
      prior_sources=len(records),changed_count=len(changed),changed=changed),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
