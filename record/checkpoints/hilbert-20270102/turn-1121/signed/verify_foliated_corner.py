"""Finite exact tests of branch closure and line transport (bare calibration) and curved density tests.

These are controls, not finite proofs of the actual fixed-tau asymptotic. Pure stdlib;
explicit gates also run with -OO. An optional --fault injects one stated adverse change.
"""
import argparse, cmath, json, math, random, sys
from collections import Counter, deque
from fractions import Fraction as T
from functools import lru_cache

Z=(0,0); I=(1,0,0,1); L=(3,-4,-2,3)
def ok(h,s):
    if not h: raise RuntimeError(s)
def plus(x,y): return (x[0]+y[0],x[1]+y[1])
def minus(x,y): return (x[0]-y[0],x[1]-y[1])
def neg(x): return (-x[0],-x[1])
def mat(A,B):
    a,b,c,d=A; e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def mv(A,V):
    a,b,c,d=A; x,y=V
    return (a*x+b*y,c*x+d*y)
def det(A): a,b,c,d=A;return a*d-b*c
def mi(A): a,b,c,d=A;return a-1,b,c,d-1
def invmv(A,v):
    a,b,c,d=A;x,y=v;D=det(A)
    return (T(d*x-b*y,D),T(-c*x+a*y,D))
