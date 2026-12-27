if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from collections import Counter
def mm(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in zip(*B)) for a in A)
I=((1,0),(0,1)); C=((3,2),(4,3))
P=I
for _ in range(5):P=mm(P,C)
assert P==((3363,2378),(4756,3363))
B=tuple(tuple((P[i][j]-I[i][j])//41 for j in range(2)) for i in range(2))
assert (B[0][0]*B[1][1]-B[1][0]*B[0][1])%41!=0
assert pow(119,5,1681)==83
def mv(C,v,N):return tuple(sum(a*b for a,b in zip(row,v))%N for row in C)
def val(x):
    if x==0:return 100
    v=0
    while x%41==0:v+=1;x//=41
    return v
cnt=0
for n in (1,2):
    N=41**n
    for v in product(range(-3,4),repeat=2):
        if v==(0,0):continue
        w=tuple(x%N for x in v); z=mv(C,w,N); t=1
        while z!=w:
            z=mv(C,z,N);t+=1
            assert t<=5*N//41
        assert t==5*41**(n-min(map(val,v))-1)
        q=lambda x:x[1]**2-2*x[0]**2
        assert (q(mv(C,w,N))-q(w))%N==0
        cnt+=1
for n in range(1,5):
    T=5*41**(n-1); m=Counter({0:1})
    for s in range(1,n+1):
        L=5*41**(s-1)
        for j in range(L):m[j*T//L]+=8
    assert sum(m.values())==41**n
    assert sum(x*x for x in m.values())<=100*41**n
    if n<=2:
        for k in range(T):
            assert sum(v*m[(i-k)%T] for i,v in m.items())<=sum(v*v for v in m.values())
print("Pell matrix identity, 41-adic cycle counts, multiplicities and adjoint convolution:",cnt)
# exact rational telescopes for boundary first-return energy via real orthogonal plane blocks
for a in [F(0),F(3,5),F(5,13),F(15,17),F(1)]:
    c2=1-a*a
    for m in range(20):
        assert sum(a**(2*j)*c2 for j in range(m+1))==1-a**(2*(m+1))
# positive triangular Fejer coefficient convolution
for H in range(1,100):
    coeff=Counter(i-j for i in range(H) for j in range(H))
    assert all(F(coeff[k],H*H)==F(H-abs(k),H*H) for k in range(1-H,H))
    assert sum(coeff.values())==H*H
# quantitative exponent conditions
for C0 in range(1,101):
    g=F(1,8*(C0+1));d=g/(2*(C0+1))
    assert g-C0*d>=g/2 and 1-C0*(2*g+d)>=F(1,2)
# polynomial dates d=N^1/5, L=N^2/3
assert F(2,5)<1 and F(1,5)+F(2,3)<1 and F(1,5)*F(5,2)==F(1,2)
assert F(1,5)*F(1,36)/2==F(1,360)
assert F(3,2)*F(1,540)==F(1,360)
print("100 exact cyclic telescopes; 99 Fejer coefficient supports; exponent arithmetic PASS")
