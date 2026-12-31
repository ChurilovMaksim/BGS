if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite guard, exact native energy/endpoint inequalities and direct Riesz/weighted spectral tests.
No repository imports. The models for dense noncommuting comparisons are explicitly synthetic.
"""
from collections import Counter
from fractions import Fraction as F
import numpy as np
from scipy.linalg import schur
from math import factorial
import json
rng=np.random.default_rng(744921)
def check(b):
    if not b: raise AssertionError('failed finite guard')
def op(X):return np.linalg.norm(X,2)
cnt=Counter(); scores=Counter(); endpoint=[]
p=41
for n in [1,2]:
    N=p**n; T=5*N//p; sq=next(t for t in range(17,N,p) if t*t%N==2); lam=(3+2*sq)%N
    xy=[(pow(lam,j,N),pow(lam,-j,N)) for j in range(T)]
    check(len(set(xy))==T)
    counts=Counter(((x+u)%N,(y+v)%N) for x,y in xy for u,v in xy)
    E=sum(x*x for x in counts.values()); K=2+16*(n//2)
    check(E<=K*T*T); cnt['exact_sums_in_native_orbit_energy']+=T*T
    for j in range(1,n+1):
        ut=5*p**(j-1); c=Counter(x%p**j for x,_ in xy)
        check(sum(m*m for m in c.values())==T*T//ut);cnt['exact_period_layer_pairs']+=1
    scores['p'+str(n)+'_energy_over_T2']=float(F(E,T*T))
a=F(1151,1000); tau=F(1,10**80)
elog=sum(F(98**i,factorial(i)) for i in range(255))
for n in range(1,28):
    N=p**n;T=5*N//p;K=2+16*(n//2); check(F(T,2)<elog)
    check(a**4*F(41,5)**2*K<F(1255,100)**4)
    check(tau**4*N**7<F(16,100000)**4)
    check(N**3*tau**2<F(1,10**29))
    if n<=26:check(tau**4*N**7<F(241,10**9)**4)
    v=F(241,10**9) if n<=26 else F(16,100000)
    def ell(x):return 1/x+2*F(5,41)/(4-x*F(5,41))*99
    def df(x,b):return b*F(1255,100)*v*ell(x)+(b*a)**2*(N**3*tau**2)/(2*x)
    x=F(1,6); l=ell(x);d=df(x,2);check(l<F(121,10));check(d<(F(74,10**6) if n<=26 else F(4861,100000)))
    m=(F(918,100) if n<27 else F(8901,1000))*(1+x*l*d/(1-d))
    check(m<(F(92,10) if n<=26 else F(985,100)))
    x1=F(4,10**6) if n<=26 else F(4,1000);d1=df(x1,1)
    check(ell(x1)<1/x1+F(61,10));check(d1<(F(76,100) if n<=26 else F(52,100)))
    def ranks_square():
        # Count lengths of nested depth grids instead of materializing a p^n array.
        S=64*sum(5*p**(n-1-max(i,j)) for i in range(n) for j in range(n))+16*n+1
        return S
    check(ranks_square()-N==37*(N-1)//5)
    cnt['native_precise_endpoints']+=1;cnt['all_rank_square_normalizations']+=1
    if n>=25:endpoint.append(dict(n=n,delta2_upper=float(d),Dmass_upper=float(m),delta1_small_radius_upper=float(d1),x1=float(x1)))
def unit(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def sp(U):
    T,P=schur(U,output='complex');return np.diag(T),P
def erank(E):return round(float(np.trace(E).real))
for rep in range(5):
 n=7;q=3;angs=np.exp(2j*np.pi*np.arange(q)/q); labels=np.array([0,0,0,1,1,2,2])
 M=np.diag(angs[labels]); z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=(z+z.conj().T)/2
 den=max(op(A),1.);A=A/den; mu=op(A);s=.008; eigs,V=np.linalg.eigh(A)
 U=(V*np.exp(1j*s*eigs))@V.conj().T@M
 E0=[np.diag((labels==k)*1.) for k in range(q)]
 harm=[sum(np.exp(-2j*np.pi*k*j/q)*np.linalg.matrix_power(M,j)@A@np.linalg.matrix_power(M.conj().T,j)/q for j in range(q)) for k in range(q)]
 K=max(map(op,harm)); U0=np.kron(M,M.conj());Ua=np.kron(U,U.conj()); b=unit(n*n);bw=rng.uniform(size=n*n)
 B=(b*bw)@b.conj().T
 for bshore,S0,S in [(1,M,U),(2,U0,Ua)]:
    N0=len(S); lab=labels if bshore==1 else (labels[:,None]-labels).ravel()%q
    h=.055;Ds=[np.diag((lab==k)*1.) for k in range(q)]
    BB=np.eye(N0)/N0 if bshore==1 else B
    Dm=max(np.trace(BB@P).real for P in Ds);ev,P=sp(S)
    for k,j in enumerate(angs):
        mask=(abs(ev-j)<h).astype(float);E=(P*mask)@P.conj().T
        check(erank(E)==erank(Ds[k])); delta=0.;lt=0.
        for theta in np.arange(12)*np.pi/6:
            z=j+h*np.exp(1j*theta);dd=abs(z-angs);l=sum(1/dd)
            dd_full=dd[lab];D=np.diag(1/np.sqrt(dd_full));G=(S-S0)
            d=bshore*s*K*l+(bshore*s*mu)**2/(2*h)
            check(op(D@G@D)<=d+1e-12);delta=max(delta,d);lt=max(lt,l)
            res=np.linalg.inv(z*np.eye(N0)-S)-np.linalg.inv(z*np.eye(N0)-S0)
            check(abs(np.trace(BB@res))<=d/(1-d)*np.trace(BB@D@D).real+1e-9)
            cnt['two_weighted_resolvent_bounds']+=1
        check(abs(np.trace(BB@(E-Ds[k])))<=h*Dm*lt*delta/(1-delta)+1e-11)
        cnt['simultaneous_riesz_ranks_and_marks']+=1
# Genuine native orbit fourth moment/singular check at small literal n=1 (nonzero real test strength).
N=41;T=5;lam=(3+2*17)%N
x=np.arange(N); inv2=pow(2,-1,N)
def W(a,b):return np.roll(np.eye(N,dtype=complex),a,axis=0)*np.exp(2j*np.pi*((b*x+a*b*inv2)%N)/N)
ws=[W(pow(lam,j,N),pow(lam,-j,N)) for j in range(T)]
for k in range(T):
 Z=sum(np.exp(-2j*np.pi*k*j/T)*v for j,v in enumerate(ws))/T
 e=np.linalg.eigvalsh(Z.conj().T@Z);check(sum(e*e)<=N*(2+16*(1//2))/T**2+1e-12);cnt['native_true_Weyl_S4']+=1
for d in [2,3,7,9]:
 A=np.diag(np.linspace(-1,1,d));G=np.kron(A,np.eye(d))-np.kron(np.eye(d),A.T)
 check(op(G)>1.99*op(A));cnt['omit_second_shore_negative']+=1
print(json.dumps({'status':'PASS','checks':dict(cnt),'endpoint_outward':endpoint,'native_energy':dict(scores),
                  'scope':'exact p=41 native arithmetic and rational finite physical endpoints; dense complex Riesz controls on noncommuting synthetic matrices explicitly not native large-level diagonalizations'},indent=2))
