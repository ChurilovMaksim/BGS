#!/usr/bin/env python3
"""Independent physical-symbol real-space differentiation and full primitive-cycle readout on explicit finite stochastic matrices. No exact native U_N eigenspectrum is inferred from a fixture."""
from fractions import Fraction as Q
import math,json,numpy as np,mpmath as mp

def need(ok,m):
 if not ok: raise ArithmeticError(m)

def jets():
 f=(2*math.pi)**4/(24*200**4);t=-25823/4000;vv=3778872111/256000000;lo=f*complex(t,math.sqrt(vv));diag=51070772446899241/16384;off=10035589461979669/8192;g=[]
 for n in (97,101,125,179):
  x=2*np.pi*np.arange(n)/n;freq=np.fft.fftfreq(n,1/n)
  def dx(h):return np.fft.ifft(freq*np.fft.fft(h))
  # Native momentum +-1 coefficient r(q+1/2), expressed in position space first.
  R=(1+np.cos(7*x))*(1-np.cos(x));dR=dx(R);h=np.exp(-3j*x)
  for l in (-4,-3,-2,-1):h=l*dR*h-R*dx(h)
  v=((-3-4j)/5)**4*h;V=np.column_stack([v,np.conj(v)]);E=np.column_stack([np.exp(-1j*x),np.exp(1j*x)]);B=E.conj().T@V/n;W=V.conj().T@V/n;mu=np.linalg.eigvals(f*B);sv=np.linalg.svd(f*V/np.sqrt(n),compute_uv=False)
  need(max(abs(mu[np.argmax(mu.imag)]-lo),abs(mu[np.argmin(mu.imag)]-lo.conjugate()))<8e-15,'real-space leading complex physical jet');need(abs(W[0,0].real/diag-1)<2e-10 and abs(abs(W[0,1])/off-1)<3e-10,'site-integrated true outgoing Gram');need(np.allclose(sv,f*np.sqrt([diag+off,diag-off]),rtol=4e-10,atol=1.e-12),'actual singular and spectral distinguish at whole Fourier collocation');need(sv[0]/abs(lo)>250000,'physical nonnormal factor')
  # arbitrary contour points: identity of actual rank-two site resolvent, computed without expanding the secular polynomial.
  A=f*V@E.conj().T/n
  for z in [0.031+.027j,-.0032j,.0086+0.001j]:
   fact=(np.eye(n)+f*V@np.linalg.solve(z*np.eye(2)-f*B,E.conj().T/n))/z;need(np.linalg.norm((z*np.eye(n)-A)@fact-np.eye(n),ord=2)<3e-12,'site resolvent exact kernel')
  g.append([float(sv[0]),float(mu[np.argmax(mu.imag)].imag)])
 return g

def finite_ramps():
 mp.mp.dps=54;total=cases=0;least=1;N=41;rad=mp.mpf('.40');pi=mp.pi
 for ph in map(mp.mpf,('2.553','2.597','2.648')):
  # Dense positive circulant with an exactly prescribed, nontrivially rotating pair.
  P=[(1+2*rad*mp.cos(2*pi*j/N-ph))/N for j in range(N)];dft={};val={};maxp=max(P)
  def tp(k,d):
   if k not in dft: dft[k]=[sum(P[j]**k*mp.exp(2j*pi*h*j/N) for j in range(N)) for h in range(N)]
   return mp.re(sum(w**d for w in dft[k]))
  for m in range(10,48):
   ds=[d for d in range(1,m+1) if m%d==0];same={}
   for d in ds:same[d]=tp(m//d,d)-sum(same[j] for j in same if d%j==0)
   full=tp(1,m);D=sum(mp.mpf(d)/m*y for d,y in same.items());need(abs(full-1-2*rad**m*mp.cos(m*ph))<mp.mpf('1e-49'),'all eigenvalues and full trace');need(-(mp.mpf('1e-48'))<full-D<=m*N*maxp**((m+1)//2)+mp.mpf('1e-48'),'positive path multiplicities all divisors; never a negative duplicate correction');val[m]=(D-1)/(rad**m);total+=len(ds)
  for m in range(10,46):
   y=list(val[j] for j in (m,m+1,m+2));need(max(y)>.4 and min(y)<-.4,'actual full rational-period correction and sign on each triple');least=min(least,float(max(y)),float(-min(y)));cases+=1
 return total,cases,least
if __name__=='__main__':
 g=jets();t,n,l=finite_ramps();print(json.dumps(dict(site_grid_physical_fourth_jets=g,divisor_classes_with_complete_primitive_weight=t,consecutive_sign_triples=n,min_both_sign_ratio=l,scope='independent physical jet and finite stochastic fixtures; pinned U phases not claimed'),sort_keys=True))
