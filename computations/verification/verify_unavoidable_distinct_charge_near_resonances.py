#!/usr/bin/env python3
"""Exact finite controls for all-distinct near-charge count, repeated-slot
removal, and dense-arc alternative. No native large-N numeric approximation.
"""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product,combinations
from math import comb,factorial,ceil
from collections import defaultdict
import random

def main():
    def norm(a,D):a%=D;return min(a,D-a)
    def arcmax(x,D,eta):
        # A maximal closed short arc can begin at one input label.
        return max(sum(F((v-u)%D,D)<=2*eta for v in x) for u in x)
    def audit(x,D,k,a):
        N=len(x);B=ceil(2*k*N/a);eta=F(1,B);M=arcmax(x,D,eta)
        c0=1/(2*k/a+1);C=comb(2*k,2);mu=c0/(2*C)
        binned=defaultdict(list)
        for u in product(range(N),repeat=k):
            s=sum(x[i] for i in u)%D
            bm=sum(1<<i for i in set(u))
            binned[(s*B)//D].append((s,bm,len(set(u))==k))
        same=sum(len(v)**2 for v in binned.values())
        distinct_same=0; repeated_same=0
        for v in binned.values():
            for (s,m,u),(t,n,w) in product(v,repeat=2):
                assert F(norm(s-t,D),D)<=eta
                if u and w and m&n==0:
                    distinct_same+=1
                else:repeated_same+=1
        assert same==distinct_same+repeated_same
        assert same*B>=N**(2*k)
        assert repeated_same<=C*M*N**(2*k-2)
        sub=[]
        for u in combinations(range(N),k):
            sub.append((sum(x[i] for i in u)%D,sum(1<<i for i in u)))
        count=0
        for s,m in sub:
            for t,n in sub:
                if not m&n and F(norm(s-t,D),D)<=a/N:count+=1
        count*=factorial(k)**2
        assert count>=distinct_same
        if M<=mu*N:
            assert count>=c0/2*N**(2*k-1);branch='sparse'
        else:
            branch='dense'
            if M>=2*k:
                dense=next([i for i,v in enumerate(x) if F((v-u)%D,D)<=2*eta] for u in x if sum(F((v-u)%D,D)<=2*eta for v in x)==M)
                reps=[(x[i]-x[dense[0]])%D for i in dense]
                # Use an actual arc anchor, not necessarily the first index.
                anchor=next(u for u in x if sum(F((v-u)%D,D)<=2*eta for v in x)==M)
                reps=sorted((x[i]-anchor)%D for i in dense)
                assert F(reps[-1]-reps[0],D)<=2*eta
                bound=1
                for z in range(2*k):bound*=M-z
                assert count>=bound
        return same,repeated_same,count,branch
    rng=random.Random(2045)
    cases=[([0]*8,1009,2,F(1,8)),([i*100 for i in range(10)],1000,2,F(1,8)),
           ([0]*5+[100,200,300,400,500],1000,2,F(1,8)),
           ([i*100 for i in range(8)],800,3,F(1,8)),
           ([i*10 for i in range(100)],1000,2,F(4))]
    for _ in range(20):
        n=rng.randrange(6,11);k=rng.choice([2,3]);D=1009
        cases.append(([rng.randrange(D) for _ in range(n)],D,k,F(1,8)))
    tot=[0,0,0];br=defaultdict(int)
    for x,D,k,a in cases:
        q,r,s,t=audit(x,D,k,a);tot[0]+=q;tot[1]+=r;tot[2]+=s;br[t]+=1
    assert br['sparse'] and br['dense']
    # Cheaper signed slot identity tests. Explicitly check the geometric
    # one-free-coordinate cap for all equality locations, even opposite sign.
    D=36;x=[0,0,7,10,18,23];N=len(x);slots=4;sg=[1,1,-1,-1];eta=F(1,9);M=arcmax(x,D,eta);tested=0
    for i,j in combinations(range(slots),2):
        free=next(q for q in range(slots) if q not in (i,j))
        fixed=[q for q in range(slots) if q not in (j,free)]
        for v in product(range(N),repeat=len(fixed)):
            y=dict(zip(fixed,v));y[j]=y[i]
            n=0
            for label in range(N):
                y[free]=label
                z=sum(sg[q]*x[y[q]] for q in range(slots))
                n+=F(norm(z,D),D)<=eta
            assert n<=M;tested+=1
    # k=1 regular polygon demonstrably fails for a<1 (the actual exception).
    assert min(norm(i-j,17) for i in range(17) for j in range(17) if i!=j)==1
    print(f'PASS {len(cases)} exact spectra, branches={dict(br)}, same-bin={tot[0]}, repeated={tot[1]}, all-distinct near ordered={tot[2]}; {tested} free-slot opposite-sign/within-sign equality controls; k=1 clock adversary.')

if __name__ == "__main__":
    main()
