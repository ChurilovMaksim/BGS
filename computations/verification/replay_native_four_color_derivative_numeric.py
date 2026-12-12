#!/usr/bin/env python3
"""Independent exact coefficient and finite numerical derivative replays."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
from math import gcd
import json


def main():
    z=run_path(str(Path(__file__).with_name('replay_native_intrinsic_family_exact.py')))
    plus,mul,scale,cos_q=z['plus'],z['mul'],z['scale'],z['cos_q']
    one={(0,0):(Q(1),0)}; sine={(1,0):(0,Q(-1,2)),(-1,0):(0,Q(1,2))}; phase={(0,1):(Q(-3,10),Q(-4,10)),(0,-1):(Q(-3,10),Q(4,10))}
    r=mul(plus(one,scale(cos_q(7),-1)),plus(one,cos_q(1)))
    raw=plus(cos_q(7),scale(r,Q(1,10)),scale(one,Q(-1,10)),scale(mul(r,sine),Q(1,100)),scale(mul(r,phase),Q(1,100)))
    odd={k:v for k,v in raw.items() if k[0]%2 or k[1]%2}
    freq={}
    for (k,l),(a,b) in odd.items():
        x=2*k*k-l*l;freq[x]=freq.get(x,0)+a
    f={x:freq.get(x,0)-freq.get(-x,0) for x in range(1,163) if freq.get(x,0)!=freq.get(-x,0)}
    assert f=={2:Q(100,1000),71:Q(3,1000),97:Q(6,1000),98:Q(900,1000),127:Q(3,1000)}
    import mpmath as mp
    def sm(n,m):
        a,b=1,0
        for _ in range(m): a,b=(3*a+4*b)%n,(2*a+3*b)%n
        return a,b
    with mp.workdps(55):
        count=0; residual=mp.mpf(0); inverse=mp.mpf(0); signs={-1:0,1:0}
        for n in (3,5,7,9,11,13,15,17,19,21,25,27,31):
            rt=[mp.exp(2j*mp.pi*k/n) for k in range(n)]; h=pow(2,-1,n); eighth=pow(8,-1,n)
            original=mp.matrix([[rt[((-eighth*(3*x*x-2*x*y+3*y*y))%n)]/mp.sqrt(n) for y in range(n)] for x in range(n)])
            for m in (n-1,n+1,n+2,n+3,n+4):
                a,b=sm(n,m)
                if gcd(a-1,n)!=1 or b==0: continue
                C=b*pow((4*(a-1))%n,-1,n)%n
                U=original**m
                tr=sum(U[x,x] for x in range(n))
                coeff=mp.mpc(0)
                for (k,l),(v,w) in odd.items():
                    q=mp.mpc(mp.mpf(Q(v).numerator)/Q(v).denominator,mp.mpf(Q(w).numerator)/Q(w).denominator)
                    coeff+=q*sum(rt[(k*(x+h*l))%n]*U[(x+l)%n,x] for x in range(n))
                measured=-mp.im(coeff*mp.conj(tr))
                predicted=-sum(mp.mpf(y.numerator)/y.denominator * mp.im(rt[(C*x)%n]) for x,y in f.items())
                residual=max(residual,abs(measured-predicted));inverse=max(inverse,abs(measured+predicted))
                assert abs(measured-predicted)<mp.mpf('1e-45'), (n,m,a,b,C,measured,predicted)
                signs[1 if measured>0 else -1]+=1;count+=1
        print(json.dumps({'exact_sine_coefficients':{str(x):str(y) for x,y in f.items()},'finite_differentiated_trace_checks':count,'sampled_signs':signs,'maximum_observed_error':mp.nstr(residual,6),'inverting_phase_changes_result': bool(inverse>mp.mpf('0.01'))},sort_keys=True))

if __name__=='__main__':main()
