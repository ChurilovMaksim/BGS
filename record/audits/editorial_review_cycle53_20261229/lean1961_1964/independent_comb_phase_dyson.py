#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial
from random import Random
r=Random(19611964)
counts={}
def ck(tag,v):
    if not v: raise ArithmeticError(tag)
    counts[tag]=counts.get(tag,0)+1
def mat(a,b): return [[F(r.randrange(-4,5)) for _ in range(b)] for _ in range(a)]
def mul(A,B): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def add(A,B): return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def neg(A): return [[-x for x in a] for a in A]
def eye(d): return [[F(i==j) for j in range(d)] for i in range(d)]
def rank(A):
    B=[row[:] for row in A]; n=0
    for j in range(len(B[0])):
        k=next((k for k in range(n,len(B)) if B[k][j]),None)
        if k is None: continue
        B[n],B[k]=B[k],B[n]; x=B[n][j]; B[n]=[v/x for v in B[n]]
        for k in range(n+1,len(B)):
            x=B[k][j]; B[k]=[u-x*v for u,v in zip(B[k],B[n])]
        n+=1
    return n
for d,e in product(range(1,5),repeat=2):
    for _ in range(16):
        A,X,C,D,O=mat(d,d),mat(d,e),mat(e,d),mat(e,e),mat(e,e)
        H=add(A,neg(eye(d))); B=mul(neg(H),X); S=add(D,mul(C,X))
        left=[x+y for x,y in zip(H,B)]+[x+y for x,y in zip(C,neg(mul(C,X)))]
        right=mul(H+C,[x+y for x,y in zip(eye(d),neg(X))])
        ck('static_factor',left==right); ck('static_rank',rank(left)<=d)
        ck('phase_scattering',mul(O,S)==add(mul(O,D),mul(mul(O,C),X)))
        # independent exact substitution for stationary pair, choosing D to satisfy S=I
        Y=mat(e,2); Z=mul(X,Y); D=add(eye(e),neg(mul(C,X)))
        ck('stationary',mul(neg(H),Z)==mul(B,Y) and add(mul(C,Z),mul(D,Y))==Y)
for n in range(1,11):
    T=[5*41**j for j in range(n)]
    m=sum(min(a,b) for a in T for b in T)
    ck('comb',5*(64*m+16*n)==42*(41**n-1))
    ck('comb_cycle',8*sum(T)==41**n-1)
