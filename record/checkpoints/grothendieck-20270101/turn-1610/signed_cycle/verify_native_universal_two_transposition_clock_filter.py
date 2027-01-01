"""Finite exact two-colored transposition tag filter and flat square signs."""
from fractions import Fraction as F
from collections import Counter
from itertools import permutations, product
from math import comb
import json
import numpy as np
def req(x,lab):
    if not x: raise RuntimeError(lab)
def cyc(p):
    z=0;ss=set()
    while z not in ss:ss.add(z);z=p[z]
    return len(ss)==len(p)
def cycles(p):
    s=set();out=[]
    for j in range(len(p)):
        if j in s:continue
        x=j;C=[]
        while x not in s:s.add(x);C.append(x);x=p[x]
        out.append(C)
    return out
cnt=Counter();adv=Counter()
P=list(permutations(range(4)));a_count=0
for pi in P:
    if sorted(map(len,cycles(pi)))!=[2,2]:continue
    sig=[s for s in P if cyc(s) and cyc(tuple(s[pi[i]] for i in range(4)))]
    req(len(sig)==2,('two sigma',pi))
    a_count+=len(sig)*2
    cnt['relative_two_cycles']+=1
req(a_count==12 and F(a_count,24)==F(1,2),'label color quotient');cnt['exact_class_factor']+=1
# Two axes centered spacing 1 or 1/sqrt2 in D-normalized coordinates.
quad=[]
for t in (.005,.01,.025,.05):
 n=3;off=(np.arange(n)+.5)/n-.5
 vals=[]
 for spacing in (1,1/np.sqrt(2)):
    z=0j
    for i in permutations(range(2)):
      for j in permutations(range(2)):
       for ix in product(range(n),repeat=4):
        u=np.array(i)*spacing+t*off[np.array(ix[:2])]
        s=np.array(j)*spacing+t*off[np.array(ix[2:])]
        z+=np.exp(-2j*np.pi*np.dot(u-np.roll(u,-1),s))
    vals.append(float((z/n**4).real))
 req(vals[0]>3.8 and vals[1]<-3.8,('local sign',t,vals));cnt['tiny_square_sign']+=1
 quad.append([t,vals])
# Exact K4(s), tag coefficient tuning and signed moments.
for N in (101,301,1001,5001,10001):
 for d in (2,4,7):
  for s in range(4*d,N//2+1,max(1,N//100)):
    raw=F(s*s,2*N**4)*comb(s-4*d+3,3)
    closed=F(s*s*(s-4*d+1)*(s-4*d+2)*(s-4*d+3),12*N**4)
    req(raw==closed,('direct duration',N,d,s));cnt['duration']+=1
def ker(L):
    a=-F(L-1,2*L)
    return [F(s) if s<L else a*L for s in range(2*L)]
def wt(t):
    return 16*max(F(0),1-4*abs(t-F(3,2)))**2
def wt2(t):
    return max(F(0), min(t-F(5,4),F(7,4)-t))
max_cap=F(0);max_lip=F(0)
for N,L in ((1001,21),(3001,31),(10001,51),(30001,71)):
    d=max(1,L//16);K=ker(L)
    req(sum(K)==0,'exact zero mass');req(sum(s*abs(v) for s,v in enumerate(K))<4*L**3,'first absolute moment')
    cnt['zero_mass']+=1
    for s in range(L,N//2+1,max(1,N//300)):
        B=F(s*s*(s-4*d+1)*(s-4*d+2)*(s-4*d+3),12*N**4)
        des=K[s] if s<2*L else F(0)
        Z=(des-s)/B
        req(Z<0 and s+Z*B==des,('pointwise product',N,L,s,Z))
        max_cap=max(max_cap,abs(Z)*F(s,N)**4)
        cnt['exact_product_tuning']+=1
        if s-Z*B!=des:adv['same_sign_wrong']+=1
    for fun,lip in ((wt,128),(wt2,1)):
        for p in range((5*N+3)//4,7*N//4+1,max(1,N//250)):
            z=sum(K[s]*fun(F(p+s,N)) for s in range(2*L))
            rat=abs(z)/F(lip*L**3,N)
            req(rat<4,('Lipschitz bound',N,L,p,rat))
            max_lip=max(max_lip,rat);cnt['Lipschitz']+=1
print(json.dumps({'counts':dict(cnt),'adverse':dict(adv),'tiny_square_quadrature':quad,'max_scaled_product_capacity':float(max_cap),'max_scaled_Lipschitz_error':float(max_lip),'pass':True},sort_keys=True))
