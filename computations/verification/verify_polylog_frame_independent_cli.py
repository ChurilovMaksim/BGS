#!/usr/bin/env python3
"""Exact four-phase fourth moments and adverse dependence, plus direct filter norm checks."""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import ceil,cos,log,pi,sin
if __name__=="__main__":
    S=(1,1j,-1,-1j)
    n=0
    for u in product((1,1+1j,-1+2j),repeat=3):
        nn=sum(int(t.real*t.real+t.imag*t.imag) for t in u)
        p4=sum(int(t.real*t.real+t.imag*t.imag)**2 for t in u)
        T0=T1=T2=0
        for v in product(S,repeat=3):
            q=sum(a.conjugate()*b for a,b in zip(u,v))
            w=int(q.real*q.real+q.imag*q.imag)
            T0+=w;T1+=w*w
            # Independently average the auxiliary quartet AND use integer arithmetic
            # for the real-small-ball event Re(w x)>=1/4 at squared-normalized scale.
            T2+=sum(16*int((h*q).real)**2>=nn for h in S)
        assert F(T0,64*nn)==1 and F(T1,64*nn*nn)==2-F(p4,nn*nn)
        assert F(T2,256)>=F(3,256)>F(1,100)
        n+=1
    # Repeated column has perfectly admissible marginal fourth moment, yet rank 1 for every draw.
    for v in product(S,repeat=3):
        assert abs(v[0]*v[1]-v[1]*v[0])==0 and 1+abs(v[2])**2==2
    for dim in (311,961,3001):
      L=max(1,int(log(dim)));D=dim/(2*pi*L);l=ceil(4*dim/D)
      for T in (1.3,2,4):
        p=ceil((4*T+5)*log(dim)/(2*log(8)))
        for i in range(1,128):
          z=D+(dim/2-D)*i/127
          val=abs(sin(pi*l*z/dim)/(l*sin(pi*z/dim)))
          assert val<1/8+1e-12
          assert 2*dim**3*val**(2*p)<=2*dim**(-4*T-2)
    print(n,'exact fourth-moment/small-ball, 64 fully-dependent rank-loss cases; 1143 direct far kernel checks')
