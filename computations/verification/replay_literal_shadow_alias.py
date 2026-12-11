#!/usr/bin/env python3
"""High-precision finite check on the actual tau=1e-80 ordinary-midpoint matrix.
Not a simulation of the asymptotic small-force/large-dimension regime."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from math import gcd
import mpmath as mp
import json

def mid(n,j):
    j%=n;return j if j<=n//2 else j-n

def run(n,m,prec):
    mp.mp.dps=prec;tau=mp.mpf('1e-80');roots=[mp.expjpi(mp.mpf(2)*j/n) for j in range(n)]
    def ch(x):return roots[x%n]
    hv=pow(2,-1,n);iv=pow(8,-1,n);M=mp.matrix([[ch(-iv*(3*x*x-2*x*y+3*y*y))/mp.sqrt(n) for y in range(n)] for x in range(n)])
    A=mp.zeros(n); rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for x in range(n):
        q=mp.mpf(x)/n;A[x,x]=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(q+mp.mpf(1)/(2*n)+mp.mpf('.5'))
        A[x,(x+1)%n]+=a;A[(x+1)%n,x]+=mp.conj(a)
    K=mp.expm(1j*n*tau*A);U=K*M
    h=gcd(4,3**m-1);v=[3**((-i)%m) for i in range(m)];W=list(product(range(n),repeat=m))
    def bareforce(d):return tuple(6*x-d[i-1]-d[(i+1)%m] for i,x in enumerate(d))
    def deck(H):return sum(u*mid(n,z) for u,z in zip(v,H))*pow(n,-1,h)%h
    def amps(U):
        return [mp.fprod(U[x[(j+1)%m],x[j]] for j in range(m)) for x in W]
    def group(uu):
        out=[mp.mpc(0) for _ in range(h)]
        for i,x in enumerate(W):
            for j,y in enumerate(W):
                D=tuple(x0-y0 for x0,y0 in zip(x,y));out[deck(bareforce(D))]+=uu[i]*mp.conj(uu[j])
        return out
    phys=group(amps(U));bare=group(amps(M));Ut=U**m;full=abs(sum(Ut[j,j] for j in range(n)))**2
    err=abs(sum(phys)-full);bar=max(map(abs,bare[1:]))
    # Independently re-expand the true finite kick operator in the COMPLETE
    # finite Weyl basis, not in its Taylor histories. Modular sources coincide.
    modes=[(mid(n,l),mid(n,k)) for l,k in product(range(n),repeat=2)]
    coeff={};wm={}
    for l,k in modes:
        sg=(-1)**((k*l)%2);cv=mp.fsum(K[x,(x+l)%n]*sg*ch(-k*(x+hv*l)) for x in range(n))/n
        coeff[l,k]=cv
        wm[l,k]=[[sg*ch(k*(x+hv*l))*M[(x+l)%n,y] for y in range(n)] for x in range(n)]
    rec=[]
    for word in product(modes,repeat=m):
        hh=[0]*m
        for j,(l,k) in enumerate(word):hh[(j+1)%m]+=-4*k+3*l;hh[j]-=l
        traj=mp.fsum(mp.fprod(wm[word[j]][x[(j+1)%m]][x[j]] for j in range(m)) for x in W)
        rec.append((hh,traj*mp.fprod(coeff[a] for a in word)))
    other=[mp.mpc(0) for _ in range(h)]
    for hp,z in rec:
        for hm,w in rec:other[deck([b-a for a,b in zip(hp,hm)])]+=z*mp.conj(w)
    err=max(err,max(abs(x-y) for x,y in zip(phys,other)))
    assert err<mp.mpf(10)**(-prec+6) and bar<mp.mpf(10)**(-prec+6)
    return sum(map(abs,phys[1:])),err,bar,len(W)**2,len(rec)**2

rows=[]
for n,m in [(3,1),(5,1),(7,1),(3,2)]:
    lo,e0,b0,_,_=run(n,m,190);hi,e,b,words,wp=run(n,m,220)
    assert abs(lo-hi)<mp.mpf('1e-183')
    rows.append(dict(N=n,m=m,dps=[190,220],native_nonzero_deck_L1=mp.nstr(hi,22) if hi>mp.mpf('1e-180') else '<1e-180',
              fine_coordinate_pairs=words,full_finite_Weyl_pairs=wp,physical_deck_and_trace_residual=mp.nstr(e,5),zero_kick_nonliftable_residual=mp.nstr(b,5)))
print(json.dumps(dict(scope='literal tau=1e-80 finite odd U_N, ordinary midpoint; two independent decompositions; delta N < 1 here, so all nonzero-deck cases necessarily geometric-far, not asymptotic clean-tube tests',rows=rows),indent=2))
