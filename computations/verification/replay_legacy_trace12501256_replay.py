if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
# exact quadratic field Q(sqrt2)
class Q:
    def __init__(self,a=0,b=0): self.a,self.b=F(a),F(b)
    def __add__(self,o):
        if not isinstance(o,Q): o=Q(o)
        return Q(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self): return Q(-self.a,-self.b)
    def __sub__(self,o): return self+-o
    def __mul__(self,o):
        if not isinstance(o,Q): o=Q(o)
        return Q(self.a*o.a+2*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def __eq__(self,o):
        if not isinstance(o,Q): o=Q(o)
        return (self.a,self.b)==(o.a,o.b)
    def sign(self):
        a,b=self.a,self.b
        if a>=0 and b>=0: return int(bool(a or b))
        if a<=0 and b<=0: return -int(bool(a or b))
        v=a*a-2*b*b
        return (1 if v>0 else -1)*(1 if a>0 else -1)
    def __abs__(self): return self if self.sign()>=0 else -self
    def __repr__(self): return f'{self.a}+({self.b})sqrt2'
def om(x,y):return x[0]*y[1]-x[1]*y[0]
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def S(x):return (3*x[0]+4*x[1],2*x[0]+3*x[1])
def ah(n):
    q,p=n
    return (Q(-F(q,2),F(p,2)),Q(-F(p,2),F(q,4)))
def phase(n):return (om(ah(n),n)-n[0]*n[1])*F(1,2)
v=list(product(range(-4,5),repeat=2))
c=0
for n in v:
    assert (phase(S(n))-phase(n)).b==0 and (phase(S(n))-phase(n)).a.denominator==1
    for k in v:
        assert phase(add(n,k))-phase(n)-phase(k)-om(ah(n),k)==-k[0]*n[1]
        c+=1
print('exact full-lattice parity cocycles',c)
c=0
for q,p in product(range(-70,71),repeat=2):
    if (q,p)==(0,0): continue
    u,s=Q(F(q,2),F(p,4)),Q(F(q,2),-F(p,4))
    E=Q(2,2)*abs(u)+Q(-2,2)*abs(s)
    assert (E-Q(0,1)).sign()>=0
    assert (E-Q(-2,2)*(abs(u)+abs(s))).sign()>=0
    c+=1
assert Q(2,2)*abs(Q(F(1,2),-F(1,4)))+Q(-2,2)*abs(Q(F(1,2),F(1,4)))==Q(0,1)
print('exact weighted integer lattice bounds',c)
# periodic seam, inverse matrix real rational; B=S^T
def matmul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
I=((1,0),(0,1)); B=((3,2),(4,3)); Bi=((3,-2),(-4,3))
def powm(B,m):
    A=I
    for _ in range(m): A=matmul(A,B)
    return A
def inv(A):
    a,b=A[0];c,d=A[1];det=a*d-b*c
    return ((F(d,det),F(-b,det)),(F(-c,det),F(a,det)))
c=0
for m in range(1,19):
    P=powm(B,m); D=tuple(tuple(P[i][j]-I[i][j] for j in range(2)) for i in range(2))
    Dinv=inv(D)
    for l in v:
        u=mv(Dinv,tuple(-x for x in l))
        for r in [m//2,(m+1)//2]:
            assert mv(powm(B,r),u)==mv(powm(Bi,m-r),tuple(a-b for a,b in zip(u,l)))
            c+=1
print('exact centered seam identities',c)
# macro bins of half-circle widening and unit-Fourier annulling cross terms
for k in range(1,5):
    p=41; C=p**k; d=(C-1)//2
    for j in [0,1,C//2,C-1]:
        bins=[(j+a)%C for a in (-1,0,1,d,d+1)]
        assert len({b%41 for b in bins})==5
        for b,c in product(bins,repeat=2):
            if b!=c:
                for s in range(k): assert (b-c)%p**(k-s)!=0
assert F(200)*3*41**40<F(1,2)*10**80
# anti-Wick scaling errors vs target; Taylor residual powers positive
assert -F(2)+F(6,16)<-F(1,16)
assert -F(1,2)+F(4,16)<-F(1,16)
print('five strobe bins, prefix orthogonality, strict finite-range and Egorov powers PASS')
# Fejer exact finite grid character averaging via quotient lattice residues
from math import gcd
counts=0
for m in range(1,5):
    P=powm(B,m); D=tuple(tuple(P[i][j]-I[i][j] for j in range(2)) for i in range(2))
    Dt=tuple(zip(*D)); J=inv(Dt)
    det=abs(D[0][0]*D[1][1]-D[0][1]*D[1][0])
    # enumerate finite Fix(B^m) from inverse lattice generators
    H=inv(D)
    gens=[tuple(int(det*H[i][j])%det for i in range(2)) for j in range(2)]
    G={(0,0)}
    todo=[(0,0)]
    while todo:
        x=todo.pop()
        for g in gens:
            y=tuple((a+b)%det for a,b in zip(x,g))
            if y not in G: G.add(y);todo.append(y)
    assert len(G)==det
    # finite dual quotient group character trivial iff D^(-T)r integral
    for r in product(range(-7,8),repeat=2):
        denom=1
        for x in mv(J,r): denom=denom*x.denominator//gcd(denom,x.denominator)
        assert det%denom==0
        h={}
        for x in G:
            t=sum(a*b for a,b in zip(x,r))%det
            h[t]=h.get(t,0)+1
        assert len(h)==denom and all(z==det//denom for z in h.values())
        assert set(h)==set(range(0,det,det//denom))
        counts+=1
print('exact quotient character denominator tests',counts)
