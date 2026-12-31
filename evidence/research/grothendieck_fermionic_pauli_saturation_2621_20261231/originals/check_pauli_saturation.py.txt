import itertools
import numpy as np

rng = np.random.default_rng(312016)

def unitary(d):
    a = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(a)[0]

def basis(d,n):
    return list(itertools.combinations(range(d),n))

def compound(a,n):
    bs=basis(len(a),n)
    return np.array([[np.linalg.det(a[np.ix_(i,j)]) for j in bs] for i in bs])

def gamma(rho,d,n):
    if not n: return np.zeros((d,d))
    bs=basis(d,n); lo={s:k for k,s in enumerate(basis(d,n-1))}
    c=np.zeros((d,len(lo),len(bs)),complex)
    for k,s in enumerate(bs):
        for j,i in enumerate(s): c[i,lo[s[:j]+s[j+1:]],k]=(-1)**j
    return np.array([[np.trace(rho@c[j].conj().T@c[i]) for j in range(d)] for i in range(d)])

def real(x):
    assert abs(x.imag) < 1e-8, x
    return x.real

def lap(rho,K,n): return real(np.trace(rho@compound(np.eye(len(K))-K,n)))

count=0; min_external=1.; min_hole=1.; min_full=1.; min_derivative=1.; tested_nondiag=0
for d in range(2,8):
  for n in range(d+1):
    for rank in range(d+1):
      for rep in range(3):
        z=unitary(d); P=z[:,:rank]@z[:,:rank].conj().T; Q=np.eye(d)-P
        v=unitary(d); T=(v*rng.uniform(0,1,size=d))@v.conj().T
        D=len(basis(d,n)); A=rng.normal(size=(D, min(D,rep+1)))+1j*rng.normal(size=(D,min(D,rep+1)))
        rho=A@A.conj().T; rho/=np.trace(rho)
        g=gamma(rho,d,n)
        assert abs(np.trace(g)-n)<1e-10
        assert np.min(np.linalg.eigvalsh(g))>-1e-10 and np.max(np.linalg.eigvalsh(g))<1+1e-10
        a=max(0., real(np.trace(g@Q@T@Q))); b=max(0., real(np.trace((P-P@g@P)@T)))
        f0=lap(rho,P@T@P,n); f1=lap(rho,T,n); fp=real(np.linalg.det(np.eye(rank)-z[:,:rank].conj().T@T@z[:,:rank]))
        assert f0+1e-10>=fp
        min_hole=min(min_hole,b-(f0-fp)); min_external=min(min_external,2*np.sqrt(a)-abs(f1-f0)); min_full=min(min_full,2*np.sqrt(a)+b-abs(f1-fp))
        assert min(min_external,min_hole,min_full)>-1e-9
        if np.linalg.norm(P@T-T@P)>1e-6 and np.linalg.norm(P@g-g@P)>1e-6: tested_nondiag+=1
        if n>0:
            t=.37; h=1e-5
            def f(t): B=P+t*Q; return lap(rho,B@T@B,n)
            deriv=(f(t+h)-f(t-h))/(2*h)
            min_derivative=min(min_derivative,2*np.sqrt(a)-abs(deriv))
            assert min_derivative>-1e-8
        count+=1

# Coherent single-particle adverse example: no linear a+b bound uniform as ε→0.
for eps in [1e-2,1e-4,1e-6,1e-8,1e-10]:
    psi=np.array([np.sqrt(1-eps),np.sqrt(eps)]); rho=np.outer(psi,psi)
    P=np.diag([1.,0.]); Q=np.eye(2)-P; T=np.ones((2,2))/2
    f=lap(rho,T,1); target=.5; a=eps/2; b=eps/2
    assert abs(abs(f-target)-np.sqrt(eps*(1-eps)))<1e-12
    assert abs(f-target)>a+b and abs(f-target)<=2*np.sqrt(a)+b
    print('adverse eps',eps,'ratio to linear',abs(f-target)/(a+b))

print('PASS',count,'arbitrary states, noncommuting',tested_nondiag)
print('min margins external/hole/full/derivative',min_external,min_hole,min_full,min_derivative)
