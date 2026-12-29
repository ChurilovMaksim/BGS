import argparse, json, sys, time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--scratch',required=True,type=Path);p.add_argument('--start',type=int,required=True);p.add_argument('--end',type=int,required=True);p.add_argument('--out',type=Path,required=True)
a=p.parse_args()
sys.path.insert(0,str(a.scratch/'N15/code'))
import c3_mid as C
if len(C.jobs)!=1560:raise RuntimeError('unexpected job census')
print('jobs',len(C.jobs),'M',C.M,'eps_c',C.eps_c,'kap_der',C.kap_der,'KAP',C.KAP,'etaT',C.etaT,'|T|_F',C.nT,'npsi',C.npsi,'eps_p',C.eps_p,'RADT',C.RADT,'Lip2',C.Lip2,flush=True)
if C.etaT>=1 or abs(C.psiPhi)<=C.eps_p or C.kap_der>=5.879e-14:raise RuntimeError('invalid arithmetic constants')
if a.out.exists():raise RuntimeError('output exists')
with a.out.open('w') as f:
 for k in range(a.start,a.end):
    kind,name,h,sg,G,e=C.jobs[k];t0=time.monotonic();w=C.window(*e)
    f.write(json.dumps(dict(k=k,kind=kind,name=name,h=h,s=sg,G=G,e=list(e),A=w[0],B=w[1],secs=round(time.monotonic()-t0,2)))+'\n');f.flush()
    if k%25==0: print(k,kind,name,G,w[0]['rad'],w[1]['rad'],round(time.monotonic()-t0,2),flush=True)
