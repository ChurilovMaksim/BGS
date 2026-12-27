"""Independent exact integer outward fixed-point enclosure of Line L carry certificate and explicit range."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import factorial,isqrt
import json
from pathlib import Path
S=10**500
def U(x):x=F(x);return -((-x.numerator*S)//x.denominator)
def D(x):x=F(x);return x.numerator*S//x.denominator
def mul(a,b):return (a*b+S-1)//S
def div(a,b):assert b>0;return (a*S+b-1)//b
def md(a,b):return a*b//S
def dd(a,b):assert b>0;return a*S//b
def powu(a,n):
 r=S
 while n:
  if n&1:r=mul(r,a)
  n//=2
  if n:a=mul(a,a)
 return r
def expu(a):
 # positive input upper; normalize to <=1 then use series plus tail <= 2/81!
 assert a>=0;k=0
 while a>S:a=(a+1)//2;k+=1
 t=S;r=S
 for j in range(1,81):t=(mul(t,a)+j-1)//j;r+=t
 r+=U(F(2,factorial(81)))
 for _ in range(k):r=mul(r,r)
 return r
def expd(a):
 assert a>=0;k=0
 while a>S:a//=2;k+=1
 t=S;r=S
 for j in range(1,81):t=md(t,a)//j;r+=t
 for _ in range(k):r=md(r,r)
 return r
def expneg_u(a):return div(S,expd(a))
# sqrt2 and pi definite rational bounds. Machin formula
R=10**130;slo=F(isqrt(2*R*R),R);shi=slo+F(1,R)
la=3+2*slo;lb=3+2*shi
def atan(q,N):
 t=sum((-1)**j*F(1,(2*j+1)*q**(2*j+1)) for j in range(N))
 u=t+(-1)**N*F(1,(2*N+1)*q**(2*N+1))
 return min(t,u),max(t,u)
a,b=atan(5,60);c,d=atan(239,20)
piup=16*b-4*c
C0up=1/(4*slo)
def bes(n):
 # J_n(1.8)>0, alternating terms decrease; even truncation upper, no transcendental
 x=F(9,10);term=x**n/factorial(n);su=term
 for j in range(1,41):
  term*=x*x/(j*(j+n));su+=(-1)**j*term
 return U(su)
J=[bes(n) for n in range(201)]
def weights(t,AM=60):
 ep=expu(t);seq=[J[0]];p=S
 for n in range(1,AM+1):p=mul(p,ep);seq.append(mul(J[n],p))
 q=mul(U(F(9,10)),ep);ratio=(q+AM+1)//(AM+2);assert ratio<S
 # same safe (overestimated by AM+1) tail as historical code
 term=(powu(q,AM+1)+factorial(AM)-1)//factorial(AM)
 tail=div(2*term,S-ratio)
 return seq,tail,seq[0]+2*sum(seq[1:])+tail
def run(fam,typ,k,rho,beta):
 rho=F(rho);beta=F(beta);c=C0up if fam==8 else C0up/2
 dev=(la/(2*(la-1))) if typ=='V' else 1/(2*(la-1))
 taus=[U(2*piup*c*rho/la**j+beta/la**(k-j)) for j in range(k)]
 theta=U(la**(-k)+dev/rho);assert theta<S
 z= D(2*beta*(1-la**(-k)));ez=expd(z);cot=div(ez+S,ez-S)
 CP=div(mul(cot,expu(U(2*beta*(dev+1))))*(1 if fam==8 else 64),S-mul(theta,theta))
 Rj=[];AK=CP
 for tt in taus:
  seq,tail,A=weights(tt);AK=mul(AK,mul(A,A))
  r={}
  for d in range(-50,51):
   s=sum(mul(seq[abs(n)],seq[abs(n-d)]) for n in range(-60,61) if abs(n-d)<=60)
   r[d]=s+2*mul(tail,A)
  Rj.append(r)
 v={(0,0):S}
 for j in range(k):
  nxt={}
  for (a,b),val in v.items():
   for e in (range(-6,7) if j<=k-3 else [0]):
    key=(b,e);dd0=e-6*b+a
    nxt[key]=nxt.get(key,0)+mul(val,Rj[j][dd0])
  v=nxt
 box=v[(0,0)]
 tail=0
 ex=expneg_u(D(14/C0up))
 for j in range(k-2):
  pr=S
  for i in range(k):
   _,_,At=weights(taus[i]+U(2/la**abs(j+1-i)))
   pr=mul(pr,mul(At,At))
  tail+=mul(ex,pr)
 IK=mul(CP,box+tail)
 target=F('1.28359') if fam==8 else F('1.4742')
 rate=F({(8,'V'):'1.26278',(8,'E'):'1.13642',(16,'V'):'1.392431',(16,'E'):'1.30276'}[fam,typ])
 assert F(IK,S)<=rate**(2*k)
 delta=(1-rate/target)/2
 eta=((1-delta/2)*target)**(2*k)/3-F(IK,3*S)
 assert eta>0
 # cW=10^-25.62 < 2.4e-26. 2.4e-26 is slightly BIGGER; suffices if c>=2.4e-26.
 ck=(eta/(6*F(AK,S)))**2
 assert ck>=F('2.4e-26')
 # Verify common q0=10^13.2 via weaker integer q=15,848,931,924,600.
 q=15848931924600
 qsqrt=F(isqrt(q*10**80),10**40)
 # exact weights w_j = (1+sqrt2)^(2j-(k-1)) + inverse
 al=1+slo;ah=1+shi
 w=[ah**abs(2*j-k+1)+al**(-abs(2*j-k+1)) for j in range(k)]
 good=None
 for fac in ('0.05','0.1','0.2','0.3','0.5','0.7','1','1.5','2','2.5','3'):
  s=F(fac)/w[0]
  pr=CP
  for j in range(k):
   _,_,A=weights(taus[j]+U(s*w[j]),200);pr=mul(pr,mul(A,A))
  T=mul(pr,expneg_u(D(2*s*qsqrt)))
  if F(T,S)<=eta:
   good=(fac,float(F(T,S)));break
 assert good
 print(fam,typ,'I upper',float(F(IK,S)),'A upper',float(F(AK,S)),'rate',float(rate),'delta',float(delta),'eta',float(eta),'c_k',float(ck),'T at q0',good,flush=True)
 return IK
for args in ((8,'V',15,'0.75','0.25'),(8,'E',14,'0.2','0.3'),(16,'V',14,'0.9','0.3'),(16,'E',14,'0.2','0.3')):run(*args)
