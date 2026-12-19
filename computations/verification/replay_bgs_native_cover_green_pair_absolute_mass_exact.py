"""Finite exact cover/action deck parity checks without a spectral inference."""
from fractions import Fraction as F
from random import Random

def require(test):
    if not test:
        raise ArithmeticError("twisted coefficient coordinate replay")

def S(x,y):
    return (-3*x*x+2*x*y-3*y*y)/8

R=Random(885)
n=0
for m in range(3,14):
    for r in range(4):
        for _ in range(20):
            q=[F(R.randint(-24,24),17) for _ in range(m)]
            k=[R.randint(-3,3) for _ in range(m)]
            a=[0];b=[0]
            for j in range(m):
                a.append(3*a[-1]-4*b[-1])
                b.append(-2*a[-2]+3*b[-1]+k[(j+1)%m])
            require(all(x%4==0 for x in a))
            qend=q+[q[0]+r]
            Q=[x+y for x,y in zip(qend,a)]
            w=r+a[-1]; v=b[-1]
            lift=sum(S(Q[j+1],Q[j]) for j in range(m))-v*Q[0]
            raw=sum(S(qend[j+1],qend[j]) for j in range(m))-sum(x*y for x,y in zip(k,q))
            correction=(v-k[0])*r+F(v*a[-1],2)-sum(F(k[j%m]*a[j],2) for j in range(1,m+1))
            require(lift==raw+correction and correction.denominator==1)
            for N in (3,41,1681):
                require(F((1-N)*w*v,2).denominator==1)
            shifts=[(r+(pow(3,m,4)-1)*s)%4 for s in range(4)]
            require(len(set(shifts))==(1 if m%2==0 else 2))
            n+=1
print(f'exact lifted winding-action and half-phase controls: {n} paths')
