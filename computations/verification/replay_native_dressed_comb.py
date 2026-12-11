"""Finite exact raw Egorov arithmetic and an independent endpoint/Duhamel orientation check."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')


from itertools import product
import json
import numpy as np
from scipy.linalg import expm, expm_frechet

def exact_checks():
 rows=[]
 for n in (3,5,7,9,15,17,21,29,39):
  ct=0
  i2=pow(2,-1,n);i8=pow(8,-1,n)
  def ex(x,j):return -i8*(3*x*x-2*x*j+3*j*j)
  for a,b in product(range(-9,10),repeat=2):
   A,B=3*a+4*b,2*a+3*b
   assert (A*B-a*b)%2==0
   for x in range(n):
    y=(x+A)%n
    out=(B*(x+i2*A))%n
    for j in (0,1,n-1):
     ph=ex(x,j)-ex(y,j+a)+b*(j+i2*a)
     assert ph%n==out
     ct+=1
    for ybad in ((y+1)%n,(y-1)%n):
     def ph(j):return ex(x,j)-ex(ybad,j+a)+b*(j+i2*a)
     assert (ph(1)-ph(0))%n
     ct+=1
  rows.append(dict(N=n,checks=ct))
 return rows

def native_coeffs():
 q=np.arange(64)/64;p=np.arange(8)/8
 Q,P=np.meshgrid(q,p,indexing='ij')
 r=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
 s0=-3/5*np.cos(2*np.pi*P)+4/5*np.sin(2*np.pi*P)
 g=np.cos(14*np.pi*Q)+(r(Q)-1)/10+r(Q)*np.sin(2*np.pi*Q)/100+r(Q+.5)*s0/100
 ret={}
 for k,l in product(range(-9,10),range(-1,2)):
  c=np.mean(g*np.exp(-2j*np.pi*(k*Q+l*P)))
  if abs(c)>1e-13:ret[l,k]=c
 assert len(ret)==32 and sum(abs(c) for c in ret.values())<2
 return ret

def dense(n,C):
 x=np.arange(n);id0=np.eye(n,dtype=complex)
 def w(a,b):
  W=np.zeros((n,n),dtype=complex)
  W[x,(x+a)%n]=np.exp(1j*np.pi*b*(2*x+a)/n)
  return W
 A=sum(c*w(a,b) for (a,b),c in C.items())
 B=sum(c*w(3*a+4*b,2*a+3*b) for (a,b),c in C.items())
 G=(3*x[:,None]**2-2*x[:,None]*x+3*x**2)%n
 M=np.exp(2j*np.pi*((-pow(8,-1,n)*G)%n)/n)/np.sqrt(n)
 assert np.linalg.norm(M@A@M.conj().T-B)<2e-13
 t=.07  # Deliberately enlarged dimensionless time; the identities are exact for all times.
 E=lambda u: expm(1j*u*t*A)
 Eprime=lambda u: expm(1j*u*t*B)
 U=E(1)@M
 err=max(
  np.linalg.norm(
   E(-u)@np.linalg.matrix_power(U,r)@E(v)-(
    E(1-u)@Eprime(v)@M if r==1 else
    E(1-u)@M@np.linalg.matrix_power(U,r-2)@E(1)@Eprime(v)@M
   )
  )
  for r,u,v in product((1,2,3,7),(0,.31,1),(0,.62,1))
 )
 assert err<2e-12
 W=np.zeros((n,n),complex)
 W[1,2]=.04*(1+1j); W[2,1]=W[1,2].conjugate();W[2,2]=.03
 X=np.zeros_like(A)
 nodes,weights=np.polynomial.legendre.leggauss(12)
 for x,w in zip((nodes+1)/2,weights/2):
  X+=w*1j*E(x)@W@E(-x)
 exact=expm_frechet(1j*t*A,1j*W,compute_expm=False)@E(-1)
 err2=np.linalg.norm(X-exact)
 assert err2<2e-14
 return dict(N=n,endpoint_chain_error=err,duhamel_orientation_error=err2,example_dimensionless_kick=t,not_a_large_N_flatness_test=True)

if __name__=='__main__':
 C=native_coeffs()
 print(json.dumps(dict(exact_midpoint_phase_arithmetic=exact_checks(),dense_endpoints=[dense(n,C) for n in (5,9,17,25)]),indent=2))
