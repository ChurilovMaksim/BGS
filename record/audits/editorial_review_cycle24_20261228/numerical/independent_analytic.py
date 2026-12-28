#!/usr/bin/env python3
"""Independent Fourier Taylor and analytic Line H operator-envelope replay, no dense products."""
import sys,json,time,argparse
from flint import arb,acb,ctx
from fractions import Fraction as Q
ctx.prec=192
p=argparse.ArgumentParser();p.add_argument('--negative',action='store_true');p.add_argument('--out',required=True);a=p.parse_args()
def ck(ok,msg):
 if not ok: raise ArithmeticError(msg)
def fmt(x):return x.str(45,radius=True)
def A(v):return arb(v.numerator)/v.denominator
r={0:Q(1),1:Q(1,2),-1:Q(1,2),7:Q(-1,2),-7:Q(-1,2),6:Q(-1,4),-6:Q(-1,4),8:Q(-1,4),-8:Q(-1,4)}
C={k:(Q(1,2)*(abs(k)==7)+r.get(k,Q(0))/10-Q(1,10)*(k==0), -(r.get(k-1,Q(0))-r.get(k+1,Q(0)))/200) for k in range(-9,10)}
C={k:v for k,v in C.items() if any(v)}
ck(0 not in C and all(C[-k]==(v[0],-v[1]) for k,v in C.items()),'real kick')
L=90
B={k:acb(-2*A(y),2*A(x)) for k,(x,y) in C.items()}
S={0:acb(1)};term={0:acb(1)}
for j in range(1,L+1):
 T={}
 for n,x in term.items():
  for k,v in B.items():T[n+k]=T.get(n+k,acb(0))+x*v
 term={n:x/j for n,x in T.items()}
 for n,x in term.items():S[n]=S.get(n,acb(0))+x
lam=3+2*arb(2).sqrt();rho=arb('.85');beta=arb('3.5');c0=1/(lam-1/lam);pi=arb.pi()
a0=2*pi*c0*rho/7;a1=a0+beta/lam/7
def exp_err(w):
 M=sum(abs(v)*(w*abs(k)).exp() for k,v in B.items()); q=M/(L+2);ck(q<1,'Taylor geometric tail')
 return M**(L+1)/arb(L+1).fac()/(1-q)
e0=exp_err(arb(0));e1=exp_err(a1);eb=exp_err(a0)
Nmax=150;Rmax=40
weights={n:abs(S.get(n,acb(0)))+e0 for n in range(-Nmax,Nmax+1)}
def tail(w,e):return sum(abs(v)*(w*abs(n)).exp() for n,v in S.items() if abs(n)>Nmax)+e
tailT=tail(a1,e1);tailB0=tail(a0,eb)
def calc(typ):
 Rc=arb(2) if typ=='V' else arb('1.5')
 parity=0 if typ=='V' else 1
 nrange=range(-2*Rmax+parity,2*Rmax+1,2)
 core=[c for c in nrange if abs(c)<=4 ] if typ=='V' else [c for c in nrange if abs(c)<=3]
 def deg(c):return (24 if abs(c)>2 else 30) if typ=='V' else (18 if abs(c)>1 else 22)
 def om(c):return (-beta*arb.max(arb(0),arb(abs(c))/2-Rc)).exp()
 def admissible(c,n):
  x=(arb(c)/2+arb(n)/7)/lam
  def nearest(v):
   f=int(float(v.mid())+.5) if v>=0 else int(float(v.mid())-.5)
   ck(abs(v-f)<arb('.5'),'rounded target interval exceeds nearest integer')
   return f
  if typ=='V':t=2*nearest(x)
  else:
   k=nearest(x-1/(2*lam));kk=nearest(x+1/(2*lam))
   if kk!=k+1:return None
   t=2*k+1
  return t,abs(x-arb(t)/2)/rho+1/lam
 def Mn(n,r):return (2*pi*c0*abs(arb(n)/7)*r).exp()
 thstar=(arb('.5')/rho if typ=='V' else arb('.5')/(lam*rho))+1/lam
 ck(thstar<1,'contractive map')
 tail1={c:arb(0) for c in core};tail2={c:arb(0) for c in core};delta_rows=[];Xrows=[];trace=arb(0);tot=0
 for c in nrange:
  dr=arb(0);xr=arb(0)
  for n,W in weights.items():
   pair=admissible(c,n)
   if pair is None:continue
   tgt,th=pair;ck(th<1,'letter contractive');tot+=1
   ratio=om(c)/om(tgt);amp=W*Mn(n,rho);hs=amp/(1-th**2).sqrt()
   trace+=ratio*amp/(1-th)
   if tgt not in core:dr+=ratio*hs
   elif c not in core:xr+=ratio*hs
   else:
    Ki=deg(tgt);Ko=deg(c)
    tail1[tgt]+=amp*th**Ki/(1-th**2).sqrt()
    # choose directed upper minimum (all valid radius bounds).
    bounds=[]
    shift=th-1/lam
    for rr in ('1.25','1.5','1.75','2','2.5','3','4'):
     z=arb(rr);g=shift+z/lam
     hs2=sum(g**(2*l) for l in range(Ki))*z**(-2*Ko)/(1-z**(-2))
     bounds.append((W*Mn(n,z*rho)*hs2.sqrt()).upper())
    tail2[tgt]+=min(bounds)
  tf=om(c)*(beta*(arb(abs(c))/(2*lam)+arb('.5'))).exp()
  dr+=tf*tailT/(1-thstar**2).sqrt(); trace+=tf*tailT/(1-thstar)
  delta_rows.append(dr);Xrows.append(xr)
 # Excluded lattice centers start at >=Rmax+1/2, both parities bounded.
 B0=sum(W*Mn(n,rho) for n,W in weights.items())+tailB0
 B1=sum(W*Mn(n,rho)*(beta*abs(arb(n)/7)/lam).exp() for n,W in weights.items())+tailT
 g1=beta;g2=beta*(1-1/lam);cmin=arb(Rmax)+arb('.5')
 def geo(g,pw):return 2*(-pw*g*cmin).exp()/(1-(-pw*g).exp())
 far2=2*((g1*Rc).exp()**2*geo(g1,2)*B0**2+beta.exp()*geo(g2,2)*B1**2)/(1-thstar**2)
 farT=((g1*Rc).exp()*geo(g1,1)*B0+(beta/2).exp()*geo(g2,1)*B1)/(1-thstar)
 v={'delta1':sum(x**2 for x in tail1.values()).sqrt(),'delta2':sum(x**2 for x in tail2.values()).sqrt(),'Delta':(sum(x*x for x in delta_rows)+far2).sqrt(),'Xnorm':sum(x*x for x in Xrows).sqrt(),'trace_norm':49*(trace+farT),'far2':far2,'letters':tot,'dimension':49*sum(deg(c) for c in core)}
 ck(v['dimension']==(6762 if typ=='V' else 3920),'exact dimensions')
 cap=arb('10672.622' if typ=='V' else '1106.332')
 if a.negative and typ=='V':cap=arb('10672.621')
 ck(v['trace_norm']<cap,'trace envelope exceeds cap')
 return {k:fmt(x) if isinstance(x,arb) else x for k,x in v.items()}
out={'L':L,'Taylor_support':[min(S),max(S)],'weighted_errors':[fmt(x) for x in (e0,e1,eb)],'tailT':fmt(tailT),'tailB0':fmt(tailB0),'V':calc('V'),'E':calc('E')}
with open(a.out,'x') as f:json.dump(out,f,indent=2)
print('PASS independent Taylor Fourier and analytic V/E operator bounds')
