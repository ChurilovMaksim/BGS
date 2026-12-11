#!/usr/bin/env python3
"""Finite-field native time startup: direct Fourier gauge jets along the two-variable Hamiltonian ODE, all 64 third-clock primitive orbits."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
import json,sys
from pathlib import Path

def calc(P,rt,R,clock=3):
    mod=14 if clock==3 else 8; eord=28 if clock==3 else 8; ebase=eord//mod
    iv=lambda x:pow(x%P,-1,P);I=pow(rt,eord//4,P)
    def plus(u,v):
        c=dict(u)
        for k,r in v.items():c[k]=(c.get(k,0)+r)%P
        return {k:x for k,x in c.items() if x}
    sc=lambda u,a:{k:a*v%P for k,v in u.items()}
    def prod0(u,v):
        w=defaultdict(int)
        for (i,j),x in u.items():
            for (p,q),y in v.items():w[i+p,j+q]+=x*y
        return {k:x%P for k,x in w.items() if x%P}
    co=lambda i,j:{(i,j):iv(2),(-i,-j):iv(2)};si=lambda i,j:{(i,j):iv(2*I),(-i,-j):-iv(2*I)%P};one={(0,0):1};c7=co(7,0);c1=co(1,0);r=prod0(plus(one,sc(c7,-1)),plus(one,c1));t=prod0(plus(one,c7),plus(one,sc(c1,-1)));b=plus(sc(co(0,1),-3),sc(si(0,1),4));A=plus(plus(plus(plus(c7,sc(r,iv(10))),sc(prod0(r,si(1,0)),iv(100))),sc(one,-iv(10))),sc(prod0(t,b),iv(500)))
    ks=list(A);cs=[A[k] for k in ks];gx=[-I*l*c%P for (k,l),c in A.items()];gy=[I*k*c%P for (k,l),c in A.items()];invs=[0]+[iv(i) for i in range(1,R+2)];i14=iv(14)
    def L(z):a,b=z;return [(3*a-4*b)%P,(-2*a+3*b)%P]
    def erg(z):a,b=z;return ((3*a-4*b)%mod,(-2*a+3*b)%mod)
    def add(*v):return [sum(k)%P for k in zip(*v)]
    def cls(h):
        out=[]
        for i in range(clock):
            if clock==3:
                a,b=add(h[i],L(h[i-1]),L(L(h[i-2])));out.append([(7*a+10*b)*i14%P,(5*a+7*b)*i14%P]);
            else:
                a,b=add(h[i],L(h[i-1]));out.append([(2*a+3*b)*iv(4)%P,(3*a+4*b)*iv(8)%P]);
        return out
    V=max(2,R);Int=[]
    for n in range(1,R+1):
        pol=[]
        for i in range(n):
            z=[1]
            for j in range(n):
                if i==j:continue
                v=[0]*(len(z)+1);d=invs[abs(i-j)]*(1 if i>j else -1)
                for k,x in enumerate(z):v[k]-=j*x*d;v[k+1]+=x*d
                z=[c%P for c in v]
            pol.append(z)
        Int.append([[sum(x*pow(u,j+1,P)*invs[j+1] for j,x in enumerate(z))%P for z in pol] for u in range(V)])
    def solve(zs):
        # S[h][v][harmonic] has weighted coefficients a_j = i j (k*dx_j+l*dy_j) and exponential values E_j.
        S=[[[([0],[pow(rt,ebase*(a*k+b*l)%eord,P)]) for k,l in ks] for v in range(V)] for a,b in zs];D=[]
        def read(n):return sum(c*t[1][n] for site in S for c,t in zip(cs,site[1]))%P
        D.append(read(0))
        for n in range(1,R+1):
            inc=[]
            for site in S:
                x=[];y=[]
                for v in range(n):
                    e=[q[1][-1] for q in site[v]];x.append(sum(a*b for a,b in zip(gx,e))%P);y.append(sum(a*b for a,b in zip(gy,e))%P)
                inc.append([[sum(a*b for a,b in zip(j,x))%P,sum(a*b for a,b in zip(j,y))%P] for j in Int[n-1]])
            end=cls([s[1] for s in inc]);isn=I*n%P;ivn=invs[n]
            for h,site in enumerate(S):
                xx,yy=L(end[h-1]);
                for v in range(V):
                    x,y=inc[h][v];x=isn*(xx+x)%P;y=isn*(yy+y)%P
                    for (k,l),(a,e) in zip(ks,site[v]):
                        a.append((k*x+l*y)%P);e.append(sum(a[i]*e[n-i] for i in range(1,n+1))*ivn%P)
            D.append(read(n))
        return D
    seen={};rows=[];inds=[]
    pts=product(range(14),repeat=2) if clock==3 else [(2,0),(2,4),(2,2),(2,6),(2,1),(2,3),(6,1),(6,3)]
    for z in pts:
        if z in seen:continue
        zz=[z,erg(z),erg(erg(z))] if clock==3 else [z,erg(z)];
        if len(set(zz))==1:continue
        for x in zz:seen[x]=len(rows)
        inds.append(z);rows.append(solve(zz))
    assert len(rows)==(64 if clock==3 else 8)
    embed=[1,5,9,13,17,25] if clock==3 else [1,5];charts=[[seen[(u*i%mod,u*j%mod)] for i,j in inds] for u in embed];gals_orbits={tuple(sorted({C[i] for C in charts})) for i in range(len(rows))}
    def rank(series):
        piv={};r=[];sub=[];indices=[]
        for n in range(R+1):
            for u,chart in zip(embed,charts):
                row=[iv(10) if n==0 else 0]+[rows[k][n] for k in chart];w=row[:]
                for j in sorted(piv):
                    b=w[j]
                    if b:w=[(x-b*y)%P for x,y in zip(w,piv[j])]
                j=next((k for k,x in enumerate(w) if x),None)
                if j is not None:
                    v=iv(w[j]);piv[j]=[x*v%P for x in w];sub.append(row);indices.append([n+1,u,j]);
            r.append(len(piv))
        return r,sub,indices
    r,sub,idx=rank(rows)
    return dict(p=P,root=rt,rank_by_action_order=r,order_embedding_pivot=idx,primitive_representative_order=inds,galois_orbit_sizes=sorted(map(len,gals_orbits)),selected_pivot_matrix=sub,natural_jets=rows,galois_permutations=charts)
