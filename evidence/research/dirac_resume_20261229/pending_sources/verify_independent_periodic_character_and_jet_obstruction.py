"""Finite determinant winding, four protected derivatives and normalized anchor controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from fractions import Fraction as F
from random import Random
from math import sqrt,pi
import numpy as np
import json
from pathlib import Path
import sys


def sig(k,u):return u[0]*k[1]-k[0]*u[1]
def ad(k,u):return tuple(a+b for a,b in zip(k,u))
def sub(k,u):return tuple(a-b for a,b in zip(k,u))
def neg(k):return tuple(-a for a in k)
def mv(A,k):return tuple(sum(a*b for a,b in zip(row,k)) for row in A)
def j_int(A,m,k):
    v=mv(A,k);s=sig(k,v)+sig(m,ad(k,v));assert s%2==0;return s//2


def determinant_controls(rng):
    S=((3,2),(4,3));count=0;aliases=0;mx=0.
    for N in (3,5,7,9,13,35,41):
        x=np.arange(N);inv8=pow(8,-1,N)
        M=np.exp(-2j*pi*(inv8*(3*x[:,None]**2-2*x[:,None]*x[None,:]+3*x[None,:]**2)%N)/N)/sqrt(N)
        def W(k):
            c,d=k;out=np.zeros((N,N),complex);out[x,(x+d)%N]=np.exp(2j*pi*c*(x+d/2)/N);return out
        for _ in range(25):
            m,k,l=[tuple(rng.randrange(-2*N,2*N) for _ in range(2)) for j in range(3)]
            v=mv(S,k);mp=ad(m,sub(k,v));j=j_int(S,m,k)
            assert all((u-z)%2==0 for u,z in zip(mp,m))
            assert j_int(S,m,k)+j_int(S,mp,l)==j_int(S,m,ad(k,l))
            det=np.linalg.det(W(m));assert abs(det-(-1)**(m[0]*m[1]))<2e-10
            V1=W(mp)@M;V0=W(k)@W(m)@W(neg(v))@M
            err=np.max(np.abs(V1@V0.conj().T-np.exp(2j*pi*j/N)*np.eye(N)))
            assert err<2e-10;mx=max(mx,float(err));count+=1
            aliases+=max(map(abs,m+k+v+mp))>=N
    return {'native_bare_homotopy_integer_controls':count,'aliased_integer_controls':aliases,'max_scalar_phase_error':mx}


def modes():
    out=defaultdict(lambda:[0,0])
    def add(l,k,a,b):out[l,k][0]+=a;out[l,k][1]+=b
    for s,a in [(-7,-1),(0,2),(7,-1)]:
        for t,b in [(-1,1),(0,2),(1,1)]:
            for l,k,re,im in [(0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)]:add(l,s+t+k,a*b*re,a*b*im)
    add(0,7,2000,0);add(0,-7,2000,0);add(0,0,-400,0)
    return {v:tuple(c) for v,c in out.items() if any(c)}


def protected_exact():
    a=modes();count=0;brackets=[]
    # g derivatives apart from fixed angular 2pi powers, evaluated with exact
    # ordinary midpoint sign (-1)^(kl) at half-grid points.
    for p in (0,1):
        for q in (0,1):
            for du,dv in ((1,0),(0,1),(1,1),(0,2)):
                re=im=0
                for (l,k),(x,y) in a.items():
                    factor=(-1)**(k*l+k*q+l*p)*k**du*l**dv
                    re+=factor*x;im+=factor*y
                assert re==im==0;count+=1
            fq=F((-1)**q*((-1)**p+1),2);fp=F(0)
            # first row e2 of S e^DX; DX e2=0 proved by exact g jets.
            brackets.append(4*fq*fq)
    assert brackets==[4,4,0,0]
    return {'exact_native_ordinary_rail_derivative_controls':count,'fixed_point_brackets':list(map(int,brackets))}


def anchors(rng):
    checks=0
    for N in (7,11,21,41):
        for r in (2,3,4,5):
            for _ in range(10):
                c=[0]*N
                for i in range(N):c[rng.randrange(N)]+=1
                k=[F(rng.randrange(1,8)) if i in (0,1,N-1) else F(0) for i in range(N)];s=sum(k);k=[w/s for w in k]
                R=[sum(k[j]*c[(i-j)%N]**(r-1) for j in range(N)) for i in range(N)]
                lhs=sum(c[i]*R[i]**2 for i in range(N))/N
                rhs=F(sum(x**(2*r-1) for x in c),N)
                assert lhs<=rhs
                checks+=1
    return {'normalized_exact_rational_anchor_controls':checks}


def main():
    rng=Random(20261229);result={'determinant':determinant_controls(rng),'rail':protected_exact(),'anchor':anchors(rng),'status':'PASS (finite controls only)'}
    data=json.dumps(result,sort_keys=True,indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
if __name__=='__main__':main()
