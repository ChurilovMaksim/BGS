"""Finite exact primitive-name algebra and high-slack triangle support.
Synthetic Fredholm factors only; no native spectral numerical claim."""
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import product
import json

def req(x,lab):
    if not x: raise RuntimeError(lab)

def add(A,i,c):
    if c:
        A[i]+=c
        if not A[i]:A.pop(i,None)

def mul(A,B,cap):
    C=defaultdict(F)
    for (p,a,b),c in A.items():
        for (q,u,v),d in B.items():
            if p+q<=cap:add(C,(p+q,a+u,b+v),c*d)
    return C
UNIT={(0,0,0):F(1)}
def times_sum(A):
    return sum(A.values(),F(0))

def poly_mul(A,B):
    C=defaultdict(F)
    for i,c in A.items():
        for j,d in B.items():add(C,i+j,c*d)
    return C

def scalar_ps(lam,n):
    return [{0:F(1)}]+[{0:lam**j,1:-lam**j} for j in range(1,n+1)]

def ps(eigs,n):
    A=[{0:F(int(j==0))} if j==0 else {} for j in range(n+1)]
    for lam in eigs:
        B=scalar_ps(lam,n);C=[defaultdict(F) for _ in range(n+1)]
        for j in range(n+1):
            for i in range(j+1):
                for h,c in poly_mul(A[i],B[j-i]).items():add(C[j],h,c)
        A=C
    return A

def H(d,P,e,cap):
    A=defaultdict(F)
    for j in range(cap//d+1):
        up=j+max(e,0);dn=j+max(-e,0)
        if up>=len(P) or dn>=len(P):continue
        for a,c in P[up].items():
            for b,f in P[dn].items():add(A,(d*j,d*a,d*b),c*f)
    return A

def profile(e,ds,Ps,cap,omit_own=False):
    p=sum(d*max(x,0) for d,x in zip(ds,e))
    req(p==sum(d*max(-x,0) for d,x in zip(ds,e)),('balance',e))
    A={(p,0,0):F(1)}
    for d,P,z in zip(ds,Ps,e):
        h=H(d,P,z,cap)
        if omit_own and z:h={i:c for i,c in h.items() if i[0]==0}
        A=mul(A,h,cap)
    return A

# direct enumeration of independently chosen positive/negative multiplicities
# with fixed excess. Different route than H profile factorization.
def direct(e,ds,Ps,cap):
    A=defaultdict(F)
    for ups in product(*(range(cap//d+1) for d in ds)):
        p=sum(d*x for d,x in zip(ds,ups))
        if p>cap:continue
        dns=tuple(x-z for x,z in zip(ups,e))
        if min(dns)<0 or any(y>=len(P) for y,P in zip(dns,Ps)):continue
        if sum(d*y for d,y in zip(ds,dns))!=p:continue
        U={0:F(1)};V={0:F(1)}
        for d,P,x,y in zip(ds,Ps,ups,dns):
            U=poly_mul(U,{d*a:c for a,c in P[x].items()})
            V=poly_mul(V,{d*b:c for b,c in P[y].items()})
        for a,c in U.items():
            for b,f in V.items():add(A,(p,a,b),c*f)
    return A

cnt=Counter();adv=Counter()
ds=(1,2,5,5)
for cap in (10,12,16,19):
    Ps=[ps(eigs,cap//d) for d,eigs in zip(ds,((F(1,3),F(-1,5)),(F(2,7),F(1,11)),(F(1,4),),(F(-1,6),F(1,9))))]
    for m in (-2,-1,0,1,2):
        core=(2*m,-m,0,0)
        for tag in (-1,0,1):
            e=(2*m,-m,tag,-tag)
            if sum(d*max(z,0) for d,z in zip(ds,e))>cap:continue
            a=profile(e,ds,Ps,cap);b=direct(e,ds,Ps,cap)
            req(a==b,('excess',cap,e))
            cnt['exact_general_profiles']+=1;cnt['exact_profile_coeffs']+=len(a)
            if a!=profile(e,ds,Ps,cap,True):adv['omit_own_common']+=1
    # Group optional tag over a specified short core. Absorb exact matched G
    # on other names, no inverses. All complete multiplicities retained.
    for m in (-2,-1,0,1,2):
        ecore=(2*m,-m,0,0);p=sum(d*max(z,0) for d,z in zip(ds,ecore))
        if p>cap:continue
        A={(p,0,0):F(1)}
        for i in (0,1):A=mul(A,H(ds[i],Ps[i],ecore[i],cap),cap)
        taglib=defaultdict(F)
        for z in (-1,0,1):
            B={(5*abs(z),0,0):F(1)}
            for i,e in ((2,z),(3,-z)):B=mul(B,H(ds[i],Ps[i],e,cap),cap)
            for x,c in B.items():add(taglib,x,c)
        factor=mul(A,taglib,cap);directsum=defaultdict(F)
        for z in (-1,0,1):
            e=(2*m,-m,z,-z)
            if p+5*abs(z)>cap:continue
            for x,c in direct(e,ds,Ps,cap).items():add(directsum,x,c)
        req(factor==directsum,('disjoint factor',cap,m));cnt['optional_tag_product']+=1

# High q cancellation is independent of coefficients on low-q rectangles:
# R=1 plus increment 1 constant row; synthetic F_T R cancels constant only q>=Q0.
# Additional arbitrary low-q rows with h=1,d,d-1 cannot hit high clock after short core shift.
def rect(A,q,j,h,c,shift=(0,0,0)):
    p0,u,v=shift
    for a,b in product((0,1),repeat=2):add(A,(q+j+p0,j+u+h*a,j+v+h*b),F(c)*(-1)**(a+b))

def tri(A,N):
    C=defaultdict(F)
    for (p,a,b),w in A.items():
        if a+b<=N:add(C,p,w*a*b)
        if a+b<N:add(C,p+N-a-b,w*(N-a)*(N-b))
    return C
for N in (21,41,61,81,101):
    cap=2*N;P=N//12;Q0=N//12;d=4
    R=defaultdict(F,UNIT);tag=defaultdict(F)
    for q in range(1,cap+1):
        for j in range(cap-q+1):
            rect(R,q,j,1,1)
            if q>=Q0:rect(tag,q,j,1,-1)
            else:
                rect(tag,q,j,d,F((q+j)%4-2,3))
                rect(tag,q,j,d-1,F((q+j)%5-2,7),(1,1,1))
    C=defaultdict(F,R)
    for x,c in tag.items():add(C,x,c)
    for p0 in range(P+1):
        for a0,b0 in product(range(p0+1),repeat=2):
            mon={(p0,a0,b0):F(1)}
            combined=tri(mul(mon,C,cap),N)
            req(all(v==0 for m,v in combined.items() if 5*N<=4*m<=7*N),('high-q',N,p0,a0,b0))
            cnt['high_q_cancel']+=1
    p0=N//2
    adverse=tri({(p0,0,0):F(1)},N)
    req(adverse.get(N+p0)==N*N and 5*N<=4*(N+p0)<=7*N,('high-core adversary',N))
    adv['high_clock_core_survives']+=1
print(json.dumps({'counts':dict(cnt),'adverse':dict(adv),'pass':True},sort_keys=True))
