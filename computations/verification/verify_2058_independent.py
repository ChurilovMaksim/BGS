#!/usr/bin/env python3
"""Independent actual-symbol Fourier dictionary, opposite-sign second-jet
calculation and finite numerical pushforward check (TRACE2058)."""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import defaultdict
from math import pi
import numpy as np
from scipy.integrate import solve_ivp
def main():
    def z(a=0,b=0):return (F(a),F(b))
    def add(a,b):return z(a[0]+b[0],a[1]+b[1])
    def mul(a,b):return z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def conj(a):return z(a[0],-a[1])
    def scale(c,a):return z(c*a[0],c*a[1])
    def div(a,b):return scale(1/(b[0]**2+b[1]**2),mul(a,conj(b)))
    def conv(A,B):
     C=defaultdict(z)
     for p,a in A.items():
      for q,b in B.items():
       r=tuple(x+y for x,y in zip(p,q));C[r]=add(C[r],mul(a,b))
     return {k:v for k,v in C.items() if v!=z()}
    def merge(*ds):
     a=defaultdict(z)
     for d in ds:
      for k,v in d.items():a[k]=add(a[k],v)
     return {k:v for k,v in a.items() if v!=z()}
    # Start from literal cosine product, not the precomputed r list.
    r=conv({(0,0):z(1),(7,0):z(F(-1,2)),(-7,0):z(F(-1,2))},
           {(0,0):z(1),(1,0):z(F(1,2)),(-1,0):z(F(1,2))})
    r1={(q,p):scale((-1)**q if q>=0 else (-1)**(-q),v)for(q,p),v in r.items()}
    g=merge({(7,0):z(F(1,2)),(-7,0):z(F(1,2))},
            {k:scale(F(1,10),v)for k,v in r.items()},
            conv(r,{(1,0):z(0,F(-1,200)),(-1,0):z(0,F(1,200))}),
            conv(r1,{(0,1):z(F(-3,1000),F(-4,1000)),(0,-1):z(F(-3,1000),F(4,1000))}),
            {(0,0):z(F(-1,10))})
    assert g[(1,0)]==z(F(1,20),F(-1,200))
    assert g[(6,1)]==z(F(3,4000),F(4,4000))
    assert g[(7,1)]==z(F(-3,2000),F(-4,2000))
    def mat(a):return (3*a[0]-2*a[1],-4*a[0]+3*a[1])
    def det(a,b):return a[0]*b[1]-a[1]*b[0]
    assert all(mat(k)[1]!=0 for k in g if k[1])
    C={}
    for n in (0,1,6):
     total=z()
     for a,ga in g.items():
      b=(n-a[0],1-a[1])
      gb=g.get(b,z())
      total=add(total,scale(b[1]*det(a,b),mul(ga,gb)))
     C[n]=div(total,g[(n,1)])
    assert C=={0:z(0,F(1,400)),1:z(F(-1,20),F(1,400)),6:z(7,F(21,400))}
    # Exact lattice/bracket paths and real-ratio separation.
    assert det(mat((1,0)),mat((6,1)))==1
    leading={k:div(conj(g[k]),g[k])for k in [(1,0),(6,1),(7,1),(0,1),(1,1)]}
    assert leading[(1,0)]==z(F(99,101),F(20,101))
    assert leading[(6,1)]==leading[(7,1)]==leading[(0,1)]==leading[(1,1)]
    h=mat((1,0));m=mat((0,1));assert det(mat((1,1)),tuple(-x for x in m))==-1
    for n in range(6):
     assert det(h,m)==1
     m=tuple(a+b for a,b in zip(m,h))
     assert m==mat((n+1,1))
    tau=F(1,10**80)
    assert 2*10**35*tau**2<tau/10000
    assert 2*3*tau*F(20,400)-2*10**35*tau**2>tau/4
    assert 12*10**35*tau**2<tau/100
    # Conservative rational derivative and third Lie bracket budgets.
    q=F(22,7)
    g1=sum(abs(a)+abs(b) for a,b in g.values());assert g1<2
    assert all(abs(k[0])+abs(k[1])<=10 for k in g)
    B=[g1*(2*q)**j*10**(j+1) for j in range(4)]
    assert all(a<b for a,b in zip(B,(30,10**4,10**7,10**8)))
    assert 30*10**7+10**4*10**4==4*10**8
    assert 30*10**8+3*10**4*10**7<4*10**11
    assert 30*4*10**11+10**4*4*10**8<10**14
    assert 2*10**13*10**12<10**27
    # Independent numerical pushforward: for (Phi_{-t})_* e evaluated
    # at x, integrate the forward Phi_t and variational D Phi_t at x,
    # then invert its derivative at x, since Phi_t and Phi_-t are inverse.
    K=np.array(list(g),float);gg=np.array([complex(float(g[k][0]),float(g[k][1])) for k in g])
    J=np.array([[0.,1.],[-1.,0.]])
    cw=-1j*(K@J.T)*gg[:,None]
    e=np.array([0.,1.])
    def jets(x):
     p=cw*np.exp(2j*pi*(K@x))[:,None]
     X=p.sum(0).real
     DX=np.einsum('mi,mj->ij',p,2j*pi*K).real
     D2=np.einsum('mi,mj,mk->ijk',p,2j*pi*K,2j*pi*K).real
     return X,DX,D2
    def ode(t,y):
     X,DX,_=jets(y[:2]);return np.concatenate([X,(DX@y[2:].reshape(2,2)).reshape(4)])
    rng=np.random.default_rng(2058);errs=[]
    for x in rng.random((10,2)):
     X,DX,D2=jets(x);Z=-DX@e;DZ=-np.einsum('ijk,k->ij',D2,e);B2=DZ@X-DX@Z
     norms=[]
     for t in (2e-5,1e-5,5e-6):
      iv=solve_ivp(ode,[0,t],np.concatenate([x,np.eye(2).reshape(4)]),rtol=2e-13,atol=2e-15)
      actual=np.linalg.solve(iv.y[2:,-1].reshape(2,2),e)
      pred=e+t*Z+(t*t/2)*B2
      err=np.linalg.norm(actual-pred);norms.append(err/t**3)
      assert err<1e14*t**3
      wrong=e-t*Z+(t*t/2)*B2
      assert np.linalg.norm(actual-wrong)>err*100
     errs.append(norms)
    print('PASS independent ordinary-half Fourier coefficient count',len(g),'exact vertical jet ratios',C,'lattice steps 6, derivative budgets and literal phase margin; numerical pushforward 30 solves; max normalized cubic error',max(max(x)for x in errs))

if __name__ == "__main__":
    main()
