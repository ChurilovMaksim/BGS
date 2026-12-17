#!/usr/bin/env python3
from fractions import Fraction as F
from math import isqrt

def ck(x,label):
    if not x: raise ArithmeticError(label)
def up(x):
    P=10**70
    return F(isqrt(x.numerator*P*P//x.denominator)+1,P)
def matrix(x):
    return [[F(z) for z in r.split()] for r in x.split(';')]
R=matrix('3.38471e-9 2.93092e-9 2.47276e-8;2.93092e-9 2.33686e-8 5.39286e-8;2.47276e-8 5.39286e-8 7.85266e-7')
S=matrix('3.883e-12 7.552e-13 1.1430e-11;7.552e-13 3.571e-10 1.4610e-10;1.1430e-11 1.4610e-10 6.598e-9')
M=matrix('1.0269e-8 4.00e-13 3.50e-12;4.00e-13 7.44e-12 1.806e-10;3.50e-12 1.806e-10 1.1477e-6')
def transfer(G,bins=1024):
    out=F(0)
    for i in range(bins):
        u,v=F(i,bins),F(i+1,bins)
        P2=(F('.153')+F('.007293')+(1-u*u)*F('.018131'))**2+F('2.159')**2*v*v
        M2=sum(G[a][b]*v**(a+b) for a in range(3) for b in range(3))
        out+=up(P2*M2)
    return 24*out/bins

eR,eS,eM=[transfer(x) for x in (R,S,M)]
ck(eR<F('.0140'),'directed regular plus negligible seam (spare >1e−4)')
ck(eS<F('.00116'),'one-caustic raw directed Gram')
ck(eM<F('.01448'),'multi-caustic raw directed Gram')
ck(eS+eM<F('.01565'),'no overlap in combined allowance: triangle')
p=41;N=p**33;T=5*p**32
rP=F(1,p**24)+F(1325,N)
amp=up(F(N**3,10**160))
sig4=up(up(F('1.443')))
Pcap=up(F(2*8*265))*2*p*up(F(p))*amp*F('1.151')
ck(Pcap<30000,'exact exceptional single-mode restricted op bound')
D4=60000*up(up(rP))
D2=2*sig4*up(up(rP))
pi=F('3.14159265')
df=F('2.159')
rare_v=28*up(rP)*(df+2*F('.153'))
rare_B=3*up(rP)*up(F('1.443'))*sum(F(1,h) for h in range(1,101))/pi
H=sum(F(1,h) for h in range(1,101))
dL=4*D4*sig4*2*H*(F(22,7)/F('1.7320508'))/(2*pi)**2
ck(dL<F('.000027'),'exceptional projection propagation to Llin')
ck(24*F('.007293')*up(F('.001943'))<F('.00772'),'direct B0 source')
ck(24*F('.00742')*(F('.007293')+F(2,3)*F('.018131'))<F('.00346'),'whole outer B0+Q term including exceptional projection on Llin')
dS=D2/(2*pi)**2*up(2*(sum(F(1,h**4) for h in range(1,101))))
rkQ=4*14*F('.064')*dS*(F(2,3)*F('.160')+F(1,4)*F('2.159')+F(8,15)*F('.018131'))
ck(rare_v+14*rare_B+rkQ<F('.000001'),'rare exceptional endpoint, Born, and Q propagation charges')
kclock=[11,12,13,14]
floor=list(map(F,('0.4748','0.4747','0.4862','0.5079')))
qsrc=list(map(F,('0.008853','0.009869','0.010885','0.012066')))
e13=F('.02060')
ecommon12=sum(map(F,('.015785','.00772','.00346','.023364','.0140','.01565')))
warnings=F('.000001')
q=[a-k*e13/13-k*ecommon12/12-b-warnings for k,a,b in zip(kclock,floor,qsrc)]
ck(ecommon12==F('.079979'),'all constant sectors paid exactly once')
ck(all(x>0 for x in q),'positive lower bounds before squaring')
W=[3600,19600,11664,784]
V=sum(F(w,1681)*x*x for w,x in zip(W,q))
ck(V>F('2.86946')>F(8,3),'full physical canonical band exceeds 8/3 from four actual clocks')
print('k12 directed scalar Woff:', *(float(v) for v in (eR,eS,eM,eS+eM)))
print('k12 common budget:', float(ecommon12))
print('exact Re q clock lowers:', '; '.join(str(x) for x in q))
print('display Re q clock lowers:', [float(x) for x in q])
print('exact energy lower:',V)
print('display energy lower:',float(V))
print('PASS literal original N=41^33 fixed-map canonical four-clock lower; no conclusion as N→∞.')
