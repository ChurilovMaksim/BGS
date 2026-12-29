"""Finite exact independent check: Weyl integration + Toeplitz determinant derivatives."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from math import comb
from functools import lru_cache
import json

@lru_cache(None)
def fourier(q,r,n):
    n=abs(n)
    v=[F(comb(j+n+q-1,q-1)*comb(j+q-1,q-1)) for j in range(2*q-1)]
    t=r*r
    ans=0
    for d in range(2*q-1):
        ans+=v[0]*t**d/(1-t)**(d+1)
        v=[b-a for a,b in zip(v,v[1:])]
    return r**n*ans

def detinv(a):
    n=len(a)
    w=[row[:]+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    det=F(1)
    for i in range(n):
        p=w[i][i]; assert p>0
        det*=p
        w[i]=[x/p for x in w[i]]
        for k in range(n):
            if k!=i:
                h=w[k][i]
                w[k]=[x-h*y for x,y in zip(w[k],w[i])]
    return det,[row[n:] for row in w]

def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def tr(a):
    return sum(row[i] for i,row in enumerate(a))

def run():
    normals=normal_negative=means=covs=cov_negative=phase=0
    for q in (1,2,3):
        for r in map(lambda p:F(*p),[(1,3),(1,2),(2,3)]):
            for n in range(1,8):
                A=lambda shift:[[fourier(q,r,i-j-shift) for j in range(n)] for i in range(n)]
                det,inv=detinv(A(0))
                if n>=q:
                    assert det*(1-r*r)**(q*q)==1; normals+=1
                else:
                    assert det*(1-r*r)**(q*q)<1; normal_negative+=1
                b={k:mm(inv,A(k)) for k in range(-4,5)}
                for k in range(1,5):
                    if n>=q+k:
                        assert tr(b[k])==q*r**k; means+=1
                        # Rotation to z=i r: U=(1/i)V with V tilted at positive real r.
                        if k%4==1:
                            assert tr(b[k])>0; phase+=1
                    for l in range(1,5):
                        cov=tr(b[k-l])-tr(mm(b[-l],b[k]))
                        if n>=q+max(k,l):
                            assert cov==(k if k==l else 0); covs+=1
                        elif q==1 and k==l==n:
                            assert cov!=k; cov_negative+=1
    assert min(normals,normal_negative,means,covs,cov_negative,phase)>0
    return dict(exact_normalizers=normals,below_threshold_normalizer_counterexamples=normal_negative,
                exact_trace_means=means,exact_mixed_covariances=covs,
                below_threshold_covariance_counterexamples=cov_negative,quarter_turn_orientation_controls=phase)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
