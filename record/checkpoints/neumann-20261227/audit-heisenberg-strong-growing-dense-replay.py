#!/usr/bin/env python3
"""Independent exact controls: nonnormal transfer P/Q identities, integer tiling,
formal inverse normalized Haar Gram vs Weingarten paths.
"""
from functools import lru_cache
from itertools import permutations, product
from fractions import Fraction
import random

# Exact arbitrary nonnormal P/Q blocks: no assumptions needed for identities.
rng=random.Random(4131730)
def zero(a,b):return tuple(tuple(0 for _ in range(b))for _ in range(a))
def eye(a):return tuple(tuple(int(i==j)for j in range(a))for i in range(a))
def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col))for col in zip(*B)) for row in A)
def add(A,B):return tuple(tuple(x+y for x,y in zip(a,b))for a,b in zip(A,B))
def powlist(A,n):
 out=[eye(len(A))]
 for _ in range(n):out.append(mul(A,out[-1]))
 return out
def block(A,r0,r1,c0,c1):return tuple(row[c0:c1]for row in A[r0:r1])
cases=0;pqchecks=0
for a,b in product(range(1,5),repeat=2):
 for _ in range(40):
    C=tuple(tuple(rng.randint(-2,2)for _ in range(a+b))for _ in range(a+b))
    A=block(C,0,a,0,a);B=block(C,0,a,a,a+b);D=block(C,a,a+b,0,a);F=block(C,a,a+b,a,a+b)
    allp=powlist(C,9);fp=powlist(F,9)
    xx=[block(M,0,a,0,a)for M in allp]
    yy=[block(M,a,a+b,0,a)for M in allp]
    pp=[block(M,0,a,a,a+b)for M in allp]
    qq=[block(M,a,a+b,a,a+b)for M in allp]
    for j in range(10):
        y=zero(b,a); p=zero(a,b); q=fp[j]
        for l in range(j):
            y=add(y,mul(mul(fp[l],D),xx[j-1-l]))
            p=add(p,mul(mul(xx[j-1-l],B),fp[l]))
            q=add(q,mul(mul(yy[j-1-l],B),fp[l]))
        assert (y,p,q)==(yy[j],pp[j],qq[j])
        pqchecks+=3
        if j==9:continue
        x=mul(A,xx[j])
        for l in range(j):
            x=add(x,mul(mul(mul(B,fp[l]),D),xx[j-1-l]))
        assert x==xx[j+1]
        pqchecks+=1
    cases+=1
print('P/Q exact arbitrary nonnormal matrices:',cases,'fixtures,',pqchecks,'renewal and first-visit identities.')

# Kinetic integer j0=ceil(C*/beta²), tile j with k=floor(j/j0).
# Verify exponent bound after replacing exp by powers of 2 algebraic inequality:
# k >= beta² j/(C*+1)-1, equivalent.
tilechecks=0
Cstar=Fraction(50)
for den in range(1,101):
 for num in range(1,den+1):
    b=Fraction(num,den)
    J=(Cstar/b)
    j0=(J.numerator+J.denominator-1)//J.denominator
    assert Cstar<=j0*b<=Cstar+1
    for j in (0,1,j0-1,j0,j0+1,2*j0+7,53*j0+2):
        k,l=divmod(j,j0)
        assert k>=b*j/(Cstar+1)-1
        assert j==k*j0+l and 0<=l<j0
        tilechecks+=1
print('Integer kinetic tiling:',tilechecks,'exact endpoint/exponent tests.')

# Formal power-series inverse Gram indexed by permutations, compare to independent
# Weingarten graph recurrence (solid swap last element, dashed deletion if fixed).
def compose(a,b):return tuple(a[i]for i in b)
def inverse(a):return tuple(a.index(i)for i in range(len(a)))
def ident(n):return tuple(range(n))
def cyc(a):
    s=set();c=0
    for i in range(len(a)):
        if i in s:continue
        c+=1;j=i
        while j not in s:s.add(j);j=a[j]
    return c
def length(a):return len(a)-cyc(a)
def trans(n,i,j):
 a=list(range(n));a[i],a[j]=a[j],a[i];return tuple(a)
@lru_cache(None)
def path(a,l):
    n=len(a)
    if l<0:return 0
    if n==0:return int(l==0)
    ans=path(a[:-1],l)if a[-1]==n-1 else 0
    if l:
        for i in range(n-1):ans+=path(compose(trans(n,i,n-1),a),l-1)
    return ans
pathchecks=0
for n in range(1,6):
    S=list(permutations(range(n)));bylen=[[]for _ in range(n)]
    for a in S:bylen[length(a)].append(a)
    # Convolution inverse of sum_a z^{|a|} a in Z[S_n][[z]].
    # This is exactly first row of inverse Gram(z), by convolution symmetry.
    invtab=[{a:int(a==ident(n))for a in S}]
    for k in range(1,13):
        row={}
        for sigma in S:
            row[sigma]=-sum(invtab[k-l][compose(inverse(a),sigma)]for l in range(1,min(n-1,k)+1)for a in bylen[l])
        invtab.append(row)
    for k,row in enumerate(invtab):
        for a,v in row.items():
            assert v==(-1)**k*path(a,k)
            if k<length(a)or(k-length(a))%2:assert v==0
            pathchecks+=1
print('Normalized Gram formal inverse vs exact independent path recursion:',pathchecks,'integer coefficients, n=1…5, order≤12.')

# Exact scaling guard for examples and all errors at one finite kinetic-time block.
gchecks=0
for du in range(2,31):
 for nu in range(1,du):
    u=Fraction(nu,du)
    if u>=Fraction(1,4):continue
    for dg in range(2,21):
     for ng in range(0,dg):
        gamma=Fraction(ng,dg)
        if u+4*gamma>=Fraction(1,4):continue
        # N-asymptotic powers of 5 terms in (10), plus zeta², gap correction.
        for exp in [2*gamma+u-1,3*gamma+(u-1)/2,4*gamma+u-Fraction(1,4),2*gamma-Fraction(1,8),u+2*gamma-Fraction(1,4),2*gamma-Fraction(1,6)]:
            assert exp<0
        if gamma<u:
            # eps N^{2r-1+2G+K}: X dominates both by power as r,G=N^gamma.
            assert u-gamma>0
        gchecks+=1
assert Fraction(1,25)<Fraction(2,25) and Fraction(2,25)+4*Fraction(1,25)<Fraction(1,4)
print('Growth: exact finite kinetic-block and strong-genus power examples',gchecks)
print('PASS independent exact strong-growing-genus controls.')
