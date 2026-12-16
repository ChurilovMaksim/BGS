#!/usr/bin/env python3
"""Exact rational outward replay for TRACE-805's fourth native word coefficient."""


def main():
    from fractions import Fraction as Q
    from collections import defaultdict
    d={0:Q(1,200),-1:Q(-1,400),1:Q(-1,400),-7:Q(1,400),7:Q(1,400),-6:Q(-1,800),6:Q(-1,800),-8:Q(-1,800),8:Q(-1,800)}
    def plus(*ds):
     o=defaultdict(Q)
     for dd in ds:
      for a,v in dd.items():o[a]+=v
     return {a:v for a,v in o.items() if v}
    def conv(x,y):
     o=defaultdict(Q)
     for a,v in x.items():
      for b,w in y.items():o[a+b]+=v*w
     return {a:v for a,v in o.items() if v}
    D=lambda dd:{k:k*v for k,v in dd.items()}
    sc=lambda c,dd:{k:c*v for k,v in dd.items()}
    pol={0:{0:Q(1)}}
    for n in range(4):pol={j:plus(conv(d,D(pol.get(j,{}))),sc(-n,conv(D(d),pol.get(j,{}))),conv(plus(sc(3,d),sc(4,D(d))),pol.get(j-1,{}))) for j in range(1,n+2)}
    def atan(q,N):
     S=sum(Q((-1)**n,(2*n+1)*q**(2*n+1)) for n in range(N)); e=Q(1,(2*N+1)*q**(2*N+1))
     return S-e,S+e
    a,b=atan(5,45);c,d=atan(239,18);w=(32*a-8*d,32*b-8*c)
    def add(A,B):return A[0]+B[0],A[1]+B[1]
    def mul(A,B):
     X=[a*b for a in A for b in B];return min(X),max(X)
    def times(A,r):return mul(A,(r,r))
    from math import factorial
    from functools import lru_cache
    @lru_cache(None)
    def trig(t,odd):
     t=(t+Q(1,2))%1-Q(1,2);lo,hi=times(w,t);x=(lo+hi)/2
     S=sum(Q((-1)**j,factorial(2*j+odd))*x**(2*j+odd) for j in range(31));e=(hi-lo)/2+Q(4)**(62+odd)/factorial(62+odd)
     return S-e,S+e
    a,b,c=2,1,5; s=Q(0),Q(0); ss=Q(0),Q(0)
    for tau,z in [(1,Q(2*c-1,14)),(-1,Q(2*c+1,14))]:
     lo,hi=Q(2*b-1,14),Q(2*b+1,14)
     for shift in range(-10,11):
      L=max((lo,0),(Q(2*a-1,84)+Q(shift,6)+z/6,Q(1,6)));U=min((hi,0),(Q(2*a+1,84)+Q(shift,6)+z/6,Q(1,6)))
      if L[0]==U[0]:raise ValueError('degenerate')
      if L>=U:continue
      for j,pp in pol.items():
       r=j-1
       for ar,P in pp.items():
        k=ar+3
        if k:
         for it,(e,f) in [(1,U),(-1,L)]:
          s=add(s,times(trig(k*e-z,1),tau*it*(-1)**j*P/k*(k*f-1)**r))
        else:
         m=U[0]-L[0];db=U[1]-L[1]
         s=add(s,times(trig(z,1),-tau*P*r*db))
         ss=add(ss,times(trig(z,0),-tau*P*m))
    w2=mul(w,w);Im=add(mul(w2,s),mul(mul(w2,w),ss)); ko=times(Im,Q(56,625));
    print(tuple(float(x) for x in Im),tuple(float(x) for x in ko))
    if not (Q(156778,10**8)<Im[0]<Im[1]<Q(156780,10**8)): raise ArithmeticError("Im I directed interval")
    if not (Q(140473,10**9)<ko[0]<ko[1]<Q(140476,10**9)): raise ArithmeticError("literal fourth coefficient interval")


if __name__ == '__main__':
    main()
