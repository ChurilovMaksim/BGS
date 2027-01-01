"""Finite exact high-clock mask, signed core and primitive disjointness controls."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import product
import json

def req(x,lab):
    if not x: raise RuntimeError(lab)

cnt=Counter();adv=Counter()
mins=[]

# complete signed core sum of exact Gaussian-rational phases via complex pairs
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def conj(z):return(z[0],-z[1])
def add(z,w):return(z[0]+w[0],z[1]+w[1])
def agg(xs):
    y=(F(0),F(0))
    for z in xs:y=add(y,z)
    return y
for L in range(2,12):
    xs=[(F((-1)**i*(i+1),L+1),F((i%3)-1,7)) for i in range(L)]
    a=agg(mul(x,conj(y)) for i,x in enumerate(xs) for j,y in enumerate(xs) if i!=j)
    s=agg(xs);m=mul(s,conj(s));d=agg(mul(x,conj(x)) for x in xs)
    b=(m[0]-d[0],m[1]-d[1])
    req(a==b and a[1]==0,('signed complete',L));cnt['signed_complete']+=1
    if a!=agg(mul(x,conj(y)) for i,x in enumerate(xs) for j,y in enumerate(xs) if i<j):
        adv['incomplete_subset']+=1

# Exact finite degree and mask supports. Every output admitted tag clock ≥ δN
# and all raw core-only outputs outside high band. No approximations.
for N in (41,61,81,101,151):
    Pmin=(9*N+9)//10;Pmax=(11*N)//10;Mmin=(5*N+3)//4;Mmax=7*N//4
    thresh=max(1,N//20)
    low=10**9
    for p in (Pmin,(Pmin+Pmax)//2,Pmax):
        req(2*p>Mmax,('own degree',N,p));cnt['own_H_G_absent']+=1
        req(Mmax-p<p,('tag names',N,p));cnt['name_disjoint']+=1
        for ell,u,v in ((0,0,0),(1,0,1),(2,2,1)):
            for a,b in product((0,p),repeat=2):
                core_p=p+ell;A=a+u;B=b+v
                if A+B<=N:req(not Mmin<=core_p<=Mmax,('bare direct',N,p,a,b,ell,u,v))
                if A+B<N:req(not Mmin<=core_p+N-A-B<=Mmax,('bare reflect',N,p,a,b,ell,u,v))
                cnt['bare_core_masks']+=1
                for h,shift in ((1,0),(4,0),(3,1)):
                    for q in range(Mmax-p-ell+1):
                        for j in range(Mmax-p-ell-q+1):
                            # principal b=0 q=0 absent; cutoff q<d absent
                            supported=(q>=1 if h==1 else q>=4)
                            for A1,B1 in product((0,1),repeat=2):
                                degA=A+j+shift+h*A1;degB=B+j+shift+h*B1
                                inp=p+ell+q+j+shift
                                # true tag numerator support as well
                                if j+shift+h*A1>q+j+shift or j+shift+h*B1>q+j+shift:continue
                                out=[]
                                if degA+degB<=N:out.append(inp)
                                if degA+degB<N:out.append(inp+N-degA-degB)
                                if supported and any(Mmin<=m<=Mmax for m in out):
                                    req(q+j+shift>=thresh,('high macroscopic tag',N,p,ell,u,v,a,b,h,q,j,A1,B1,out))
                                    req(q+j+shift<p,('name split',N,p,q,j,shift))
                                    low=min(low,q+j+shift)
                                    cnt['admitted_macroscopic_rows']+=1
                                    if q<N//20 and j>N//20:adv['q_only_localization_insufficient']+=1
    mins.append((N,low))

# Synthetic exact row cancellation on macroscopic q+j domain:
# all remaining raw low-tag-clock rectangle terms have no band support.
def addpoly(A,key,c):
    if c:
        A[key]+=c
        if not A[key]:A.pop(key,None)
def rect(A,q,j,h,c,shift):
    for a,b in product((0,1),repeat=2):
        addpoly(A,(q+j+shift,j+shift+h*a,j+shift+h*b),F(c)*(-1)**(a+b))
def high(A,N,p,a,b,ell,u,v):
    out=defaultdict(F)
    for (q,c,d),w in A.items():
        P=p+ell+q;C=a+u+c;D=b+v+d
        if C+D<=N and 5*N<=4*P<=7*N:addpoly(out,P,w*C*D)
        if C+D<N and 5*N<=4*(P+N-C-D)<=7*N:addpoly(out,P+N-C-D,w*(N-C)*(N-D))
    return out
for N in (41,61,81,101):
    cap=2*N;Q0=max(1,N//20)
    R=defaultdict(F,{(0,0,0):F(1)});tag=defaultdict(F)
    for q in range(1,cap+1):
        for j in range(cap-q+1):
            rect(R,q,j,1,1,0)
            if q+j>=Q0:rect(tag,q,j,1,-1,0)
            elif q>=4:
                rect(tag,q,j,4,F((q+j)%5-2,3),0)
                rect(tag,q,j,3,F((q+j)%7-3,5),1)
    A=defaultdict(F,R)
    for key,c in tag.items():addpoly(A,key,c)
    ps=((9*N+9)//10,N,(11*N)//10)
    for p in ps:
        for a,b in product((0,p),repeat=2):
            for ell,u,v in ((0,0,0),(1,0,1),(2,2,1)):
                req(not high(A,N,p,a,b,ell,u,v),('exact high cut',N,p,a,b,ell,u,v))
                cnt['exact_symmetric_tag_cancel']+=1
    # Raw direct p in high band can survive; not covered by theorem.
    p=(3*N)//2
    req(high({(0,0,0):F(1)},N,p,N//4,N//4,0,0,0),('high core adverse direct',N))
    adv['in_band_core_survives']+=1
print(json.dumps({'counts':dict(cnt),'adverse':dict(adv),'min_admitted_tag_clock':mins,'pass':True},sort_keys=True))
