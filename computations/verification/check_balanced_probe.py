if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

"""Exact connected partition, signed Euler-graph and quadratic clock controls.
All spectrum fixtures below are finite and nonnative.
"""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import comb, factorial, gcd, prod
import numpy as np


def partitions(n):
    def go(t,blocks):
        if t==n:
            yield tuple(tuple(b) for b in blocks);return
        for b in blocks:
            b.append(t);yield from go(t+1,blocks);b.pop()
        blocks.append([t]);yield from go(t+1,blocks);blocks.pop()
    yield from go(0,[])


def connected_edges(k,part):
    blk=[0]*(2*k)
    for i,b in enumerate(part):
        if len(b)%2 or sum(j%2 for j in b)*2!=len(b):return None
        for j in b:blk[j]=i
    adj=[set() for _ in part]
    edges=[(blk[2*j],blk[2*j+1]) for j in range(k)]
    for x,y in edges:adj[x].add(y);adj[y].add(x)
    seen={0};stack=[0]
    while stack:
        for i in adj[stack.pop()]:
            if i not in seen:seen.add(i);stack.append(i)
    return edges if len(seen)==len(part) else None


def circle_cumulants(k):
    # log sum t^d/(d!)^2, derived independently by logarithmic derivative.
    a=[F(1,factorial(j)**2) for j in range(k+1)]
    c=[F(0)]*(k+1)
    for j in range(1,k+1):
        c[j]=a[j]-sum((i*c[i]*a[j-i] for i in range(1,j)),F(0))/j
    return [c[j]*factorial(j)**2 for j in range(k+1)]


def graphsum(H,edges,v):
    n=len(H)
    return sum(prod(H[x[a]][x[b]] for a,b in edges)
               for x in product(range(n),repeat=v))


def exact_moments(H,k):
    n=len(H)
    es=list(product(range(n),repeat=2))
    ans=[1]
    for j in range(1,k+1):
        res=0
        for edges in product(es,repeat=j):
            if Counter(a for a,b in edges)==Counter(b for a,b in edges):
                res+=prod(H[a][b] for a,b in edges)
        ans.append(res)
    return ans


def exact_cumulants(m):
    c=[F(0)]*len(m)
    for k in range(1,len(m)):
        c[k]=m[k]-sum(comb(k-1,j-1)*c[j]*m[k-j] for j in range(1,k))
    return c


def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def graph_controls():
    fixtures=[[[2,1,-1],[1,-1,2],[-1,2,0]],
              [[0,2,1],[2,0,-1],[1,-1,3]],
              [[1,2,-1],[2,4,-2],[-1,-2,1]]]
    kmax=5; cc=circle_cumulants(kmax)
    assert cc[1]==1 and cc[2]==-1 and cc[3]==4
    graphs={}
    for k in range(1,kmax+1):
        parts=[]
        for part in partitions(2*k):
            e=connected_edges(k,part)
            if e is not None:parts.append((part,e))
        assert sum(len(part)==k for part,e in parts)==factorial(k-1)
        graphs[k]=parts
    for H in fixtures:
        raw=exact_cumulants(exact_moments(H,kmax))
        Lam=max(sum(abs(a) for a in row) for row in H)
        d=[sum(a*a for a in row) for row in H]
        D=max(d);tr2=sum(d);h=max(abs(H[j][j]) for j in range(len(H)))
        Hp=[[int(i==j) for j in range(len(H))] for i in range(len(H))]
        for k in range(1,kmax+1):
            Hp=mul(Hp,H);gp=0;total=0
            for part,es in graphs[k]:
                v=len(part);val=graphsum(H,es,v)
                coefficient=prod(cc[len(b)//2] for b in part)
                total+=coefficient*val
                if v==k:
                    gp+=val
                    continue
                if k==2:assert val==sum(H[j][j]**2 for j in range(len(H)))
                if k==3:assert abs(val)<=h*tr2
                if k>=4:assert abs(val)<=((Lam**(k-4))*D+(Lam**(k-3))*h)*tr2
            assert total==raw[k],(k,total,raw[k])
            assert gp==factorial(k-1)*sum(Hp[j][j] for j in range(len(H)))
    print("Connected partition counts:",{k:len(v) for k,v in graphs.items()})
    print("Three exact integer Hermitian fixtures: all connected cumulants,"
          " Gaussian single cycles, signed remainder bounds through order five passed.")


def fft_controls():
    p=41;N=p**2
    for M in [p,N]:
        js=np.arange(M,dtype=np.int64)
        sigma=(js+p*js**2)%M
        assert len(set(map(int,sigma)))==M
        for m in range(1,11):
            a=np.exp(2j*np.pi*(m*sigma%M)/M)
            ker=np.fft.fft(np.tile(a,N//M))/N
            assert np.max(abs(a.mean()))<1e-12
            assert np.max(abs(ker))<=np.sqrt(gcd(p*m,M)/M)+1e-12
            assert np.max(abs(ker[np.arange(N)%(N//M)!=0]),initial=0)<1e-12
    # In a tiny interval b=1/2 unsplit clustered reference has K=N/M with
    # probability bM/N and K=0 otherwise. Its exact physical Fourier-basis
    # contrast variance is 2b(1-1/M), tending to 2b even as the hit mass ->0.
    for n in range(2,15):
        N=p**n;M=p**(n//2);d=N//M;b=F(1,2)
        hit=b/d
        assert hit*d==b
        assert hit*2*(d-F(d*d,N))==2*b*(1-F(1,M))
    print("Exact Fourier quadratic permutation/suppression, two clustered/clock sizes,"
          " and rare-cluster contrast variance floors passed.")


def poisson_constants():
    # Normalized local pure-P kernel power integrals: a=1 small compared to N
    # is immaterial once in scaled variable u. Check beta integral constants
    # by direct numerical quadrature for several k.
    import mpmath as mp
    mp.mp.dps=50
    for k in range(1,9):
        got=mp.quad(lambda u:(2/(1+4*mp.pi**2*u*u))**k,[-mp.inf,0,mp.inf])
        target=mp.mpf(comb(2*k-2,k-1))/2**(k-1)
        assert abs(got-target)<mp.mpf('1e-40')
    print("Scaled pure annular kernel cumulant constants k=1..8 passed.")


if __name__=='__main__':
    graph_controls();fft_controls();poisson_constants()
    print("All controls are algebraic or nonnative finite fixtures; no pinned BGS limit evaluated.")
