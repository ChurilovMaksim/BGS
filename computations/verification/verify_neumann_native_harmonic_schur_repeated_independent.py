#!/usr/bin/env python3
"""Independent exact compact-group convolution, repeated matching, Catalan and finite Haar guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import permutations, product, combinations
from math import comb, factorial
import sympy as sp

def ck(p,msg):
    if not p:raise AssertionError(msg)

def inv(p):
    q=[None]*len(p)
    for i,j in enumerate(p):q[j]=i
    return tuple(q)
def compose(p,q):return tuple(p[j] for j in q)
def cycles(p):
    seen=set();ls=[]
    for i in range(len(p)):
        if i not in seen:
            j=i;n=0
            while j not in seen:seen.add(j);n+=1;j=p[j]
            ls.append(n)
    return ls
def length(p):return len(p)-len(cycles(p))
def cat(k):return comb(2*k,k)//(k+1)
def p0(p):
    v=1
    for l in cycles(p):v*=cat(l-1)
    return v
def pad(p,d):return p+tuple(range(len(p),len(p)+d))

# Exact deterministic completion matching the theorem: keep all old-original edges.
def compatible(A,B):
    if Counter(A)!=Counter(B):return
    keys=sorted(set(A));ps=[[i for i,a in enumerate(A) if a==key] for key in keys]
    qs=[[i for i,b in enumerate(B) if b==key] for key in keys]
    for lists in product(*(permutations(q) for q in qs)):
        out=[None]*len(A)
        for ii,jj in zip(ps,lists):
            for i,j in zip(ii,jj):out[i]=j
        yield tuple(out)
def defect(a,b):
    return len(a)-sum((Counter(a)&Counter(b)).values())
def complete(r,sigma,a,b):
    ans=[None]*r
    for i in range(r):
        if sigma[i]<r:
            ck(a[i]==b[sigma[i]],"retained equal-label edge")
            ans[i]=sigma[i]
    P=[i for i in range(r) if ans[i] is None];Q=[j for j in range(r) if j not in ans]
    d0=defect(a,b)
    ck(defect(tuple(a[i] for i in P),tuple(b[j] for j in Q))==d0,"preserved residual defect")
    for label in sorted(set(a+b)):
        pp=[i for i in P if a[i]==label];qq=[j for j in Q if b[j]==label]
        for i,j in zip(pp,qq):ans[i]=j;P.remove(i);Q.remove(j)
    for i,j in zip(P,Q):
        ck(a[i]!=b[j],"last-stage mismatches")
        ans[i]=j
    ans=tuple(ans)
    ck(sum(a[i]!=b[ans[i]] for i in range(r))==d0,"minimal mismatch completion")
    return ans
naug=0;nfiber=0
# Exhaustive binary label pairs at modest size, including unmatched/r=2,d=2.
cases=[(1,1),(2,1),(2,2),(3,1),(3,2),(4,1)]
for r,d in cases:
    R=r+d
    for A in product(range(2),repeat=R):
        for B in product(range(2),repeat=R):
            a=A[:r];b=B[:r];D=defect(a,b)
            cnt=Counter()
            for s in compatible(A,B):
                ck(D<=d,"exact auxiliary mismatch threshold")
                alpha=complete(r,s,a,b)
                diff=compose(inv(pad(alpha,d)),s)
                ck(sum(i!=u for i,u in enumerate(diff))<=2*d and length(diff)<=2*d,"local permutation support")
                cnt[alpha]+=1;naug+=1
            for alpha,n in cnt.items():
                ck(n<=sum(comb(r,j)*factorial(j+d) for j in range(d+1))<=R**(4*d),"per-preimage bound")
                nfiber+=1
# Exact Catalan ratio and length change under one transposition.
ntrans=0
for R in range(2,8):
    for pi in permutations(range(R)):
        p=p0(pi);l=length(pi)
        for i,j in combinations(range(R),2):
            q=list(pi);q[i],q[j]=q[j],q[i];q=tuple(q)
            ck(p0(q)<=R**8*p and abs(length(q)-l)==1,"one transposition Catalan/length bound")
            ntrans+=1

# Small exact Haar Weingarten checks on repeated cells.
# Use inverse Gram (independent of path expansion), rational matrices.
nh=0
for k in range(1,5):
    Ps=list(permutations(range(k)));ix={p:i for i,p in enumerate(Ps)}
    for N in (max(k,2),k+2,2*k+3):
        G=sp.Matrix([[N**len(cycles(compose(inv(a),b))) for b in Ps] for a in Ps])
        e=sp.zeros(len(Ps),1);e[ix[tuple(range(k))]]=1
        W=G.inv()*e
        # Test all binary row and column label tuples of size k.
        for a,b in product(product(range(2),repeat=k),repeat=2):
            A=list(compatible(a,a));B=list(compatible(b,b))
            H=factorial(1)
            for x in Counter(zip(a,b)).values():H*=factorial(x)
            pairs=Counter(compose(inv(alpha),zz) for alpha in A for zz in B)
            ck(pairs[tuple(range(k))]==H and all(v==H for v in pairs.values()),"H coset count for each attainable permutation")
            haar=sum(v*W[ix[pi]] for pi,v in pairs.items())
            ck(haar>0,"positive Haar moment")
            # For N big enough compare with first-order geometric leading bound
            mass=sum(F(v*p0(pi),N**(k+length(pi))) for pi,v in pairs.items())
            ck(mass>=F(H,N**k),"absolute diagram identity lower")
            if N>4*k*k:
                t=F(4*k*k,N)
                ck(mass<=F(H,N**k)/(1-t),"geometric leading mass upper")
            nh+=1
# Independent rational Schur convolution in a noncentral S3 law using standard subrep of permutation rep.
Ps=list(permutations(range(3)))
def Pmat(p):return sp.Matrix(3,3,lambda i,j:int(i==p[j]))
P0=sp.eye(3)-sp.ones(3)/3
P1=sp.ones(3)/3
# Deliberately noncentral law on e and one 3-cycle / transposition.
A=(2*sp.eye(3)+Pmat((1,2,0))+3*Pmat((1,0,2)))/6
ck(A*P0!=P0*sp.trace(A*P0)/2,"actual source nonscalar")
nSchur=0
for mult in (1,2,4,7):
    B=sp.Rational(2,mult)*A*P0
    integral=sp.zeros(3)
    for g in Ps:
        R=Pmat(g)
        b=mult*sp.trace(B*R.T)
        integral+=R*b/6
    ck(integral==A*P0 and integral*P1==sp.zeros(3),"Schur multiplier D/m and no centrality")
    nSchur+=1
# Exact corridor example and tilt degree slack.
gamma=F(1,7);u=F(1,25);delta=F(1,30)
ck(u+F(18,5)*gamma<F(3,5) and u+2*gamma<F(1,2) and u+3*gamma<F(1,2)
   and u+F(7,2)*gamma<F(5,8) and delta<u,"power corridor")
ntilt=0
for r in (100,1000,10000):
    for l in (1,2,5):
        for de in (F(1,20),F(1,100)):
            T=F(3,4)*r;tj=T/l
            ks=[((1+de)*tj).__ceil__() for _ in range(l)]
            ck(sum(ks)<=r and all(k>=tj for k in ks),"tilt degree fixture")
            if sum(ks)+2<=r and de*tj>=4:
                ck(all(k+1+de*tj/2<=(1+2*de)*tj for k in ks),"rounded event interval")
                ntilt+=1
print(f"PASS {naug} exact augmented matchings, {nfiber} deterministic preimage fibers incl repeated/unmatched")
print(f"PASS {ntrans} exhaustive Catalan/length transposition guards through S7")
print(f"PASS {nh} exact inverse-Gram Haar moments/stabilizer diagram fixtures, {nSchur} noncentral Schur multipliers, {ntilt} tilt fixtures")
