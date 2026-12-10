#!/usr/bin/env python3
"""Exact finite frame/sector algebra; separate floating native tent control at tau=0."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math, json, hashlib, time
import numpy as np
p=Path(__file__)
def outer(v): return [[x*y for y in v] for x in v]
def combo(w,m): return [[sum(Q(a)*P[i][j] for a,P in zip(w,m)) for j in range(2)] for i in range(2)]
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def mv(A,v):return [sum(a*b for a,b in zip(row,v)) for row in A]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mtr(A):return (A[0][0]+A[1][1])/2
def finite():
    vec=[(1,0),(0,1),(Q(3,5),Q(4,5)),(Q(-4,5),Q(3,5))]
    P=[outer(v) for v in vec]; I=[[1,0],[0,1]]
    T=lambda f:combo([Q(s,2) for s in f],P)
    assert T([1]*4)==I
    rr=loss=cc=0
    for f in product([-1,0,1],repeat=4):
        B=T(f); B2=mm(B,B); U=T([x*x for x in f]); D=combo([1,-1],[U,B2])
        assert D[0][0]>=0 and D[1][1]>=0 and D[0][0]*D[1][1]>=D[0][1]**2
        for v in vec:
            x=mv(B,v)
            residual=sum((dot(w,x)-y*dot(w,v))**2 for w,y in zip(vec,f))/2
            assert dot(v,mv(D,v))==residual; rr+=1
        opt=sum(sum((a-x*b)**2 for a,b in zip(mv(B,v),v)) for v,x in zip(vec,f))/4
        assert opt==sum(map(lambda z:Q(z*z,4),f))-mtr(B2); loss+=1
        for z in [(0,1,-1,2),(-2,3,1,1),(1,1,1,0)]:
            M=T(z); M2=T([a*a for a in z])
            explicit=sum(Q(1,8)*dot(v,w)**2*(y-x)**2 for v,x in zip(vec,f) for w,y in zip(vec,z))
            risk=opt+mtr(combo([1,-1],[M2,mm(M,M)]))+mtr(mm(combo([1,-1],[M,B]),combo([1,-1],[M,B])))
            assert risk==explicit; cc+=1
    pri=[Q(1,4),Q(1,2),Q(1,4)]; sym=[0,0,1,1,1,1,2,2]
    names=list(product([-1,0,1],repeat=3))
    def mean(f):return sum(a*b for a,b in zip(pri,f))
    def T0(f):return [mean(f)]*4+[Q(f[i]) for i in sym]
    flags=[1]*4+[0]*8; family=0
    for f,g in product(names,names):
        fg=[a*b for a,b in zip(f,g)]; cov=mean(fg)-mean(f)*mean(g)
        assert [x-y*z for x,y,z in zip(T0(fg),T0(f),T0(g))]==[cov*e for e in flags]
        assert sum(a*b for a,b in zip(T0(f),T0(g)))/12==Q(1,3)*mean(f)*mean(g)+Q(2,3)*mean(fg)
        family+=1
    fs=[-1,0,1]; sq=[x*x for x in fs]; gap=[a-b*b for a,b in zip(T0(sq),T0(fs))]; V=mean(sq)-mean(fs)**2
    assert [int(t>=V/2) for t in gap]==flags
    return dict(exact_projective_residuals=rr,exact_kadison_and_bayes_scores=loss,
                exact_nonprojective_excesses=cc,exact_sector_covariance_and_products=family,
                exact_pilot_flag=[str(V),sum(flags),len(flags)])
def native():
    rows=[]; err=0.; best=0.
    A=np.array([[3,-4],[-2,3]],dtype=int)
    for n in (7,13,21,31):
        L=math.isqrt(n); S=np.arange(n); tent=np.maximum(0,L-np.minimum(S,n-S)).astype(float); tent/=np.linalg.norm(tent)
        vec=np.array([np.roll(tent,q)*np.exp(2j*np.pi*d*S/n) for q in range(n) for d in range(n)])
        q,d=np.meshgrid(S,S,indexing='ij'); centers=np.column_stack([q.ravel(),d.ravel()])
        def to(c):return (vec.T*c[None,:])@vec.conj()/n
        err=max(err,float(np.max(np.abs(to(np.ones(n*n))-np.eye(n)))))
        v=vec[n*(n//3)+2]; jv=np.conj(vec)@v
        for j in (0,1,2):
            Bm=np.linalg.matrix_power(A,j)
            for k,l in [(1,0),(3,0),(0,3)]:
                w=Bm.T@np.array([k,l],dtype=int)
                ph=2*np.pi/n*(centers@w)
                for trig in ('cos','sin'):
                    cf=np.prod(np.sinc(w/n))*(np.cos(ph) if trig=='cos' else np.sin(ph))
                    cf2=.5*(1+(1 if trig=='cos' else -1)*np.prod(np.sinc(2*w/n))*np.cos(2*ph))
                    Tf=to(cf); D=to(cf2)-Tf@Tf
                    lhs=float(np.vdot(v,D@v).real); a=np.conj(vec)@(Tf@v)
                    rhs=float(np.sum(abs(a)**2-2*cf*np.real(a.conj()*jv)+cf2*abs(jv)**2).real/n)
                    err=max(err,abs(rhs-lhs)); best=max(best,lhs)
                    assert -1e-12<=lhs<=1+1e-12 and abs(rhs-lhs)<3e-13
            rows.append([n,j])
    # Tail-free smooth arithmetic for the five-score separation: random k-displacements
    # satisfying the calibrated inequalities; test each of the 4 real candidates.
    rng=np.random.default_rng(20261210); k=37; dmin=0.25/(16*k); dmax=1/(8*k); m=10000
    angles=rng.uniform(-np.pi,np.pi,m); lengths=rng.uniform(dmin,dmax,m)
    z=rng.uniform(size=(m,2)); zz=z+lengths[:,None]*np.column_stack([np.cos(angles),np.sin(angles)])
    def phi(x):return np.column_stack([np.cos(2*np.pi*k*x),np.sin(2*np.pi*k*x)])
    sep=np.max(abs(phi(z)-phi(zz)),axis=1); guard=2*k*dmin
    assert sep.min()>guard
    return dict(native_bare_dilations=len(rows)*6,dimensions=[7,13,21,31],bare_clocks=[0,1,2],
      max_identity_error=err,largest_local_true_Kadison_defect=best,random_separation_controls=m,
      smallest_real_Fourier_separation=float(sep.min()),guaranteed_separation=guard)
if __name__=="__main__":
    out={"exact":finite(),"floating":native()}
    print(json.dumps(dict(status='passed',results=out,
      source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
      boundary="Exact finite algebra and separate zero-coupling tent controls; not a finite simulation of tau=10^-80 or the asymptotic norm gap."),indent=2))
