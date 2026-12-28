#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import pathlib, argparse, subprocess, json, hashlib, re, io, zipfile
PIN='df9452b3320873632622e9da4f537dd44b7082f2'
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=pathlib.Path);a=p.parse_args()
 def git(*args):return subprocess.check_output(['git','-C',str(a.repo),*args])
 paths=git('ls-tree','-r','--name-only',PIN).decode().splitlines()
 objs=[l.split(' ',1) for l in git('rev-list','--objects','--all').decode().splitlines() if ' ' in l]
 sha=lambda b:hashlib.sha256(b).hexdigest()
 srcs=['computations/verification/lineN6/code/cert_core.py','computations/verification/lineN12/code/a_ops.py','computations/verification/lineN12/code/f_adapted.py','computations/verification/lineN12/SHA256_N12.txt','computations/verification/lineN12/logs/adapted_norm_t0.0_k0.45.json','evidence/executions/20261101/lineNgas/EXCLUDED.md','evidence/executions/20261101/lineNgas/excluded.json','evidence/executions/20261101/lineNgas/receipt.json','evidence/executions/20261101/lineNgas/manifests.log']
 hashes={s:sha(git('show',PIN+':'+s)) for s in srcs}
 ex=json.loads(git('show',PIN+':'+srcs[6]))['files']
 assert ex[0]['sha256']=='a4b36f30c1e75ffce8435c15190f2eebbe5faca49371b5af71e46987e3c10fe3' and ex[0]['bytes']==15699622
 assert ex[1]['sha256']=='c7f741182b9b92da8d887be32dacc32fabadc12021e1579ed2d2e5c72b962550'
 rec=json.loads(git('show',PIN+':'+srcs[7]))['sha256']
 assert srcs[1] in rec and srcs[2] in rec and rec[srcs[1]]==hashes[srcs[1]] and rec[srcs[2]]==hashes[srcs[2]]
 assert ex[0]['path'] not in paths and ex[1]['path'] not in paths
 pathlog=git('log','--all','--format=%H','--','*/adapted_norm_t0.0_k0.45.npz','*/a_ops.npz').decode().splitlines()
 pat=re.compile(r'(?:^|/)(?:adapted_norm[^/]*\.npz|a_ops\.npz|(?:phi|psi)[^/]*\.(?:npy|npz|json))$',re.I)
 matches=[x for x in objs if pat.search(x[1])]
 archives=[]
 for oid,path in objs:
  if not path.endswith('.npz'):continue
  size=int(git('cat-file','-s',oid))
  item=dict(oid=oid,path=path,size=size)
  if size<=10*1024**2:item['members']=zipfile.ZipFile(io.BytesIO(git('cat-file','blob',oid))).namelist()
  else:item['members']='skipped >10MiB'
  archives.append(item)
 out=dict(pin=PIN,shallow=git('rev-parse','--is-shallow-repository').decode().strip(),ref_count=len(git('for-each-ref','--format=%(refname)').splitlines()),reachable_commit_count=int(git('rev-list','--all','--count')),source_hashes=hashes,excluded_originals=ex[:2],exact_path_history=pathlog,reachable_candidate_paths=matches,all_reachable_npz=archives,other_tracked_array_paths=[p for p in paths if re.search(r'lineN(?:6|12|13|14|15|16|21)/.*\.(?:zip|tar|gz|bin|pkl|h5|hdf5|npy|npz)$',p)])
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
