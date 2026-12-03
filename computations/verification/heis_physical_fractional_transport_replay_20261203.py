"""Convolution, integer guards, and exact fractional transport inequalities."""
from fractions import Fraction as Q
import runpy
from pathlib import Path
from math import isqrt
from random import Random
def req(t,*m):
    if not t: raise ArithmeticError(m)
def up(q,d=10**14):
    q=Q(q); n=isqrt(q.numerator*d*d//q.denominator)
    return Q(n,d) if n*n*q.denominator==d*d*q.numerator else Q(n+1,d)
def expplus_lower(q,n):
    t=z=Q(1)
    for k in range(1,n+1): t*=Q(q,k);z+=t
    return z
d=runpy.run_path(str(Path(__file__).with_name('replay_ternary_post_heisenberg_interval_20261202.py')));L=d['L'];pi=Q(22,7)
mx=max(Q((i+1)**2,L**2)*d['hi'][i]/(d['WL']*(1-pi**2*Q(i+1-L,L)**2/6)**2) for i in range(L,3*L//2))
Wtilde=d['WL']/(L*d['G']**2)**2
tail=pi**2/(Wtilde*expplus_lower(Q(64,7),50))
req(mx<8 and tail<8,'sinc cap',mx,tail); print('smooth / edge sup bounds',float(mx),float(tail))
req(d['lo'][(12*L+10)//11]/d['WU']>Q(412,100),'inert positive mass')
# Check source constants and numeric bands including smallest sizes separately.
for j,cut in [(106,Q(43,100)),(107,Q(38,100)),(108,Q(10,100))]:
    a=Q(10753,10**6)*up(Q(1,27**(109-j)))
    b=Q(4684,10**6*27**(109-j))
    dr=up(a*a+20*a*b+Q(20,7)*b*b)
    cost=Q(3,16)*(125*a*a+40*a*b+Q(20,7)*b*b)
    amp=2*pi*up(24)*Q(3,16)*dr+up(8)*(up(Q(16,3))+up(Q(136,9)))*up(cost)
    # This elementary application is only needed above j=99.
    small=3**100 if j==106 else 3**j
    val=(up(Q(558784,10**6)+Q(20,small))+amp)**2-1+Q(20,small)
    req(val<-cut,'signed endpoint',j,val)
    print('j, Q/W upper',j,float(val))
# Fractional long endpoints in uniform bins with sparse rotated simple clocks.
rng=Random(1276); ntest=0
for n in (3,9,27,81):
    R=4*n//3
    for _ in range(135):
        sites=rng.sample(range(R),n); weights=[Q(rng.randrange(9),8) for i in sites]
        phase0=Q(rng.randrange(19),19*n); B=Q(rng.randrange(17),17*n)
        D=lambda z: min((z-B)%1,(B+Q(1,n)-z)%1) if (z-B)%1>Q(1,n) else Q(0)
        K=sum(weights);cost=sum(w*D((Q(i,R)+phase0)%1) for i,w in zip(sites,weights))
        req(K*K<=(1+Q(2*R,n))*K+4*R*cost,'fractional bin',R);ntest+=1
print('PASS fractional-bin cases:',ntest)
