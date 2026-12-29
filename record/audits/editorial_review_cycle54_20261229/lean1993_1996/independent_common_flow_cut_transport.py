"""Independent exact finite controls: no repository code or numerical tolerance."""
from fractions import Fraction as Q
from itertools import product
from math import ceil
from collections import Counter
counts=Counter()
def check(name,condition):
    counts[name]+=1
    if not condition:raise RuntimeError(name)
for a,b,c,d,t in product(range(-3,4),repeat=5):
    # genuine 2-coordinate alternating directional carrier; arbitrary step
    check('carrier',a*(c+d+t*b)+b*(c-d-t*a)-a*c-b*c==a*d-b*d)
for c,d in product(range(-12,13),repeat=2):
    check('paired_quintic',(c-d)**5+d**5==c*(c**4-5*c**3*d+10*c*c*d*d-10*c*d**3+5*d**4))
for n in range(4,300):
    for j in range(2,11):
        if j*j<=n:
            m=(n+j-1)//j
            check('stage',m>=j and j*m>=n and 41**m*41**(n-m)==41**n)
# Matrix operations over Q with noncommuting X,z,M, and actual Cayley relation
I=(Q(1),Q(0),Q(0),Q(1))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def inv(a):
    x,y,z,w=a; det=x*w-y*z
    return tuple(v/det for v in (w,-y,-z,x))
noncomm=0
for v in product(range(-2,3),repeat=4):
    X=tuple(map(Q,v)); A=sub(I,X)
    if A[0]*A[3]==A[1]*A[2]:continue
    z=(Q(1),Q(2),Q(-1),Q(3)); M=(Q(0),Q(1),Q(-1),Q(0))
    U=mul(inv(A),mul(add(I,X),M))
    check('noncomm_cayley',mul(A,sub(z,U))==sub(sub(z,M),mul(X,add(z,M))))
    noncomm+=mul(X,M)!=mul(M,X)
check('noncomm_nontrivial',noncomm>0)
for l,r in product(range(-4,5),repeat=2):
    if l>r:continue
    for x in product(range(-4,5),repeat=3):
        check('halfopen_count',sum(l<t for t in x)-sum(r<t for t in x)==sum(l<t<=r for t in x))
for a in product(range(4),repeat=3):
    for b in product(range(4),repeat=3):
        match=sum(min(x,y) for x,y in zip(a,b))
        check('matching',sum(a)-match<=sum(abs(x-y) for x,y in zip(a,b)))
for T in (3,5,7,9):
    for q in range(1,24):
        g=[Q((i*i+q)%13,q) for i in range(T)]
        check('cyclic_sum',sum(sum(g[j]*g[(j-d)%T] for j in range(T)) for d in range(T))==sum(g)**2)
for k in range(2,10):
    for den in range(1,10):
        for a in range(1,10):
            p=Q(k)+Q(a,den); s=Q((k-1)*(p-1),p-k)
            for extra in (Q(0),Q(1,3),Q(2)):
                u=s+extra
                check('threshold',1+(k-1)*u/(u-1)<=p and u*(1-Q(k,p))+Q(k-1,p)>=k-1)
            check('cap',Q(k*(k-1),k)==k-1)
for g,b in product(range(18),repeat=2):
    check('mixed_tuple',(g+b)**3-g**3<=5*(b*g*g+b**3))
for N in (41,41**2,41**3,41**4,41**5,41**6):
    for h in range(1, min(N,350)):
        eta=Q(h,N); s=2
        while N*eta**s>1:s+=1
        a=N*eta**s;m=ceil(1/a)
        check('calibration',1<=a*m<=2)
        for j in range(1,8):
            for e in (-1,1):
                check('signed_echo',(e*eta)*(e**j*eta**j)==e**(j+1)*eta**(j+1))
# Pairwise independent centered class functions: exact four independent signs.
for b in product(range(-2,3),repeat=4):
    for v in (1,2,3):
        samples=[sum(x*y*w for x,y,w in zip(b,sg,(1,v,2,3))) for sg in product((-1,1),repeat=4)]
        var=Q(sum(x*x for x in samples),len(samples))-Q(sum(samples),len(samples))**2
        expected=sum(x*x*w*w for x,w in zip(b,(1,v,2,3)))
        check('variance',var==expected and ((var==0)==all(x==0 for x in b)))
# Hostile controls: wrong endpoint, missing sign, insufficient exponent and missing independence.
check('negative_cut',sum(0<t<=1 for t in (0,0,1))!=sum(0<=t<1 for t in (0,0,1)))
check('negative_sign',(-1)**(2+1)!=(-1)**2)
check('negative_exponent',1+Q(2)*Q(3,2)/Q(1,2)>4)
check('negative_covariance',sum((x-x)**2 for x in (-1,1))==0)
print('PASS',sum(counts.values()),'exact checks',dict(sorted(counts.items())))
