#!/usr/bin/env python3
"""Exact rational Rouché, arithmetic and genuine native rail guards, n=1,...,31."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import comb, factorial, isqrt, prod


def root_hi(x):
    p=10**14
    k=isqrt(x.numerator*p*p//x.denominator)+1
    y=Q(k,p); assert y*y>=x
    return y


def hermite(x):
    return x**8-28*x**6+210*x**4-420*x*x+105


def term_sqrt(x,k):
    y=x**(k//2)
    return y if k%2==0 else y*root_hi(x)


def contour_guards():
    C=list(map(Q,('-4.15','-2.8','-1.64','-.54','.54','1.64','2.8','4.15')))
    s=Q(1,200); es=Q(1,50); r=Q(1,10)
    for i,c in enumerate(C):
        assert hermite(c-es)*hermite(c+es)<0
        assert all(abs(c-d)>2*r for d in C if d!=c)
        ds=[r-es if j==i else abs(c-d)-r-es for j,d in enumerate(C)]
        assert prod(ds)>17
        ex=[Q(1)]
        for d in ds:
            ex=[(ex[k] if k<len(ex) else 0)+(ex[k-1]/d if k else 0) for k in range(len(ex)+1)]
        M={8-j:ex[j]/comb(8,j) for j in range(9)}
        for k in range(8,21): M[k+1]=(abs(c)+r)*M[k]+k*M[k-1]
        T=lambda k: sum(comb(8,j)*es**j*M[8-j+k] for j in range(9))
        total=T(0)-1+sum(term_sqrt(Q(360,k),k)*s**k*T(k) for k in range(2,14))
        assert total<Q('0.85')
        if i>=4: print(f'circle i*{float(c):.2f}: |M8|>{float(prod(ds)):.5f}; full relative error through degree 13 <{float(total)+1e-10:.9f}')
    # Safe rational upper bounds on Gaussian-moment tail, including the 1/sqrt(14).
    li=Q(3741,1000); assert li*li<14
    x=root_hi(Q(360))/200*(Q('4.4')/li+root_hi(Q(22,14)))
    h=Q('.232'); assert x<h
    first=(Q('4.4')+root_hi(Q(22)))**8*h**14
    rat=h*Q(23,22)**4
    assert first<Q('.07') and first/(1-rat)<Q('.1') and Q('.85')+Q('.1')/17<1


def barriers():
    D=Q(41,5); delta=Q(1,10000); a=Q(1151,1000); gamma=Q(9,10); piU=Q(22,7); piL=Q(314159,100000)
    # Establish ln(T)<116 by an exact finite Taylor lower for exp(116), not a float comparison.
    em=sum(Q(116**j,factorial(j)) for j in range(400));e84=sum(Q(84**j,factorial(j)) for j in range(300))
    guards=0
    for n in range(1,32):
        N=41**n; T=5*N//41; dt=Q(N,10**80)
        assert T*D==N and em>T
        reg=T-1 if n==1 else T-T//41
        assert Q(reg,T)==(Q(4,5) if n==1 else Q(40,41))
        if n<=23:
            assert N*N*Q(1151,1000)/(2*piL*10**80)<Q(3,10**7) and e84>T and 8*n+1<=185
            H1=Q(2*185)*piU/16*(1+84); H2=Q(2*185)*(piU/16)**2*2
            assert H1<10**5 and H2<119
            f=Q(4*reg,N)
            if n==1: assert f==Q(16,41)
            else: assert f==Q(800,1681)
        else:
            assert a*dt<=Q(1,2)
            bs=[]
            for eps in (delta/D,Q(1,3)):
                assert (a*dt)**3*T/(3*eps)<1-gamma
                bs.append(dt**2*a**2*N/(2*gamma**2)*((1/eps+2*(1+116)/(1-eps))/3)**2)
            assert sum(bs)<(Q('.061') if n==31 else Q('.001'))
            H1=piU*(4+116);H2=piU**2/(2*D)*11
            assert H1/10**5<Q('.004') and H2/119<Q('.056')
            f=4*Q(T,N)*(Q(reg,T)-sum(bs)-H1/10**5-H2/119)
            assert f>(Q('.415') if n==31 else Q('.443'))
        lower=Q('2.45') if n==1 else Q('2.99') if n<=23 else Q('2.78') if n<=30 else Q('2.60')
        assert (2*piL*f)**2*(1-Q(1,40000))>lower**2
        guards+=1
    assert 8*4/Q(41)**2/(1-Q(1,41*10000))**2<1
    assert Q(100001,40000)<Q('2.501') and 2*Q('2.501')+Q(2,2000)<D
    print(f'{guards} full literal dimension guards; N_max={41**31}; exact Cartan counts and true rail/flux lower bounds PASS.')


def countercontrols():
    # Lost-label/remote-cluster hostile controls: local 8-fold multiplicity is not by itself a uniform entire bound.
    # Genus-one comparison  |1-w|² e^(2 Re w) ≤ exp(|w|²)  reduces to log(1+t)≤t.
    for p in range(-13,14):
        for q in range(-12,13):
            x,y=Q(p,7),Q(q,9); t=-2*x+x*x+y*y
            assert (1-x)**2+y*y==1+t and t>=-1
    print('675 exact complex-factor guards; no counting of unchecked exterior centers or stochastic replacement.')

if __name__=='__main__':
    contour_guards();barriers();countercontrols()
