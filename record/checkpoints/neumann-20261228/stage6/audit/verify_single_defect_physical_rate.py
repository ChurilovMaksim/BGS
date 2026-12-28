#!/usr/bin/env python3
"""Directed true two-step jets, elementary contour/derivative margins and exhaustive single-defect interference collapse."""
from math import gcd,pi,sqrt
from fractions import Fraction as F
import numpy as np
from itertools import product
from verify_sparse_position_relation import native
from verify_lit_gauge_outliers_and_order import paths
def need(k,m):
 if not k:raise RuntimeError(m)
def physics():
 # Exact coordinate-frequency drift using all full symbol shifts, not just the surviving one.
 survivors=[]
 for l in range(-35,36):
  if not l:continue
  for a,b in product(range(-9,10),range(-1,2)):
   if abs(a)+abs(b)>9:continue
   if -24*l+4*a+3*b==0:survivors.append((l,a,b,-17*l+3*a+2*b))
   need(-24*l+b!=0,'outer kick spuriously reaches zero momentum')
 need(survivors==[(-1,-6,0,-1),(1,6,0,1)],'exact inner mode resolution')
 t=F(1,10**80);need(2**24*(28000*t)**2*9/(1-28000*t)<2*10**17*t*t,'all finite columns Taylor')
 need(F(5,10**8)*(6*10**13)**2*2*10**15*t/(1-6*10**13*2*10**15*t)<4*10**35*t,'projector variation')
 # Direct Fourier integral for g6,0 over both phase-space coordinates.
 n=193;q=(np.arange(n)/n)[:,None];p=(np.arange(n)/n)[None,:];r=lambda u:(1-np.cos(14*pi*u))*(1+np.cos(2*pi*u));al=np.arctan2(4,-3)
 g=np.cos(14*pi*q)+r(q)/10+r(q)*np.sin(2*pi*q)/100+r(q+.5)*np.cos(2*pi*p-al)/100-.1
 c=(g*np.exp(-2j*pi*6*q)).mean();need(abs(c+1/40+1j/400)<1e-14,'true sixth momentum-zero Fourier phase')
 vt=paths(-3,-4,1);z=((-3-4j)/5)**4;f=(2*pi)**4/(24*200**4)
 B=f*np.array([[z*float(vt[-1]),np.conj(z)*float(vt[1])],[z*float(vt[1]),np.conj(z)*float(vt[-1])]])
 us=np.linalg.eigvals(B);mu=us[us.imag>0][0];P=(B-mu.conjugate()*np.eye(2))/(mu-mu.conjugate());H=np.array([[0,(-48*pi*c).conjugate()],[-48*pi*c,0]])
 A=np.trace(H@P);cstar=48*pi*(complex(1/40,1/400)*complex(99603/80000,-3969/5000)).real/sqrt(3778872111/256000000)
 need(abs(A+1j*cstar)<1e-12 and 1.2<cstar<1.4,'literal signed quadrature')
 return cstar
def collapse():
 n=5; U=np.array(native(n).tolist(),dtype=complex);rng=np.random.default_rng(16);Usr=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))[0]
 cnt=0
 for u in [U,Usr]:
  P=abs(u)**2;m=4;z=np.exp(2j*pi*np.arange(n)/n);w=tuple(product(range(n),repeat=m));amps={x:np.prod([u[x[i],x[(i+1)%m]] for i in range(m)]) for x in w}
  for phi in [np.ones(n),np.array([.92,.1,0.,0.,.1]),np.cos(2*pi*np.arange(n)/n),np.cos(4*pi*np.arange(n)/n)]:
   K=-(P@P)*phi[0];co=np.fft.fft(phi)/n
   for s in range(n):K=K+co[s]*abs(u@np.diag(z**(-s))@u)**2
   tot=0j
   for x in w:
    for j in range(m):
     for b in range(n):
      if x[j]==b:continue
      y=x[:j]+(b,)+x[j+1:];tot+=phi[(b-x[j])%n]*amps[x]*amps[y].conjugate();cnt+=1
   need(abs(tot-m*np.trace(K@np.linalg.matrix_power(P,m-2)))<3e-12,'incorrect actual rooted one-change interference collapse')
   need(np.max(np.abs(K.sum(0)))+np.max(np.abs(K.sum(1)))<1e-13,'nonzero uniform-column contribution')
 return cnt
if __name__=='__main__':print(f'PASS signed source coefficient c*={physics():.12f}; {collapse()} ordered one-change physical/toy path-weight checks, four actual cutoffs; 70 input frequencies/two signed two-step jets and two exact rational perturbation margins.')
