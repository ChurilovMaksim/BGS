"""Finite witness checks for averaged Cramer, physical sequential effects and sharp TV."""
import itertools, json, math
from collections import Counter
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
if not __debug__: raise RuntimeError("unoptimized verification required")
rng=np.random.default_rng(2027010144);ct=Counter();mx=0.;mr=0.
def ck(v,s):
    if not v:raise AssertionError(s)
    ct[s]+=1
def adj(x):return x.conj().T
def her(x):return (x+adj(x))/2
def trace1(n):g=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));x=g@adj(g);return x/np.trace(x)
def op(x):return np.linalg.norm(x,2)
for m in range(1,28):
    K=np.array(list(itertools.product(range(-m,m+1),repeat=2))); num=0;ss=0.
    for k in K:
        ds=abs(k[0]*K[:,1]-k[1]*K[:,0]);num+=int((ds==0).sum());ss+=np.sum(1/ds[ds!=0])
    rat=ss/(m*m*math.log(2*m)**2);mx=max(mx,rat)
    ck(ss<=100*m*m*math.log(2*m)**2 and num<=100*m*m*math.log(2*m),'reciprocal_and_zero_determinants')
for n in (3,4,5,7):
  I=np.eye(n);U=np.diag(np.exp(2j*np.pi*np.arange(n)/n));V=np.roll(I,1,axis=0)
  V=expm(.003j*her(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))))@V
  h=op(U@V-V@U)
  for m in (2,3,4):
    def all_g(T):
        return [sum(np.exp(-2j*np.pi*a*j/m)*np.linalg.matrix_power(T,j)/m for j in range(m)) for a in range(m)]
    gu,gv=all_g(U),all_g(V);P=[];errs=[]
    for a,b in itertools.product(range(m),repeat=2):
        X=adj(gu[a])@adj(gv[b])@gv[b]@gu[a];P.append(her(X))
        R=sum((m-abs(j))*(m-abs(l))*np.exp(-2j*np.pi*(a*j+b*l)/m)/m**4*np.linalg.matrix_power(U,j)@np.linalg.matrix_power(V,l) for j,l in itertools.product(range(1-m,m),repeat=2))
        ck(op(X-R)<=m*m*h+1e-12 and np.linalg.eigvalsh(her(X)).min()>-1e-12,'positive_to_ordered_Fejer')
        errs.append(op(X-R))
    ck(op(sum(P)-I)<1e-12,'sequential_POVM_exact_sum')
    Z=her(trace1(n));Z/=op(Z);E=.53*I+.41*Z;v,Q=np.linalg.eigh(E);Q=(Q*(v>=.5))@adj(Q)
    sigma=trace1(n*n);J=her(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));J/=op(J)
    W=np.kron((Q-E)@J,I);diffs=[np.trace(sigma@W@np.kron(a,b)) for a,b in itertools.product(P,repeat=2)]
    rhs=math.sqrt(np.trace(sigma@np.kron((Q-E)@(Q-E),I)).real);mr=max(mr,sum(abs(x) for x in diffs)/rhs)
    ck(sum(abs(x) for x in diffs)<=rhs+1e-12,'complex_full_TV_no_cell_count')
    # Noncommuting probe of the ordered two-copy slot Ward, no exact invariance.
    C=U@V@adj(U)@adj(V);T,Qc=np.linalg.eig(C); delta=1/n
    D=Qc@np.diag(np.angle(T)/(2*np.pi*delta))@np.linalg.inv(Qc)
    eps=max(np.linalg.svd(G@sigma@adj(G)-sigma,compute_uv=False).sum() for G in (np.kron(U,U),np.kron(V,V)))
    E1=np.kron(E,I);D1=np.kron(D,I);D2=np.kron(I,D)
    tau=max(op(C@E-E@C) for C in (U,V));H=max(1.,op(D),h/delta)
    for rep in range(15):
        p,q,r,s=rng.integers(1-m,m,size=4)
        F1=np.linalg.matrix_power(U,int(p))@np.linalg.matrix_power(V,int(q));F2=np.linalg.matrix_power(U,int(r))@np.linalg.matrix_power(V,int(s))
        X=np.kron(F1,F2); t=np.trace(sigma@E1@D1@X);t2=np.trace(sigma@E1@D2@X)
        err=max(abs(p*t+r*t2),abs(q*t+s*t2)); bound=(eps+tau)/delta+m*m*H*(eps+tau)+m**3*delta*H**2
        ck(err<=3*bound,'unequal_ordered_selector_transverse_rows')
eta=F(1,10**8)
for a,s,u,rho in [(F(45,100),F(1,40),F(4999,100000),F(1,2)),(F(3,10),F(1,10),F(19999,100000),F(1,2)),(F(3,8),F(1,16),F(12,100),F(308,1000))]:
 d=1-2*a; vals=[eta-2*s,d-s-rho,s+eta-rho,2*s-d+2*eta,-1+eta+d]
 ck(max(vals)<-u,'claimed_cutoff_rate_all_five_terms')
print(json.dumps({'checks':dict(ct),'max_reciprocal_scaled':round(mx,9),'max_full_TV_over_HS_bound':round(mr,9)},sort_keys=True,indent=2))
