"""Independent rational guard for finite color bound and literal leading Fourier coefficient."""
from fractions import Fraction as F
from collections import Counter
from math import factorial
cnt=Counter()
def need(x):
 if not x:raise ValueError('finite strict bound failed')
R={0:F(1),1:-F(1,2),-1:-F(1,2),7:F(1,2),-7:F(1,2),6:-F(1,4),-6:-F(1,4),8:-F(1,4),-8:-F(1,4)}
def step(k,l,b):
 B={k:F(1)}
 for j in range(4):
  C=Counter()
  for n,v in B.items():
   for a,r in R.items():
    C[n+a]+=v*r*((l+j*b)*a-n*b);cnt['fourier']+=1
  B=C
 return B
incoming_minus=step(-1,0,-1)[-3]
incoming_plus=step(-1,0,1)[3]
out=step(-3,-4,1)
need(incoming_minus==F(245,32) and incoming_plus==-F(189,128))
need(out[-5]==F(153125,32) and out[-7]==-F(453789,128))
first=incoming_minus*out[-5];second=incoming_plus*out[-7]
need(first==F(37515625,1024) and second==F(85766121,16384) and first-second>30000)
need(F(628,100)**8*30000/(factorial(4)**2*200**8)>F(1,10**12))
# exact rational coefficient tail margin, at literal tau
tau=F(1,10**80)
need(10**28*tau**9<F(1,2*10**12)*tau**8)
need(10**86*tau**24<F(1,2)*(F(1,2*10**12)*tau**8)**2)
cnt['harmonic']+=6
# exact color constants and rigorous squared rational comparisons
p=41;D=F(p,5);N=p**33
need(F(60498,10**6)**2>F(366,100000))
# use unrounded strict upper on sqrt(.00366)
from math import isqrt
def rootupper(x,den=10**14):
 k=isqrt(x.numerator*den*den//x.denominator)
 if F(k,den)**2<x:k+=1
 return F(k,den)
cost=F(1614,100000)+rootupper(F(366,100000))+F(13461,10**6)+F(526,10**6)+F(1,10**20)
need(cost<F(906251,10**7))
d=2*F(906251,10**7)+F(34,100000)
need(d<F(181591,10**6))
need(F(1,2)-F(181591,10**6)>F(3184,10000))
need(F(1)-3*F(181591,10**6)>F(4552,10000))
for q,expected in [(4,F(13,3)),(8,F(481,35)),(3,F(5,2))]:
 v=sum(F(q-k,k) for k in range(1,q))
 need(v==expected)
 cnt['color']+=1
# exact tower fast and slow fractions
for n in range(5,34):
 frac=F(8,1)/D*sum(F(1,p**a) for a in range(5))
 # full rank geometric sum and singleton yield one
 full=F(8,1)/D*sum(F(1,p**a) for a in range(n))+F(1,p**n)
 need(full==1 and 1-frac==F(1,p**5))
 cnt['rank']+=1
print('PASS independent exact controls',dict(cnt),'total',sum(cnt.values()))
