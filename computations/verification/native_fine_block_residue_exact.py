"""Finite exact bookkeeping for fine-block charge and residue derivatives.

Gaussian-rational examples test ordered tuple labels, common twist derivative
identities, and the canonical ramp normalization. They are not a physical
simulation or a numerical test of any asymptotic spectral assertion.
"""
from fractions import Fraction as Q
from itertools import product

Z=(Q(0),Q(0)); O=(Q(1),Q(0)); I=(Q(0),Q(1))
def ck(test,tag):
    if not test: raise ArithmeticError(tag)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def conj(a):return (a[0],-a[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sc(a,t):return (a[0]*t,a[1]*t)
def norm(a):return a[0]*a[0]+a[1]*a[1]
def su(xs):
    a=Z
    for b in xs:a=add(a,b)
    return a
def powz(a,k):
    if k<0:a=conj(a);k=-k
    out=O
    while k:
        if k&1:out=mul(out,a)
        a=mul(a,a);k//=2
    return out
def madd(A,B):return tuple(add(a,b) for a,b in zip(A,B))
def mscale(A,t):return tuple(sc(a,t) for a in A)
def mprod(A,B,d):
    return tuple(su(mul(A[i*d+k],B[k*d+j]) for k in range(d)) for i in range(d) for j in range(d))
def meye(d):return tuple(O if i==j else Z for i in range(d) for j in range(d))
def mpow(A,k,d):
    out=meye(d)
    for _ in range(k):out=mprod(out,A,d)
    return out
def msum(As,d):
    out=(Z,)*(d*d)
    for A in As:out=madd(out,A)
    return out
def tensor(A,B):
    return tuple(mul(A[i*2+j],B[k*2+l]) for i in range(2) for k in range(2) for j in range(2) for l in range(2))
W=((sc(O,Q(3,5)),Z,Z,sc(O,Q(3,5))),
   (Z,sc(I,Q(4,5)),sc(I,Q(4,5)),Z))
p=(Q(9,25),Q(16,25))
U=msum(W,2); B=msum((mscale(W[i],p[i]) for i in range(2)),2)
C=msum((tensor(w,tuple(conj(z) for z in w)) for w in W),4)
K=msum((tensor(w,w) for w in W),4)
for b in range(1,7):
    blocks=[]
    for a in product(range(2),repeat=b):
        A=meye(2);prob=Q(1)
        for i in a:A=mprod(A,W[i],2);prob*=p[i]
        blocks.append((a,A,prob))
    ck(len(blocks)==2**b,'distinct ordered labels')
    ck(sum(prob for _,_,prob in blocks)==1,'probability mass')
    ck(sum(prob*prob for _,_,prob in blocks)==sum(x*x for x in p)**b,'purity')
    ck(msum((A for _,A,_ in blocks),2)==mpow(U,b,2),'unmarked power')
    ck(msum((mscale(A,prob) for _,A,prob in blocks),2)==mpow(B,b,2),'charge power')
    ck(msum((tensor(A,tuple(conj(z) for z in A)) for _,A,_ in blocks),4)==mpow(C,b,4),'matched power')
    ck(msum((tensor(A,A) for _,A,_ in blocks),4)==mpow(K,b,4),'same-shore power')
print('PASS: exact tuple charge, probability and both tensor powers, b=1..6')

# Unit-modulus Gaussian fractions, including a negative real eigenvalue.
u=((Q(3,5),Q(4,5)),(Q(5,13),Q(12,13)),(Q(-1),Q(0)))
ck(all(norm(a)==1 for a in u),'unit eigenvalues')
def trace(m,weights=None):
    if weights is None:weights=(Q(1),)*len(u)
    return sc(su(sc(powz(a,m),w) for a,w in zip(u,weights)),Q(1,len(u)))
count=0
for b in (2,3,7,40):
    for r in (1,2,3):
        m=b*r;base=trace(m)
        for j in range(1,b):
            hs=tuple(tuple(powz(a,j)[l] for a in u) for l in (0,1))
            halfD=0
            for h in hs:
                first=trace(m,h); second=trace(m,tuple(t*t for t in h))
                halfD+=norm(first)-mul(conj(base),second)[0]
            target=(norm(trace(m+j))+norm(trace(m-j)))/2-norm(base)
            ck(halfD==target,'commuting residue derivative identity')
            count+=1
print('PASS: exact symmetric residue derivative',count)
# w(t)=16(1-4|t-3/2|)^2. Write y=t-3/2, by symmetry integral t*w=3/2*2*16* integral_0^{1/4}(1-4y)^2dy.
a=Q(1,4)
ck(Q(3,2)*32*(a-4*a*a+Q(16,3)*a**3)==4,'canonical ramp integral')
for b in (2,3,40):
    ck(b*Q(4,b*b)==Q(4,b),'grouped rotation normalization')
print('PASS: exact grouped rotation normalization')
