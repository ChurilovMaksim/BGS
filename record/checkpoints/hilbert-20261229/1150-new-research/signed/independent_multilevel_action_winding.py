"""Independent finite Hill/winding, transverse parity and Vandermonde dual-gauge tests."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from itertools import product
from math import gcd,lcm,comb
from collections import Counter
import json
C=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    C[s]+=1
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
I=[[1,0],[0,1]]
L=[[3,-4],[-2,3]]
def lv(z):return tuple(sum(a*b for a,b in zip(row,z)) for row in L)
def sub(z,y):return tuple(a-b for a,b in zip(z,y))
def gauss(A,V=False):
    a=[[Q(v) for v in x] for x in A];D=Q(1)
    for j in range(len(a)):
        k=next((k for k in range(j,len(a)) if a[k][j]),None)
        if k is None:return Q(0)
        if k!=j:a[k],a[j]=a[j],a[k];D=-D
        u=a[j][j];D*=u;a[j]=[w/u for w in a[j]]
        for k in range(len(a)):
            if k!=j:
                t=a[k][j];a[k]=[w-t*y for w,y in zip(a[k],a[j])]
    return [v[-1] for v in a] if V else D
for m in range(1,12):
 for seed in range(7):
  b=[Q(233+(i*i+seed*i)%23,1000) for i in range(m)];d=[Q(-1500-(2*i+seed)%143,1000) for i in range(m)]
  A=[[Q(0) for _ in range(m)] for _ in range(m)];D=I;bp=Q(1)
  for i in range(m):
    A[i][i]=-d[i]; A[i][(i+1)%m]-=b[i];A[i][(i-1)%m]-=b[i-1]
    bp*=b[i];D=mul([[-d[i]/b[i],-b[i-1]/b[i]],[1,0]],D)
  ck(gauss(A)==bp*(D[0][0]+D[1][1]-2),'full-variable-Hill-cyclic-determinant-including-one-two-edges')
# All physical BGS lifted bare edge/boundary phases exactly mod 1 with nontrivial half-character.
def act(z,m):
 q0=z[0];y=z;v=Q(0)
 for j in range(m):
    q,p=y;y=lv(y);u=y[0]
    v-=Q(3*u*u-2*q*u+3*q*q,8)
 nq,np=sub(y,z)
 return v-np*(q0+Q(nq,2)),int(nq*np)%2
for m in range(1,8):
 D=I
 for k in range(m):D=mul(L,D)
 T=[(D[i][0]-(i==0),D[i][1]-(i==1)) for i in range(2)]
 inv=gauss(T);(A,B),(c,d)=T
 for n,q in product(range(-2,3),repeat=2):
    z=(Q(d*n-B*q,inv),Q(A*q-c*n,inv));v,h=act(z,m)
    for sh in ((1,0),(0,1),(-2,3)):
     zz=tuple(z[i]+sh[i] for i in range(2));u,j=act(zz,m)
     ck((v-u).denominator==1 and h==j,'lift-invariance-with-odd-half-character')
    u,j=act(lv(z),m);ck((v-u).denominator==1 and j==h,'cyclic-action-and-boundary-half-sign')
def primitive(b,r):
 xyz=[Q(b**j) for j in range(r+2)]
 # independently solve affine data sum prefactor =0 and inverse moments, fixing highest weight to 1.
 E=[[a for a in xyz]]+[[a**(-k) for a in xyz] for k in range(1,r+1)]
 sol=gauss([list(a[:-1])+[-a[-1]] for a in E],True)+[Q(1)]
 mult=lcm(*(x.denominator for x in sol));v=[int(x*mult) for x in sol]
 g=gcd(*v);return [i//g for i in v]
def eg(a,b):
 if not b:return(abs(a),1 if a>0 else -1,0)
 g,u,v=eg(b,a%b);return(g,v,u-v*(a//b))
for r in range(1,7):
 p=primitive(2,r);d=-sum(p)
 b=max(2,abs(d));q=primitive(b,r);e=-sum(q);g,u,v=eg(d,e)
 ck(g==1,'independent-Vandermonde-fundamental-frequency-is-primitive')
 W=Counter()
 for a,vec,t in ((2,p,u),(b,q,v)):
    for j,w in enumerate(vec):W[a**j]+=t*w
 for N in (3,17,41,97,503):
    ck(sum(w*(a*(N+1)-1) for a,w in W.items())==1 and sum(W.values())==-1,'all-odd-exact-unit-phase-exponent')
    for k in range(1,r+1):
     err=sum(Q(w,(a*(N+1)-1)**k) for a,w in W.items())
     for t in range(k,r+1):
      ck(sum(Q(w*comb(t-1,k-1),a**t) for a,w in W.items())==0,'all-counterterms-of-the-stencil-vanish-exactly')
     upper=sum(abs(w)*2**(r+1)*Q(1,(a*(N+1))**(r+1)) for a,w in W.items())
     ck(abs(err)<=upper,'quantitative-uniform-real-multilevel-tail')
# Exact polynomial trace parity even with noncommuting varying transverse matrices.
def dm(i,t):
 return [[Q(3+i%3,70)+t*t*Q(i%2+1,111),t*Q(i+1,101)], [t*Q(i%3+1,78),Q(1,91)+t*t*Q(1,117)]]
for m in range(1,20):
 for t in [Q(0),Q(1,71),Q(2,53)]:
    A=B=I
    for i in range(m):A=mul(dm(i,t),A);B=mul(dm(i,-t),B)
    tr=lambda R:R[0][0]+R[1][1]
    ck(tr(A)==tr(B) and tr(A)>0,'true-transverse-trace-nonzero-at-short-times-even-in-jet')
print(json.dumps(dict(sorted(C.items())),indent=2))
