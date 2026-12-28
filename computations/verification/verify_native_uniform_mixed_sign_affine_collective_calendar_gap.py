#!/usr/bin/env python3
"""Finite constituent checks: mixed classical stripe/bracket algebra, ideal
independent-shore shear log drift, exact signed phase fibers/projective losses,
permutation invariants. Does not simulate native C² word approximation or
semiclassical logarithmic gap."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,permutations
import numpy as np
import math,json,random

def det(a,b):return a[0]*b[1]-a[1]*b[0]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def bracket(A,B):
    out={}
    for (p,q),u in A.items():
        for (r,s),v in B.items():
            c=det(p,r)+det(q,s)
            if c:
                k=(add(p,r),add(q,s));out[k]=out.get(k,0)+c*u*v
    return {k:v for k,v in out.items() if abs(v)>1e-14}
def norm_to(A,k):
    assert set(A)=={k} and abs(A[k])>0
    return {k:1.}
def stripe_brackets():
    w=(-4,3);k=(7,-5);z=(0,0);H={(w,z):1.,(z,neg(w)):(99+20j)/101};p={(k,z):1};m={(z,neg(k)):1};pneg={(neg(k),z):1};mneg={(z,k):1}
    assert det(w,k)==-1
    pp=norm_to(bracket(p,H),(add(w,k),z));pm=norm_to(bracket(pneg,H),(add(w,neg(k)),z));pw=norm_to(bracket(pp,pneg),(w,z));
    mp=norm_to(bracket(m,H),(z,neg(add(w,k))));mm=norm_to(bracket(mneg,H),(z,neg(add(w,neg(k)))));mw=norm_to(bracket(mp,mneg),(z,neg(w)))
    assert all(len(a)==1 for a in (pp,pm,pw,mp,mm,mw))
    return 7

def stretch():
    rng=np.random.default_rng(625);s0=1e-3;normals=[np.array(x,float)/math.hypot(*x) for x in ((1,0),(0,1),(1,1),(1,-1))];rmin=1.;count=0
    for r in range(1,13):
        for _ in range(400):
            signs=rng.choice((-1,1),size=r);tangent=rng.normal(size=(r,2));tangent/=np.linalg.norm(tangent);phases=rng.uniform(0,2*math.pi,size=(r,4));l=0.
            for target in (-1,1):
                for j,a in enumerate(normals):
                    b=np.array([-a[1],a[0]]);yy=tangent@a
                    for phase in (0,math.pi/2):
                        for sg in (-1,1):
                            s=sg*s0*np.cos(phases[:,j]+phase)*(signs==target);new=tangent+(s*yy)[:,None]*b;l+=math.log(np.linalg.norm(new))
            mean=l/32;rmin=min(rmin,mean);assert mean>s0**2/40;count+=1
    return count,rmin

def kp(a,r):
    q=np.ones((1,1),complex)
    for _ in range(r):q=np.kron(q,a)
    return q

def unitary(n,rng):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(a);d=np.diag(r);return q*(d/abs(d)).conj()
def permmat(n,r,p):
    t=list(product(range(n),repeat=r));lookup={x:i for i,x in enumerate(t)};R=np.zeros((len(t),len(t)))
    for j,x in enumerate(t):R[lookup[tuple(x[i] for i in p)],j]=1
    return R

def quantum():
    rng=np.random.default_rng(921);cnt=0;inv=0;worst=0.
    for n,r in ((3,2),(3,3),(5,2)):
      tuples=list(product(range(n),repeat=r));D=len(tuples);Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
      for signs in product((-1,1),repeat=r):
        if abs(sum(signs))==r:continue
        c=np.array([sum(s*x for s,x in zip(signs,t))%n for t in tuples]);l=(c[:,None]-c[None,:]).ravel()%n;assert all(np.count_nonzero(l==j)==n**(2*r-1) for j in range(n));phase=np.exp(2j*np.pi*l/n)
        for _ in range(3):
            u=unitary(n,rng);U=kp(u,r);V=np.kron(U,U.conj());cs=rng.integers(0,n,size=3)
            x=(rng.normal(size=D*D)+1j*rng.normal(size=D*D))*(l==cs[0]);x/=np.linalg.norm(x);y1=V@x;x1=y1*(l==cs[1]);y2=V@x1;x2=y2*(l==cs[2]);l1=np.linalg.norm(y1-x1);l2=np.linalg.norm(y2-x2);L=1-np.linalg.norm(x2)**2
            err=abs(L-l1*l1-l2*l2);assert err<1e-10;worst=max(worst,float(err))
            # Apply full phase powers to V^j x directly, no expensive dense matrix power of D_-j.
            uvec=x.copy()
            for j in range(3):
                for m in (-n-1,-1,0,1,n+1):
                    e=np.exp(2j*np.pi*int(cs[j])*m/n);assert np.linalg.norm(phase**m*uvec-e*uvec)<=2*np.sqrt(max(0,2*L))+1e-9;cnt+=1
                uvec=V@uvec
            ps=[]
            for p in permutations(range(r)):
                R=permmat(n,r,p);rv=R.ravel();assert np.linalg.norm(V@rv-rv)<1e-10
                keep=all(signs[i]==signs[p[i]] for i in range(r))
                if keep:assert np.linalg.norm(phase*rv-rv)<1e-10;ps.append(rv)
                else: assert np.linalg.norm(phase*rv-rv)>1e-8
                inv+=1
            assert len(ps)==math.factorial(signs.count(1))*math.factorial(signs.count(-1))
            if n>=r:assert np.linalg.matrix_rank(np.stack(ps,axis=1),tol=1e-7)==len(ps)
    return cnt,inv,worst
if __name__=='__main__':
    a=stripe_brackets();b,v=stretch();c,d,e=quantum();print(json.dumps({'exact_stripe_bracket_controls':a,'mixed_multichord_stretch_cases':b,'min_mean_log_stretch':v,'signed_affine_full_power_checks':c,'permutation_invariant_controls':d,'max_loss_defect':e,'status':'PASS'},sort_keys=True))
