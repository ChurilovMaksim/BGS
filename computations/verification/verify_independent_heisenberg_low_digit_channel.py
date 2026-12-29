"""Finite two-sided channel and adaptive-coset controls, independently assembled."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from itertools import product
from collections import Counter
import json
import numpy as np
from scipy.linalg import expm
C=Counter();rng=np.random.default_rng(625)
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def physical(N,t):
    x=np.arange(N);i,j=x[:,None],x[None,:]
    U=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*i*i-2*i*j+3*j*j))%N)/N)/np.sqrt(N)
    q=x/N
    w=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
    A=np.diag(np.cos(14*np.pi*q)+w(q)/10*(1+.1*np.sin(2*np.pi*q))-.1).astype(complex)
    for h in (-1,1):A[x,(x+h)%N]=w(q+.5+h/(2*N))*(-3-4j*h)/1000
    return expm(1j*N*t*A)@U
def cg(m,n=0):return rng.normal(size=(m,n or m))+1j*rng.normal(size=(m,n or m))
def trace_norm(x):return np.linalg.svd(x,compute_uv=False).sum()
for K in (2,3,4):
 for D in (K,K+2):
    J=cg(K*K)
    for _ in range(25):
        A=cg(D,K);A/=np.linalg.norm(A);B=cg(D,K);B/=np.linalg.norm(B)
        r=np.kron(A,np.eye(K))@J@np.kron(B.conj().T,np.eye(K))
        ck(trace_norm(r)<=np.sqrt(K)*np.linalg.norm(J)+1e-12,'all_ancilla_schatten_bound_on_rank_one_inputs')
def digit(n,k):
    x=np.arange(n);X=np.arange(n*n);a,b=X//n,X%n
    ws=np.zeros((n*n,n,n),complex)
    for t,(a,b) in enumerate(product(range(n),repeat=2)):
        ws[t,x,(x+b)%n]=np.exp(2j*np.pi*a*(x+b/2)/n)
    emb=[]
    for d,b in product(range(k),repeat=2):
        E=np.zeros((n,n));y=np.arange(n//k)*k;E[y+d,y+b]=np.sqrt(k)
        cj=ws.reshape((n*n,-1)).conj()@E.ravel()/n
        allowed={s*n+(b-d)%n for s in range(0,n,n//k)}
        ck(max((abs(v) for i,v in enumerate(cj) if i not in allowed),default=0)<2e-13,'digit_matrix_unit_in_no_carry_weyl_span')
        emb.append(E)
    emb=np.array(emb)
    U=physical(n,.043);U0=U.copy()
    pvec=[]
    for m in (1,2,4,8):
        U=np.linalg.matrix_power(U0,m);c=U@emb@U.conj().T
        G=emb.reshape(k*k,-1).conj()@c.reshape(k*k,-1).T/n
        for d,b in product(range(k),repeat=2):
            E0=emb[d*k+b]/np.sqrt(k)
            R=(U@E0@U.conj().T).reshape(n//k,k,n//k,k)
            out=np.einsum('akab->kb',R)/(n//k)
            ck(np.max(abs(out.ravel()-G[:,d*k+b]))<6e-14,'mixed_env_partial_trace_exact_supermatrix_column')
        g=np.eye(k).ravel()/np.sqrt(k);G=G-np.outer(g,g)
        allowed=sorted({i*n+j%n for i in range(0,n,n//k) for j in range(1-k,k)}-{0})
        XW=ws[allowed].reshape(len(allowed),-1)
        H=XW.conj()@(U@ws[allowed]@U.conj().T).reshape(len(allowed),-1).T/n
        ck(np.linalg.norm(G)<=np.linalg.norm(H)+1e-13,'two_sided_tracefree_compression')
        ck(np.linalg.norm(G@ g)+np.linalg.norm(g@G)<2e-13,'scalar_removed_on_both_sides')
        u=abs(ws.reshape(n*n,-1).conj()@U.ravel()/n)**2;pvec.append(u);ck(abs(u.sum()-1)<2e-13,'physical_weyl_parseval_normalization')
    return pvec
v=digit(9,3);digit(25,5)
n=9;l=3;X=list(product(range(n),repeat=2))
def cyclic(a):return {((t*a[0])%n,(t*a[1])%n) for t in range(n)}
def plus(a,b):return ((a[0]+b[0])%n,(a[1]+b[1])%n)
cy={frozenset(cyclic(z)) for z in X}
sub={frozenset(plus(a,b) for a in A for b in B) for A in cy for B in cy}
allcos={frozenset(plus(a,x) for x in h) for h in sub for a in X}
for p in v:
    reduced=np.zeros((l,l))
    for a,z in zip(X,p):reduced[a[0]%l,a[1]%l]+=z
    tv=np.sum(abs(reduced-1/l**2))/2;dis=0
    for A in allcos:
        mass=sum(p[a[0]*n+a[1]] for a in A);di=abs(mass-len(A)/n**2);dis=max(dis,di)
        ck(di<=tv+(0 if len(A)*l>=n*n else 1/l)+1e-12,'all_cosets_one_common_low_digit_variation')
    ck(dis<=tv+1/l+1e-12,'postclock_adaptive_supremum')
# Fourier transform of the translated probability Fejer window, including a
# genuinely complex polarized spectral measure and clocks far from zero.
ph=rng.uniform(-np.pi,np.pi,13);c=rng.normal(size=13)+1j*rng.normal(size=13);c/=sum(abs(c))
for D in (3,7,9):
    t=np.arange(1-D,D);ww=(D-abs(t))/(D*D)
    for off in (-93,0,124):
        S=np.exp(1j*(t[:,None]+off)*ph[None,:])@c
        w=ph[:,None]-ph[None,:];K=np.exp(1j*off*w)*abs(sum(np.exp(1j*i*w) for i in range(D))/D)**2
        q=np.sum(c[:,None]*c.conj()[None,:]*K)
        ck(abs(np.dot(ww,abs(S)**2)-q)<6e-15,'translated_fejer_polarized_measure_sign_exact')
print(json.dumps({'scope':'Finite native physical digit channels and all N=9 subgroup effects, not a spectral pin bound.','checks':C},sort_keys=True,indent=2))
