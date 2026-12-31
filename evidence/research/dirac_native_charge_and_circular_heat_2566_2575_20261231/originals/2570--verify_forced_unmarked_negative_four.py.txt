#!/usr/bin/env python3
"""All literal rate/entropy bounds plus direct enumeration of true bare toral windings with cyclic coherent affinely dechirped test words and both primitive exclusions. No huge Floquet diagonalization."""
from fractions import Fraction as Q
import numpy as np,itertools as it,math,json
from collections import Counter
cc=Counter();mx={}
def ck(x,k):
 if not x:raise AssertionError(k)
 cc[k]+=1
def near(x,y,k,tol=2e-8):
 t=float(abs(x-y));mx[k]=max(mx.get(k,0),t);ck(t<tol*(1+abs(y)),k)
def det(x,y):return int(x[0])*int(y[1])-int(x[1])*int(y[0])
L=np.array([[3,-4],[-2,3]],int);rng=np.random.default_rng(6252564)
def groups(m):
 A=np.linalg.matrix_power(L,m)-np.eye(2,dtype=int);h=abs(det(A[:,0],A[:,1]));B=np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]]);bag={(0,0)};tail=[(0,0)]
 while tail:
  x=tail.pop()
  for f in B.T:
   y=tuple((x+f)%h)
   if y not in bag:bag.add(y);tail.append(y)
 X=np.array(sorted(bag));lk={tuple(x):j for j,x in enumerate(X)};marks=np.zeros(h,int);size=np.zeros(h,int)
 for i,x in enumerate(X):
  if size[i]:continue
  t=x;orb=[]
  while lk[tuple(t)] not in orb:orb.append(lk[tuple(t)]);t=L@t%h
  marks[orb]=i;size[orb]=len(orb)
 return A,h,B,X,lk,marks,size
for m in (1,2,3,4):
 A,h,B,X,lk,marks,size=groups(m);wx=(X@A.T)//h;basis=B.T.copy()
 def char(z,x):return det(z,x)%h
 def chkey(z):return tuple(char(z,b) for b in basis)
 def chf(v):return np.exp(2j*np.pi*v/h)
 for N in ((3,5) if m<4 else (3,7)):
  kap=chf(np.array([0]*h));kap=np.exp((1j*np.pi/h)*np.array([(N*(int(l[0])*int(l[1])*h+det(l,x)))%(2*h) for l,x in zip(wx,X)]))
  z=(1,0);letters=[]
  for j in range(m):
   letters.extend([(np.array(z),(.6+.2j)/m),(-np.array(z),(-.17+.3j)/m)])
   z=L@z
  tot=sum(abs(w) for _,w in letters);letters=[(z,w/tot) for z,w in letters];s=.08
  words=[(np.array((0,0)),1+0j,0)]
  for k in range(1,4):
   for ww in it.product(letters,repeat=k):
    z=sum((v for v,_ in ww),np.array((0,0)));weight=(s**k/math.factorial(k))*math.prod(a for _,a in ww)
    words.append((z,weight,k))
  co={};rep={}
  for z,w,k in words:
   key=chkey(z);co[key]=co.get(key,0j)+w;rep[key]=z
  gam=sum((a*chf(np.array([det(rep[k],x)%h for x in X])) for k,a in co.items()),np.zeros(h,complex))/np.sqrt(h)
  beta=gam*kap;p=sum(beta);rv=sum(beta[size!=m])
  near(max(abs(beta[i]-beta[lk[tuple(L@x%h)]]) for i,x in enumerate(X)),0,'actual-bare-chirp-and-dated-frequency-fixture-cyclic')
  K=int(np.all((N*X)%h==0,axis=1).sum());store=[];keys=[]
  for i,v in enumerate(X):
   st=np.array([lk[tuple(y)] for y in (X+v)%h]);phi=tuple((N*det((A@b)//h,v))%h for b in basis);keys.append(phi)
   zz=np.sum(beta*beta[st].conj());cc1=cc2=0j
   for key,w in co.items():
    plus=tuple((u+k)%h for u,k in zip(key,phi));minus=tuple((u-k)%h for u,k in zip(key,phi))
    ph=chf(-det(rep[key],v)%h)
    cc1+=co.get(plus,0)*w.conjugate()*ph;cc2+=co.get(minus,0)*w.conjugate()*ph
   near(zz,kap[i].conjugate()*cc1,'forced-bare-polarization-shift-on-every-real-toral-displacement')
   if abs(zz-kap[i].conjugate()*cc2)>.0000001:cc['wrong-conjugate-shift-sign-detected']+=1
   bad=(size<m)|(size[st]<m);same=(~bad)&(marks[st]==marks);cross=(~bad)&(~same)
   a=beta*beta[st].conj()
   store.append((zz,a[bad].sum(),a[same].sum(),a[cross].sum()))
  cnt=Counter(keys);ck(all(v==K for v in cnt.values()),'actual-perfect-polarization-image-each-fiber-exact-K')
  C=np.array(store);near(C[:,1].sum(),abs(p)**2-abs(p-rv)**2,'signed-global-both-improper-shores')
  near(C[:,2].sum(),m*np.sum(abs(beta[size==m])**2),'actual-global-full-primitive-same-orbit-mass')
  for rad in (0,1,2,3):
   S={chkey(z) for z,w,k in words if k<=rad};far=np.array([t not in S for t in keys]);inside=~far
   tail=K*sum((2*s)**k/math.factorial(k) for k in range(rad+1,19))
   ck(sum(abs(C[far,0]))<=tail+1e-10,'whole-forced-outside-bound-no-full-group-factor')
   near(C[far,3].sum(),C[far,0].sum()-(abs(p)**2-abs(p-rv)**2-C[inside,1].sum())-(m*np.sum(abs(beta[size==m])**2)-C[inside,2].sum()),'true-far-primitive-by-signed-global-minus-inside-each-exclusion')
   if far.sum() and abs(C[far,3].sum()+m*np.sum(abs(beta[size==m])**2))>.01:cc['zero-displacement-must-not-be-subtracted-twice']+=1
def exlower(x,n):return sum(x**j/math.factorial(j) for j in range(n+1))
def exupper(x,n):return exlower(x,n)+x**(n+1)/math.factorial(n+1)/(1-x/(n+2))
a=Q(1151,1000);e=exupper(Q(1),15)
ck(e*2*a*Q(3,1000)*20<Q(38,100) and 2*a*Q(3,1000)*20<Q(14,100),'factorial-geometric-tail-literal-domain')
ck(Q(641)*e<exlower(Q(374,50),50),'directed-binomial-exponent-.374m')
ck(exupper(Q(3,5),16)*Q(38,100)<Q(7,10),'directed-far-exponent-vs-.03')
ck(Q(6,1)*Q(14,10**6)<Q(1,1000) and exlower(Q(14),40)>10**6,'all-polynomial-costs-in-signed-exclusion-become-negligible')
for n in range(33,49):
 N=41**n;m0=(5*N+3)//4;s=Q(N,10**80)
 ck(s<Q(3,1000) and m0>10**6 and m0>N,'all-sixteen-genuine-levels-including-first-after-strong-collapse')
ck(Q(41**49,10**80)>Q(3,1000),'scope-adverse-level49-outside-proved-range')
print(json.dumps(dict(source='7f0139110c57c73f37dc48a0754da7ff60a35b601a1f757ba52ff5a0b71424b6',status='PASS',checks=dict(cc),total=sum(cc.values()),max_error=mx),indent=2,sort_keys=True))
