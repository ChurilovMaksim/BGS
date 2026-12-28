if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import sys,pathlib,json,numpy as np
sys.path.insert(0,'/tmp/legacy-recheck307/N6/code')
import cert_core as C
from flint import arb,acb,ctx
ctx.prec=128
P=pathlib.Path('/tmp/legacy-recheck326')
z=np.load(P/'N12/logs/a_ops.npz');MS=z['MS'];NS=list(map(int,z['NS']));COEF=z['COEF0'];RAD=arb(float(z['RAD']))
u=arb(2)**-53;D=C.D;K=C.K;nb=D//K
assert D==495 and K==55 and NS==sorted(set(n for i,n in C.blocks))
by={}
# Check actual binary64 entries enclose exact defined Arb blocks via intrinsic input radius plus mid rounding.
count=0;maxratio=0.0
for (i,n),(j,B) in C.blocks.items():
    i0=C.idx[i]*K;j0=C.idx[j]*K
    key=(NS.index(n),i0//K,j0//K);assert key not in by;by[key]=True
    for a in range(K):
        for b in range(K):
            m=acb(complex(MS[key[0],i0+a,j0+b]));v=B[a,b]
            rr=v.real.rad()+v.imag.rad()
            assert rr <= RAD*(1+arb('1e-12')) # RADT 1.01 padding covers this
            # component float midpoint rounding is included in N15 KAP; exact Arb check for this generated cache.
            assert abs(v-m)<=RAD*(1+arb('1e-12'))+2*u*abs(m)+arb('1e-300'),(key,a,b)
            count+=1
for k,n in enumerate(NS):
    for i in range(nb):
        for j in range(nb):
            if (k,i,j) not in by: assert np.count_nonzero(MS[k,i*K:(i+1)*K,j*K:(j+1)*K])==0
    w=C.wa(4,n);x=acb(complex(COEF[k]))
    assert abs(w-x)<2*u*abs(x)+arb('1e-300'),n
out=dict(D=D,K=K,blocks=len(by),entries=count,coefficients=len(NS),RAD=str(RAD))
print(json.dumps(out,indent=2));json.dump(out,open(P/'input_bridge.json','w'),indent=2)
