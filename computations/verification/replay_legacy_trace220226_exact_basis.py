if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
from itertools import product
from math import gcd
import json,hashlib
P=(Path(__file__).resolve().parents[2]/'computations/verification/lineJ')
def nsw(m):
 a,b=1,0
 for _ in range(m):a,b=a+2*b,a+b
 return a,b
def params(m,a,b):
 h,y=nsw(m);nu=(a//2*pow(b//2,-1,h))%h
 if nu%2==0:nu+=h
 k=(b*nu-a)//(2*h); assert (b*nu-a)%(2*h)==0
 return dict(h=h,yp=y,nu=nu,k=k%b,psi0=y%b,psi1=(3*y-2*h)%b,b=b)
def autom(P):
 b=P['b']
 def step(s,n):return (((6*(s//b)-(s%b)+n*P['psi1'])%b)*b+((s//b+n*P['psi0'])%b))
 S={0};Q=[0]
 while Q:
  q=Q.pop()
  for n in range(b):
   s=step(q,n)
   if s not in S:S.add(s);Q.append(s)
 S=sorted(S);pos={s:i for i,s in enumerate(S)}
 maps=[]
 for n in range(b):
  v=[(pos[step(s,n)],(-P['k']*(P['psi0']*n*n+2*n*(s//b)))%b) for s in S]
  assert len({x for x,_ in v})==len(S)
  maps.append(v)
 return S,maps
def zpow(a,b):
 a%=b;v=[0]*(b//2);v[a%(b//2)]=1 if a<b//2 else -1;return v
def zero(b):return [0]*(b//2)
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,c):return [c*x for x in a]
def mul(a,b):
 n=len(a);v=[0]*n
 for i,x in enumerate(a):
  for j,y in enumerate(b):v[(i+j)%n]+=x*y*(1 if i+j<n else -1)
 return v
def conj(a):
 b=2*len(a);v=zero(b)
 for i,x in enumerate(a):v=add(v,scale(zpow(-i,b),x))
 return v
def zsum(e,b):
 v=zero(b)
 for x in e:v=add(v,zpow(x,b))
 return v
def inner(x,y,b):
 return zsum((y[i]-x[i] for i in x.keys()&y.keys()),b)
def apply(n,f,maps,b):return {maps[n][i][0]:(e+maps[n][i][1])%b for i,e in f.items()}
def zunit(a):return sum(x*x for x in a)==1
# b8 exact saved witnesses, all sectors
B=json.load(open(P/'logs/sectors_exact.json'))['cases'];cnt=0
for key,V in B.items():
 m,a=map(int,key.split(','));p=params(m,a,8);assert p==V['params'];S,M=autom(p);assert S==V['states'] and len(S)==16
 Fv={int(k):dict(enumerate(v)) for k,v in V['f_exponents'].items()};assert sorted(Fv)==[0,2,4,6]
 for k,f in Fv.items():
  for n in range(8):
   assert apply(n,f,M,8)=={s:(v+k*n)%8 for s,v in f.items()};cnt+=1
  for l,g in Fv.items():assert inner(f,g,8)==([16,0,0,0] if k==l else zero(8))
  raw=mul(zpow(-f[0],8),zsum(f.values(),8))
  assert raw==V['c'][str(k)]['c_times16']
  assert sum(x*x for x in raw)==64 and sum(x!=0 for x in raw)==1
 for i in range(16):
  v=zero(8)
  for f in Fv.values():v=add(v,mul(zsum((-e for e in f.values()),8),zpow(f[i],8)))
  assert v==[16,0,0,0]
for m in (9,15,21,27):
 for k in (0,2,4,6):
  a=B[f'{m},2']['c'][str(k)]['c_times16'];b=B[f'{m},-2']['c'][str((k+4)%8)]['c_times16']
  assert a==scale(conj(b),1 if k in (2,6) else -1)
  if k in (2,6):assert a==[8,0,0,0]
print('b8 exact actions',cnt,'sector sign relations',16)
# b16 exact blocks and J coordinate norm squared
Q=P/'J3/logs/blocks16_exact.json'
assert hashlib.sha256(Q.read_bytes()).hexdigest()=='814e4659b8868391df0bffd3ab509d1dcde1e878b43bc6fca06a52ffde073960'
A=json.load(open(Q))['cases'];cnt=0;uniq=set(); norms=Counter()
for key,V in A.items():
 m,a=map(int,key.split(','));p=params(m,a,16);assert p==V['params'];S,M=autom(p);assert len(S)==64 and S[0]==0
 fs=[];assert len(V['blocks'])==8
 for B in V['blocks']:
  f,g=[{int(k):v for k,v in B[t].items()} for t in ('f1','f2')];vs=[f,g];fs+=vs
  assert len(f)==len(g) and len(f) in (32,64)
  for n in range(16):
   A_n=B['act'][str(n)]; assert sorted(A_n['perm'])==[0,1]
   for j in range(2):
    tgt=vs[A_n['perm'][j]]; exp=A_n['exps'][j]
    assert apply(n,vs[j],M,16)=={i:(e+exp)%16 for i,e in tgt.items()};cnt+=1
  uniq.add((a,tuple((tuple(B['act'][str(n)]['perm']),tuple(B['act'][str(n)]['exps'])) for n in range(16))))
  J=B['J_times_nrm']
  total=zero(16)
  for i,j in product(range(2),repeat=2):
   expected=scale(mul(zpow(-vs[i][0],16) if 0 in vs[i] else zero(16),zsum(vs[j].values(),16)),64//len(vs[i]))
   assert J[i][j]==expected
   total=add(total,mul(expected,conj(expected)))
  assert total[1:]==[0]*7 and total[0]<=1024
  norms[total[0]]+=1
 for i,f in enumerate(fs):
  for j,g in enumerate(fs):assert inner(f,g,16)==([len(f)]+[0]*7 if i==j else zero(16))
 for i in range(64):
  v=zero(16)
  for f in fs:
   if i in f:v=add(v,scale(mul(zsum((-e for e in f.values()),16),zpow(f[i],16)),64//len(f)))
  assert v==[64]+[0]*7, (key,i)
print('b16 exact actions',cnt,'distinct factors',len(uniq),'J Frobenius squared numerators /4096',norms)
