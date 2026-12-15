"""Finite exact constants and cyclic dictionary regrouping."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, factorial
from collections import defaultdict
from replay_native_pinned_return_channels import require

def constants():
    a=Q(23,10)
    modulus=Q(1001,1000)
    cg2=modulus**2*(1+Q(2376,1000)/a**2)*(a/(8*Q(999,1000)))/Q(145,100)**2
    ce2=modulus**2/(16*Q(999,1000)*a)
    require(cg2<Q(446,1000)**2 and ce2<Q(166,1000)**2,'Gaussian margins')
    upp=Q(1619,1000)
    require((2*upp-1)**2>5 and Q(612,1000)*upp<Q(991,1000),'golden margin')
    require(6*Q(72,1000)<Q(419,1000)+2*Q(45,1000)-Q(4,1000),'no triple')
    last,cur=1,1
    for s in range(1,16):
        require(sum(not any(w[i]==w[i+1]==w[i+2] for i in range(s-2))
                    for w in product((0,1),repeat=s))==2*cur,('binary runs',s))
        last,cur=cur,last+cur

def coeff(T,i,r,length):
    c={i:-1}
    for j in range(i+1,i+length+1):
        c[j]=-sum(c.get(a,0) for a in range(max(i,j-r+1),j)) if j in T else 0
    return c

def check_pattern(T,m,r):
    rootless=0; sums=defaultdict(int)
    for k in range(1,len(T)+1):
      for S in combinations(T,k):
        gap=[S[i+1]-S[i] for i in range(k-1)]+[m+S[0]-S[-1]]
        breaks=[i for i,g in enumerate(gap) if g>=r]
        if not breaks:
            rootless+=(-1)**k
            continue
        grp=[]
        for i in breaks:
            j=(i+1)%k; start=S[j]; length=0
            while gap[j]<r:
                length+=gap[j];j=(j+1)%k
            grp.append((start,length))
        sums[tuple(sorted(grp))]+=(-1)**k
    periodic=set(T)|{t+m for t in T}
    for grp,value in sums.items():
        w=1
        for start,length in grp:
            w*=coeff(periodic,start,r,length)[start+length]
        require(w==value,('clump',T,m,r,grp,value,w))
    predicted=0
    for i in T:
        vv=coeff(set(T),i,r,m-1-i)
        predicted+=sum(vv[j] for j in range(max(i,m+i-r+1),m))
    require(rootless==predicted,('wrap',T,m,r,rootless,predicted))
    require(abs(predicted)<=m,'wrap polynomial bound')
    return len(sums)

def check_triple_coefficients(nmax=100):
    c=[0]
    for n in range(nmax):
        c.append(int(n<=1)-n*c[n]-n*(n-1)//2*c[n-1])
    moments=[1]
    for n in range(1,nmax+1):
        m=sum(comb(n-1,k-1)*c[k]*moments[n-k] for k in range(1,n+1))
        require(m==int(n<=2),('exponential sieve',n))
        require(c[n]**2*2**n<=4*factorial(n-1)**2,('root bound',n))
        moments.append(m)
    return nmax

if __name__=='__main__':
    constants()
    allsets=0; clumps=0
    for m in range(3,10):
        for r in range(2,min(m,5)):
            for bits in product((0,1),repeat=m):
                T=tuple(i for i,v in enumerate(bits) if v)
                clumps+=check_pattern(T,m,r)
                allsets+=1
    print('exact sharp Gaussian / Fibonacci tests',18)
    print('exact cyclic dictionaries support sets',allsets,'proper clump identities',clumps)
    print('exact triple-sieve coefficients',check_triple_coefficients())
