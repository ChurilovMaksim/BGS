#!/usr/bin/env python3
import argparse,hashlib,json,pathlib,subprocess
p=argparse.ArgumentParser();p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--current',action='store_true');p.add_argument('--negative',action='store_true');a=p.parse_args()
M=json.loads(pathlib.Path(__file__).with_name('source-scope-hashes.json').read_text())
R=a.repo
def ck(x,m):
 if not x:raise ArithmeticError(m)
def h(x):return hashlib.sha256(x).hexdigest()
if a.negative:M['git'][next(iter(M['git']))]='0'*64
base=M['recovered_verified_baseline']
ck(subprocess.check_output(['git','-C',str(R),'show','-s','--format=%T',base]).decode().strip()==M['tree'],'baseline tree')
for p,v in M['git'].items():
 b=subprocess.check_output(['git','-C',str(R),'show',base+':'+p])
 ck(h(b)==v and (not a.current or (R/p).read_bytes()==b),'source hash mismatch '+p)
ck(h(subprocess.check_output(['git','-C',str(R),'show',base+':record/claims.json']))==M['registry_baseline_sha256'],'registry baseline hash')
print('exact baseline source files',len(M['git']),'PASS; registry SHA bound')
