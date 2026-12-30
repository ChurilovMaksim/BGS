#!/usr/bin/env python3
import json, math, itertools
from fractions import Fraction as F
import numpy as np
R=np.random.default_rng(433);u=F(5,41);ds=[];dsmall=[];wc=[]; count=0
def ck(b,key):
 if not b: raise ArithmeticError(key)
for j in range(11,15):
 v=j*u; B=v/200;x=u*B;K=(1-B/82)*8*u*(1-x)*(1-(j+6)*x/2)*(1-F(7,2)*(j-1)*x/(1-x))-F(15,164); D=lambda W:K*(1-B/82)-F(44,7)*v*W
 ds.append(D(F(43,1000))); dsmall.append(D(F(39,10**6)));wc.append(16*(1-4*abs(v-F(3,2)))**2)
ck(min(dsmall)>F(82,100),'n31'); mu=sum(w*d*d for w,d in zip(wc,ds));lo=sum(w*(d-F(1,20))**2 for w,d in zip(wc,ds));lo41=sum(w*(F(82,100)-F(36,100))**2 for w in wc)
ck(mu>F(403856,100000) and lo>F(31678,10000) and lo41>F(448,100),'actual margins')
for N,p,z,zinc in [(41,F(2,3),F(1,5),F(3,20)),(1681,F(1,100),F(1,40),F(3,200))]:
 for j in range(11,15):
  ck(z*z*200/(4*(j*u)**2)>p and zinc*zinc*200*N/(4*(j*u)**2)>p,'bracket_exp');ck((j*u)**2/400<F(3,400),'mesh_drift')
 x=p*N;series=sum(x**k/math.factorial(k) for k in range(70));ck(series>3200*(N+1),'strict_failure_ratio')
for n in [3,5,7]:
 Z=R.normal(size=(n,n))+1j*R.normal(size=(n,n));U=np.linalg.qr(Z)[0];W=[np.linalg.matrix_power(U,j) for j in range(16)];Fs=[np.trace(y)/n for y in W]; Hs=[]
 for i in range(n):
  H=np.zeros((n,n),complex);H[i,i]=1;Hs.append(H)
  for j in range(i+1,n):
   H=np.zeros((n,n),complex);H[i,j]=H[j,i]=1/np.sqrt(2);Hs.append(H.copy());H[i,j]=1j/np.sqrt(2);H[j,i]=-1j/np.sqrt(2);Hs.append(H)
 for m in range(1,14):
  f2=0j;sq=0
  for H in Hs:
   D1=1j*H@U;D2=-H@H@U; V=np.eye(n,dtype=complex);A=np.zeros_like(V);B=np.zeros_like(V)
   for _ in range(m):V,A,B=V@U,A@U+V@D1,B@U+2*A@D1+V@D2
   f2+=np.trace(B)/(2*n**2);sq+=abs(np.trace(A).real/n)**2/n
  target=-m/2*(Fs[m]+sum(Fs[j]*Fs[m-j] for j in range(1,m)));ck(abs(f2-target)<4e-11,'split_join');ck(sq<=(m/n)**2+1e-12,'directional_bracket');count+=1
print(json.dumps({'means2':float(mu),'path_n_2_to_32':float(lo),'path_n1':float(lo41),'independent_generator_brackets':count,'scope':'finite native transfer arithmetic and complex Brownian generator guards'},indent=2))
