#!/usr/bin/env python3
"""Independent bounded checks: linear-map crossing branches, normalized backward
Markov words with exact coboundaries, and global chart-colored class sums.
These checks do not prove physical nonlinear or asymptotic statements."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations
from fractions import Fraction as F
import math,json,random
import numpy as np
rng=random.Random(106104)

def check(x):
    if not x: raise RuntimeError('failed')

# Symplectic eigenframe for L, det=+1. Both axis chart coordinates normalized.
E=2**(-.25)*np.array([[1.,1.],[-1/math.sqrt(2),1/math.sqrt(2)]])
Ei=np.linalg.inv(E); L=np.array([[3,-4],[-2,3]],dtype=np.int64); lam=3+2*math.sqrt(2)
branch_ct=flight_ct=0; maxerr=0.
for m in (1,2,3,4):
    Lm=np.linalg.matrix_power(L,m); t=lam**m
    for trial in range(12):
        x=np.array([rng.random(),rng.random()]); y=np.array([rng.random(),rng.random()]); a=.03; b=.047
        # bare y-label = diag(t,1/t) x-label + Ei(L^m x-y-n)
        center=Lm@x-y; radius=np.abs(E)@np.array([t*a+b,a/t+b]); lo=np.floor(center-radius).astype(int); hi=np.ceil(center+radius).astype(int)
        nfull=0
        for i,j in product(range(lo[0],hi[0]+1),range(lo[1],hi[1]+1)):
            n=np.array([i,j]); c=Ei@(center-n); U0=-c[0]/t; S0=c[1]
            # full unstable target interval lies in expanded source, full stable source maps into target.
            if abs(U0)+b/t>a or abs(S0)+a/t>b: continue
            nfull+=1; branch_ct+=1
            for U,s0 in product((-b,0,b),(-a,0,a)):
                u=(U-c[0])/t; S=s0/t+c[1]; start=x+E@np.array([u,s0]); end=y+E@np.array([U,S]); err=float(np.linalg.norm(Lm@start-n-end)); maxerr=max(maxerr,err)
                check(err<1e-10 and abs(u)<=a+1e-12 and abs(S)<=b+1e-12); flight_ct+=1
        # random boundary loss controls: full branch area is exact 4ab/t; if m sufficiently large all branch weights bounded.
        check(nfull*4*a*b/t<=4*a*a+1e-12)

def matmul(a,b):
    n=len(a); return [[sum(a[i][l]*b[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
def power(a,m):
    n=len(a); out=[[F(int(i==j)) for j in range(n)] for i in range(n)]
    for _ in range(m):out=matmul(a,out)
    return out
# P[prev][next] is normalized on predecessor, so L1=1; each column sums to 1.
# q_h = logP_h, f_h = logP_h+logg_h(x)-logg_h(shift x). End fixed future j.
# For start J word a and end J backwards block b the product law uses stationary future
# cylinder times conditional past cylinder. Exact coboundary telescope can be checked by words.
matchecks=word_ct=0; errors=[]
for m in (5,8,12,16):
  for n in (2,3):
    for t0 in range(5):
        # doubly stochastic fully positive via permutation mixture, stationary uniform.
        p=[[F(1,2*n) for j in range(n)] for i in range(n)]
        perm=list(range(n)); rng.shuffle(perm)
        for i,j in enumerate(perm):p[i][j]+=F(1,2)
        g=[F(i+1,2) for i in range(n)]
        pwr=power(p,m-3)
        for i0,i1,b0,b1,end in product(range(n),repeat=5):
            endp=p[b0][b1]*p[b1][end]; startp=p[i0][i1]
            direct=g[i0]/g[end]*startp*pwr[i1][b0]*endp
            target=g[i0]/g[end]*startp*F(1,n)*endp
            check(abs(direct-target)<=g[i0]/g[end]*startp*endp*F(1,2)**(m-3))
            matchecks+=1
        if m==5:
          for end in range(n):
            direct=F(0); explicit=F(0)
            for w in product(range(n),repeat=m):
                v=w+(end,); q=math.prod(p[v[j]][v[j+1]] for j in range(m)); f=math.prod(p[v[j]][v[j+1]]*g[v[j]]/g[v[j+1]] for j in range(m))
                check(f==q*g[w[0]]/g[end]); direct+=q; explicit+=f; word_ct+=1
            check(direct==1 and explicit==sum(power(p,m)[i][end]*g[i]/g[end] for i in range(n)))

# Direct color constraints / factorization for relative permutations, arbitrary sigma.
def cycles(p):
    unseen=set(range(len(p))); out=[]
    while unseen:
        x=min(unseen); c=[]
        while x in unseen: unseen.remove(x); c.append(x); x=p[x]
        out.append(c)
    return out
color_ct=all_fixed=0
for k in range(2,7):
    perms=list(permutations(range(k)))
    for trial in range(45):
        sig=rng.choice(perms); tau=rng.choice(perms); inv=[sig.index(j) for j in range(k)]; pi=tuple(inv[tau[j]] for j in range(k)); C=cycles(pi)
        ncolor=3; Z={(l,c):F(rng.randrange(-7,8),rng.randrange(1,6)) if l>1 else F(0) for l in range(1,k+1) for c in range(ncolor)}
        direct=F(0)
        for b in product(range(ncolor),repeat=k):
            a=tuple(b[inv[j]] for j in range(k))
            if any(not (b[i]==a[sig[i]]==a[tau[i]] and sig[i]!=tau[i]) for i in range(k)): continue
            direct+=math.prod(Z[(len(c),b[c[0]])] for c in C)
        fact=math.prod(sum(Z[(len(c),c0)] for c0 in range(ncolor)) for c in C)
        check(direct==fact); color_ct+=1; all_fixed+=int(any(len(c)==1 for c in C))
print(json.dumps(dict(status='PASS',linear_flights=flight_ct,full_branches=branch_ct,max_abs_error=maxerr,markov_cylinder_products=matchecks,exact_word_coboundaries=word_ct,global_color_class_checks=color_ct,fixed_point_adverse=all_fixed),sort_keys=True))
