#!/usr/bin/env python3
"""Bare open sector phases via independent exact path/orthogonality; sharp classes and vacuum."""
from itertools import product,permutations
from collections import Counter,defaultdict
from math import gcd
import json,random

def ck(ok,ctx):
    if not ok: raise ArithmeticError(ctx)
def seq(l):
    u=[0,1]
    for _ in range(l):u.append(6*u[-1]-u[-2])
    return u
def center(x,n):
    x%=n;return x if 2*x<n else x-n
def arc_label(n,x,y,u):
    l=len(x)-1;d=[a-b for a,b in zip(x,y)]
    if l==1:return 0
    r=[center(6*d[j]-d[j-1]-d[j+1],n) for j in range(1,l)]
    a=u[l]*d[1]-u[l-1]*d[0]-d[-1]-sum(u[l-j]*r[j-1] for j in range(1,l));ck(a%n==0,'Dirichlet affine label integrality')
    return a//n%u[l]
def predicted(n,l,x0,y0,xl,yl,t,u):
    A=x0-y0;B=xl-yl;uu=u[l];s=u[l-1]*A+B+n*t
    if s%uu:return None
    D=[A,s//uu]
    while len(D)<=l:D.append(6*D[-1]-D[-2])
    ck(D[-1]==B+n*t,'integer homogeneous endpoint')
    return (-pow(8,-1,n)*((3*A-D[1])*(x0+y0)+(3*B-D[l-1])*(xl+yl)))%n
def phi(n):return [1]*n if n in (3,5,7) else [1,0,0,1,0,0,1] if n==9 else []
def red(v,n):
    p=phi(n);h=len(p)-1;v=list(v)
    for j in reversed(range(h,n)):
        t=v[j];i=j-h
        for k,g in enumerate(p):v[i+k]-=t*g
    return tuple(v[:h])
def exact(n,l):
    u=seq(l);paths=list(product(range(n),repeat=l+1));iv=pow(8,-1,n);angle=lambda x:(-iv*sum(3*b*b-2*a*b+3*a*a for a,b in zip(x,x[1:])))%n
    phase=[angle(x) for x in paths];out=defaultdict(lambda:[0]*n)
    for ix,x in enumerate(paths):
        for iy,y in enumerate(paths):
            t=arc_label(n,x,y,u);out[(x[0],y[0],x[-1],y[-1],t)][(phase[ix]-phase[iy])%n]+=1
    bad=nz=0
    for k,H in out.items():
        pred=predicted(n,l,*k,u);P=[0]*n
        if pred is not None:P[pred]=n**(l-1);nz+=1
        else:bad+=1
        ck(red(H,n)==red(P,n),'all bare endpoint entries including phase and hard boundary multipliers')
    wanted=0
    g=gcd(n,u[l]);v=u[l]//g;ivg=pow(n//g,-1,v) if v>1 else 0
    for A0,X0,A1,X1 in product(range(n),repeat=4):
        rhs=-(u[l-1]*(A0-X0)+A1-X1)
        if rhs%g:continue
        base=(rhs//g*ivg)%v
        for t in range(base,u[l],v):ck((A0,X0,A1,X1,t) in out,'no missing allowed nonzero entry');wanted+=1
    ck(wanted==nz,'complete support coverage')
    return dict(N=n,ell=l,cyclotomic_endpoint_cells=len(out),doubled_paths=len(paths)**2,nonzero_resonant_cells=nz,impossible_inhabited_cells=bad,g=g)

def cutoff():
    ct=deps=below=eq=0;badcounts=[];maxsupport=0
    for ell in range(1,34):
        u=seq(ell);k=ell//2;thr=u[k] if ell%2==0 else u[k+1]-u[k];gcd_cases=0
        for n in range(3,154,2):
            c=Counter((y+u[ell-1]*x)%u[ell] for x,y in product(range(n),repeat=2));ok=len(c)==n*n;ck(ok==(n<=thr),'sharp Choi rank/depolarization threshold by exhaustive grid')
            ck(sum(c.values())==n*n and max(c)>=0,'normalized spectrum positive with total one');ct+=1;deps+=ok;below+=not ok;eq+=(n==thr)
            if n<=15 and ell<=17:
                g=gcd(n,u[ell]);v=u[ell]//g;iv=pow(n//g,-1,v) if v>1 else 0;support=set()
                for A,B in product(range(-n+1,n),repeat=2):
                    rhs=-(u[ell-1]*A+B)
                    if rhs%g==0:support.update(range((rhs//g*iv)%v,u[ell],v))
                ck(len(support)<4*n*n,'whole bare labels entropy independent of clock');maxsupport=max(maxsupport,len(support))
        if ell<=8:badcounts.append([ell,thr])
    return dict(exhaustive_grid_clock_pairs=ct,depolarizing=deps,not_depolarizing=below,exact_boundary_odd=eq,first_thresholds=badcounts,max_in_small_bare_support=maxsupport)

def vacuum():
    n=3;ckc=0
    for f in range(1,7):
        rng=random.Random(222+f);pp=list(permutations(range(f)))
        for _ in range(75):
            p=rng.choice(pp);q=rng.choice(pp);ip=[q.index(i) for i in range(f)];z=[ip[p[i]] for i in range(f)];todo=set(range(f));s=0
            while todo:
                i=next(iter(todo));s+=1
                while i in todo:todo.remove(i);i=z[i]
            direct=sum(tuple(x[i] for i in p)==tuple(x[i] for i in q) for x in product(range(n),repeat=f));ck(direct==n**s,'all-scalar permutation count');ckc+=1
    return ckc
if __name__=='__main__':
    cases=[exact(n,l) for n,l in [(3,1),(3,2),(3,3),(3,4),(3,5),(5,2),(5,3),(7,2),(9,2)]]
    print(json.dumps(dict(scope='exact integer endpoint phases and cyclotomic cells, not bare-only tests of kicked estimates',doubled_paths=sum(z['doubled_paths'] for z in cases),cases=cases,sharp_cutoff=cutoff(),seam_vacuum_cases=vacuum()),indent=2))
