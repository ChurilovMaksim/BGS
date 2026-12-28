"""Finite real-centre shadow geometry and margins; no long-time norm claim."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

if __name__ == "__main__":
    from fractions import Fraction as F
    import numpy as np
    from math import sqrt
    from numpy.random import default_rng
    tau=F(1,10**80);rho=F(1,1000);e=8*rho+585*tau
    assert e<F(801,100000) and rho+2*e<F(1,50) and F(1,40)+200*tau<F(1,30) and 8*F(1,20)<1
    L=np.array([[3.,-4.],[-2.,3.]])
    la=3+2*sqrt(2);Pu=(L-np.eye(2)/la)/(la-1/la);Ps=np.eye(2)-Pu
    assert abs(np.max(np.sum(abs(Ps),axis=1))-(1+sqrt(2))/2)<5e-15
    assert abs((np.linalg.norm(Ps,np.inf)+np.linalg.norm(Pu,np.inf)/la)/(1-1/la)-
               (2+sqrt(2))/2)<1e-14
    rng=default_rng(274133)
    cases=0;worst=0.;rec=0
    for M in [1,2,7,23,37,106,800]:
     for j in range(12):
      eta=.008;E=rng.uniform(-eta,eta,(M,2));E[0]=[eta,-eta];E[-1]*=0.5
      z=np.zeros((M+1,2));w=np.zeros(2)
      for t in range(M):
       w=w/la+Ps@E[t];z[t+1]+=w
      w=np.zeros(2)
      for t in reversed(range(M)):
       w=(w-Pu@E[t])/la;z[t]+=w
      a=rng.uniform(0,1,(M+1,2))
      for t in range(M):a[t+1]=(L@a[t]+E[t])%1
      y=(a-z)%1
      err1=np.max(abs(z[1:]-z[:-1]@L.T-E))
      err2=np.max(abs((y[1:]-y[:-1]@L.T +.5)%1-.5))
      assert err1<3e-15 and err2<4e-15
      assert abs(z).max()<=2*eta
      rec=max(err1,err2,rec);worst=max(worst,abs(z).max()/eta);cases+=1
    print(cases,'finite pseudo-orbits; maximum residual',rec,'max |z|/eta',worst)
    # independent integer ordinary-label support check before compression; nonzero cut matrix
    T=np.array([[3,2],[4,3]]);J=np.array([[0,-1],[1,0]]);mod=4001
    inc=[np.array(n) for n in [(0,0),(1,0),(-2,1),(3,-3),(1,2)]]
    for j in range(1000):
     d0=rng.integers(0,mod,2);n=inc[rng.integers(0,len(inc))];d1=(T@d0+n)%mod
     a0=(J@d0/mod+rng.uniform(-.001,.001,2))%1
     a1=(J@d1/mod+rng.uniform(-.001,.001,2))%1
     dis=np.max(abs((a1-L@a0+.5)%1-.5));assert dis<=.008+3/mod+2e-15
    print('1000 exact modular innovations passed C∞=8 radius bound; rational margins passed')

