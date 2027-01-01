#!/usr/bin/env python3
"""Independent exact ordered-cycle, Haar grouping and DM duration moments."""
from collections import Counter,defaultdict
from itertools import permutations,product
from math import comb,factorial,prod
from fractions import Fraction
import json,random

def require(c,label):
    if not c: raise RuntimeError(label)

def cyc(p):
    seen=set();out=[]
    for i in range(len(p)):
        if i not in seen:
            block=[];x=i
            while x not in seen:seen.add(x);block.append(x);x=p[x]
            out.append(block)
    return out

def comp(s,k,lo=0):
    if k==1:
        if s>=lo:yield (s,)
        return
    for a in range(lo,s-lo*(k-1)+1):
        for b in comp(s-a,k-1,lo):yield (a,)+b

def parts(n,m=1):
    if n==0:yield ()
    for j in range(m,n+1):
        for rest in parts(n-j,j):yield (j,)+rest

def hook(k,p):
    a=[1]+[0]*k
    for n in p:
        b=a[:]
        for r in range(n,k+1):b[r]-=(-1)**n*a[r-n]
        a=b
    b=[];last=0
    for r in range(k):
        last=a[r]-last;b.append(last)
    require(a[k]==last,('hook polynomial',k,p))
    return b

def schurs(k,Z):
    out=[Fraction(0) for _ in range(k)]
    for p in parts(k):
        z=prod(a**n*factorial(n) for a,n in Counter(p).items())
        c=Fraction(prod(Z[a] for a in p),z)
        for r,x in enumerate(hook(k,p)):out[r]+=c*x
    return out

def c_weight(k,h,b,r):
    s=0
    for n in comp(k,h,1):
        u=0
        for bits in product((0,1),repeat=h):
            if sum(n[i] for i in range(h) if bits[i])<=r:u+=(-1)**sum(bits)
        s+=prod(n[i]**b[i] for i in range(h))*u
    return s

def rising(x,k):return prod(x+j for j in range(k))
def falling(x,k):return prod(x-j for j in range(k))

def main():
    counts=defaultdict(int);rng=random.Random(13717)
    for k in range(2,8):
        perm=list(permutations(range(k)))
        for trial in range(4):
            Z=[0,0]+[rng.randint(-5,5) for _ in range(k-1)]
            ss=schurs(k,Z)
            # σ=(0..k-1), relative σ^-1π label π(i)-1.
            S=0;T=0; weighted=defaultdict(int)
            alist={h:[a for j in range(h,6) for a in comp(j,h,1)] for h in range(1,min(3,k)+1)}
            for p in perm:
                cy=cyc(p);h=len(cy)
                f=prod(Z[len(x)] for x in cyc(tuple((p[i]-1)%k for i in range(k))))
                if h==1:S+=f
                if h==2:T+=2*len(cy[0])*len(cy[1])*f
                if h in alist:
                    for n in permutations(tuple(len(x) for x in cy)):
                        # permutations of equal sizes intentionally repeated; actual ordered geometric cycles differ.
                        for a in alist[h]:weighted[h,a]+=f*prod(n[i]**a[i] for i in range(h))
            require(S==factorial(k-1)*sum(ss[r]/comb(k-1,r) for r in range(k)),('S',k,Z));counts['full_cycle']+=1
            require(T==factorial(k)*sum(Fraction(k-1-2*r,comb(k-1,r))*ss[r] for r in range(k)),('T',k,Z));counts['ordered_split']+=1
            for (h,a),actual in weighted.items():
                b=tuple(x-1 for x in a)
                rhs=factorial(k)*sum(ss[r]*Fraction(c_weight(k,h,b,r),comb(k-1,r)) for r in range(k))
                require(actual==rhs,('weighted hooks',k,Z,h,a));counts['weighted_ordered_hooks']+=1
            for h in range(1,min(3,k)+1):
                for a in alist[h]:
                    # exact endpoint character equal sign on all proper subsets.
                    b=tuple(x-1 for x in a)
                    x=c_weight(k,h,b,k-1)
                    y=(-1)**(h-1)*sum(prod(n[i]**b[i] for i in range(h)) for n in comp(k,h,1))
                    require(x==y,('endpoint sign',k,h,a));counts['hook_endpoint']+=1
    for j in range(1,6):
        pers=[cyc(p) for p in permutations(range(j))]
        for m in range(j,11):
            P=[0]+[rng.randint(-4,5) for _ in range(m)]
            direct=Fraction(m,j)*sum(prod(P[sum(d[i] for i in b)] for b in blocks) for d in comp(m,j,1) for blocks in pers)
            rhs=Fraction(0)
            for h in range(1,j+1):
                for a in comp(j,h,1):
                    for l in comp(m,h,1):
                        if any(l[i]<a[i] for i in range(h)):continue
                        rhs+=Fraction(m*factorial(j-1),factorial(h))*prod(Fraction(comb(l[i]-1,a[i]-1)*P[l[i]],a[i]) for i in range(h))
            require(direct==rhs,('all Haar group',j,m));counts['exact_Haar_grouping']+=1
    for k in range(2,7):
        for s in range(0,8):
            R=list(comp(s,k));nr=len(R)
            for h in range(1,min(k,3)+1):
                for n in comp(k,h,1):
                    starts=[];t=0
                    for ni in n:starts.append((t,t+ni));t+=ni
                    sums=[tuple(sum(r[x:y]) for x,y in starts) for r in R]
                    for a in product(range(1,4),repeat=h):
                        L=2+rng.randint(0,4)
                        actual=Fraction(sum(prod(comb(L*n[i]+v[i],a[i]) for i in range(h)) for v in sums),nr)
                        expected=Fraction(0)
                        for b in product(*(range(ai+1) for ai in a)):
                            B=sum(b)
                            expected+=Fraction(falling(s,B),rising(k,B))*prod(Fraction(comb(L*n[i],a[i]-b[i])*rising(n[i],b[i]),factorial(b[i])) for i in range(h))
                        require(actual==expected,('DM grouped binomial moments',k,s,n,a,L));counts['DM_duration_moments']+=1
    for j in range(1,15):
        lead=sum(Fraction((-1)**(h-1),factorial(h)*prod(a)) for h in range(1,j+1) for a in comp(j,h,1))
        require(lead==(1 if j==1 else 0),('leading cancellation',j));counts['all_order_leading_cancellation']+=1
    print(json.dumps({'status':'PASS','counts':dict(counts),'scope':'exact ordered primitive cycle class sum, full Haar contractions, exact grouped duration binomial moments and formal leading sign cancellation; physical geometry and endpoint asymptotics analytic separately'},sort_keys=True,indent=2))
if __name__=='__main__':main()
