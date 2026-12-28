if not __debug__:
 raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import argparse,subprocess,collections,json,hashlib
from pathlib import Path
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--pin',required=True);a=p.parse_args()
 def git(*x):return subprocess.check_output(['git','-C',str(a.repo),*x])
 raw=git('show',a.pin+':record/claims.json');C={x['id']:x for x in json.loads(raw)['claims']}
 d=collections.defaultdict(list)
 for x in C.values():
  for y in x.get('dependencies',[]):d[y].append(x['id'])
 root='BGS-TRACE-106';q=[root];seen={root}
 for x in q:
  for y in d[x]:
   if y not in seen:seen.add(y);q.append(y)
 direct=[dict(id=x,state=C[x]['state'],title=C[x]['title'],source=C[x]['source'],source_sha256=hashlib.sha256(git('show',a.pin+':'+C[x]['source'])).hexdigest()) for x in d[root]]
 print(json.dumps(dict(pin=a.pin,registry_sha256=hashlib.sha256(raw).hexdigest(),trace106_source_sha256=hashlib.sha256(git('show',a.pin+':'+C[root]['source'])).hexdigest(),direct=direct,transitive_count=len(q)-1,state_counts=collections.Counter(C[x]['state'] for x in q[1:])),indent=2))
if __name__=='__main__':main()
