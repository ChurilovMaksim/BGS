#!/usr/bin/env python3
if not __debug__:raise RuntimeError('run without optimization')
from fractions import Fraction as Q
from itertools import product
from math import factorial,comb,prod,exp
from collections import Counter
import numpy as np
from scipy.optimize import root
import json
ct=Counter()
def tuples(s,k):
    if s==0:return [()] if k==0 else []
    return [x+(j,) for j in range(k//s+1) for x in tuples(s-1,k-j*s)]
def mom(a,b):
    if a!=b:return 0
    return prod(factorial(k)*(i+1)**k for i,k in enumerate(a))
for s in range(1,6):
    L=[(a,b) for k in range(s+1) for a,b in product(tuples(s,k),repeat=2)]
    top=(s,)+(0,)*(s-1)
    assert [(a,b) for a,b in L if sum(a)+sum(b)==2*s]==[(top,top)]
    gram=[]
    for a,b in L:
        row=[]
        for c,d in L:
            row.append(mom(tuple(x+y for x,y in zip(a,d)),tuple(x+y for x,y in zip(b,c))))
            ct['stable_complex_gaussian_gram_entries']+=1
        gram.append(list(map(Q,row)))
    for i in range(len(gram)):
        diag=gram[i][i];assert diag>0
        for j in range(i+1,len(gram)):
            c=gram[j][i]/diag
            if c:
                for k in range(i,len(gram)):gram[j][k]-=c*gram[i][k]
        ct['exact_positive_central_pivots']+=1
    # Independently calculated monic Laguerre normal-equation response.
    q=[(-1)**(s+j)*comb(s,j)*factorial(s)//factorial(j) for j in range(s+1)]
    for a,b in L:
        v=(sum(q[j]*factorial(j+a[0]) for j in range(s+1))*prod((k+1)**i*factorial(i) for k,i in list(enumerate(a))[1:]) if a==b else 0)
        assert v==((factorial(s)**2) if a==top and b==top else 0)
        ct['leading_central_signature_exact_tests']+=1
for n,hmax in [(2,5),(3,3)]:
    units=[]
    for j in range(n):
        U=np.zeros((n,n),complex);U[j,j]=1;units.append(U)
    for i in range(n):
        for j in range(i):
            U=np.zeros((n,n),complex);U[i,j]=U[j,i]=1/np.sqrt(2);units.append(U)
            U=np.zeros((n,n),complex);U[i,j]=1j/np.sqrt(2);U[j,i]=-1j/np.sqrt(2);units.append(U)
    assert np.max(abs(sum(U@U for U in units)-n*np.eye(n)))<1e-12
    for h in range(1,hmax+1):
        for positive in range(h+1):
            C=np.zeros((n**h,n**h),complex)
            for U in units:
                K=np.zeros_like(C)
                for j in range(h):
                    R=np.ones((1,1))
                    for l in range(h):R=np.kron(R,(U if l<positive else -U.conj()) if l==j else np.eye(n))
                    K+=R
                C+=K@K
            ev=np.linalg.eigvalsh(C)
            assert ev[0]>-1e-10 and ev[-1]<h*h*n+1e-10
            ct['direct_mixed_heat_casimir_operators']+=1
a,b=root(lambda x:[exp(-x[0])-exp(-x[1])-.5,x[0]*exp(-x[0])-x[1]*exp(-x[1])],[.4,1.9]).x
c=1/(2*a*exp(-a)*(b-a))
assert abs(a-.43555167)<1e-8 and abs(b-1.91795087)<1e-8 and abs(c-1.19707906)<1e-8
print(json.dumps(dict(status='PASS',two_threshold_cap=round(c,10),**ct),sort_keys=True))
