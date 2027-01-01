"""Finite noncommuting filter checks, exact power margins and scalar multiplier."""
from collections import Counter
import math, json, numpy as np
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("unoptimized verification required")
rng=np.random.default_rng(20270101066); c=Counter(); worst=0.
def ck(v,k):
    if not v: raise AssertionError(k)
    c[k]+=1
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z);return q*np.exp(-1j*np.angle(r.diagonal()))
for n in (3,5,8,11,17,24):
 for it in range(40):
    V=haar(n);W=haar(n)
    def fs(V):
        j,k=sorted(rng.choice(n+1,size=2,replace=False))
        a=np.arange(n); lo=(a<j);hi=(a<k); f=lo+(hi.astype(float)-lo)*rng.random(n)
        mat=lambda a:(V*a)@V.conj().T
        return mat(lo),mat(f),mat(hi)
    p,S,P=fs(V);q,U,B=fs(W)
    F=lambda a,b:np.linalg.norm(a@b,'fro')**2
    z=F(P,B)-F(p,q)
    e=np.linalg.norm(S@U-P@B,'fro')**2;worst=max(worst,e/max(1e-14,z))
    ck(-1e-12<=z and e<=2*z+1e-12,'nested_rotated_filter_HS')
    ck(F(p,q)-1e-12<=F(S,U)<=F(P,B)+1e-12,'positive_squared_filter_bounds')
    T=S@U@(S@U).conj().T
    H=haar(n);evals=np.sort(rng.random(n)); cost=float(np.dot(evals,(H.conj().T@T@H).diagonal().real))
    barrier=.23
    ck(barrier*(np.trace(T).real-np.count_nonzero(evals<=barrier))<=cost+1e-12,'noncommuting_density_rank_markov')
for t in np.r_[np.logspace(-5,-1,100),np.linspace(.1,500,1300)]:
    f=t*t/(1+t*t); h=2*(1-math.sin(t)/t)
    ck(.32*f<=h<=4*f,'sinc_Dirichlet_comparison')
for beta in (Q(1,100),Q(1,4),Q(2,3),Q(1)):
 for D in (0,1,7,30):
    B=D+3; F=2;m=10; j=2*(4+2*F)+B+D+10
    ck(4+2*F+B/2+(D-j)/2<-1 and 4+2*F+F+D-j<-1 and 4-F*(m-2)<-1 and D-B<-beta/2,'simultaneous_polynomial_power_choices')
print(json.dumps({'checks':dict(c),'max_squared_filter_ratio':round(worst,9)},sort_keys=True,indent=2))
