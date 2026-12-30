"""Finite conditional coupling, moving Cauchy average, calendar covariance and density recovery adversaries."""
import math,json,itertools
from fractions import Fraction as F
import numpy as np
from collections import Counter
C=Counter();M={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def peak(k,v):M[k]=max(M.get(k,0.),float(v))
# On an exact finite two-component Markov path the terminal state belongs to the SAME hidden
# class. Its noisy local readout erases past information but its class is identified from a whole terminal. 
def kernel(p,x,i,j,age):return (x**age if i==j else 0)+(1-x**age)*(p if j==1 else 1-p)
for p,x in [(F(1,3),F(2,7)),(F(4,5),F(3,8))]:
 for u in range(5):
  for v in range(5):
   for i,j in itertools.product((0,1),repeat=2):
    ck('true-conditional-single-increment-and-Markov-composition',sum(kernel(p,x,i,k,u)*kernel(p,x,k,j,v) for k in (0,1))==kernel(p,x,i,j,u+v))
 for A,B,H in [(1,7,30),(10,13,31),(6,2**5,14),(21,33,4),(12,4,43)]:
  for i,j,k,l in itertools.product((0,1),repeat=4):
   vals=[p if b else 1-p for b in (j,k,l)];T=kernel(p,x,i,j,A)*kernel(p,x,j,k,B)*kernel(p,x,k,l,H)
   ck('simultaneous-different-long-gaps-no-hidden-order',abs(T-math.prod(vals))<=x**A+x**B+x**H)
# Sine density dyadic readout uses variance bound d |J| and a finite geometric tail, even as d→0.
for d in (F(0),F(1,31),F(3,4),F(19,5)):
 for b in range(1,16):
  ck('proper-density-dyadic-summable-variance',sum(d/F(2**j) for j in range(b,b+30))<=(2*d/F(2**b)))
# A finite positive convolution semigroup on random shifts: cycle heat Fourier convolution,
# including inseparably drifting offset and nonconstant random field.
for M0 in (19,36,65):
 k=np.arange(M0);omega=1-np.cos(2*np.pi*k/M0);x=np.arange(M0)
 for d,inten in ((0.,.32),(.73,1.31),(2.6,.59)):
  signal=d+.21*np.sin(2*np.pi*3*x/M0)+inten*((x%5)==0);mean=np.mean(signal)
  for b in (.11,.67,2.9):
   rb=np.fft.ifft(np.fft.fft(signal)*np.exp(-b*omega)).real
   for spread in (.3,1.2,6.,19.):
    R=np.fft.ifft(np.exp(-spread*omega)).real
    ck('nonnegative-additive-kernel',R.min()>-3e-15 and abs(R.sum()-1)<2e-14)
    rd=np.fft.ifft(np.fft.fft(signal)*np.exp(-(b+spread)*omega)).real
    for ofs in (-31,-2,0,1,7,41):
     conv=np.roll(np.fft.ifft(np.fft.fft(rb)*np.fft.fft(R)).real,ofs)
     ck('same-translation-uniform-all-outer-widths',max(abs(conv-np.roll(rd,ofs)))<3e-14 and np.mean(abs(conv-mean))<=np.mean(abs(rb-mean))+3e-14)
# Real line normalized Cauchy analytic Fourier transform on a periodic three-frequency density,
# independent of finite-state semigroup and no approximate positivity of truncated kernels needed.
for L in (3.,5.,12.):
 xx=np.arange(4096)*L/4096;xi=np.arange(1,5);co=np.array([.22,-.13,.37,-.31])
 for shift in (-4.2,.03,.45,6.17):
  for w in (.1,.83,2.,5.,17.):
   signal=1+.1*np.sum(co*np.exp(-w*xi/L)*np.sin(2*np.pi*xx[:,None]*xi/L),axis=1)
   for h in (.2,1.7,12.,31.):
    conv=1+.1*np.sum(co*np.exp(-(w+h)*xi/L)*np.sin(2*np.pi*(xx[:,None]+shift)*xi/L),axis=1)
    ck('actual-line-Cauchy-multiplier-at-physically-drifting-translate',np.mean(abs(conv-1))<=np.mean(abs(signal-1))+1e-8)
# Counting O(KL) exceptional pairs does not need time-stationary joint law.
for n in (2,7,20,131):
 for shift in (0,1,11,101,300):
  for K in (1,3,7,15):
   grid=np.arange(shift+1,shift+n+1)
   count=np.sum((np.abs(grid[:,None]-grid[None,:])<K)|(np.minimum(grid[:,None],grid[None,:])<K))
   ck('all-translation-calendar-pair-exceptions',count<=4*K*n)
# Equal laws of densities do not imply pathwise equality on an arbitrary coupling. One whole
# same appended terminal must identify both; separate fresh late samples do not suffice.
for n in range(2,33):
 X=np.arange(n);Y=np.roll(X,1)
 ck('separate-terminal-couplings-can-have-equal-law-but-unequal-densities',sorted(X)==sorted(Y) and np.all(X!=Y))
print(json.dumps({'source':'3c56848fabaa77bf4ea76d7e093a8a89fdb5477f86825630a0a2b827d7491c77','checks':dict(C),'scope':'independent finite tests of proof interfaces and false couplings, not direct high-dimensional Dyson convergence'},sort_keys=True,indent=2))
