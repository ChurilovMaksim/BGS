"""Finite exact guards: independent decreasing-subsequence permutation counts,
Haar tableau moments, grid determinant recurrence, canonical tent integrals.
Analytic entropy and RSK union proof separate."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import permutations
from fractions import Fraction as Q
from math import factorial, comb

def parts(n,m=None):
    if n==0:yield ();return
    if m is None:m=n
    for a in range(min(n,m),1-1,-1):
        for b in parts(n-a,a):yield (a,)+b

def hook_count(p):
    n=sum(p);h=1
    for i,a in enumerate(p):
        for j in range(a):h*=a-j+sum(j<b for b in p[i+1:])
    assert factorial(n)%h==0
    return factorial(n)//h

def lds(seq):
    a=[]
    for i,x in enumerate(seq):a.append(1+max([a[j] for j in range(i) if seq[j]>x],default=0))
    return max(a,default=0)

cases=0
for r in range(1,9):
    P=list(parts(r));counts=[0]*(r+1)
    for seq in permutations(range(r)):counts[lds(seq)]+=1
    assert sum(counts)==factorial(r)
    for N in range(1,r+1):
        h=sum(hook_count(p)**2 for p in P if len(p)<=N)
        assert h==sum(counts[:N+1])
        assert h<=factorial(r)
        missing=Q(factorial(r)-h,factorial(r))
        if r>N:assert missing<=Q(comb(r,N+1),factorial(N+1))
        else:assert missing==0
        cases+=1
# Exact Δ_m=trace(R^m)-2 for det R=1.
R=((3,4),(2,3));I=((1,0),(0,1));M=I;tt=[2,6]
for m in range(1,20):
    M=tuple(tuple(sum(M[i][k]*R[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    if m>=2:tt.append(6*tt[-1]-tt[-2])
    A=((M[0][0]-1,M[0][1]),(M[1][0],M[1][1]-1))
    assert abs(A[0][0]*A[1][1]-A[0][1]*A[1][0])==tt[m]-2
# w(z)=16(1-4|z-3/2|)^2 on ±1/4; exact symmetric polynomial integral.
side=Q(1,4);W=2*16*(side-4*side**2+Q(16,3)*side**3)
assert W==Q(8,3) and Q(3,2)*W==4
print('PASS',cases,'small RSK/Haar moment and decreasing-subsequence union guards; 19 exact deck determinants; canonical tent integrals 8/3,4')
