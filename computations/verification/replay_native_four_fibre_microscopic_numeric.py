#!/usr/bin/env python3
"""Independent finite high-precision check of microscopic inter-fibre identifications."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
from itertools import product
import json

def main():
    z=run_path(str(Path(__file__).with_name('replay_native_intrinsic_family_exact.py')))
    plus,mul,scale,cos_q=z['plus'],z['mul'],z['scale'],z['cos_q']
    one={(0,0):(Q(1),0)}
    sine={(1,0):(0,Q(-1,2)),(-1,0):(0,Q(1,2))}
    phase={(0,1):(Q(-3,10),Q(-4,10)),(0,-1):(Q(-3,10),Q(4,10))}
    r=mul(plus(one,scale(cos_q(7),-1)),plus(one,cos_q(1)))
    raw=plus(cos_q(7),scale(r,Q(1,10)),scale(one,Q(-1,10)),scale(mul(r,sine),Q(1,100)),scale(mul(r,phase),Q(1,100)))
    import mpmath as mp
    with mp.workdps(145):
        q=lambda x:mp.mpf(Q(x).numerator)/Q(x).denominator
        e=lambda x:mp.exp(2j*mp.pi*q(x))
        err=mp.mpf(0);trerr=err;err_wrong=err
        dims=(3,5,7,9,11,13,17)
        count=0;clocks=0
        for n in dims:
            eighth=pow(8,-1,n); half=pow(2,-1,n)
            rt=[e(Q(j,n)) for j in range(n)]
            orig=mp.matrix([[rt[((-eighth*(3*x*x-2*x*y+3*y*y))%n)]/mp.sqrt(n) for y in range(n)] for x in range(n)])
            def W(nq,np):
                k,l=np,-nq
                out=mp.matrix(n)
                for x in range(n):
                    out[x,(x+l)%n]=(-1)**((k*l)%2)*rt[(k*(x+half*l))%n]
                return out
            def V(z,sign=1,lt=mp.mpf('1e-80')):
                zq,zp=z; Lq,Lp=3*zq-4*zp,-2*zq+3*zp
                gq,gp=(Lq-zq)*n,(Lp-zp)*n
                assert gq.denominator==gp.denominator==1
                A=mp.matrix(n)
                for (k,l),(a,b) in raw.items():
                    val=mp.mpc(q(a),q(b))*e(sign*(k*zq+l*zp))
                    for x in range(n):
                        A[x,(x+l)%n]+=val*rt[(k*(x+half*l))%n]
                return e(n*(zq*Lp-zp*Lq)/2)*mp.expm(1j*lt*n*A)*W(int(gq),int(gp))*orig
            for w in product(range(2),repeat=2):
                mz=tuple(Q(i,2*n) for i in w)
                hz=tuple(Q(i,2) for i in w)
                d=W(*[(n-1)*i//2 for i in w])
                mi,ma=V(mz),V(hz)
                guess=d*ma*d.H
                res=max(abs(x-y) for x,y in zip(mi,guess))
                err=max(err,res)
                assert res<mp.mpf('1e-136'),(n,w,res)
                if n>7 and any(w):
                    bad=V(mz,-1)
                    err_wrong=max(err_wrong,max(abs(x-y) for x,y in zip(bad,guess)))
                count+=1
                for m in (1,n-1,n+1,n+2,2*n-1):
                    a,b=mi**m,ma**m
                    t1=abs(sum(a[i,i] for i in range(n)))**2
                    t2=abs(sum(b[i,i] for i in range(n)))**2
                    trerr=max(trerr,abs(t1-t2))
                    assert abs(t1-t2)<mp.mpf('1e-134')
                    clocks+=1
        assert err_wrong>mp.mpf('1e-81')
        print(json.dumps({"odd_dimensions":dims,"matrix_comparisons":count,"trace_clock_comparisons":clocks,"digits":mp.mp.dps,"literal_coupling":"1e-80","max_matrix_observed_error":mp.nstr(err,7),"max_trace_observed_error":mp.nstr(trerr,7),"wrong_shift_observed_error":mp.nstr(err_wrong,7)},sort_keys=True))

if __name__=="__main__":
    main()
