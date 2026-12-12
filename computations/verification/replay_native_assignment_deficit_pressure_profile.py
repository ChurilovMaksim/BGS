"""Finite exact checks for Part V. Not a test of the analytic asymptotic."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from collections import Counter
from random import Random

def logupper(x):
    # log(x)=2 atanh((x-1)/(x+1)); positive terms, geometric remainder.
    assert x>=1
    z=(x-1)/(x+1)
    return 2*sum(z**(2*k+1)/(2*k+1) for k in range(64))+2*z**129/(129*(1-z*z))

def check_entropy():
    p=Q('.131')
    assert 64*(Q('202.002')-Q('199.13'))/Q('1411.2')<p
    assert p*logupper(8/p)+(1-p)*logupper(1/(1-p))<Q('.67')
    assert Q('24894')/125-2*Q('1.41422')/Q('3.14159')*(Q('1.763')/100+
            3*10**10*Q(1,10**80)/(Q(1,10**19)-Q(1,10**80)))>Q('199.13')

def cat(x,n):
    a,b=x
    return ((3*a+4*b)%n,(2*a+3*b)%n)

def cat_replay(N):
    dates=orbits=0
    freq=Counter()
    for n in range(1,N+1):
        rem={(i,j) for i in range(n) for j in range(n)}
        while rem:
            first=next(iter(rem))
            orb=[]
            x=first
            while x in rem:
                rem.remove(x)
                orb.append(x)
                x=cat(x,n)
            assert x==first
            L=len(orb)
            dates+=L
            orbits+=1
            es=[Q((7*a)%n,n)-Q(1,2) for a,b in orb]
            ks=[es[(j+1)%L]+es[j-1]-6*es[j] for j in range(L)]
            assert all(k.denominator==1 and abs(k)<=4 for k in ks)
            freq.update(ks)
            assert sum(k*k for k in ks)<=64*sum(e*e for e in es)
            # Recover e_0,e_1 by a periodic solution of the inhomogeneous recurrence.
            a,b,c,d,u,v=1,0,0,1,0,0
            for j in range(L):
                a,b,c,d,u,v=c,d,6*c-a,6*d-b,v,6*v-u+int(ks[(j+1)%L])
            det=(1-a)*(1-d)-b*c
            assert det
            e0,e1=Q((1-d)*u+b*v,det),Q(c*u+(1-a)*v,det)
            assert e0==es[0] and e1==es[1%L]
            for j,(A,B) in enumerate(orb):
                r0,r1,h=7*A//n,7*orb[(j+1)%L][0]//n,4*B//n
                q0=(es[j]+Q(1,2)+r0)/7
                q1=(es[(j+1)%L]+Q(1,2)+r1)/7
                p0=(h+((q1-3*q0)%1))/4
                assert (q0,p0)==(Q(A,n),Q(B,n))
    return orbits,dates,{int(k):freq[k] for k in sorted(freq)}

def tangent_replay():
    tests=0
    for a0 in range(8,21):
        # A purely algebraic rational family, not the physical pressure.
        chi0=Q(a0,10)
        P=Q(1)+chi0/2
        d=1+2*P/chi0
        for t in (Q(2),Q(3),Q(13,2)):
            q=(chi0*d/4-t*chi0)/P
            b=2*t-q
            assert b==d*(Q(1,2)-q) and q<0
            for a1 in range(1,10):
                chi=chi0+Q(a1,10)
                D=1+2*P/chi
                f=2*(t*chi+q*P)/chi
                assert f==q*D+b and f>D/2
                for j in range(1,10):
                    alpha=(1-Q(j,10))/d+Q(j,10)/D
                    beta=(alpha*d-1)/(d-D)
                    assert 0<beta<alpha and beta*D<1
                    sigma=Q(1,2)+beta*(f-D/2)
                    assert sigma==q+alpha*b==Q(1,2)+(alpha-1/d)*b>Q(1,2)
                    beta1=beta*Q(99,100)
                    sigma1=Q(1,2)+beta1*(f-D/2)
                    shell=1+beta1*f-beta1*D-(alpha-beta1)*d/2
                    assert shell<sigma1<sigma
                    tests+=1
    return tests

def max_partial(source,target,r):
    # Integer bipartite augmenting paths for arbitrary repeated dates.
    owner={}
    def augment(i,seen):
        for j,y in enumerate(target):
            if j in seen or abs(source[i]-y)>r:
                continue
            seen.add(j)
            if j not in owner or augment(owner[j],seen):
                owner[j]=i
                return True
        return False
    for i in range(len(source)):
        augment(i,set())
    return len(source)-len(owner)

def shield_replay(M):
    gen=Random(20261212)
    strict=0
    for _ in range(M):
        m=gen.randrange(10,55)
        a=[gen.randrange(300) for i in range(m)]
        b=[gen.randrange(300) for i in range(m)]
        r=gen.randrange(1,5)
        boxes=[(40*i+9,40*i+28) for i in range(7)]
        counts=lambda v:[sum(u<=x<=w for x in v) for u,w in boxes]
        X,Y=counts(a),counts(b)
        T=sum(abs(x-y) for x,y in zip(X,Y))
        border=sum(any(min(abs(x-u),abs(x-w))<=r for u,w in boxes) for x in a+b)
        J=max_partial(a,b,r)
        assert T<=2*J+border
        strict+=int(T>border)
    return strict

if __name__=="__main__":
    check_entropy()
    print("entropy margin and fixed-point approximation: pass")
    print("bare cat orbits, dates and integer residual counts:",cat_replay(40))
    print("rational slope and shell identities:",tangent_replay())
    print("shield bounds tested: 512; nontrivial:",shield_replay(512))
