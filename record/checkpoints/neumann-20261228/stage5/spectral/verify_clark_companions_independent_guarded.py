"""Independent actual simple-unitary eigenvalue/finite-difference checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np
from math import pi, prod
def pair(t,p,phi):
    n=len(p); z=np.exp(1j*t); v=np.sqrt(p)
    U=(np.eye(n)+(np.exp(1j*phi)-1)*np.outer(v,v))@np.diag(z)
    zz,V=np.linalg.eig(U); y=np.mod(np.angle(zz),2*pi);ix=np.argsort(y);V=V[:,ix]
    V/=np.linalg.norm(V,axis=0)
    return y[ix],abs(v@V)**2,abs(V)**2
def run():
    rng=np.random.default_rng(550829)
    dets=ext=osc=0
    for n in [2,3,4,5,7,9]:
      for phi in [.7,2.1,pi,5.2]:
        t=np.arange(n)*2*pi/n+np.r_[0,rng.uniform(-.12,.12,n-1)]*2*pi/n
        p=rng.uniform(.8,2,n);p/=sum(p)
        y,q,T=pair(t,p,phi);s=np.sin(phi/2)
        assert np.min(np.diff(np.ravel(np.stack((t,y),axis=1))))>0
        T2=s*s*p[:,None]*q[None,:]/np.sin((y[None,:]-t[:,None])/2)**2
        assert np.max(abs(T2-T))<1e-10
        eig=np.linalg.eigvalsh(np.eye(n)-T@T.T); assert -1e-11<eig[0]<1e-11 and eig[1]>0
        dj=n*(2*s)**(n-1)*np.sqrt(prod(p)/prod(q))/prod(eig[1:])
        jac=[];h=1e-6
        for i in range(1,n):
            d=np.zeros(n);d[i]=h
            jac.append((pair(t+d,p,phi)[1][1:]-pair(t-d,p,phi)[1][1:])/(2*h))
        assert abs(abs(np.linalg.det(jac))*dj-1)<2e-6
        dets+=1
        # Flat native-style seed comparator: direct gap curvature and formal power prefix.
        tt=np.arange(n)*2*pi/n+np.r_[0,rng.uniform(-.01,.01,n-1)]*2*pi/n
        r=np.ones(n)/n
        yy,qq,_=pair(tt,r,pi)
        curv=np.sum(.25/np.sin((yy[:,None]-tt[None,:])/2)**2,axis=1)
        assert np.max(abs(n/(4*curv)-qq))<2e-11
        L=max(1,n//2);m=[sum(r*np.exp(1j*k*tt)) for k in range(L+1)]
        mp=[sum(qq*np.exp(1j*k*yy)) for k in range(L+1)]
        z=[1]+[0]*L
        for j in range(1,L+1):z[j]=-2*sum(m[k]*z[j-k] for k in range(1,j+1))
        assert max(abs(mp[j]-z[j]/2) for j in range(1,L+1))<2e-11
        for j in range(1,L+1):
            delta=max(abs(x) for x in m[1:])
            assert abs(mp[j]+m[j])<=delta*((1+2*delta)**(j-1)-1)+2e-11
        ext+=1
        u=np.arange(n)*2*pi/n; y0,q0,T0=pair(u,r,phi)
        for k in range(1,n):
            mode=np.exp(2j*pi*np.arange(n)*k/n)
            e=(mode.conj()@T0@mode)/n
            assert abs((1-abs(e)**2)-4*s*s*k*(n-k)/(n*n))<3e-12
            osc+=1
    print("PASS independent true-unitary Clark volume determinants",dets,"flat-reflection curvature/series cases",ext,"clock Fourier modes",osc)
if __name__=="__main__":run()
