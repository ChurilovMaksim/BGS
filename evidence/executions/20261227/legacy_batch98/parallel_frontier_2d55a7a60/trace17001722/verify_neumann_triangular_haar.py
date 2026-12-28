#!/usr/bin/env python3
"""Independent finite counterexample and arithmetic replay of triangular corridor.
No claim of a numerical full Haar channel at giant N; operator/calculus arguments
are mathematical proofs. All specific decimal guards use rational arithmetic."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import math
import numpy as np

p=41
assert Q(34,p**3)+Q(51,10**8)<Q(5,10000)
assert Q(2,1)+Q(4,5)<3     # sqrt(41)-1>5
assert Q(1,100)*Q(2223,1000)**2<Q(5,100)
for n in (34,35,41,62,90,120,240):
    N=p**n
    K=math.isqrt(10**16*N)
    if K*K<10**16*N:K+=1
    assert (K-1)**2<10**16*N<=K*K and 2*K<5*p**(n-1)
    E4=Q(8*N,K*K)+Q(8*p*(1+16*n),5*K)
    assert E4<Q(1,1000)**4
    h=Q(5,10000); d=Q(2*p**22,N)
    obs=4-8*h-2*(1+Q(84,100))*(1+d)-Q(4,1000)
    assert obs>Q(30,100)
    assert Q(837803,10**6)+Q(10*p**10,K)<Q(84,100)
    for beta in (Q(1,10**12),Q(1,10**17),Q(1,10**40)):
        c=Q(1,100)/(1+34*K*beta**2)**2
        upper=c*(Q(2223,1000)+Q(336,10)*K*beta**2)**2
        assert upper<Q(5,100)<obs

# Complete classes: distinguish stationary *unit* roots from all roots.
# Some one-unit fixtures have numerous nonunit stationary roots of the
# quadratic: discarding this restriction would reintroduce a false log loss.
assert len([u for u in range(41**2) if u*u%(41**2)==0])==41
assert not any(u%41 and u*u%(41**2)==0 for u in range(41**2))

def finite_arc(p,s,mu,e):
    q=p**s; H=e*p**(s-1); k=(s+1)//2; t=s-k; pr=p**t
    lift=pow(mu,e*p**(k-1),q)
    al=(lift-1)//p**k%pr;gamma=pow(al,-1,pr)
    U=[1]
    for _ in range(H-1): U.append(mu*U[-1]%q)
    assert len(set(U))==H
    inv=[pow(u,-1,q) for u in U]
    S=np.exp(2j*np.pi*np.arange(q)/q)
    hf=np.arange(H)
    pure=["one unit","two units"]
    missing=0.; worst_class=0.; tri_res=0.; num=0
    for A,B in [(1,0),(0,1),(p,1),(1,p),(p**2,1),(1,p**2),(1,1),(1,-1),(4,-4),(2,3)]:
        if A%p==B%p==0:continue
        four=S[[(A*u+B*x)%q for u,x in zip(U,inv)]]
        twist=np.fft.ifft(four)
        rt=[0]*pr
        for u in range(pr):
            if u%p:rt[((B*pow(u,-1,pr)-A*u)*al)%pr]+=1
        if A%p==0 or B%p==0:
            assert max(rt)<=1
        else:
            for j in range(1,t+1):
                qj=p**j
                hits=[h for h in range(qj) if (gamma**2*h*h+4*A*B)%qj==0]
                assert len(hits)<=2 and all(h%p for h in hits)
        for h,z0 in enumerate(twist):
            assert abs(z0)<=p/e/pr*rt[h%pr]+1e-10
            if rt[h%pr]==0: missing=max(missing,abs(z0))
        for K in (11,math.isqrt(q)+1,H//3,H+7,2*H+3):
            lengths=np.zeros(H)
            for i in range(K):lengths[i%H]+=1/K
            kappa=np.fft.fft(lengths)
            W=abs(kappa)**2
            # Verify all constituent progression classes at each depth.
            for j in range(t+1):
                mod=p**j; cap=1+2*H/(K*mod)
                for a in range(mod):
                    v=np.sum(W[a::mod]); worst_class=max(worst_class,v/cap)
                    assert v<=cap+2e-8
            direct_weights=np.fft.ifft(kappa**2).real
            assert np.min(direct_weights)>-1e-12
            actual=np.dot(direct_weights,four)
            rec=np.dot(twist,kappa**2)
            tri_res=max(tri_res,abs(actual-rec))
            assert abs(actual-rec)<1e-10
            # Independent primitive-case bound, with exact prime-dependent
            # constant instead of the specialized p=41 simplification.
            cap=(2*p/e)*p**(-t)*(2*p**(t/2)+(2+4/(math.sqrt(p)-1))*H/K)
            assert abs(actual)<=cap+1e-9
            num+=1
    print("triangular-arithmetic",p,s,H,num,"max class ratio",worst_class,
          "empty-root DFT residual",missing,"Fourier reconstruction",tri_res)

for fixture in [(5,6,6,1),(5,7,6,1),(7,5,2,3),(41,3,119,5)]:
    finite_arc(*fixture)

# Taper constants, all m up to 1000, exact.
for J in range(4,1001):
    a=[min(j,J-j) for j in range(J+1)]
    da=[a[j]-(a[j-1] if j else 0) for j in range(J+1)]+[0]
    assert sum(x*x for x in da)*J*J<=64*sum(x*x for x in a)

# Square-integrated residual identity on dense nonnormal 2x2 examples. Sup
# power is not replaced by a spectral-radius assumption. Bounds follow from
# the *explicit* Jordan resolvent and binomial expansion.
rng=np.random.default_rng(4134102)
for r,b in [(.5,.8),(.9,.35),(.97,.51)]:
    U=np.array([[r,b],[0,r]],complex); I=np.eye(2); M=1+b/(1-r)**2
    eps=1/(1/(1-r)+b/(1-r)**2)
    x=rng.normal(size=2)+1j*rng.normal(size=2);x/=np.linalg.norm(x)
    for J in [4,7,19,32]:
        a=np.array([min(j,J-j) for j in range(J+1)],float)
        y=[np.linalg.matrix_power(U,j)@x for j in range(J+1)]
        rhs=sum((a[j]-(a[j-1] if j else 0))**2*np.vdot(y[j],y[j]).real for j in range(J+1))
        l2=0.
        for h in range(2*J+1):
            z=np.exp(-2j*np.pi*h/(2*J+1))
            F=sum(a[j]*z**j*y[j] for j in range(J+1))
            residual=(I-z*U)@F
            assert np.linalg.norm(residual)+1e-11>=eps*np.linalg.norm(F)
            l2+=np.vdot(residual,residual).real/(2*J+1)
        assert abs(l2-rhs)<1e-8*max(1,rhs)
        assert np.linalg.norm(np.linalg.matrix_power(U,J),ord=2)<8*M*M/(J*eps)
print("Exact taper and nonnormal Fourier residual replays passed.")

