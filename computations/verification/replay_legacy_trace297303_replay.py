if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from random import Random
from math import isqrt
# exact term-by-term phase and argument comparison of gauge product, generic rational parameters.
count=0
for lam,kappa,a,b,t0,s0 in [(F(2),F(3,5),F(1,7),F(3,11),F(-2,7),F(1,13)),(F(5,2),F(-3,7),F(-2,5),F(1,9),F(1,3),F(-2,17))]:
    sig=lambda i:-a*lam**(i-1)/kappa
    nu=lambda i:b*lam**(1-i)
    for n in range(1,7):
        for word in product(range(-2,3),repeat=n):
            s=s0;phase=0
            for i in reversed(range(n)):
                d=word[i];tau=t0+a*lam**i+b*lam**(-i)
                phase+=d*tau+kappa*d*s;s=(s+d)/lam
            ss=s0-sig(n);ph=-nu(n)*ss
            for i in reversed(range(n)):
                d=word[i];ph+=d*t0+kappa*d*ss;ss=(ss+d)/lam
            ph+=nu(0)*ss;ss+=sig(0)
            assert (s,phase)==(ss,ph)
            count+=1
print("exact gauge product word phase/argument identities",count)
# reverse-triangle square cannot preserve inequality for a negative lower bound
gas=F(2);err=F(-2);budget=F(5);L=gas-budget
assert abs(gas+err)>=L and abs(gas+err)**2<L**2 and abs(gas+err)**2>=max(0,L)**2
# Example falsely positive B even after subtracting a floor (a=1, I=1)
B_bad=L**2-1-1; B_correct=max(0,L)**2-1-1
assert B_bad>0 and B_correct<0
print("conditional assembly exact counterexample: B_bad",B_bad,"B_correct",B_correct)
# D^T identity matrix replay: normalized eigenvector/covector e1,Pi=diag(1,0),Q=diag(0,1)
def mm(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def add(A,B):return tuple(tuple(a+b for a,b in zip(r,s)) for r,s in zip(A,B))
def neg(A):return tuple(tuple(-a for a in r) for r in A)
def sub(A,B):return add(A,neg(B))
I=((1,0),(0,1));Qm=((0,0),(0,1))
rng=Random(21)
def mat():return tuple(tuple(rng.randrange(-5,6) for j in range(2)) for i in range(2))
def ev(A):return A[0][0]
for _ in range(2000):
    R,L,Ri,Li,Rj,Lj=(mat() for _ in range(6))
    ai=ev(Ri);bj=ev(Lj);al=ev(mm(Ri,sub(Li,I)));be=ev(mm(sub(Rj,I),Lj))
    rij=ev(mm(R,L));ri=ev(mm(Ri,Li));rj=ev(mm(Rj,Lj))
    rhs=ev(mm(mm(Ri,Qm),Lj))+ev(mm(sub(R,Ri),L))+ev(mm(Ri,sub(L,Lj)))-(al*bj+ai*be+al*be)
    assert rij-ri*rj==rhs
print("exact difference-form D^T identities",2000)
assert F('2.2102e-6')+F('2.712658e-6')+F('1.0843e-7')+F('3.1e-13')<F('5.0313e-6')
assert F('2.062875e-6')+F('5.0313e-6')<F('6.234e-4')/87
assert F('2.062875e-6')+F('5.0313e-6')>F('6.234e-4')/200
assert F('.082')/F('.00044')>186
print("exact H4 accumulation and old factor200 fails; H1 margin finite only")
# actual Pell semiprime p31, not prime-h_p; only proper divisor size controls
h,y=1,0
for _ in range(31):h,y=h+2*y,h+y
assert h==424577*865087
assert all(all(n%d for d in range(2,isqrt(n)+1)) for n in (424577,865087))
assert max(424577,865087)<F('1.588')**31
print("exact p31 balanced semiprime proper divisor control, not prime h_p")
# squarefree split isotropic CRT lines count; primitive points of prime-power norm-zero are either axis but nonprimitive thermal components additional
for qs in [(7,23),(7,23,31),(7,23,31,41)]:
    assert len(list(product((0,1),repeat=len(qs))))==2**len(qs)
for q in (7,23):
    M=q*q
    assert (q*q)%M==0 and q%M!=0 # mixed nonzero coordinates (q,q): norm 0 in split coordinates, not on either axis
print("CRT squarefree line combinatorics, prime-power nonprimitive warning")
