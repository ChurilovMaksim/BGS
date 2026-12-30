#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools as it,argparse,json,numpy as np
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify_native_deformed_weyl_holonomy import L,Li,require
from verify_holonomy_symbol_gram import calc,finite

def recurrence(bad):
    ncheck=0; lam=Q(6);lm=Q(5)
    for m in range(1,19):
        # Arbitrary exact scalar error sequence in stable/unstable eigencoordinates.
        ds={-m:Q(2,7)};du={m:Q(-3,11)}
        es={j:Q((j*j+3*j+1)%11-5,37) for j in range(-m,m)}
        eu={j:Q((j*j-2*j+4)%13-6,43) for j in range(-m,m)}
        for j in range(-m,m):ds[j+1]=ds[j]/lam+es[j]
        for j in range(m-1,-m-1,-1):du[j]=(du[j+1]-eu[j])/lam
        for j in range(-m,m+1):
            st=lam**(-j-m)*ds[-m]+sum(lam**(k+1-j)*es[k] for k in range(-m,j))
            un=lam**(j-m)*du[m]+(1 if bad=='Green' else -1)*sum(lam**(j-1-k)*eu[k] for k in range(j,m))
            require(st==ds[j] and un==du[j],'false two-sided Green recurrence sign')
            for k in range(-m,m+1):
                wj=lm**(m-abs(j));wk=lm**(m-abs(k))
                require(wj/wk<=lm**abs(j-k),'false weighted Green ratio')
                ncheck+=1
            # Weighted geometric cap with slack factors for both orientations.
            wj=lm**(m-abs(j));
            su=sum(wj/lm**(m-abs(k))*lam**(k+1-j) for k in range(-m,j))
            uu=sum(wj/lm**(m-abs(k))*lam**(j-1-k) for k in range(j,m))
            require(su+uu<=2*lam/(1-lm/lam),'false weighted Green geometric majorant')
    return ncheck

def sigma(bad):
    c=0
    for z,w in it.product(it.product(range(-3,4),repeat=2),repeat=2):
        z=np.array(z);w=np.array(w);v=L@z;u=L@w
        det=lambda a,b:int(a[0])*int(b[1])-int(a[1])*int(b[0])
        require(det(v,u)==(-1 if bad=='symplectic' else 1)*det(z,w),'false deck determinant under common clock')
        c+=1
    return c

def centered(bad):
    # Finite positive discrete measures (not literal quantum or native asymptotic claim).
    # Test centered Gram and the variance inequality algebra using complex phases.
    rng=np.random.default_rng(126);out=[]
    for R in [2,3,5]:
        pts=rng.uniform(size=(25,2));p=rng.uniform(size=25);p/=p.sum()
        labels=np.array(list(it.product(range(-R,R+1),repeat=2)))
        V=np.exp(2j*np.pi*pts@labels.T)
        X=V.conj().T@(p[:,None]*V);mean=p@V
        Y=X+(1 if bad=='center' else -1)*np.outer(mean.conj(),mean)
        C=V-mean
        E=C.conj().T@(p[:,None]*C)
        err=float(np.linalg.norm(Y-E));require(err<1e-10,'false centered Gram rank-one sign')
        require(np.linalg.eigvalsh(Y)[0]>-1e-10,'centered Gram PSD')
        c=rng.normal(size=len(labels))+1j*rng.normal(size=len(labels));c/=np.linalg.norm(c);f=V@c
        var=float(np.dot(p,abs(f-p@f)**2));quad=float(np.real(c.conj()@Y@c))
        require(abs(var-quad)<1e-10,'centered variance quadratic form')
        out.append(dict(R=R,error=err,variance_error=abs(var-quad)))
    return out

def physical():
    # The same exact original-symbol nonliteral truncated holonomy as main replay,
    # extend the Gram to include z=0 so subtraction of genuine normalized trace is tested.
    import verify_holonomy_symbol_gram as v
    v.ZS=[np.array(z) for z in [(0,0),(1,0),(0,1),(-1,1)]]
    H=finite(41,1);M=calc(256,1)
    X=H-np.outer(H[:,0],H[0,:]);Y=M-np.outer(M[:,0],M[0,:]);e=norm_max(H-M)
    require(norm_max(X-Y)<=3*e+1e-12,'false centered Gram entry comparison')
    require(np.linalg.eigvalsh(X)[0]>-1e-10,'physical centered Gram PSD')
    return dict(n=41,m=1,tau=v.TAU,entry_error=e,centered_entry_error=norm_max(X-Y))
def norm_max(a):return float(np.max(abs(a)))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--bad',choices=['Green','center','symplectic'],default='');a=p.parse_args()
    r=recurrence(a.bad);s=sigma(a.bad);c=centered(a.bad)
    if a.bad:raise RuntimeError('negative control did not fail as intended')
    print(json.dumps(dict(weighted_recurrence_checks=r,determinant_checks=s,centered_finite=c,physical_truncated=physical()),indent=2))
