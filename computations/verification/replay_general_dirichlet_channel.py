#!/usr/bin/env python3
"""Independent finite matrix controls of the general real-diagonal channel twists."""
from math import gcd
import json
import numpy as np
from scipy.linalg import expm
from replay_general_dirichlet_sheet import recurrence, phase

G={(1,0):.35,(-1,0):.35,(0,1):.13+.04j,(0,-1):.13-.04j,
   (1,-1):.06+.025j,(-1,1):.06-.025j}

def require(p,why):
    if not p: raise ArithmeticError(why)
def vectors(n):
    k=np.arange(n)
    out={}
    for p,z in G:
        K=np.zeros((n,n),dtype=complex)
        K[k,(k+z)%n]=np.exp(2j*np.pi*((p*(k+pow(2,-1,n)*z))%n)/n)
        out[p,z]=K
    return out

def control(n,t,ell,tau):
    a,b,c,d=t
    require(gcd(n,c)==1,'odd grid with inverse cat coordinate')
    u=recurrence(a+d,ell);U=u[ell]
    zw=np.arange(n)
    cw=[]
    M=np.exp(2j*np.pi*np.array([[phase(n,t,int(x),int(y))%n for y in zw] for x in zw])/n)/np.sqrt(n)
    vs=vectors(n)
    beta=np.array([0.] + [u[ell-j]/U for j in range(1,ell)] + [0.])
    worst_orth=0.; worst_tp=0.
    for s in range(abs(c)):
        mi=np.diag(np.exp(2j*np.pi*s*(d-beta[1])*zw/abs(c)))
        mo=np.diag(np.exp(-2j*np.pi*s*zw/(abs(c)*U)))
        C=np.zeros((n*n,n*n),dtype=complex)
        for q in range(U):
            th=float(q)*beta
            D1=np.diag(np.exp(-2j*np.pi*th[1]*zw/n))
            DL=np.diag(np.exp(-2j*np.pi*th[ell-1]*zw/n))
            E=D1@mi
            for j in range(1,ell+1):
                X=(-c*th[j]/n)+s*(-c*beta[j])/abs(c)
                Y=(a*th[j]-th[j-1])/n+s*(a*beta[j]-beta[j-1]-(j==1))/abs(c)
                A=sum(G[p,z]*np.exp(2j*np.pi*(p*X+z*Y))*W for (p,z),W in vs.items())
                V=expm(1j*n*tau*A)@M
                E=V@E
                if j==1 and ell>1:
                    E=np.exp(2j*np.pi*(q*zw%n)/n)[:,None]*E
            E=mo@DL@E
            worst_orth=max(worst_orth,np.linalg.norm(E.conj().T@E-np.eye(n)))
            col=E.reshape(n*n)
            C+=np.outer(col,col.conj())/(U*n)
        arr=C.reshape(n,n,n,n)
        worst_tp=max(worst_tp,np.linalg.norm(np.trace(arr,axis1=0,axis2=2)-np.eye(n)/n))
        worst_tp=max(worst_tp,np.linalg.norm(np.trace(arr,axis1=1,axis2=3)-np.eye(n)/n))
        cw.append(C)
    principal=cw[0];theta=np.mean(cw,axis=0); D=np.eye(n*n)/(n*n)
    eig_order=np.linalg.eigvalsh(abs(c)*theta-principal)[0]
    require(worst_orth<2e-12 and worst_tp<2e-12 and eig_order>-2e-12,'finite twisted channels and CP order')
    return dict(N=n,cat=t,length=ell,physical_parameter=tau,characters=U,sheets=abs(c),
      min_order_eigenvalue=float(eig_order),worst_unitarity_error=float(worst_orth),
      worst_partial_trace_error=float(worst_tp),
      principal_choi_distance_from_depolarizing=float(np.linalg.norm(principal-D,2)),
      integer_choi_distance_from_depolarizing=float(np.linalg.norm(theta-D,2)))

if __name__=='__main__':
    cs=[(3,(2,1,1,1),3,.001),(3,(2,1,1,1),5,.001),(3,(2,1,1,1),7,.001),
        (5,(2,1,1,1),6,.001),(3,(3,2,4,3),3,.001),(5,(3,2,4,3),3,.001),
        (3,(3,-2,-4,3),3,.001),(3,(3,-4,-2,3),3,.001),(5,(1,1,3,4),3,.001)]
    print(json.dumps(dict(scope='binary64 finite audit of exactly defined finite matrices; no asymptotic inference',cases=[control(*p) for p in cs]),indent=2))
