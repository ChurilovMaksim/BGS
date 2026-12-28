if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import t9_hardened as T, json, math, sys, time
from pathlib import Path
iv=json.loads(Path('b1_intervals.json').read_text())
B=0.1/(4*math.sqrt(2));K=B/2
for i in map(int,sys.argv[1:]):
    e0,e1=iv[i];R1=min(20,8+round(e1/4))*4*math.sqrt(2);x2=min(50,25+round(e1/2))
    a=T.run(e0,e1,B,K,R1,x2)
    assert all(r['valid'] for r in a)
    rho=max(r['rho'] for r in a)+1e-7;C=sum(r['C'] for r in a)*(1+1e-6)
    assert rho<1
    d=dict(idx=i,interval=[e0,e1],rho_padded=rho,C_padded=C,subcases=a)
    Path(f'hardened_{i:03d}.json').write_text(json.dumps(d,indent=2))
    print('RESULT',i,rho,C,flush=True)
