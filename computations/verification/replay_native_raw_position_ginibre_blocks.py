"""Exact Boolean blocks and complex-Ginibre comparison guards.
Small unitaries are algebraic controls, not physical onset estimates.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter, defaultdict
from math import comb, factorial, prod


# Pairs (a,b) represent a+b*w, w^2=-1-w.
zero = (0,0)
one = (1,0)
def plus(A,B):
    return A[0]+B[0], A[1]+B[1]
def times(A,B):
    a,b = A
    c,d = B
    return (a*c-b*d, b*c+a*d-b*d)
def scale(A,k):
    return (k*A[0],k*A[1])
def star(A):
    return (A[0]-A[1],-A[1])
def mag2(A):
    a,b = A
    return a*a-a*b+b*b
def total(seq):
    a = b = 0
    for c,d in seq:
        a += c
        b += d
    return a,b
def root(k):
    return (one,(0,1),(-1,-1))[k%3]


I = range(3)
def comparison():
    # K=H(v) diag(1,w,w) H(u), H(a) the reflection in a^perp.
    v=(1,2,3)
    u=(1,1,4)
    H={(i,j):total(scale(root(int(k!=0)),
                   (7*int(i==k)-v[i]*v[k])*(9*int(k==j)-u[k]*u[j]))
                   for k in I) for i,j in product(I,repeat=2)}
    for i,j in product(I,repeat=2):
        assert total(times(H[i,k],star(H[j,k])) for k in I)==(63**2*int(i==j),0)
    return 3,H,63**2

def walsh():
    I=range(2)
    return 2,{(i,j):((-1)**(i*j),0) for i,j in product(I,repeat=2)},2

def verify(n,U,q,m,L,special=True):
    # U is the integer numerator; actual denominator sqrt(q).
    R,r=divmod(m,L)
    assert not r or special
    lengths=[L]*(R-1)+[L+r]
    colors=[0]*(R-1)+[int(special)]
    starts=[L*j for j in range(R)]
    full=defaultdict(lambda:zero)
    occ=defaultdict(lambda:zero)
    for x in product(range(n),repeat=m):
        a=one
        for i,b in enumerate(x):
            a=times(a,U[b,x[i-1]])
        key=tuple(sorted((c,x[i:i+d]) for c,i,d in zip(colors,starts,lengths)))
        full[key]=plus(full[key],a)
        sites=tuple(sorted(x))
        occ[sites]=plus(occ[sites],a)
    B=sum(map(mag2,full.values()))
    E=sum(map(mag2,occ.values()))
    assert E<=n*n*q**m
    # Endpoint polynomial: independent of internal paths.
    coeff=defaultdict(lambda:zero)
    for word in product(tuple(product(range(n),repeat=2)),repeat=R):
        a=one
        for j,(b,s) in enumerate(word):
            a=times(a,U[s,word[j-1][0]])
        key=tuple(sorted((c,b,s) for c,(b,s) in zip(colors,word)))
        coeff[key]=plus(coeff[key],a)
    mom={}
    for c,d in set(zip(colors,lengths)):
        for b,s in product(range(n),repeat=2):
            paths=[]
            for inside in product(range(n),repeat=d-2):
                w=(s,)+inside+(b,)
                paths.append(prod(mag2(U[y,x]) for x,y in zip(w,w[1:])))
            h=[1]+[0]*R
            for v in paths:  # Independent circular-convolution moments.
                h=[sum(comb(k,j)**2*h[k-j]*v**j for j in range(k+1))
                   for k in range(R+1)]
            V=sum(paths)
            assert h[1]==V and V
            for k,M in enumerate(h):
                hi=factorial(k)*V**k
                assert hi>=M>=hi*prod(max(0,1-i*F(max(paths),V)) for i in range(k))
                mom[(c,b,s),k]=M
    B2=sum(mag2(a)*prod(mom[t,k] for t,k in Counter(K).items())
           for K,a in coeff.items())
    assert B==B2
    g=sum(mag2(a)*prod(factorial(k) for k in Counter(K).values())
          for K,a in coeff.items())
    assert F(g,(n*q)**R)==wick(n,R)/(R if special else 1)
    return F(B,q**m),F(E,q**m)

def wick(n,R):
    z1=F(sum(factorial(j+R)//factorial(j) for j in range(max(n-R,0),n)),n**R)
    z2=F(prod(n+j for j in range(1,R+1))-prod(n-j for j in range(1,R+1)),
         (R+1)*n**(R-1))
    assert z1==z2
    return z1

def count(R):
    c=Counter()
    d=Counter()
    for p in permutations(range(R)):
        h=[0]*R
        for i,j in enumerate(p):
            h[(p[i-1]+1)%R]=j
        seen=set()
        k=0
        for i in range(R):
            if i in seen:
                continue
            k+=1
            while i not in seen:
                seen.add(i)
                i=h[i]
        c[k]+=1
        if p[-1]==R-1:
            d[k]+=1
    assert all(c[k]==R*d[k] for k in c)
    for n in range(1,R+3):
        assert F(sum(n**k*v for k,v in c.items()),n**R)==wick(n,R)
    return sum(c.values())

if __name__=="__main__":
    tests=0
    words=0
    neg=0
    for data,L,mm in ((comparison(),3,range(6,11)),(walsh(),4,range(8,17))):
        for m in mm:
            for special in ([True] if m%L else [True,False]):
                B,E=verify(*data,m,L,special)
                print("n,m,L,distinguished,B,E:",data[0],m,L,special,B,E)
                tests+=1
                words+=data[0]**m
                neg+=int(B>E)
    assert neg>0
    print("tests, rooted words, negative within-occupancy complements:",tests,words,neg)
    print("full permutation checks:",sum(count(R) for R in range(1,10)))
    assert F(1,50)**2/(2*(1+F(5,2)))-F(25,10**60)>F(1,20000)
