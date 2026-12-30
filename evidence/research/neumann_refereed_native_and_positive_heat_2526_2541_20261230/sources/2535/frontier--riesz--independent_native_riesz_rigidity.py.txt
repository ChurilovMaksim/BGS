"""Independent exact endpoint + all-harmonic finite-matrix controls. No author code."""
from fractions import Fraction as F
from collections import Counter
import json, math
import numpy as np
from scipy.linalg import expm
counts=Counter()
def ok(k,v):
    if not v: raise RuntimeError(k)
    counts[k]+=1
def order(l,p,n):
    x=1; xs=[]
    while True:
        xs.append(x);x=x*l%p**n
        if x==1:return xs
def val(x,p,k):
    n=0
    while n<k and x%p==0:x//=p;n+=1
    return n
for p,n,l in [(41,1,10),(41,2,10),(11,1,3),(11,2,3),(11,3,3),(31,1,2),(31,2,2)]:
    N=p**n; T=5*p**(n-1)
    if len(order(l,p,n))!=T:
        l=next(m for m in range(2,N) if math.gcd(m,N)==1 and len(order(m,p,n))==T and len(order(m,p,1))==5)
    xs=order(l,p,n); ys=[pow(x,-1,N) for x in xs]
    fs=Counter(((x+u)%N,(y+v)%N) for x,y in zip(xs,ys) for u,v in zip(xs,ys))
    ok('full_energy',sum(v*v for v in fs.values())<=2*(1+(p-1)*int(n/2)/5)*T*T)
    for i,x in enumerate(xs):
        for j,u in enumerate(xs):
            f=fs[((x+u)%N,(ys[i]+ys[j])%N)]
            ok('root_fiber',f<=2*p**min(val(x-u,p,n),n//2))
    for j in range(1,n//2+1):
        cs=Counter(x%p**j for x in xs)
        ok('exact_valuation_layer',sum(k*k for k in cs.values())*5*p**(j-1)==T*T)
for n in range(1,28):
    N=41**n;T=5*N//41
    kap=F(1255,100);a=F(1151,1000); tau=F(1,10**80)
    ok('quartic_bound',kap**4>a**4*F(41,5)**2*(2+16*(n//2)))
    ok('log_T_bound',sum(F(98**k,math.factorial(k)) for k in range(170))>F(T,2))
    v=F(16,100000) if n==27 else F(241,10**9)
    ok('power_bound',tau**4*N**7<v**4)
    for b,x,lim in [(1,F(1,250) if n==27 else F(1,250000),F(52,100) if n==27 else F(76,100)),(2,F(1,6),F(4861,100000) if n==27 else F(74,10**6))]:
        l=1/x+2*F(5,41)/(4-x*F(5,41))*99
        d=b*kap*v*l+(b*a*tau)**2*N**3/(2*x)
        ok('endpoint_disjoint_radii',d<lim<1 and x<=1)
        if b==2:
            mass=F(8901,1000) if n==27 else F(918,100)
            ok('arc_cap',mass*(1+x*l*d/(1-d))<(F(985,100) if n==27 else F(92,10)))
rng=np.random.default_rng(20261230)
for T,dim in [(3,5),(5,8),(5,9),(7,10)]:
    groups=np.arange(dim)%T; zs=np.exp(2j*np.pi*groups/T); M=np.diag(zs)
    A=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim));A=(A+A.conj().T)/2;A/=np.linalg.norm(A,2)
    harm=[sum(np.exp(-2j*np.pi*q*h/T)*np.diag(zs**h)@A@np.diag(zs**(-h)) for h in range(T))/T for q in range(T)]
    kap=max(np.linalg.norm(H,2) for H in harm)
    for i in range(T):
        for j in range(T):
            sl=np.ix_(groups==i,groups==j)
            ok('coupled_harmonic_matrix_blocks',np.linalg.norm(A[sl]-harm[(i-j)%T][sl])<1e-12)
    G=np.kron(A,np.eye(dim))-np.kron(np.eye(dim),A.conj())
    spec=(zs[:,None]*zs.conj()[None,:]).ravel()
    phase=((groups[:,None]-groups[None,:])%T).ravel()
    # PSD generically noncommuting and complex; directly compare exact eigenprojectors.
    V=rng.normal(size=(dim*dim,4))+1j*rng.normal(size=(dim*dim,4)); B=V@V.conj().T
    Dmax=max(np.trace(B[np.ix_(phase==j,phase==j)]).real for j in range(T));h=.024
    for s in [.00031,.00113]:
        U=expm(1j*s*A)@M
        Q=np.kron(U,U.conj());Q0=np.diag(spec)
        # Diagonalize one unitary without any charge diagonalization gauge.
        lam,vec=np.linalg.eig(U); vec/=np.linalg.norm(vec,axis=0)
        pairs=(lam[:,None]*lam.conj()[None,:]).ravel()
        ev=np.kron(vec,vec.conj())
        for j in range(T):
            zeta=np.exp(2j*np.pi*j/T); mask=abs(pairs-zeta)<h
            ok('charge_rank',mask.sum()==np.sum(phase==j))
            true=np.linalg.norm(ev[:,mask].conj().T@V,'fro')**2
            bare=np.linalg.norm(V[phase==j,:],'fro')**2
            dmax=0.
            for ang in [0,.83,2.4,4.87]:
                z=zeta+h*np.exp(1j*ang);d=abs(z-spec); t=1/np.sqrt(d)
                L=sum(1/abs(z-np.exp(2j*np.pi*q/T)) for q in range(T))
                delta=2*kap*s*L+2*s*s/h
                actual=np.linalg.norm((Q-Q0)*t[:,None]*t[None,:],2)
                ok('two_shore_sandwich',actual<=delta<1)
                ok('spectator_no_dimension',np.linalg.norm(G*t[:,None]*t[None,:],2)<=2*kap*L+1e-8)
                dmax=max(dmax,h*L*delta/(1-delta))
            # Uniform over contour using formula 5 with r=h*T; no artificial denominator N.
            L=1/h+2*T/(4-h*T)*(1+math.log(T/2))
            delta=2*kap*s*L+2*s*s/h
            ok('noncommuting_B_projector',abs(true-bare)<=Dmax*h*L*delta/(1-delta))
print(json.dumps(dict(sorted(counts.items())),indent=2))
