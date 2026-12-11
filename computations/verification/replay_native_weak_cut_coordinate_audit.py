"""Portable check of the actual native cut, interaction-product orientation, and shifted Gram.

The floating diagnostic uses an enlarged (nonphysical) kick to see error orders.
The actual fixed coupling is evaluated independently in 110-digit arithmetic.
Neither diagnostic certifies an asymptotic bound.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import json
from fractions import Fraction
import numpy as np
from scipy.linalg import expm
import mpmath as mp

def cut_rows(n):
 h=(n+1)//2
 roots=[Fraction(j,7) for j in range(7)]+[Fraction(1,2)]
 residues={round(n*x)%n for x in roots}
 out=sorted((r-h)%n for r in residues)
 for x in roots:
  d=min(abs(x-Fraction(z,n)-q) for z in residues for q in (-1,0,1))
  assert d<=Fraction(1,2*n)
 return out

def dense_float(n,tau):
 x=np.arange(n); h=(n+1)//2
 r=lambda q:(1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))
 t=n*tau
 D=np.cos(14*np.pi*x/n)+(r(x/n)-1)/10+r(x/n)*np.sin(2*np.pi*x/n)/100
 A=np.diag(D+0j); B=np.zeros((n,n),complex)
 for j in range(n):
  v=(-3-4j)*r(((j+h)%n)/n)/1000;k=(j+1)%n
  A[j,k]=v;A[k,j]=v.conjugate()
  if j in cut_rows(n):B[j,k]=v;B[k,j]=v.conjugate()
 G=(3*x[:,None]**2-2*x[:,None]*x+3*x**2)%n
 M=np.exp(2j*np.pi*((-pow(8,-1,n)*G)%n)/n)/np.sqrt(n)
 U=expm(1j*t*A)@M;V=expm(1j*t*(A-B))@M
 E=np.zeros_like(A)
 for j in cut_rows(n):
  k=(j+1)%n; w=t*(D[j]-D[k])
  z=np.exp(.5j*w)*np.sinc(.5*w/np.pi)
  E[j,k]=1j*t*B[j,k]*z;E[k,j]=1j*t*B[k,j]*z.conjugate()
 assert np.linalg.norm(E+E.conj().T)<1e-14
 return U,V,E,sorted(set(cut_rows(n))|{(j+1)%n for j in cut_rows(n)})

def floating_case(n,tau,m):
 U,V,E,S=dense_float(n,tau); Un=np.eye(n,dtype=complex);product=Un.copy();linear=np.zeros_like(U)
 Q=V@U.conj().T
 for j in range(m):
  product=product@(Un@Q@Un.conj().T)
  linear-=Un@E@Un.conj().T
  Un=Un@U
 Vn=np.linalg.matrix_power(V,m)
 np.testing.assert_allclose(product@Un,Vn,atol=2e-12,rtol=0)
 np.testing.assert_allclose(np.trace(linear@Un),-m*np.trace(E@Un),atol=1e-13,rtol=0)
 R=4
 def gram(shift):
  work=np.linalg.matrix_power(U,shift)
  cols=[]
  for j in range(R):cols.append(work[:,S]);work=work@U
  Y=np.hstack(cols);return Y.conj().T@Y
 gram_diff=np.linalg.norm(gram(0)-gram(m))
 assert gram_diff<1e-11
 remainder=np.trace(Vn-Un-linear@Un)
 return dict(N=n, nonphysical_tau=tau, clock=m, sites=len(S), shifted_gram_error=gram_diff, trace_remainder=abs(remainder), remainder_over_tau_squared=abs(remainder)/tau**2)

def literal_case(n,m):
 with mp.workdps(110):
  tau=mp.mpf(10)**-80;t=n*tau;h=(n+1)//2
  r=lambda q:(1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q))
  D=[];A=mp.matrix(n);B=mp.matrix(n);E=mp.matrix(n);i=mp.j
  for x in range(n):
   q=mp.mpf(x)/n;D.append(mp.cos(14*mp.pi*q)+(r(q)-1)/10+r(q)*mp.sin(2*mp.pi*q)/100);A[x,x]=D[-1]
  for x in range(n):
   y=(x+1)%n;a=(-3-4*i)*r(mp.mpf((x+h)%n)/n)/1000
   A[x,y]=a;A[y,x]=a.conjugate()
   if x in cut_rows(n):
    B[x,y]=a;B[y,x]=a.conjugate();w=t*(D[x]-D[y])
    z=mp.exp(i*w/2)*mp.sinc(w/2)
    E[x,y]=i*t*a*z;E[y,x]=i*t*a.conjugate()*z.conjugate()
  M=mp.matrix([ [mp.exp(2*i*mp.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n) for y in range(n)] for x in range(n)])
  U=mp.expm(i*t*A)*M;V=mp.expm(i*t*(A-B))*M
  Un=U**m;Vn=V**m
  tr=lambda C: sum(C[x,x] for x in range(n))
  d=tr(Vn-Un); q=-m*tr(E*Un)
  assert abs(q)>mp.mpf('1e-90')
  assert abs(d-q)<mp.mpf('1e-102')
  return dict(N=n, tau='1e-80', clock=m, absolute_true_trace_change=mp.nstr(abs(d),22), absolute_linear_prediction=mp.nstr(abs(q),22), finite_precision_residual_not_certified=mp.nstr(abs(d-q),4))

if __name__=='__main__':
 result=dict(exact_cut_selection_dimensions=0,floating=[],literal=[])
 for n in range(3,4098,2):cut_rows(n);result['exact_cut_selection_dimensions']+=1
 for n in (41,97):
  for t in (1e-3,5e-4):result['floating'].append(floating_case(n,t,n+3))
 for n in (11,17):result['literal'].append(literal_case(n,n+2))
 print(json.dumps(result,indent=2))
