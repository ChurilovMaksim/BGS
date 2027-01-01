"""Finite exact arithmetic group and signature accounting controls.
No finite claim to reproduce the actual nonlinear quantum beta phases.
"""
import json, math, random, cmath
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

L=Matrix([[3,-4],[-2,3]])
lam=3+2*math.sqrt(2)
group_cases=track_cases=0
max_count_ratio=0.
for m in range(2,8):
    A=L**m-Matrix.eye(2)
    det=int(A.det()); D=abs(det)
    adj=A.adjugate()
    ad=[int(z)*(1 if det>0 else -1) for z in adj]
    H=hermite_normal_form(A)
    h1,h2=int(H[0,0]),int(H[1,1])
    points={((ad[0]*i+ad[1]*j)%D,(ad[2]*i+ad[3]*j)%D)
            for i in range(h1) for j in range(h2)}
    assert len(points)==D==h1*h2
    balanced=A.inv()*L**(m//2)
    assert abs(balanced.det())==1/D or abs(balanced.det())*D==1
    group_cases+=1
    def centered(a): return (a+D//2)%D-D//2
    def count(r):
        total=0
        for p,q in points:
            x,y=centered(p),centered(q)
            ok=True
            for _ in range(r):
                u,v=3*x-4*y,-2*x+3*y
                if u!=centered(u) or v!=centered(v):
                    ok=False; break
                x,y=u,v
            total+=ok
        return total
    for r in range(1,m//2+1):
        c=count(r)
        ratio=c/(D*lam**(-r))
        # For this bounded range, a generous absolute constant
        # validates the strip count numerically, not its asymptotics.
        assert ratio<10
        max_count_ratio=max(max_count_ratio,ratio)
        track_cases+=1

rng=random.Random(74192)
sig_cases=conditional_cases=0
max_signed_error=0.
for _ in range(480):
    n=rng.randrange(15,100); J=rng.choice([6,9,16,31])
    K=rng.choice([1,2,4,8]); B=J*K
    raw=[rng.randrange(1,1000) for i in range(n)]
    Z=sum(raw)
    w=[x/Z for x in raw]
    theta=[rng.random() for i in range(n)]
    sig=[(min(J-1,int(t*J)),rng.randrange(K)) for t in theta]
    # arbitrary symmetry preserving eligibility graph with loops
    bad={(i,i) for i in range(n)}
    for i in range(n):
        for j in range(i+1,n):
            if rng.random()<.03: bad.add((i,j)); bad.add((j,i))
    masses={}
    for s,p in zip(sig,w): masses[s]=masses.get(s,0)+p
    A=sum(p*p for p in masses.values())
    assert A>=1/B-1e-14
    shared=sum(w[i]*w[j] for i,j in bad)
    chosen=[(i,j) for i in range(n) for j in range(n)
            if sig[i]==sig[j] and (i,j) not in bad]
    absC=sum(w[i]*w[j] for i,j in chosen)
    assert absC>=A-shared-1e-14
    phase=lambda i,j: cmath.exp(2j*math.pi*(theta[j]-theta[i]))
    Sc=sum(w[i]*w[j]*phase(i,j) for i,j in chosen)
    assert abs(Sc.imag)<1e-14
    assert Sc.real>=math.cos(2*math.pi/J)*absC-1e-14
    target=sum(w[i]*cmath.exp(2j*math.pi*theta[i]) for i in range(n))
    SS=sum(w[i]*w[j]*phase(i,j) for i,j in bad)
    rest=sum(w[i]*w[j]*phase(i,j) for i in range(n) for j in range(n)
             if sig[i]!=sig[j] and (i,j) not in bad)
    err=abs(Sc+SS+rest-abs(target)**2)
    assert err<1e-13
    max_signed_error=max(max_signed_error,err)
    eps=.2
    small=sum(w[i] for i in range(n) if masses[sig[i]]<eps/B)
    assert small<=eps+1e-14
    for i in range(n):
        if masses[sig[i]]>=eps/B:
            local=sum(w[j] for j in range(n) if sig[j]==sig[i] and (i,j) not in bad)
            bmass=sum(w[j] for j in range(n) if (i,j) in bad)
            assert local>=masses[sig[i]]-bmass-1e-14
            conditional_cases+=1
    sig_cases+=1
print(json.dumps(dict(status='PASS',group_cases=group_cases,track_cases=track_cases,
    max_count_ratio=max_count_ratio,signature_cases=sig_cases,conditional_cases=conditional_cases,
    max_signed_identity_error=max_signed_error),sort_keys=True))
