if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import cmath, json, math, random
import numpy as np


def phases_exact():
 points=[]
 for q,r in product((Q(0),Q(1,2)),range(4)):
  n=-q-Q(r,2)
  if n.denominator!=1:continue
  p=(-q/2+Q(r,4))%1;T=-(3*q*q-2*q*(q+r)+3*(q+r)**2)/8;A=(T-n*q)%1;points.append(((q,p),r,int(n),A))
 points.sort();assert [q[1]for q in points]==[0,2,1,3] and [q[2]for q in points]==[0,-1,-1,-2] and [q[3]for q in points]==[Q(0),Q(1,2),Q(3,4),Q(3,4)]
 ntest=0;bad=0
 for den in range(1,40):
  for a in range(den):
   t=Q(a,den)
   for n in range(1,92,2):
    ntest+=1;assert (((2*n+1)*t)%1-2*((n*t)%1))%1==t%1
    half=(t+Q(1,2))%1;assert ((n+2)*t-n*t)%1==((n+2)*half-n*half)%1
    if t!=half:bad+=1
 return ntest,bad


def actual_bare(n):
 p=math.pi;x=np.arange(n);X,Y=np.meshgrid(x,x,indexing='ij');P=3*X*X-2*X*Y+3*Y*Y;M=np.exp((2j*p/n)*((-pow(8,-1,n)*P)%n))/np.sqrt(n);deltas=[]
 for u,v in ((0,0),(0,1),(1,0)):
  A=np.zeros_like(M)
  for a,k in ((1,1.),(2,.5),(-1,-1.),(-2,-.5)):
   for b,t in ((0,1.),(1,.5),(-1,.5)):
    A[x,(x+b)%n]+=(-1 if (a*u+b*v)%2 else 1)*k*t*np.exp(1j*p*a*(2*x+b)/n)/(16j*p)
  H=A-M@A@M.conj().T;d,E=np.linalg.eigh(H);V=(E*np.exp(1j*d)[None,:])@E.conj().T;dt=np.einsum('ij,ji->',V-np.eye(n),M);deltas.append(dt/abs(dt))
 return [deltas[0]*np.conj(z)for z in deltas[1:]]

def run():
 n,b=phases_exact();results=[];E=[]
 for j in (103,171,245):
  lo=actual_bare(j);hi=actual_bare(2*j+1);L=np.array(hi)*np.conj(lo)**2;ee=[float(abs(x-y))for x,y in zip(L,(-1,1j))];E.append(ee);results.append([j,2*j+1, [[float(x.real),float(x.imag)]for x in L]])
 assert max(E[-1])<.055 and E[-1][1]<E[0][1]
 return dict(exact_odd_full_phase_decoders=n,exact_failures_of_adjacent_odd_identifiability=b,exact_odd_native_actions=['0','1/2','3/4','3/4'],actual_bare_known_modulo_one_targets=['-1','i'],odd_pair_spectral_phase_reconstructions=results,largest_N245_global_phase_errors=E[-1],nonlinear_exact_target='i exp(2 i tau) for the first versus third fixed point; analytic evaluation, tiny phase not resolved numerically',scope='Odd scalar/doubling and genuine bare matrix controls; not a finite recovery of the literal 1e-80 coupling.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
