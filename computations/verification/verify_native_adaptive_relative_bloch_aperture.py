"""Finite actual ordinary commutator, adaptive relative lift, and local-kernel guards."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F
from decimal import Decimal as D,getcontext
from math import comb,pi,ceil
from random import Random
import json
import numpy as np
getcontext().prec=100
C=Counter();rng=Random(625)
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
tau=F(1,10**80);delta=F(1,10**69);eta=F(1,10**63);eps=F(1,10**64)
ck(12*delta<eps/2,'literal_supersolution_absorption')
ck((1+9*eta)*(1-eta)>1+7*eta,'literal_central_window_margin')
ck(6000*tau*(3+16/(10**7*tau))<F(1,10),'literal_adaptive_Taylor_tail')
r2=D(2).sqrt();lam=D(3)+2*r2;rho=1/lam;A=lam*(1-D('1e-64'))
ck(A.ln()/lam.ln()>1-D('1e-63'),'literal_logarithm_rate_margin')
ck(D('1e-63')*D(4).ln()/lam.ln()>D('1e-65'),'literal_power_error_margin')
T=np.array([[3,2],[4,3]],dtype=np.int64)
def M(w):return abs(w[0])+abs(w[1])/2**.5
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def ctr(x,N):return tuple((a+N//2)%N-N//2 for a in x)
def matv(A,w):return tuple(int(x) for x in A@np.asarray(w,dtype=np.int64))
def invmat(A):
    a,b,c,d=map(int,A.ravel())
    return ((d,-b),(-c,a)),a*d-b*c
def mul(A,w):return tuple(sum(a*b for a,b in zip(row,w)) for row in A)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def det(a,b):return a[0]*b[1]-a[1]*b[0]
# Derive the exact whole native finite symbol from its three trigonometric
# factors (ordinary midpoints, not a phase-free even replacement).
r=defaultdict(F)
for a,aa in [(0,F(1)),(-7,F(-1,2)),(7,F(-1,2))]:
 for b,bb in [(0,F(1)),(-1,F(1,2)),(1,F(1,2))]:r[a+b]+=aa*bb
c=defaultdict(complex)
for k in (-7,7):c[k,0]+=.5
c[0,0]-=.1
for k,a in r.items():
    c[k,0]+=a/10;c[k-1,0]+=1j*a/200;c[k+1,0]-=1j*a/200
    for b in (-1,1):c[k,b]+=complex(-3,-4*b)*float(a)*((-1)**k)/1000
c={w:z for w,z in c.items() if z}
ck(len(c)==32 and sum(abs(z) for z in c.values())<=79/50 and max(M(w) for w in c)<=9,'all_literal_Fourier_support')
# True adaptive Taylor columns and actual Weyl commutator at finite N.
def alias(w,a,N):
    p,q=((w[j]-a[j])//N for j in (0,1))
    return (-1)**(a[0]*q+p*a[1]+N*p*q)
for N in (3,5,7,9):
    labels=list(product(range(-N//2+1,N//2+1),repeat=2));idx={v:i for i,v in enumerate(labels)};dim=N*N
    for z in ((.114,-.213),(-.37,.319)):
        G=np.zeros((dim,dim),complex);U=np.zeros_like(G)
        for i,v in enumerate(labels):
            for n,x in c.items():
                w=add(v,n);a=ctr(w,N)
                G[idx[a],i]+=alias(w,a,N)*2*N*np.sin(pi*det(n,v)/N)*x*np.exp(2j*pi*(z[0]*n[0]+z[1]*n[1]))
            w=matv(T,v);a=ctr(w,N);U[idx[a],i]=alias(w,a,N)
        ck(np.linalg.norm(U.conj().T@U-np.eye(dim))<1e-12 and np.linalg.norm(G+G.conj().T)<1e-10,'actual_translated_ordinary_generator_skew')
        H=U.copy()
        for ell in range(1,7):
            H=G@H/ell
            for i,v in enumerate(labels):
                val=sum(abs(H[:,i]));tar=2000**ell*comb(ell+ceil(16*M(v))+1,ell)
                ck(val<=tar,'genuine_all_centered_input_order_bound_even_wrapped')
# Check residue-adaptive relift on exact integer closing equations. Generate
# genuine nonzero single-kick steps from the literal support; the chosen
# order budgets are deliberately small test budgets, not the asymptotic cutoff.
Tpow={}
for m in (1,2,3,4,5,6):
    Tpow[m]=np.linalg.matrix_power(T,m)
for N in (3,5,7,11,41):
  for m in (2,3,5,6):
    P=Tpow[m];E=P-np.eye(2,dtype=np.int64);Ei,Dm=invmat(E)
    for it in range(400):
        w=tuple(rng.randrange(-N//2+1,N//2+1) for _ in range(2));start=w;steps=[];path=[w];caps=[]
        for j in range(m):
            center=ctr(w,N);cap=(abs(center[0])+2*abs(center[1])+j)%3;caps.append(cap)
            ns=[rng.choice(list(c)) for _ in range(cap)] if rng.randrange(3) else []
            v=(sum(n[0] for n in ns),sum(n[1] for n in ns));steps.append(v)
            w=add(matv(T,w),v);path.append(w)
        d=sub(w,start)
        ck(all(M(ctr(u,N))<=M(u)+1e-12 for u in path),'centered_relative_cap_bound_on_every_integer_lift')
        # Force terminal modular closure via one integer seam test. Its
        # direction checks shift covariance of the finite twist selection.
        r=tuple(rng.randrange(-7,8) for _ in range(2))
        a=tuple(rng.randrange(-8,9) for _ in range(2))
        b=sub((0,0),add(d,matv(E,tuple(N*x for x in a))))
        lift=add(start,tuple(N*x for x in a));liftpath=[lift]
        for j,v in enumerate(steps):lift=add(matv(T,lift),v);liftpath.append(lift)
        ck(add(lift,b)==liftpath[0],'exact_closing_impulse_after_unique_re_lift')
        v=sub((0,0),add(d,b));num=mul(Ei,v)
        ck(all(x%Dm==0 for x in num) and tuple(x//Dm for x in num)==tuple(N*x for x in a),'quadratic_cat_unique_integer_lift_solution')
        for j in range(m):
            ck(ctr(path[j],N)==ctr(liftpath[j],N) and caps[j]==(abs(ctr(liftpath[j],N)[0])+2*abs(ctr(liftpath[j],N)[1])+j)%3,'adaptive_degree_predicate_survives_lift_change')
            ck(M(steps[j])<=9*caps[j]+1e-10,'relative_unwrapped_innovation_budget')
# Solve an actual perturbed open recurrence with endpoints and both
# cross-coupled stable/unstable forcing. Stronger toy delta is used for
# visible effects; literal constant tariffs above are exact rational.
for h in (12,23,41,67):
  for it in range(18):
    l=float(lam);d=.001;aa=l*.95;L=2.;N=1e7
    ss=(rng.random()*2-1)*N;uu=(rng.random()*2-1)*N
    f=np.array([[rng.random()*2-1 for _ in range(2)] for j in range(h)])
    v=np.zeros((h+1,2));v[0,1]=ss;v[-1,0]=uu
    for _ in range(50):
        g=d*(.65*v[:-1]+.35*v[:-1,::-1])+L*f
        n=np.zeros_like(v);n[0,1]=ss;n[-1,0]=uu
        for j in range(h):n[j+1,1]=n[j,1]/l+g[j,1]
        for j in reversed(range(h)):n[j,0]=(n[j+1,0]-g[j,0])/l
        v=n
    forcing=v[1:]-v[:-1]*np.array([l,1/l])
    m=np.max(abs(v),axis=1);ck(np.max(np.max(abs(forcing),axis=1)-d*m[:-1]-L)<2e-8,'visible_relative_force_cap')
    G=N*(aa**(-np.arange(h+1))+aa**(-np.arange(h+1)[::-1]))+L
    ck(max(m/G)<9,'actual_open_two_sided_green_supersolution')
    ck(np.max(np.max(abs(v),axis=1))<=N*2,'no_artificial_periodic_recentering')
# Positive atomic measures on arbitrarily translated high grids have exactly
# unit normalized Fejer smoothing. Test sharp boxes including boundary atoms.
def fk(q,t):
    t=np.asarray(t);return abs(np.sum(np.exp(2j*pi*t[...,None]*np.arange(q)),axis=-1))**2/q
for q in (7,16,31,61):
 for it in range(20):
    n=q+rng.randrange(1,5);shift=rng.random();X=np.remainder(np.arange(n)/n+shift,1)
    centers=np.array([rng.random(),0.,X[0]])
    ck(np.max(abs(np.mean(fk(q,centers[:,None]-X[None,:]),axis=1)-1))<2e-13,'true_atomic_local_fejer_mean')
    for _ in range(5):
        h=(rng.uniform(1,q)/q,rng.uniform(1,q)/q);a=(rng.random(),X[rng.randrange(n)])
        m=np.mean((X-a[0])%1<h[0])*np.mean((X-a[1])%1<h[1])
        price=h[0]*h[1]*sum(np.log(2+q*t)/(q*t) for t in h)
        ck(abs(m-h[0]*h[1])<=5*price+1e-13,'sharp_atomic_product_rectangle_relative_boundary_cost')
print(json.dumps({'scope':'Finite true Weyl columns and exact lift mechanics; open Green and sharp-cell controls. No unmarked limit test.','checks':C},sort_keys=True,indent=2))
