#!/usr/bin/env python3
"""Independent exact Hellinger matching cycle powers, MAP and uniform mixture
checks; models use square-valued rational sensors for exact square roots.
No finite comparator is claimed to evaluate the true critical field."""
import sys
if sys.flags.optimize or not __debug__:raise RuntimeError('optimized Python refused')
from itertools import product,permutations
from fractions import Fraction as F
from math import prod,factorial
from collections import Counter
import json
def ck(q,m):
    if not q:raise ArithmeticError(m)
def tc(p):
    u=set();L=[]
    for i in range(len(p)):
        if i not in u:
            r=0;j=i
            while j not in u:u.add(j);r+=1;j=p[j]
            L.append(r)
    return L
def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col))for col in zip(*B)]for row in A]
def tr(A):return sum(row[i]for i,row in enumerate(A))
def check():
    pairs=terms=rows=mapct=bads=counts=0;laws=0
    for d in (2,3,4):
      hits=range(d);sqrtb=[i+1 for i in hits];Q=5
      # u_xy=(W_xy/Q)^2 exactly: deliberately nonsymmetric row/col values.
      W=[[Q if x==y else 1+(2*x+3*y)%3 for y in hits]for x in hits]
      B=[[sqrtb[x]*sqrtb[y]*W[x][y]for y in hits]for x in hits]
      H=mm(list(zip(*B)),B);P=tr(H);S=max(map(sum,B))*max(map(sum,zip(*B)))
      powers={1:P};D=H;TrueP=F(P,Q*Q)
      for j in range(2,7):
        D=mm(D,H);powers[j]=tr(D)
        ck(powers[j]<=P*S**(j-1),'Schur row-column and trace powers')
      for r in range(1,5 if d<4 else 4):
        pp=list(permutations(range(r)));base=Q**(2*r);totH=[0]*len(pp);mx=bo=su=err=0
        C=Counter(r-len(tc(p))for p in pp)
        # Compare coefficients of Stirling cycle enumerator.
        poly=[1]
        for j in range(r):
            new=[0]*(len(poly)+1)
            for i,c in enumerate(poly):new[i]+=c;new[i+1]+=j*c
            poly=new
        ck(all(poly[i]==C[i]for i in range(len(poly))),'all exact cycle counter coefficients');counts+=len(poly)
        for X in product(hits,repeat=r):
         for Y in product(hits,repeat=r):
            mass=prod((sqrtb[i]**2 for i in X+Y))
            scores=[prod(W[x][Y[p[i]]]for i,x in enumerate(X))for p in pp]
            tile=[q*q for q in scores]
            for j,z in enumerate(scores):
                totH[j]+=mass*scores[0]*z;terms+=1
            denom=base**len(pp);u=denom-prod(base-q for q in tile)
            # Deterministic lex first on ties.
            chosen=max(range(len(pp)),key=lambda i:(tile[i],-i))
            ee=sum(tile)-tile[chosen]
            hcross=sum(scores[i]*scores[j]for i in range(len(pp))for j in range(i))
            ck(ee<=hcross and max(tile)*base**(len(pp)-1)<=u<=sum(tile)*base**(len(pp)-1),'Hellinger/argmax pointwise')
            if sum(v==tile[chosen]for v in tile)>1:bads+=1
            mx+=mass*tile[chosen];su+=mass*sum(tile);bo+=mass*u;err+=mass*ee;mapct+=1
        for t,perm in zip(totH,pp):
            ls=tc(perm)
            ck(t==prod(powers[n]for n in ls),'true Hellinger alternating cycles equality')
            ck(t<=P**len(ls)*S**(r-len(ls)),'finite Schur cycle bound')
            pairs+=1
        ck(su==(factorial(r)*P**r)and su-mx==err,'exact uniform latent mixture mass')
        ck(F(bo,base**(len(pp)-1))<=su and mx<=F(bo,base**(len(pp)-1)),'normalized upper lower Boolean')
        ck(2*err<=factorial(r)*sum(totH[1:]),'MAP latent ambiguity finite union')
        law=prod((1+F(j*S,P))for j in range(r))
        ck(F(sum(totH),P**r)<=law,'complete enumerator upper')
        laws+=1
    return dict(relative_permutation_cycle_identities=pairs,pointwise_Hellinger_monomials=terms,true_tuple_MAP_cases=mapct,multiple_MAP_tie_cases=bads,stirling_enumerator_coefficients=counts,full_model_laws=laws)
def extras():
    # Partial equality of two tiny scores: product-only cross control can be
    # arbitrarily small while the latent maximizer is wrong half the time.
    for d in (10,100,1000,10000):
        a=F(1,d);ck(a*a/(2*a)==F(1,2*d)and(a+a-max(a,a))/(2*a)==F(1,2),'product overlap does not decode')
    # Exact pooled marked Laplace from a rare single component; check one of
    # three colours and a designated time arc, no Gaussian phase approximation.
    z=0
    for r in range(1,13):
      for den in (10*r,17*r):
       for t in (F(0),F(1,3),F(7,8),F(1)):
        for k in range(r+1):
            # Two positive-shore bands use different mark weights.
            ans=(1-F(1,den)*(1-t))**k*(1-F(1,den)*(1-t*t))**(r-k)
            enum=F(0)
            from math import comb
            for i in range(k+1):
              for j in range(r-k+1):
                enum+=comb(k,i)*comb(r-k,j)*F(1,den)**(i+j)*(1-F(1,den))**(r-i-j)*t**(i+2*j)
            ck(ans==enum,'independent exact two-band marked finite law');z+=1
    return dict(product_only_negative_controls=4,exact_pooled_laplace_factors=z)
print(json.dumps(dict(scope='exact finite matching/decoding kernels; no nonlinear W6 evaluation',cycles=check(),controls=extras()),sort_keys=True,indent=2))
