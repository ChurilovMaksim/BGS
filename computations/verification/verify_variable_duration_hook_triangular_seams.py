#!/usr/bin/env python3
"""Independent exact subset/character/direct-reflected seam controls, no root-script imports."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from itertools import combinations
from fractions import Fraction
from math import comb
import random,json

def require(c, label):
    if not c: raise RuntimeError(label)

def parts(n,m=2):
    if n==0: yield ()
    for i in range(m,n+1):
        for p in parts(n-i,i): yield (i,)+p

def chi_hooks(k,p):
    c=[1]+[0]*k
    for a in p:
        d=c[:]; sign=-(-1)**a
        for j in range(a,k+1): d[j]+=sign*c[j-a]
        c=d
    q=[]; prev=0
    for j in range(k):
        v=c[j]-prev; q.append(v); prev=v
    require(c[k]==prev,('hook quotient',k,p))
    return q

def trace_table(k,r,d):
    # k^2 times exact trace product coefficient; all subset vectors from original real exterior spaces.
    a=[(frozenset(s),sum(d[i] for i in s)) for s in combinations(range(k),r)]
    b=[(frozenset(s),sum(d[i] for i in s)) for s in combinations(range(k),r+1)]
    out=defaultdict(int)
    for A,x in a:
        for C,y in a:
            if A==C: out[x,y]+=(k-r)**2
            elif len(A-C)==1: out[x,y]+=1
    for B,x in b:
        for C,y in b:
            if B==C: out[x,y]+=(r+1)**2
            elif len(B-C)==1: out[x,y]+=1
    for A,x in a:
        for B,y in b:
            if A<=B:
                out[x,y]-=k;out[y,x]-=k
    return {key:v for key,v in out.items() if v}

def tent(m,N): # canonical squared tent proportional, exact rational
    t=Fraction(m,N)
    return max(Fraction(0),1-4*abs(t-Fraction(3,2)))**2

def main():
    counts=defaultdict(int); rng=random.Random(301179)
    max_hook_sum=0.; min_interior_rate=1.; seam_counts=defaultdict(int)
    for k in range(3,21):
        for p in parts(k):
            c=chi_hooks(k,p); counts['exact_derangement_classes']+=1
            for r in range(k):
                b=sum(comb(k//2,j) for j in range(min(r//2,k//2)+1))
                require(abs(c[r])<=b,('character bound',k,p,r));counts['character_bound']+=1
            end=k*45//100
            h=sum(Fraction(abs(c[r]),comb(k-1,r)) for r in range(1,end+1))
            max_hook_sum=max(max_hook_sum,float(k*h))
            if k>=10:
                interior=sum(Fraction(abs(c[r]),comb(k-1,r)) for r in range(max(1,(k+9)//10),end+1))
                if interior>0:
                    min_interior_rate=min(min_interior_rate,-__import__('math').log(float(interior))/k)
    # all counts and cutoff boundaries from exact k^2 polynomial table. Highly UNEQUAL d included as exact algebra adversary,
    # and near-balanced d for the fixed-band geometric seam inequalities at small epsilon.
    for k in range(3,11):
        for trial in range(7):
            d=[rng.randint(1,101) for _ in range(k)] if trial<4 else [100+rng.randint(0,5) for _ in range(k)]
            m=sum(d); L=min(d); s=m-k*L
            for r in range(k):
                t=trace_table(k,r,d); dim=comb(k-1,r)
                require(sum(t.values())==0,('M1²',k,r,d));counts['M1']+=1
                require(all(r*L<=x<=(r+1)*L+s and r*L<=y<=(r+1)*L+s for x,y in t),('range',k,r,d));counts['degree_support']+=1
                require(sum(abs(v) for v in t.values())<=4*dim*k*k,('l1',k,r,d));counts['L1_bound']+=1
                require(sum(x*y*v for (x,y),v in t.items())==dim*m*m,('mixed derivative',k,r,d));counts['derivative']+=1
                # Explicit exact endpoint seam: output weight same direct/reflection rule. Full hook direct derivative verified on many N.
                for N in sorted({max(1,m//2),max(1,2*m//3),max(1,m),2*m}):
                    direct=0; refl=0
                    for (a,b),v in t.items():
                        if a+b<=N:
                            direct+=v*a*b*tent(m,N); seam_counts['direct']+=1
                        if a+b<N:
                            refl+=v*(N-a)*(N-b)*tent(m+N-a-b,N);seam_counts['reflected']+=1
                        if a+b==N:
                            seam_counts['exact_boundary']+=1
                    if all(a+b<=N for (a,b) in t):
                        require(direct==dim*m*m*tent(m,N),('full direct',k,r,d,N));counts['full_direct_exact']+=1
                    # Since output support t∈[1.25,1.75] implies all admitted scalar weights≤1,
                    # exact absolute bound by the coefficient L1 norm (normalized by N²).
                    require(abs(direct+refl)<=8*dim*k*k*N*N,('triangle bound',k,r,d,N));counts['triangle_mass_bound']+=1
    # Pure inequality replay for geometric near-balance c0=.1; no enormous exterior table needed.
    for k in range(30,151):
        for N,m in ((1000000,1250000),(1000000,1500000),(1000000,1750000)):
            epsilon=Fraction(1,100); L=((1-epsilon)*m+k-1)//k;s=m-k*L
            require(s>=0,('duration',k,m));counts['duration_nonnegative']+=1
            for r in range(k):
                lo=2*r*L;hi=2*((r+1)*L+s)
                if lo<=N: require(100*r<=45*k,('upper hook cap',k,r,m))
                if lo<=N<=hi: require(10*r>=k,('partial interior',k,r,m))
                if lo<N and hi>=m-Fraction(3,4)*N: require(10*r>=k,('reflect interior',k,r,m))
                counts['geometric_degree_bounds']+=1
    print(json.dumps({'status':'PASS','counts':dict(counts),'seam_monomials':dict(seam_counts),'k_times_max_character_sum_k_le20':max_hook_sum,'minimum_sample_interior_exp_rate':min_interior_rate,'scope':'exact exterior subset coefficients and direct/reflected seam arithmetic; not physical geometry proof'},sort_keys=True,indent=2))
if __name__=='__main__':main()
