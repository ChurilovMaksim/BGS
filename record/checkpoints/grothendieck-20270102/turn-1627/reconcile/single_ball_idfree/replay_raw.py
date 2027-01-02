from pathlib import Path
import hashlib,subprocess,sys,json,os
R=Path('raw');O=Path('fresh');O.mkdir(exist_ok=True)
H=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
rows=[]
for base,name,expected,lean,leanlog in [
 ('packet-1556/root_occupancy','verify_boolean_occupancy.py','finite.json','BooleanOccupancyFinite.lean','lean.log'),
 ('packet-1556/half/result','verify_boolean_occupancy_peer.py','boolean_peer.json',None,None),
 ('packet-1618/half/result','verify_single_ball_first_entry.py','single_ball_first_entry.json','SingleBallFirstEntryFinite.lean','single_ball_first_entry_lean.log'),
 ('packet-1618/half/result','verify_canonical_short_palm.py','canonical_short_palm.json',None,None),
 ('packet-1618/half/result','verify_local_block_grid.py','local_block_grid_finite.json','LocalBlockGridFinite.lean','local_block_grid_lean.log')]:
 p=R/base
 for suffix,args,target in [('normal',[sys.executable,name],expected),('OO',[sys.executable,'-OO',name],expected)]+([('lean',['/tmp/lean4331/bin/lean','-DwarningAsError=true',lean],leanlog)] if lean else []):
  z=subprocess.run(args,cwd=p,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
  f=O/(Path(name).stem+'_'+suffix+'.log');f.write_bytes(z.stdout)
  same=f.read_bytes()==(p/target).read_bytes();rows.append({'name':name,'mode':suffix,'exit':z.returncode,'sha256':H(f),'exact_raw_stdout':same,'raw_expected_sha256':H(p/target)})
  print(name,suffix,z.returncode,same,flush=True)
(O/'receipt.json').write_text(json.dumps(rows,indent=2)+'\n')
sys.exit(any(r['exit']!=0 or not r['exact_raw_stdout'] for r in rows))