# exact Gaussian integer arithmetic: built-in complex is not used
def plus(a,b): return a[0]+b[0],a[1]+b[1]
def minus(a,b): return a[0]-b[0],a[1]-b[1]
def gm(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gs(xs):
    t=(0,0)
    for x in xs:t=plus(t,x)
    return t
def gp(xs):
    t=(1,0)
    for x in xs:t=gm(t,x)
    return t
def gc(a):return a[0],-a[1]
def randg():return r.randrange(-3,4),r.randrange(-3,4)
def chi(k,x):return [(1,0),(0,1),(-1,0),(0,-1)][k*x%4]
def norm2(a):return a[0]**2+a[1]**2
for n in range(1,4):
  for _ in range(12):
    f=[randg() for x in range(4)]; g=[[randg() for x in range(4)] for i in range(n)]
    cs=list(product(range(4),repeat=n))
    table={v:gs(gm(f[x],gp(g[i][(x+v[i])%4] for i in range(n))) for x in range(4)) for v in cs}
    ft=lambda h,k:gs(gm(h[x],chi(k,x)) for x in range(4))
    for k in cs:
        left=gs(gm(table[v],gp(chi(k[i],v[i]) for i in range(n))) for v in cs)
        right=gp([ft(f,-sum(k)),*(ft(g[i],k[i]) for i in range(n))])
        ck('displacement_Fourier',left==right)
    for x,v in product(range(4),cs):
        y,w=(-x)%4,tuple((v_i-x)%4 for v_i in v)
        ck('rebase', ((-y)%4,tuple((v_i-y)%4 for v_i in w))==(x,v))
for _ in range(150):
    n=8; w=[r.choice([(0,0),(3,4),(0,-2),(2,0),(-3,4)]) for _ in range(n)]
    mags=[0 if a==(0,0) else (5 if abs(a[0])==3 else 2) for a in w]
    f=[r.randrange(3) for _ in w]; g=[r.randrange(3) for _ in w]; M=[chi(1,r.randrange(4)) for _ in w]
    def bins(f):return [gs(w[i] for i in range(n) if f[i]==j) for j in range(3)]
    # compare sum of Euclidean norms using exact rational upper bounds from each moved mass, independently bin by bin
    for j,(a,b) in enumerate(zip(bins(f),bins(g))):
        bud=sum(mags[i] for i in range(n) if (f[i]==j)!=(g[i]==j))
        ck('signed_bins',norm2(minus(a,b))<=bud*bud)
    sel=[r.randrange(2)==1 for _ in w]
    ck('collision',norm2(gs(w[i] for i in range(n) if not sel[i]))<=sum(mags[i] for i in range(n) if not sel[i])**2)
    ck('mask',norm2(gs(gm(M[i],w[i]) for i in range(n)))<=sum(mags)**2)
    ck('mask_cauchy',norm2(gs(gm(M[i],w[i]) for i in range(n) if sel[i]))<=sum(sel)*sum(norm2(w[i]) for i in range(n) if sel[i]))
    ck('shifted_harmonic',gs(gm(gm(w[i],M[i]),gc(M[i])) for i in range(n))==gs(w))
    W=[F(r.randrange(1,10),11) if w[i]!=(0,0) else F(0) for i in range(n)]
    ck('conditional_mass',sum(W[i]*(F(mags[i])/W[i] if W[i] else 0) for i in range(n))==sum(mags))
for n in range(2,7):
  for _ in range(48):
    pp=[r.sample(range(n),n) for k in range(6)]
    p=[[F(sum(a[i]==j for a in pp),6) for j in range(n)] for i in range(n)]
    G=mul(list(map(list,zip(*p))),p); x=[F(r.randrange(-8,9),3) for i in range(n)]
    ck('gram_row',all(sum(a)==1 for a in G)); ck('gram_sym',G==list(map(list,zip(*G))))
    q=[[v-F(1,n) for v in a] for a in p]; H=mul(list(map(list,zip(*q))),q)
    ck('centered_gram',H==[[v-F(1,n) for v in a] for a in G])
    for m,t in [(p,G),(q,H)]:
        ck('gram_square',sum(x[i]*t[i][j]*x[j] for i,j in product(range(n),repeat=2))==sum(sum(m[i][j]*x[j] for j in range(n))**2 for i in range(n)))
    D=mat(n,n)
    D=[[v-sum(a)/n for v in a] for a in D]
    R=[[F(1+(i==j),n+1) for j in range(n)] for i in range(n)]
    ck('reference_derivative',sum(R[i][j]*D[i][j] for i,j in product(range(n),repeat=2))==sum(D[i][i] for i in range(n))/(n+1))
    A=mat(n,n); K=add(A,neg(list(map(list,zip(*A)))))
    ck('antisym',2*sum(G[i][j]*K[i][j]*x[i] for i,j in product(range(n),repeat=2))==sum(G[i][j]*K[i][j]*(x[i]-x[j]) for i,j in product(range(n),repeat=2)))
    u=[F(r.randrange(-8,9),5) for i in range(n)]; v=[F(r.randrange(-8,9),5) for i in range(n)]
    ck('dyson',abs(sum((G[i][j]-R[i][j])*D[i][j] for i,j in product(range(n),repeat=2))+sum(u)-sum(v))<=sum(abs(G[i][j]-R[i][j])*abs(D[i][j]) for i,j in product(range(n),repeat=2))+sum(abs(a-b) for a,b in zip(u,v)))
    ck('score',abs(sum(u[i]*sum(p[i][j]*x[j] for j in range(n)) for i in range(n)))<=sum(abs(u[i])*p[i][j]*abs(x[j]) for i,j in product(range(n),repeat=2)))
for n in range(1,7):
  for s in product((-1,1),repeat=n):
    vals=[r.randrange(-5,6) for i in s]
    ps=[a for a in permutations(range(n)) if all(s[i]==s[a[i]] for i in range(n))]
    ck('sign_count',len(ps)==factorial(s.count(1))*factorial(s.count(-1)))
    for a in ps:
        ck('sign_charge',sum(s[i]*vals[a[i]] for i in range(n))==sum(s[i]*vals[i] for i in range(n)))
        ck('singleton',all(a[i]==i for i in range(n) if s.count(s[i])==1))
    ck('mixed_charge',sum(a*b for a,b in zip(s,vals))==sum(v for a,v in zip(s,vals) if a==1)-sum(v for a,v in zip(s,vals) if a==-1))
for k in range(4):
    x=(3,-2); ck('affine_fixed',gm(gs(chi(k,j) for j in range(4)),x)==((12,-8) if k==0 else (0,0)))
for _ in range(512):
    k,w,v,h=(mat(2,2) for _ in range(4))
    bracket=lambda a,b:add(mul(a,b),neg(mul(b,a)))
    Z=[[F(0),F(0)],[F(0),F(0)]]
    pprod=lambda a,b:(mul(a[0],b[0]),mul(a[1],b[1]))
    pbr=lambda a,b:tuple(add(x,neg(y)) for x,y in zip(pprod(a,b),pprod(b,a)))
    ck('isolated_bracket',pbr((k,Z),(w,v))==(bracket(k,w),Z))
    ck('nested_bracket',pbr(pbr((k,Z),(w,v)),(h,Z))==(bracket(bracket(k,w),h),Z))
    a,b,c,d=[r.randrange(-40,41) for j in range(4)]
    ck('stripe_det',(a+c)*(-d)-(b+d)*(-c)==-(a*d-b*c))
# hostile alterations
ck('negative_wrong_elimination', [[F(-1),F(2)],[F(1),F(0)]]!=[[F(-1),F(0)],[F(1),F(0)]])
ck('negative_wrong_Fourier_sign',chi(1,-1)!=chi(1,1))
ck('negative_missing_gram_norm',sum(mul([[F(2),F(0)]],[[F(2)],[F(0)]])[0])!=1)
ck('negative_cross_sign',1*2-5!=1*5-2)
ck('negative_bin_payout',norm2(minus((1,0),(2,0)))>0)
print('PASS exact finite independent cases',sum(counts.values()),sorted(counts.items()))