@lru_cache(None)
def power(m):
    if m==0:return I
    half=power(m//2);sq=mat(half,half)
    return mat(L,sq) if m%2 else sq
def frac(v): return (v[0]%1,v[1]%1)
def center(v,sgn=1):
    if sgn==-1: return neg(center(neg(v)))
    return tuple((a+T(1,2))%1-T(1,2) for a in v)
def within(v,sgn=1):
    return center(v,sgn)==v
def random_root(rng,k):
    A=mi(power(k)); D=abs(det(A))
    return frac(invmv(A,(rng.randrange(D),rng.randrange(D))))
def group(k):
    A=mi(power(k));D=abs(det(A))
    c1,c2=mv((A[3],-A[1],-A[2],A[0]),(1,0)),mv((A[3],-A[1],-A[2],A[0]),(0,1))
    seen={Z};walk=deque([Z])
    while walk:
        v=walk.popleft()
        for h in (c1,c2):
            z=((v[0]+h[0])%D,(v[1]+h[1])%D)
            if z not in seen:seen.add(z);walk.append(z)
    ok(len(seen)==D,'lattice order')
    return D,seen
def gridcenter(v,M,sign):
    if sign<0:return neg(gridcenter(neg(v),M,1))
    return tuple((x+M//2)%M-M//2 for x in v)
def canonical(Y,k):
    v=invmv(mi(power(k)),center(mv(mi(power(k)),Y)))
    return frac(minus(Y,v)),v
def schedule(D,b,m):
    if 2*b<D:
        p=1+D//b
        return [(p*b,'r'),(m-p*b,'z')],p
    d=min(D,b)
    return [(k,Q) for k,Q in ((d,'q'),(b-d,'z'),(d,'s'),(m-b-d,'v')) if k>0],0
def accepted(Y,D,b,sgn):
    w=center(mv(mi(power(b)),Y),sgn)
    return within(mv(power(D),w),sgn)
def recover(Y,D,b,m,sgn):
    sched,p=schedule(D,b,m); cur=Y;w=center(mv(mi(power(b)),Y),sgn)
    qs=[]; vs=[]
    for k,j in sched:
        if j=='r':
            v=invmv(mi(power(b)),w);q=frac(minus(Y,v))
        elif j=='s':q=qs[0];v=plus(vs[0],w)
        else:q,v=canonical(cur,k)
        ok(frac(plus(q,v))==cur,'entrance root')
        ok(frac(mv(power(k),q))==q,'reference periodicity')
        qs.append(q);vs.append(v);cur=frac(mv(power(k),cur))
    ok(cur==Y,'cyclic root')
    ns=[]
    for a,(k,j) in enumerate(sched):
        h=minus(vs[(a+1)%len(qs)],mv(power(k),vs[a]))
        n=minus(h,minus(qs[a],qs[(a+1)%len(qs)]))
        ok(all(u.denominator==1 for u in map(T,n)),'non-integral branch jump')
        ns.append(tuple(map(int,n)))
    return sched,p,qs,vs,ns
def replay(sched,qs,ns,sgn,D,b):
    C=Z;hs=[];m=sum(k for k,_ in sched)
    for a,(k,_j) in enumerate(sched):
        h=plus(minus(qs[a],qs[(a+1)%len(qs)]),ns[a]);hs.append(h)
        C=plus(mv(power(k),C),h)
    v0=invmv(mi(power(m)),neg(C));vs=[];v=v0;p=0
    for a,(k,j) in enumerate(sched):
        vs.append(v)
        if j=='r':
            p=k//b;w=mv(mi(power(b)),v)
            if not (within(w,sgn) and within(mv(power(D),w),sgn)):return None
        elif j=='s':
            w=minus(v,v0)
            if not (within(w,sgn) and within(mv(power(D),w),sgn)):return None
        elif not within(mv(mi(power(k)),v)):return None
        v=plus(mv(power(k),v),hs[a])
    ok(v==v0,'periodic Green closure')
    return frac(plus(qs[0],v0)),vs
def action(y,k):
    value=0
    for _ in range(k):
        x,z=y;image=mv(L,y);n=tuple(map(math.floor,image));y=frac(image)
        value+=-3*x*x+8*x*z-6*z*z-n[0]*y[1]
    return value%1
def frame(y):# exact pair for r+s sqrt(2)
    x,z=y;return (T(x*z,2),T(x*x-2*z*z,8))
def horizontal(q,A,B):
    x,z=q;dx,dz=minus(B,A)
    return T(x*dz-z*dx,2),T(-x*dx+2*z*dz,4)
def deck(B,n):
    return plus((n[0]*B[1],0),minus(frame(B),frame(plus(B,n))))
def flux(sched,qs,vs,ns,Y,stats,fault):
    anchor=0;corner=Z;decksum=Z
    for a,(k,j) in enumerate(sched):
        q=qs[a];v=vs[a];A=plus(q,v);B=plus(q,mv(power(k),v))
        anchor+=action(q,k);corner=plus(corner,horizontal(q,A,B))
        decksum=plus(decksum,deck(B,ns[a]))
    direct=action(Y,sum(k for k,_ in sched))
    raw=plus((anchor,0),plus(corner,decksum));diff=minus(raw,(direct,0))
    ok(diff[1]==0 and T(diff[0]).denominator==1,'exact quadratic-field line holonomy')
    if fault=='deck':raw=plus((anchor,0),corner)
    if fault=='flux':raw=plus((anchor,0),minus(decksum,corner))
    diff=minus(raw,(direct,0))
    ok(diff[1]==0 and T(diff[0]).denominator==1,'injected missing deck or orientation')
    for key,alt in [('no_deck',plus((anchor,0),corner)),('reversed_flux',plus((anchor,0),minus(decksum,corner)))]:
        diff=minus(alt,(direct,0))
        if diff[1] or T(diff[0]).denominator!=1:stats[key]+=1
    stats['exact_bundle_action']+=1
def smooth_tests(stats,fault):
    # A product field with nonseparable area in a nonlinear physical chart.
    # This is an adverse, not a surrogate for the native nonlinearity.
    rng=random.Random(277)
    f=lambda u:u+.18*math.sin(1.7*u)/1.7
    df=lambda u:1+.18*math.cos(1.7*u)
    g=lambda s:s-.12*math.sin(1.3*s)/1.3
    dg=lambda s:1-.12*math.cos(1.3*s)
    def inv(H,D,y):
        x=y
        for _ in range(10):x-=(H(x)-y)/D(x)
        return x
    def density(u,s):
        return df(u)*dg(s)*(1+.12*(f(u)*g(s))**2)
    def B(u,s):
        z=f(u)*g(s)
        return z+.12*z**3/9
    for _ in range(350):
        anchor=rng.uniform(-1,1);t=rng.uniform(-1,1);v=rng.uniform(-1,1);w=rng.uniform(-1,1)
        R=math.exp(rng.uniform(.25,2.4))
        U=inv(f,df,R*f(anchor)); S=inv(g,dg,g(t)/R)
        u1=R*df(anchor)/df(U);s1=dg(t)/(R*dg(S))
        e=abs(density(U,S)*u1*s1-density(anchor,t))
        ok(e<3e-11,'area invariance')
        jac=R*density(anchor,0)/density(U,0)
        if fault=='density':jac=R
        ok(abs(jac-u1)<3e-11,'density rather than flat derivative')
        if abs(R-u1)>1e-5:stats['flat_density_rejected']+=1
        direct=(B(anchor,t)-B(v,t))+(B(w,t)-B(anchor,t))-(B(w,t)-B(v,t))
        ok(abs(direct)<1e-12,'plaquette telescoping')
        stats['curved_chart_jacobian']+=1
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--fault',choices=['flux','deck','density','halfopen']); f=parser.parse_args().fault
    rng=random.Random(731820);c=Counter()
    for m in range(2,6):
        M,G=group(m)
        for y in G:
            for b in range(1,m):
                for sg in (-1,1):
                    w=gridcenter(minus(mv(power(b),y),y),M,sg);v=w
                    if any(2*abs(t)==M for t in w):c['actual_root_half_face']+=1
                    keep=True
                    for D in range(1,m):
                        v=mv(L,v);bounded=gridcenter(v,M,sg)==v;keep=keep and bounded
                        ok(keep==bounded,'true intermediate lifts vs two ends')
                        c['exact_lattice_endpoint_tests']+=1
    for M in (2,4,8,16,24):
        for v in [(M//2,0),(-M//2,0),(0,M//2),(0,-M//2)]:
            if f=='halfopen':ok(gridcenter(v,M,1)==gridcenter(v,M,-1),'injected closed tie convention')
            ok(gridcenter(v,M,1)!=gridcenter(v,M,-1),'opposite half-open faces');c['opposite_faces']+=1
    for _ in range(2700):
        m=rng.randrange(12,86);D=rng.randrange(2,m//4+1);b=rng.randrange(1,m//2+1);sg=rng.choice((-1,1))
        sched,p=schedule(D,b,m);qs=[]
        for k,j in sched:
            qs.append(qs[0] if j=='s' else random_root(rng,b if j=='r' else k))
        ns=[]
        for i,q in enumerate(qs):
            diff=minus(qs[(i+1)%len(qs)],q)
            ns.append(tuple(math.floor(a+T(1,2)) for a in diff))
        if rng.random()<.30:
            i=rng.randrange(len(ns));n=ns[i];nidx=rng.randrange(2);h=rng.choice((-1,1))
            ns[i]=tuple(a+h*(j==nidx) for j,a in enumerate(n))
        out=replay(sched,qs,ns,sg,D,b)
        c['inverse_branch_proposals']+=1
        if out is None:continue
        Y,vs=out;c['admitted_branches']+=1
        ok(accepted(Y,D,b,sg),'physical source predicate')
        newsched,newp,newqs,newvs,newns=recover(Y,D,b,m,sg)
        ok((newsched,newp,newqs,newvs,newns)==(sched,p,qs,vs,ns),'canonical branch one-to-one')
        c['overlap_long_power' if p else ('separated_two_gaps' if len(sched)==4 else 'touching_gap')]+=1
        if f in ('deck','flux') or c['exact_bundle_action']<475:flux(sched,qs,vs,ns,Y,c,f)
    for key,n in [('admitted_branches',600),('exact_bundle_action',450),('overlap_long_power',25),('separated_two_gaps',350),('touching_gap',70),('no_deck',40),('reversed_flux',40)]:
        ok(c[key]>=n,('missing coverage',key,c[key],n))
    for D in range(1,501):
        for b in range(1,501):
            if 2*b>=D:
                d=min(b,D);a=(math.log(3+2*math.sqrt(2))/2-.001)*d
            else:
                p=1+D//b;a=math.log(5)*p*b/2-math.log(3+2*math.sqrt(2))*b
            ok(a>=.15*D,'uniform rate, all overlaps');c['rate_splits']+=1
    smooth_tests(c,f)
    print(json.dumps(dict(sorted(c.items())),sort_keys=True,indent=2))
if __name__=='__main__':main()
