#!/usr/bin/env python3
"""Independent homoclinic jump complexity, exact local-bit polymer expansions, and profile packing."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
import itertools,math,cmath,random
import mpmath as mp
import numpy as np
mp.mp.dps=75
def need(k,m):
 if not k:raise RuntimeError(m)
L=mp.matrix([[3,-4],[-2,3]]);T=L.T;la=3+2*mp.sqrt(2);ls=1/la;Ps=(la*mp.eye(2)-L)/(la-ls);Pu=mp.eye(2)-Ps
def modv(x):return mp.matrix([t-mp.nint(t) for t in x])
def norm(x):return max(abs(t) for t in x)
def orbit(k,t):
 k=mp.matrix(k)
 return modv(-(ls**t)*(Ps.T*k)) if t>=0 else modv((la**t)*(Pu.T*k))
def jumps():
 H={};ct=0;z=0
 for k in itertools.product(range(-18,19),repeat=2):
  if k==(0,0):continue
  ws=[orbit(k,t) for t in range(-14,16)];ds=[]
  for a,b in zip(ws,ws[1:]):
   d=T*a-b;r=tuple(int(mp.nint(c)) for c in d);need(norm(mp.matrix(r)-d)<mp.mpf('1e-64'),'exact centered jump alias');ct+=1
   if norm(a)<mp.mpf('0.009'):need(r==(0,0),'inactive nonzero jump');z+=1
   ds.append(r)
  h=tuple(ds);need(h not in H,'two bounded homoclinic recurrences share jump word');H[h]=k
 return len(H),ct,z
def polymer():
 rng=random.Random(729);tests=0;guards=0
 a=[-Ps@mp.matrix([1,0]),-Ps@mp.matrix([0,1])]
 for ell in (3,5,8):
  for seed in range(10):
   K=4;js=[ell*j for j in range(K)];ii=[rng.randrange(2) for _ in js];freq=[rng.uniform(.1,.45) for _ in js];phase=lambda bits:cmath.exp(-2j*math.pi*sum(b*f for b,f in zip(bits,freq)))
   bits=list(itertools.product([0,1],repeat=K));us=list(range(-20,js[-1]+21));cells=[[u for u in us if min(range(K),key=lambda j:abs(u-js[j]))==k] for k in range(K)]
   # Actual homoclinic local shifts of the bare cat, toy periodic smooth potential.
   def hvector(j,u):
    t=u-js[j];e=mp.matrix([int(ii[j]==0),int(ii[j]==1)])
    return modv(-(ls**t)*(Ps*e)) if t>=0 else modv((la**t)*(Pu*e))
   x={u:np.array([rng.random(),rng.random()]) for u in us};hp={(u,j):np.array([float(w) for w in hvector(j,u)]) for u in us for j in range(K)}
   psi=lambda v:.3*math.cos(2*math.pi*v[0])+.21*math.sin(2*math.pi*v[1])+.15*math.cos(2*math.pi*(v[0]+v[1]))
   def S(j,r,b):
    return sum(psi(x[u]-sum((hp[u,k]*b[k] for k in range(K) if abs(k-j)<=r),np.zeros(2)))-psi(x[u]) for u in cells[j])
   one=[[S(j,0,[int(k==j and b) for k in range(K)]) for b in (0,1)] for j in range(K)];Sinc={(j,r):max(abs(S(j,r,b)-S(j,r-1,b)) for b in bits) for j in range(K) for r in range(1,K)}
   for (j,r),z in Sinc.items():
    need(z<60*float(la)**(-ell*(r-.5)),'local polymer geometric tail lost');guards+=1
   v=[math.exp(sum(S(j,K,b) for j in range(K))) for b in bits]
   q=max(abs(sum(cmath.exp(-2j*math.pi*freq[j]*b)*math.exp(one[j][b]) for b in (0,1))/sum(math.exp(t) for t in one[j])) for j in range(K))
   bound=q**K*math.exp(sum(Sinc.values()))*math.prod(1+q**(-min(K,2*r+1))*math.expm1(s) for (j,r),s in Sinc.items())
   actual=abs(sum(w*phase(b) for b,w in zip(bits,v)))/sum(v);need(actual<=bound+1e-12,'polymer signed/positive denominator ratio');tests+=1
 return tests,guards
def profiles():
 rng=np.random.default_rng(42);c=0
 for _ in range(30):
  n=49;q=13;x=rng.random(n);w=rng.dirichlet(np.ones(n));f=np.exp(2j*np.pi*rng.random(n))*rng.random(n);B=np.exp(2j*np.pi*np.arange(-q,q+1)[:,None]*x)
  v=B@(w*f);s=.15;S=np.flatnonzero(abs(v)>=s);vals=[]
  for i in S:
   if all(abs(np.exp(2j*np.pi*(i-j)*x)@w)<=s*s/8 for j in vals):vals.append(i)
  need(len(vals)<=8/s**2,'profile Gram packing');c+=1
 return c
if __name__=='__main__':print('PASS independent homoclinic jump injectivity/inactive tests',jumps(),'; bit-local polymers and tail checks',polymer(),'; weighted profile Gram packings',profiles())
