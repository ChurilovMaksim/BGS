if not __debug__:raise RuntimeError('nonoptimized only')
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json,re
B=Path(__file__).resolve().parent
P=B.parents[4]/'computations/verification/lineJ'
tight=json.load(open(B/'tightened_existing.json'))
manifest=json.load(open(B/'trace223_full_manifest.json'))
meta=json.load(open(B/'build_metadata_index.json'))
import hashlib
classes=['1:3','2:1','0:1','1:2','1:5','0:3','1:0','0:2']
# Exact arctan alternating series Machin formula.
def atan_interval(q,N=100):
 terms=[(-1)**k*F(1,(2*k+1)*q**(2*k+1)) for k in range(N)]
 p=sum(terms);n=p+(-1)**N*F(1,(2*N+1)*q**(2*N+1))
 return min(p,n),max(p,n)
a,b=atan_interval(5);c,d=atan_interval(239)
pi0=16*a-4*d;pi1=16*b-4*c
from math import factorial
def cos_bounds(x0,x1):
 def at(x):
  t=sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(24))
  n=t+x**48/factorial(48)
  return min(t,n),max(t,n)
 return at(x1)[0],at(x0)[1] # x range in [0,pi/2], monotonic
def outward(L,U,den=10**14):
 return F(L.numerator*den//L.denominator,den),F(-((-U.numerator*den)//U.denominator),den)
cos={k:outward(*cos_bounds(pi0*k/7,pi1*k/7)) for k in (1,2,3)}
def nsw(m):
 a,b=1,0
 for _ in range(m):a,b=a+2*b,a+b
 return a,b
def Wb(m,a):
 h,y=nsw(m); nu=(a//2*pow(4,-1,h))%h
 if nu%2==0:nu+=h
 ts=[j*y%7 for j in range(1,7) if gcd(nu+(2*h//7)*j,2*h)==1]
 out={};hists={}
 for C in classes:
  p,q=map(int,C.split(':'));N=(p*p-2*q*q)%7
  hist=[0]*7
  for t in ts:hist[(pow(t,-1,7)*N)%7]+=6
  hists[C]=hist
  if N==0:L=U=F(6*len(ts),49)
  elif len(ts)==6:L=U=F(6,49)
  else:
   omitted=(set(range(1,7))-set(ts)).pop();k=(pow(omitted,-1,7)*N)%7;k=min(k,7-k)
   l,u=cos[k];L=l*F(12,49);U=u*F(12,49)
  out[C]=(L,U)
 return out,hists
# Build exact conservative radii trace-norm bounds from archived records.
top={2:{'2:1':4,'0:1':0,'1:3':6},-2:{'2:1':0,'0:1':4,'1:3':2}}
Rtop={'2:1':F('.8'),'0:1':F('.9'),'1:3':F('1')}
MU={'2:1':F('1.28359524'),'0:1':F('1.2624308'),'1:3':F('1.2837144')}
MSU=F('1.9154753');XI=F('2.4586893');GROW=F('1.0184224');H0=F('1506.18');CW=F('0.8443062870')
assert GROW*(1+pi0/100000000000)<F('1.018422463') # trivial margin, actual sqrt2 lower later
from math import isqrt
S=10**60;sl=F(isqrt(2*S*S),S);sh=sl+F(1,S);lamlo=(1+sl)**2
assert XI/(1+sh)>GROW
assert CW<cos_bounds(F('1.131054119')/2,F('1.131054119')/2)[0]
assert 6*F('1.130677114')>2*pi1
blocks={}
for a in (2,-2):
 for b,C in enumerate(classes):
  R=[]
  for s in (0,2,4,6):
   def norm_fresh(typ):
    name=f'{typ}_{a}_s{s}.json'
    md=manifest['builders'][name[:-5]]; fresh=B/next(x['path'] for x in meta.values() if x['sha256']==md['fresh_metadata_sha256']); assert hashlib.sha256(fresh.read_bytes()).hexdigest()==md['fresh_metadata_sha256']
    old=json.load(open(P/'data/cert'/name))['trace_norm']; now=json.load(open(fresh))['trace_norm']
    assert now==old
    return F(str(now))*(1+F(1,10**12))
   TV=norm_fresh('V');TE=norm_fresh('E')
   if top[a].get(C)==s:RV=Rtop[C]
   else:
    v=json.load(open(P/'logs/cert'/f'V_{a}_s{s}_b{b}_rest.json'));assert v['certified'];RV=F(tight[f'V_{a}_s{s}_b{b}_rest']['R'])
   e=json.load(open(P/'logs/cert'/f'E_{a}_s{s}_b{b}_rest.json'));assert e['certified'];RE=F(tight[f'E_{a}_s{s}_b{b}_rest']['R'])
   assert max(RV,RE)*MSU<XI
   R.append((RV,TV,RE,TE))
  blocks[a,C]=R
# table displayed K_j read exact decimals
md=(P.parents[2]/'mathematics/fixed-map/lineJ_d7_twisted_coefficient.md')
# parents[2] is /tmp/bgs-audit-main? P /tmp/.../computations/verification/lineJ
text=md.read_text()
table={}
for l in text.splitlines():
 m=re.match(r'\| (\d+) \|(?: yes)?\s*\| ([\d.]+) \| (\d+) \| ([\d.]+) \| (\d+) \|',l)
 if m: j,w,m0,k,m1=m.groups();table[int(j)]=(int(m0),F(k),int(m1))
assert len(table)==28,len(table)
# normalized lower bound for D7/(xi^m); direct rational, no cancellation rounding
def check(m,W):
 def E(a,C):return sum(rv**(m-1)*tv+re**(m-1)*te for rv,tv,re,te in blocks[a,C])/6
 tops={C:MU.get(C,F(0))**m/2 for C in classes}
 eps={(a,C):E(a,C) for a in (2,-2) for C in classes}
 err=sum(W[C][1]*(MSU**m*eps[a,C]/2+H0*(tops[C]+eps[a,C])) for a in (2,-2) for C in classes)
 sq=sum(6*(F(6,7)*sum(tops[C]+eps[a,C] for C in classes))**2 for a in (2,-2))
 q=XI**m
 bracket=CW*W['2:1'][0]/2-W['0:1'][1]/2*(MSU*MU['0:1']/XI)**m-err/q
 cm2=(1-lamlo**(-m))**2
 return 4*cm2*bracket-2*sq/q
n0=n1=0
for j,(m0,K,m1) in sorted(table.items()):
 W,H=Wb(j+336,2); Wm,Hm=Wb(j+336,-2)
 for C in classes:
  assert Hm[C]==[H[C][(-k)%7] for k in range(7)]
  assert Wb(j+504,2)[1][C]==H[C]
 assert W['1:2'][0]==W['1:5'][0] and W['1:2'][0]>=F(30,49)
 # no hidden rounding; conservative input slightly weaker than original certificates
 C0=check(m0,W);n0+=C0>=K
 C1=check(m1,W)*GROW**m1/m1;n1+=C1>=1
 print(j,m0,float(C0),float(K),m1,float(C1),flush=True)
print('tightened radius M0,M1 pass counts',n0,n1)

assert n0==n1==28
