#!/usr/bin/env python3
"""Independent exact N=3 register y/n: sum actual diagonal phases/real-translated
first-order kicks over every c and doubled coordinate word, versus forced integer
shooting with an explicit e(s a0/4). All cyclotomic coefficients rational."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from collections import defaultdict
from math import lcm
import json

def ck(ok,ctx):
    if not ok:raise ArithmeticError(ctx)
def seq(l):
    u=[0,1]
    for _ in range(l):u.append(6*u[-1]-u[-2]);
    return u
def div(p,q):
    a=p[:];out=[0]*(len(p)-len(q)+1)
    for i in reversed(range(len(q)-1,len(p))):
        x=a[i];j=i-len(q)+1;out[j]=x
        if x:
            for k,v in enumerate(q):a[j+k]-=x*v
    ck(not any(a),'integer cyclotomic polynomial division');return out
@lru_cache(None)
def phi(n):
    a=[-1]+[0]*(n-1)+[1]
    for i in range(1,n):
        if n%i==0:a=div(a,phi(i))
    return a
def reduced(p,q):
    h=phi(q);d=len(h)-1;a=p[:]
    for i in reversed(range(d,q)):
        x=a[i];j=i-d
        if x:
            for k,v in enumerate(h):a[j+k]-=x*v
    return tuple(a[:d])
def modes():
    g=defaultdict(lambda:[F(0),F(0)]);r={0:F(1),1:F(1,2),-1:F(1,2),7:-F(1,2),-7:-F(1,2)}
    for j in [6,8,-6,-8]:r[j]=-F(1,4)
    g[7,0][0]=g[-7,0][0]=F(1,2);g[0,0][0]-=F(1,10)
    for k,t in r.items():
        g[k,0][0]+=t/10
        for i in [-1,1]:g[k+i,0][1]+=-i*t/200
        w=(-1 if k%2 else 1)*t/1000;g[k,1][0]-=3*w;g[k,1][1]-=4*w;g[-k,-1][0]-=3*w;g[-k,-1][1]+=4*w
    v={k:l for k,l in g.items() if any(l)};D=lcm(*(q.denominator for w in v.values() for q in w));return {k:tuple(int(q*D) for q in a) for k,a in v.items()},D

def case(n,l,x0,y0,xl,yl,order):
    u=seq(l);U=u[l];Q=4*n*U;A=x0-y0;B=xl-yl;g,den=modes();iv8=pow(8,-1,n);t=[0]+[u[l-i] for i in range(1,l)]+[0];z0=[0]*Q
    coeff=[[(0,1,1,0,den,0)]] if not order else [[(j,sg,k,v,ar,ai) for j in range(1,l+1) for sg in (-1,1) for (k,v),(ar,ai) in g.items()]]
    ins=coeff[0]
    if not order:ins=[(0,0,0,0,den,0)]
    # direct coordinate / translated-unitary sum; no modular force or integer lift filtering at this stage.
    raw=[[0]*Q for _ in range(4)];integer=[[0]*Q for _ in range(4)];count=0
    def theta(x,ed,sg,k,v):
        c=0
        for i in range(1,l+1):
            y=x[i]+(v if ed==i else 0);c-=2*iv8*(3*y*y-2*y*x[i-1]+3*x[i-1]**2)
            if i==ed:c+=2*k*x[i]+k*v
        return c
    plus=[(x0,)+v+(xl,) for v in product(range(n),repeat=l-1)];minus=[(y0,)+v+(yl,) for v in product(range(n),repeat=l-1)]
    for ed,sg,k,v,ar,ai in ins:
        hre,hie=((-ai,sg*ar) if order else (den,0))
        pp=[theta(x,ed if sg==1 else 0,sg,k,v) for x in plus];mm=[theta(x,ed if sg==-1 else 0,sg,k,v) for x in minus]
        # derive phase from individual endpoint D, middle D, and translated symbol s_j(c)+Ns/4*(...)
        cw=sg*(-4*t[ed]*k+(3*t[ed]-t[ed-1])*v) if order else 0
        for i,x in enumerate(plus):
            for j,y in enumerate(minus):
                b0=(pp[i]-mm[j])*(2*U);h=4*U*(x[1]-y[1])-4*t[1]*A-4*B+4*cw
                add=n*((3*U-t[1])*A-B+cw-(sg*U*v if ed==1 else 0))
                for s in range(4):
                    ex=(b0+s*add)%Q
                    for c in range(U):
                        s0=(ex+c*h)%Q;raw[s][s0]+=hre;raw[s][(s0+Q//4)%Q]+=hie
        # separate integer shooting and exact carrier; no c averages, symbol translates, or endpoint chirps here.
        H=[0]*(l+1)
        if order:
            if ed<l:H[ed]+=sg*(4*k-3*v)
            if ed>1:H[ed-1]+=sg*v
        tmp=u[l-1]*A+B+sum(u[l-i]*H[i] for i in range(1,l))
        if tmp%U:continue
        d=[A,tmp//U]
        while len(d)<=l:
            i=len(d)-1;d.append(6*d[-1]-d[-2]-H[i])
        ck(d[-1]==B,'prescribed exact integer lifted endpoint');a=(3*A-d[1]-(sg*v if ed==1 else 0))%4
        y=(y0,)+(0,)*(l-1)+(yl,);x=tuple(yy+dd for yy,dd in zip(y,d));ex=(theta(x,ed if sg==1 else 0,sg,k,v)-theta(y,ed if sg==-1 else 0,sg,k,v))*2*U;count+=1
        # relative normalization direct = sum over U c and n^(l-1) common interior translations
        mult=U*n**(l-1);integer[a][ex%Q]+=hre*mult;integer[a][(ex+Q//4)%Q]+=hie*mult
    useful=[];s0all=None
    for s in range(4):
        ref=[0]*Q
        for a,p in enumerate(integer):
            ix=s*a*(Q//4)
            for j,v in enumerate(p):ref[(j+ix)%Q]+=v
        x=reduced(raw[s],Q);y=reduced(ref,Q);ck(x==y,'full physical finite-difference phase and correct exact sheet Fourier character')
        if s==0:s0all=x
        useful.append(sum(v!=0 for v in x))
    vals=[reduced(z,Q) for z in integer];active=[a for a,r in enumerate(vals) if any(r)]
    # Character average is precisely the unshifted integer sheet.
    avg=[sum(z[j] for z in raw) for j in range(Q)];ck(reduced(avg,Q)==tuple(4*x for x in vals[0]),'exact CP selector at each tested perturbation order')
    return dict(N=n,ell=l,endpoints=[x0,y0,xl,yl],taylor_order=order,cyclotomic_order=Q,direct_coordinate_word_twist_insertions=len(ins)*len(plus)*len(minus)*U*4,
        independent_resonant_insertions=count,nonzero_sheets=active,coefficients_after_exact_reduction=useful)
if __name__=='__main__':
    rows=[case(3,l,*z,o) for l,z,o in [(3,(1,2,1,2),1),(3,(2,1,0,1),1),(3,(0,0,1,1),1),(2,(0,0,2,2),1),(2,(0,2,1,0),1),
        (3,(0,0,1,1),0),(3,(2,1,1,2),0),(2,(0,2,1,0),0),(2,(1,1,1,1),0)]]
    print(json.dumps(dict(scope='exact physical native four-character CPTP filter tested against an independent unfiltered coordinate Taylor sum and integer shooting; no floating or statistical convergence assumptions',
        signed_coordinate_terms=sum(r['direct_coordinate_word_twist_insertions'] for r in rows),rows=rows),indent=2))
