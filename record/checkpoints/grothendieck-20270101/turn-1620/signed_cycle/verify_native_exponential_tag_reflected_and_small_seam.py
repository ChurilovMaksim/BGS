"""Finite exact Laurent moment and original finite triangular small-seam controls.
Synthetic formal series, no native spectral numerical claim."""
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import product
from math import factorial
import json

def req(x,lab):
    if not x: raise RuntimeError(lab)
def add(P,k,c):
    if c:
        P[k]+=c
        if not P[k]:P.pop(k,None)
def mul(P,Q,cap):
    A=defaultdict(F)
    for (p,a,b),c in P.items():
        for (r,u,v),d in Q.items():
            if p+r<=cap:add(A,(p+r,a+u,b+v),c*d)
    return A
U={(0,0,0):F(1)}
def exp_germ(lam,cap,scalar=False):
    # recurrence m c_m=Σ_s s log_s c_{m-s}
    H=[defaultdict(F) for _ in range(cap+1)];H[0][(0,0)]=F(1)
    for m in range(1,cap+1):
        for s,z in lam.items():
            if s>m:continue
            if scalar:
                for (a,b),c in H[m-s].items():add(H[m],(a,b),c*z*F(s,m))
            else:
                for (a,b),c in H[m-s].items():
                    for u,v in product((0,s),repeat=2):add(H[m],(a+u,b+v),c*z*F(s,m)*(-1)**((u>0)+(v>0)))
    return {(p,a,b):c for p,H0 in enumerate(H) for (a,b),c in H0.items()}
def RR(cap):
    Q=defaultdict(F,U)
    for q in range(1,cap+1):
      for j in range(cap-q+1):
        for a,b in product((0,1),repeat=2):add(Q,(q+j,j+a,j+b),F((-1)**(a+b)))
    return Q
def tri(H,N,p,A,B,mcap):
    O=defaultdict(F)
    for (r,u,v),c in H.items():
        P=p+r;a=A+u;b=B+v
        if a+b<=N and P<=mcap:add(O,P,c*a*b)
        if a+b<N and P+N-a-b<=mcap:add(O,P+N-a-b,c*(N-a)*(N-b))
    return O
def expected(M,N,p,A,B,mcap):
    O=defaultdict(F);g=N-A-B
    if g<0:return O
    for (r,u,v),c in M.items():
        req(u==v==0,'scalar')
        if p+r<=mcap:add(O,p+r,c*A*B)
        if g>0:
            if p+r+1<=mcap:add(O,p+r+1,-c*A*B)
            for z in range(1,g+1):
                if p+r+z<=mcap:add(O,p+r+z,c)
    return O

cnt=Counter();adv=Counter()
for L in (3,5,7,9):
    cap=26
    # arbitrary long/window coefficients, λ_s=1/s below L
    lam={s:F(1,s) for s in range(1,L)}
    lam.update({s:F((s%5)-2,7*s) for s in range(L,2*L)})
    S=exp_germ(lam,cap);M=exp_germ(lam,cap,True)
    R=RR(cap);H=mul(M,mul({(0,0,0):F(1),(1,0,0):F(-1)},R,cap),cap)
    Sr={k:v for k,v in S.items() if k[1]+k[2]<L}
    Hr={k:v for k,v in H.items() if k[1]+k[2]<L}
    req(Sr==Hr,('small numerator seam identity',L))
    cnt['exact_small_num_coefficients']+=len(Sr)
    for N in (11,17,23):
       for A in range(N+1):
        for g in range(L):
          B=N-A-g
          if B<0:continue
          p=max(A,B)+2;mcap=p+cap
          a=tri(S,N,p,A,B,mcap);b=expected(M,N,p,A,B,mcap)
          req(a==b,('exact seam convolution',L,N,A,B,p,a,b))
          cnt['seam_controls']+=1
          cnt['seam_output_coefficients']+=len(a)
          if g==0:cnt['equality_shell']+=1
          if g>0:
             wrong=defaultdict(F)
             for (r,u,v),c in M.items():
                if p+r<=mcap:add(wrong,p+r,c*A*B)
                for z in range(1,g+1):
                    if p+r+z<=mcap:add(wrong,p+r+z,c)
             if wrong!=a:adv['missing_impulse_difference']+=1

# Five-window exact moments with rational prescribed log mass (-7), not irrational numerical log N.
def solve(A,b):
    R=[list(map(F,row))+[F(x)] for row,x in zip(A,b)]
    for i in range(len(b)):
        j=next(j for j in range(i,len(b)) if R[j][i]);R[i],R[j]=R[j],R[i]
        z=R[i][i];R[i]=[x/z for x in R[i]]
        for k in range(len(b)):
            if k!=i:
                z=R[k][i];R[k]=[x-z*y for x,y in zip(R[k],R[i])]
    return [r[-1] for r in R]
def pmul(A,B,n=3):
    return [sum(A[i]*B[j-i] for i in range(j+1)) for j in range(n)]
def pexp(A,n=3):
    req(A[0]==0,'zero normalized log')
    H=[F(1)]+[F(0)]*(n-1)
    for j in range(1,n):H[j]=sum(i*A[i]*H[j-i] for i in range(1,j+1))/j
    return H
for L in (3,7,17,41):
    rs=(-2,-1,0,1,2)
    A=[[sum(F(s)**r for s in range(i*L,(i+1)*L))*L for i in range(1,6)] for r in rs]
    b=[(-7 if r==-2 else 0)-sum(F(s)**(r+1) for s in range(1,L)) for r in rs]
    c=solve(A,b)
    K={s:F(s) for s in range(1,L)}
    for i in range(1,6):
        for s in range(i*L,(i+1)*L):K[s]=L*c[i-1]
    lam={s:k/F(s*s) for s,k in K.items()}
    for r in rs:req(sum(k*F(s)**r for s,k in K.items())==(-7 if r==-2 else 0),('five moments',L,r))
    cnt['five_moments']+=5
    # Euler expansion y=e^t: normalize M by its e^-7 mass.
    qlog=[F(0)]+[sum(z*((s**i)+((-s)**i))/factorial(i) for s,z in lam.items()) for i in (1,2)]
    Q=pexp(qlog)
    Ulog=[F(0)]+[sum(s*z*(-s)**i/factorial(i) for s,z in lam.items()) for i in (1,2)]
    UVlog=[sum(k*(-s)**i/factorial(i) for s,k in K.items()) for i in (0,1,2)]
    U=pmul(Q,Ulog);UV=pmul(Q,[a+b for a,b in zip(pmul(Ulog,Ulog),UVlog)])
    req(Q==[1,0,0] and U==[0,0,0] and UV==[0,0,0],('reflected moments',L,Q,U,UV))
    cnt['reflected_laurent_moments']+=9
    Mlog=[F(0)]+[sum(z*s**i/factorial(i) for s,z in lam.items()) for i in (1,2)]
    req(pexp(Mlog)==[1,0,0],'scalar normalized moments');cnt['scalar_moments']+=3
print(json.dumps({'counts':dict(cnt),'adverse':dict(adv),'pass':True},sort_keys=True))
