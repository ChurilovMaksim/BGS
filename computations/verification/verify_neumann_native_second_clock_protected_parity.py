"""Finite exact protected second-clock sector/parity guards, not quantum asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product
from collections import Counter

def L(q,p):return 3*q-4*p,-2*q+3*p
def F(Q_,q):return -(3*Q_*Q_-2*Q_*q+3*q*q)/8
C=Counter();P=Counter();M=Counter()
for i,j in product(range(4),range(8)):
    q,p=Q(i,4),Q(j,8);x,y=L(q,p);z,w=L(x,y);nq,np=z-q,w-p
    assert nq==4*i-3*j and np==-3*i+2*j
    c=(int(nq)%2,int(np)%2);assert c==(j%2,i%2);C[c]+=1
    if i%2==0:
        B=(F(x,q)+F(z,x)-np*q)%1
        a=lambda q:Q(9,10) if q%1==0 else Q(-11,10) if q%1==Q(1,2) else (_ for _ in ()).throw(ValueError())
        action=a(x)+a(z)
        (P if c==(0,0) else M)[B,action]+=1
assert C==Counter({(0,0):8,(1,0):8,(0,1):8,(1,1):8})
assert P==Counter({(Q(0),Q(9,5)):2,(Q(1,4),Q(9,5)):2,(Q(1,2),Q(-11,5)):2,(Q(3,4),Q(-11,5)):2})
assert M==Counter({(Q(13,16),Q(-1,5)):4,(Q(5,16),Q(-1,5)):4})
# Physical tiny amplitude margin, using pi>3, |t|<tau/6.
amp=Q(8*10**8,6*10**80)
assert 4*amp<Q(1,10**69) and amp**2<Q(1,10**138)
q=41;B=q*q*(q*q-1)//3
assert q-Q(B,50000)>20
assert Q(1,100000)-Q(2,10**69)>Q(9,1000000)
print('PASS: 32 exact bare sectors; colors and protected actions:',C, P, M)
print('PASS: retained physical amplitude and deterministic width margins.')
