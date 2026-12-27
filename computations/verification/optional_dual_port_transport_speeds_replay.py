#!/usr/bin/env python3
"""Independent finite tests for the local-tent and atomic reciprocal-speed identities."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
import importlib.util
import json
from pathlib import Path
src=Path(__file__).with_name("dual_port_carrier_replay.py")
spec=importlib.util.spec_from_file_location('dpc_main',src)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

def exact_tents():
    count=0
    for q in (5,7,11,13,17,19):
        _,v,w,_=mod.root_degrees(q)
        T=q+1
        z=F(0)
        def roots(pr,a):
            for (L,E),c in pr.items():
                for j in range(L):
                    x=((E*a+j)/L+F(1,2))%1-F(1,2)
                    yield x,c
        for a in [F(0),F(1,T),F(1,q*T),F(q-1,q*T),F(17,97*q),F(1,271)]:
            vroot=list(roots(v,a)); wroot=list(roots(w,a))
            for R in [F(1,T),F(1,q),F(1,T-2),F(2,7)]:
                # The finite sum is direct, no integration formula used.
                f=lambda u:max(z,R-abs(u))
                tent=sum(c*f(x) for x,c in vroot)-sum(c*f(x) for x,c in wroot)
                cut=sorted({z,R}|{abs(x) for x,c in vroot+wroot if abs(x)<=R})
                vals=[]
                for l,r in zip(cut,cut[1:]):
                    h=(l+r)/2
                    dp=mod.nroots(v,a,z,h,False)-mod.nroots(w,a,z,h,False)
                    dm=mod.nroots(v,a,-h,z,True)-mod.nroots(w,a,-h,z,True)
                    assert dp>=0 and dm>=0
                    vals.extend([(r-l)*dp,(r-l)*dm])
                assert sum(vals)==tent
                # Taking arbitrary signs on the two derivative halves can never improve the tent;
                # enumerate all sign patterns on short examples without storing exponential output.
                if q==5 and len(vals)<=14:
                    from itertools import product
                    assert max(abs(sum(s*v for s,v in zip(ss,vals))) for ss in product((-1,1),repeat=len(vals)))==tent
                count+=1
    return count

def speeds():
    import numpy as np
    rng=np.random.default_rng(140427)
    out={"crossings":0,"max_projection_residual":0.,"max_angular_speed_residual":0.,
         "max_sum_rule_residual":0.}
    for n,d in ((6,2),(8,4),(12,4)):
        H,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        phases=np.arange(n)*.37
        phases[1]=0
        vals=np.exp(1j*phases)
        Q=(H*vals)@H.conj().T
        A,B,C,D=Q[:d,:d],Q[:d,d:],Q[d:,:d],Q[d:,d:]
        def Y(z):
            return z*A+z*z*B@np.linalg.solve(np.eye(n-d)-z*D,C)
        acc=np.zeros((d,d),complex)
        for t in sorted(set(phases)):
            E=(H[:,phases==t])@(H[:,phases==t]).conj().T
            z=np.exp(-1j*t)
            HH=np.eye(d)-Y(z)
            _,sv,vh=np.linalg.svd(HH)
            S=vh.conj().T[:,sv<1e-8]
            X=z*np.linalg.solve(np.eye(n-d)-z*D,C)
            G=np.eye(d)+X.conj().T@X
            weights=S@np.linalg.solve(S.conj().T@G@S,S.conj().T)
            # Add any decoupled dark eigenvectors in R as a direct sum: the right
            # port remains unchanged and those projections have zero top-left block.
            e0=np.linalg.norm(E[:d,:d]-weights,2)
            h=5e-7
            Gdiff=-1j*Y(z).conj().T@(Y(z*np.exp(1j*h))-Y(z*np.exp(-1j*h)))/(2*h)
            e1=np.linalg.norm(S.conj().T@(G-Gdiff)@S,2)
            out["max_projection_residual"]=max(out["max_projection_residual"],float(e0))
            out["max_angular_speed_residual"]=max(out["max_angular_speed_residual"],float(e1))
            out["crossings"]+=S.shape[1]; acc+=weights
        out["max_sum_rule_residual"]=max(out["max_sum_rule_residual"],float(np.linalg.norm(acc-np.eye(d),2)))
    assert out["max_projection_residual"]<1e-10 and out["max_angular_speed_residual"]<5e-6 and out["max_sum_rule_residual"]<1e-10
    return out

if __name__=="__main__":
    print(json.dumps({"exact_tent_cases":exact_tents(),"dense_speeds":speeds()},indent=2,sort_keys=True))
