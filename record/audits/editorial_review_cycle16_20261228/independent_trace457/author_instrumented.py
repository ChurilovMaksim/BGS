#!/usr/bin/env python3
"""Independent integral reduction fixtures and literal diagonal moment determinants."""
import itertools as it
import json
import random
import mpmath as mp

def check(x):
    if not x:
        raise ArithmeticError("diagonal trace rigidity replay failed")

rng=random.Random(120212026)
reductions=raw_entries=0
for n,p in it.product((2,3,5,7,11,13),(3,5,7,11)):
    scale=p**(3*n+6)
    for _ in range(3):
        B=[[((1 if y==x+1 else 0)+p*rng.randrange(scale))%scale
               for y in range(n)] for x in range(n)]
        M=[[rng.randint(1,p-1)+p*rng.randrange(1,p**2)
               for y in range(n)] for x in range(n)]
        G=[0]
        for _ in range(n-1):
            G.append(G[-1]+rng.randrange(1,3))
        f=[rng.randrange(n) for x in range(n)]
        K=[[int(i==j) for j in range(n)] for i in range(n)]
        for k in range(n):
            for x in range(n):
                value=sum(K[x][y]*p**(G[-1]-G[y])*M[y][f[x]] for y in range(n))
                expected=M[-1][f[x]]%p if x+k==n-1 else 0
                check(value%p==expected)
                raw_entries+=1
            K=[[sum(K[i][a]*B[a][j] for a in range(n))%scale for j in range(n)] for i in range(n)]
        reductions+=1

mp.mp.dps=110
res=[]
fixtures=[]
for n in (3,5,7,9,11,13,15,17,19,21,35,49,63):
    a=mp.matrix(n)
    length=n//7 if n%7==0 else n
    x0=(-pow(2,-1,n)+1)%n
    xord=[(x0+j)%n for j in range(n)]
    def r(q): return (1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q))
    inv2=pow(2,-1,n)
    for i,x in enumerate(xord):
        q=mp.mpf(x)/n
        a[i,i]=mp.cos(14*mp.pi*q)+r(q)/10+r(q)*mp.sin(2*mp.pi*q)/100-mp.mpf(1)/10
        if (i+1)%length:
            v=mp.mpf((x+inv2)%n)/n
            a[i,i+1]=mp.mpc(-3,-4)*r(v)/1000
            a[i+1,i]=a[i,i+1].conjugate()
    M=mp.matrix(n)
    for i,j in it.product(range(n),repeat=2):
        x,y=xord[i],xord[j]
        b=(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n
        M[i,j]=mp.exp(2j*mp.pi*b/n)/mp.sqrt(n)
    mini=mp.inf
    for off in range(0,n,length):
        idx=range(off,off+length)
        B=mp.matrix([[a[x,y] for y in idx] for x in idx])
        f=[rng.randrange(n) for _ in idx]
        fixtures.append([n,off,f])
        L=mp.matrix(length)
        W=mp.matrix([[M[x,y] for y in f] for x in idx])
        for k in range(length):
            for x in range(length):
                L[k,x]=W[x,x]
            W=B*W
        logdet=mp.log10(abs(mp.det(L)))
        check(mp.isfinite(logdet) and logdet>-95)
        mini=min(mini,logdet)
    res.append(dict(N=n,blocks=n//length,block_length=length,
                    min_log10_transversal_determinant_modulus=mp.nstr(mini,10)))
print(json.dumps(dict(exact_integral_reductions=reductions, exact_reduced_entries=raw_entries,
    literal_working_digits=110,literal_moment_determinants=res,
    scope='Finite integral reduction and fixed generator diagonal-moment fixtures; not numerical stable decoding.'),indent=2))

from pathlib import Path
Path("author-fixtures.json").write_text(json.dumps(fixtures,separators=(",",":"))+"\n")
