#!/usr/bin/env python3
"""Exact finite controls: true D_m, viable arbitrary-word relative polygon,
disjoint sign-strata, inclusion-exclusion and optimal Fourier comparator.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product, combinations
from collections import deque, Counter
import random, cmath, math
L=((3,-4),(-2,3));S=((3,4),(2,3))
I=((1,0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j]for k in range(2))for j in range(2))for i in range(2))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x))for row in A)
def sub(A,B):return tuple(tuple(a-b for a,b in zip(r,s))for r,s in zip(A,B))
def tr(A):return tuple(zip(*A))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def adj(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def power(A,k):
 M=I
 for _ in range(k):M=mm(M,A)
 return M
def group(B):
 D=abs(det(B));A=adj(B);cols=tuple(zip(*A))
 Q=deque([(0,0)]);seen={(0,0)}
 while Q:
    x=Q.popleft()
    for g in cols:
        y=tuple((a+b)%D for a,b in zip(x,g))
        if y not in seen:seen.add(y);Q.append(y)
 assert len(seen)==D
 return sorted(seen),D
def frac(x,D):return tuple(F(a,D)for a in x)
def center(x):return x-math.floor(x+F(1,2))
def tor(x):return tuple(center(a)for a in x)
def diff(x,y):return tuple(a-b for a,b in zip(x,y))
def norm(x):return max(map(abs,x))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
rng=random.Random(4131703)
checks=0;cells=0;rowchecks=0
for m in (2,3,4):
 B=sub(power(L,m),I);points,D=group(B);P=[frac(x,D)for x in points]; lp=[power(L,s)for s in range(4)]
 rho=F(1,50) # finite geometry illustration; no-wrap 16*rho<1
 for itr in range(8):
    H=rng.randint(1,min(3,m));wordlist=[];members=[];polys=[]
    for j in range(4):
        b=rng.choice(P)
        centers=[tor(tuple(x+F(rng.randint(-2,2),100)for x in mv(lp[s],b)))for s in range(H+1)]
        if itr%7==0 and j==3:centers[-1]=tor(tuple(x+F(1,3)for x in centers[-1]))
        mask=[all(norm(tor(diff(mv(lp[s],a),centers[s])))<=rho for s in range(H+1))for a in P]
        members.append(mask)
        if not any(mask):continue
        ref=P[mask.index(True)];ds=[tor(diff(mv(lp[s],ref),centers[s]))for s in range(H+1)]
        local=[all(norm(tuple(x+y for x,y in zip(mv(lp[s],tor(diff(a,ref))),ds[s])))<=rho for s in range(H+1))for a in P]
        assert local==mask
        checks+=len(P)
        # Reconstruct global centered-chart clipped convex polygons via translates.
        pcs=[]
        for shift in product((-1,0,1),repeat=2):
            rows=[]
            for s in range(H+1):
                for i,row in enumerate(lp[s]):
                    t=rho-ds[s][i]+dot(row,tuple(x+y for x,y in zip(tor(ref),shift)))
                    rows.append((row,t))
                    row=tuple(-x for x in row)
                    t=rho+ds[s][i]+dot(row,tuple(x+y for x,y in zip(tor(ref),shift)))
                    rows.append((row,t))
            pcs.append(rows)
        polys.append((pcs,mask))
    # Sign pattern of all bounding lines assigns exact disjoint stratum labels.
    # This is not a full arrangement enumeration, but verifies membership constant on observed strata.
    allrows=[]; polyix=[]
    for pcs,actual in polys:
        ids=[]
        for pp in pcs:
            k0=len(allrows)
            for r,t in pp:allrows.append((r[0]*t.denominator,r[1]*t.denominator,t.numerator*D))
            ids.append((k0,len(allrows)))
        polyix.append((ids,actual))
    seen={}
    U=[any(mm1[i]for mm1 in members)for i in range(len(P))]
    for idx,a0 in enumerate(points):
        x,y0=(int(a)-D if 2*a>=D else int(a)for a in a0)
        vals=[r*x+s*y0-t for r,s,t in allrows]
        sign=tuple((v>0)-(v<0)for v in vals)
        mem=[]
        for ids,actual in polyix:
            y=any(all(v<=0 for v in sign[k0:k1])for k0,k1 in ids)
            assert y==actual[idx]
            mem.append(y)
            rowchecks+=1
        assert any(mem)==U[idx]
        out=tuple(mem)
        if sign in seen:assert seen[sign]==out
        else:seen[sign]=out
    cells+=len(seen)
    assert len(seen)<=4*(len(allrows)+4)**2
print('Arbitrary real-word geometry:',checks,'exact local no-wrap polygon comparisons;',rowchecks,'global clipped polygon membership checks;',cells,'observed disjoint constant-membership strata.')

# Optimal Fourier comparator on actual finite winding groups and actual half characters.
tests=0;worst=0;quotchecks=0
for m in (3,4,5):
 B=sub(power(L,m),I);G,D=group(B);GP,DP=group(tr(B));assert D==DP
 # dual chars via y in Fix B^t (natural pairing y dot integer B*a).
 half=(D//2,0); assert half in GP
 kmap={a:tuple((v//D)for v in mv(B,a))for a in G}
 halfval={a:(-1 if kmap[a][0]%2 else 1)for a in G}
 # Use 2-torsion plus an L- and inversion-orbit of a small number of extra actual directions.
 Bs={a for a in G if ((2*a[0])%D,(2*a[1])%D)==(0,0)}
 seed=rng.choice(G)
 for i in range(m):
    a=tuple(v%D for v in mv(power(L,i),seed));Bs.add(a);Bs.add(tuple(-x%D for x in a))
 R=[a for a in G if a not in Bs];M=len(R);b=sum(halfval[a]for a in R)
 assert abs(b)<=len(Bs)
 K=9
 vplus=F(K-2,M+b);vminus=F(K,M-b);c=(vplus+vminus)/2;d=(vplus-vminus)/2
 aa={a:(vplus if halfval[a]==1 else vminus)for a in R}
 assert sum(aa.values())==K-1 and sum(aa[a]*halfval[a]for a in R)==-1
 L2=sum(x*x for x in aa.values())
 assert F((K-1)**2,M)<=L2<=F(K*(K-1),D-2*len(Bs))
 assert K*len(Bs)/(D-2*len(Bs))<1
 for y in GP:
    # full group orthogonality leaves only deleted B sum except at trivial character
    chi=lambda a:cmath.exp(2j*math.pi*((dot(y,kmap[a])%D)/D))
    ks=D*(y==(0,0))-sum(chi(a)for a in Bs)
    ksh=D*(y==half)-sum(chi(a)*halfval[a]for a in Bs)
    val=1+float(c)*ks+float(d)*ksh
    assert abs(val.imag)<1e-10
    assert -1e-10<=val.real<=K+1e-10
    if y==(0,0):assert abs(val-K)<1e-10
    if y==half:assert abs(val)<1e-10
    tests+=1
 # Exact affine deck quotient lift counts for actual A_m=S^m−I. Y in Fix S^m.
 SY,DD=group(sub(power(S,m),I));assert DD==D
 for N in (3,5,7):
    A=sub(power(S,m),I);im={tuple(x%N for x in mv(A,a))for a in product(range(N),repeat=2)}
    ker=N*N//len(im)
    for Y in SY[::max(1,D//25)]:
        k=tuple(v//D for v in mv(A,Y))
        counts=Counter(tuple((x+y)%N for x,y in zip(k,mv(A,a)))for a in product(range(N),repeat=2))
        assert set(counts)=={tuple((x+y)%N for x,y in zip(k,a))for a in im}
        assert set(counts.values())=={ker}
        quotchecks+=1
print('Optimal signed Fourier comparator:',tests,'actual dual evaluations, exact positive coefficient/mass/L2 bounds,',quotchecks,'actual affine-deck quotient lift-count checks.')
print('PASS independent finite geometry and Fourier obstruction.')
