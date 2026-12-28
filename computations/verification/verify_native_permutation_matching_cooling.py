#!/usr/bin/env python3
"""Positive whole permutation matching and true toral two-shift certificates.
Weights on the bookkeeping tests are rational/combinatorial, never claimed
to compute the literal physical W6 coefficients or their asymptotic energy."""
import sys
if sys.flags.optimize or not __debug__:raise RuntimeError('optimized Python refused')
from itertools import product,permutations,combinations
from math import gcd,prod,factorial,comb
from fractions import Fraction as F
from collections import Counter,deque
from functools import lru_cache
import json
def ck(v,s):
    if not v:raise ArithmeticError(s)
def L(x):a,b=x;return 3*a-4*b,-2*a+3*b
def mod(x,D):return tuple(t%D for t in x)
def dm(x,y,D):return tuple((a-b)%D for a,b in zip(x,y))
def cent(x,D):return tuple((a+D//2)%D-D//2 for a in x)
@lru_cache(None)
def group(m):
    A,B=(1,0),(0,1)
    for i in range(m):A,B=L(A),L(B)
    a,c=1-A[0],-A[1];b,d=-B[0],1-B[1];D=abs(a*d-b*c)
    gg=[mod((d,-c),D),mod((-b,a),D)];q=deque([(0,0)]);seen={(0,0)}
    while q:
        x=q.popleft()
        for h in gg:
            y=mod(tuple(s+t for s,t in zip(x,h)),D)
            if y not in seen:seen.add(y);q.append(y)
    ck(len(seen)==D,'lattice size');return D,sorted(seen)
def toral():
    cc=pre=lowpairs=bon=0;dims=[]
    for m in range(1,7):
        D,roots=group(m);seq={};cw={};dims.append(D)
        for x in roots:
            line=[];cost=0;z=cent(x,D)
            for _ in range(m):
                line.append(mod(z,D));n=cent(L(z),D);cost+=L(z)!=n;z=n
            seq[x]=line;cw[x]=cost
        for s,t in combinations(range(m),2):
            h=Counter(dm(seq[y][t],seq[y][s],D)for y in roots)
            g=group(gcd(m,t-s))[0]
            ck(all(n==g for n in h.values())and len(h)*g==D,'exact translated overlap resolvent')
            pre+=len(h);cc+=1
            if m<=5:
                sparse=[v for v in roots if cw[v]<=1]
                compressed=sum(h[dm(vt,vs,D)]for vt in sparse for vs in sparse)
                orig=sum(dm(seq[y][t],dm(seq[y][s],v,D),D)in set_s for set_s in [set(sparse)]for y in roots for v in sparse)
                ck(orig==compressed<=g*len(sparse)**2,'two centered sparse supports fiber count');lowpairs+=1
        if m<=3:
            # Positive D^m scaled pair weight; nonsymmetric true toral cost.
            E=(4*D*D)**m;A=zz=uni=ov=0
            wt={x:1+min((3*a+b)%5 for a,b in seq[x])for x in roots}
            diag=sum(q*q for q in wt.values())
            for x in roots:
                for y in roots:
                    z=[]
                    for s in range(m):
                        z.append(prod(4*D*D-(D+max(map(abs,cent(seq[x][i],D))))*max(map(abs,cent(dm(seq[y][(s+i)%m],seq[x][i],D),D)))for i in range(m)))
                    alpha=wt[x]*wt[y];b=E**m-prod(E-q for q in z)
                    hard=x in seq[y];uni+=alpha*b;zz+=alpha*z[0];A+=alpha*hard
                    sum2=sum(z[i]*z[j]for i,j in combinations(range(m),2))
                    ck(E*sum(z)*E**(m-1)-E*b<=sum2*E**(m-1),'Bonferroni pointwise')
                    ov+=alpha*sum2;bon+=1
            err=F(uni,E**m)-A
            ck(0<=m*F(zz,E)-F(uni,E**m)<=F(ov,E**2),'all-offset integrated recovery')
            ck(abs(err-m*(F(zz,E)-diag))<=F(ov,E**2)+abs(m*diag-A),'both signed recovery errors')
    return dict(cardinalities=dims,shift_pairs=cc,individual_preimage_fibers=pre,low_carry_graph_counts=lowpairs,weighted_periodic_pair_Bonferroni=bon)
def perms():
    det=offcases=lowercases=nondisjoint=allhard=0;maxrel=F(0);neg=0
    for names in (2,3,4):
        I=tuple(range(names));a=tuple([1,2,1,1][:names]);n2=[k*k for k in a];A=sum(n2);pmax=F(max(n2),A)
        for r in range(1,5 if names<4 else 4):
            S=list(permutations(range(r)));B=5
            w=[[B if x==y else (2*x+3*y+1)%(B-1)for y in I]for x in I]
            e=F(sum(a[x]*a[y]*w[x][y]for x in I for y in I if x!=y),B)
            V=hard=tot=partial=0;freq=Counter()
            for X in product(I,repeat=r):
                for Y in product(I,repeat=r):
                    pax=prod(a[x]for x in X)*prod(a[y]for y in Y)
                    hardhere=sorted(X)==sorted(Y);prods=[prod(w[x][Y[p[i]]]for i,x in enumerate(X))for p in S]
                    denom=(B**r)**len(S);U=denom-prod(B**r-v for v in prods)
                    ck((U==denom)==hardhere,'soft union sure exactly on hard sector')
                    if hardhere:hard+=pax;allhard+=1
                    else:
                        tot+=pax*U;offcases+=1
                        if len(set(X))==r and len(set(Y))==r and len(set(X)&set(Y))==r-1:
                            ix=next(i for i,x in enumerate(X)if x not in Y);iy=next(j for j,y in enumerate(Y)if y not in X)
                            key=(ix,iy,tuple((i,Y.index(x))for i,x in enumerate(X)if i!=ix))
                            freq[key]+=1;partial+=pax*w[X[ix]][Y[iy]];lowercases+=1
                            ck(U*B>=denom*w[X[ix]][Y[iy]],'unique visible partial matching')
                    nd=sum(v==B**r for v in prods)
                    ck(nd==(prod(factorial(n)for n in Counter(X).values())if hardhere else 0),'true permutation multiplicity')
                    nondisjoint+=nd>1;det+=1
            tv=F(tot,denom);upper=factorial(r)*((A+e)**r-A**r)
            expected=F(0)
            for x,y in product(I,repeat=2):
                if x==y:continue
                allowed=[j for j in I if j!=x and j!=y]
                inside=sum(prod(n2[z]for z in Z)for Z in permutations(allowed,r-1))
                expected+=F(a[x]*a[y]*w[x][y],B)*inside
            expected*=r*factorial(r)
            ck(F(partial,B)==expected,'r r! disjoint missing configurations')
            ck(r*factorial(r)*A**(r-1)*e*(1-(comb(r-1,2)+2*(r-1))*pmax)<=expected<=tv<=upper,'positive error sandwich')
            if upper:maxrel=max(maxrel,tv/upper)
            model=sum(prod(a[x]*(1 if x%2==0 else -1)for x in X)*prod(a[y]*(1 if y%2==0 else -1)for y in Y)
                       for X in product(I,repeat=r)for Y in product(I,repeat=r)if sorted(X)!=sorted(Y))
            cap=sum(a[x]*(-1)**x for x in I)**(2*r)
            ck(model==cap-hard,'complete signed residual, not selected witnesses');neg+=model<0
            moments=sum((factorial(r)//prod(factorial(n)for n in C))**2*prod(z**n for z,n in zip(n2,C))
                        for C in product(range(r+1),repeat=names)if sum(C)==r)
            ck(moments==hard,'once-counted actual multinomial')
            ck(factorial(r)*A**r*(1-comb(r,2)*pmax)<=hard<=factorial(r)*A**r,'finite positive Wick comparison')
    return dict(tested_tuples=det,hard_tuples=allhard,off_tuples=offcases,visible_partial_tuples=lowercases,multiply_witnessed_hard=nondisjoint,negative_complete_residuals=neg,tight_max_upper=str(maxrel))
print(json.dumps(dict(scope='true lattice and nonflat exact model, not asymptotic numerical evaluation of nonlinear W6',toral=toral(),matching=perms()),sort_keys=True,indent=2))
