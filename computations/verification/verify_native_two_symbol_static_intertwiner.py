if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import defaultdict
import math,json,numpy as np,mpmath as mp
from scipy.linalg import polar


def modes():
 c=defaultdict(lambda:[0,0]);
 for u,a in ((-7,-1),(0,2),(7,-1)):
  for v,b in ((-1,1),(0,2),(1,1)):
   for l,k,r,i in ((0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)):
    z=c[k+u+v,l];z[0]+=a*b*r;z[1]+=a*b*i
 c[7,0][0]+=2000;c[-7,0][0]+=2000;c[0,0][0]-=400
 return {(k,l):tuple((-1 if k*l%2 else 1)*z for z in v)for(k,l),v in c.items()if v!=[0,0]}

def check_cubic():
 s=modes();mp.mp.dps=160;p=mp.pi;t=mp.mpf('1e-80');ct=0;worst=mp.mpf(0);literal=0;best=mp.mpf(0)
 for n in (3,5,7,9,13,19,41,83,167,331,659):
  for l in ((3,4),(2,3)):
   coeff={};dc={}
   for (a,b),c in s.items():
    z=a*l[1]-b*l[0];h=2*n*mp.sin(p*z/n);hz=2*p*z-p**3*z**3/(3*n*n);rem=(p*abs(z))**5/(60*n**4);assert abs(h-hz)<=rem+mp.mpf('1e-140');ct+=1
    if z:worst=max(worst,abs(h-hz)/rem)
    coeff[a+l[0],b+l[1]]=mp.mpc(*c)*hz/4000;dc[a+l[0],b+l[1]]=mp.mpc(*c)*(h-hz)/4000
   if n<=7:
    def W(a,b):
     T=mp.matrix(n)
     for x in range(n):T[x,(x+b)%n]=mp.exp(mp.j*p*a*(2*x+b)/n)
     return T
    A=mp.matrix(n);Z=W(*l)
    for (q,v),w in s.items():A+=mp.mpc(*w)*W(q,v)/4000
    T=mp.expm(mp.j*n*t*A);Y=T*Z*T.H;pred=Z.copy();rr=mp.matrix(n)
    for k,h in coeff.items():pred+=t*h*W(*k);rr+=t*dc[k]*W(*k)
    err=mp.norm((Y-pred)-rr);assert err<mp.mpf('1e-151');best=max(best,err);literal+=1
 return ct,worst,literal,best

def bare(n):
 x=np.arange(n);X,Y=np.meshgrid(x,x,indexing='ij');P=3*X*X-2*X*Y+3*Y*Y;return np.exp(2j*np.pi*(((-pow(8,-1,n)*P)%n)/n))/np.sqrt(n)

def V(A):
 n=len(A);z=np.linalg.eigvals(A);return sum(16*max(0,1-4*abs(m/n-1.5))**2*abs(sum(z**m))**2/n**2 for m in range(1,2*n+1))

def ground():
 rng=np.random.default_rng(411382);geo=[];nr=qct=0
 for n in (3,5,7,9,11,13):
  I=np.eye(n);B=[np.diag(np.exp(2j*np.pi*np.arange(n)/n)),np.roll(I,-1,axis=0)];g=sorted(4*(np.sin(np.pi*a/n)**2+np.sin(np.pi*b/n)**2)for a in range(n)for b in range(n));U=bare(n);Y=[U@W@U.conj().T for W in B];
  H=lambda S: sum((E:=np.kron(I,W.T)-np.kron(T,I)).conj().T@E for W,T in zip(B,S));G=H(Y);assert max(abs(np.linalg.eigvalsh(G)-g))<2e-13;assert max(abs(np.linalg.eigvalsh(H(B))-g))<2e-13
  for e in (0.,n**-4,-n**-4):
   S=[t+e*np.diag(np.exp(2j*np.pi*rng.random(n)))for t in Y];ev,Z=np.linalg.eigh(H(S));X=np.sqrt(n)*Z[:,0].reshape(n,n);phase=np.vdot(U,X);phase/=abs(phase);Q,_=polar(X);dn=np.linalg.norm(Q-phase*U)/np.sqrt(n);qn=np.linalg.norm(X-phase*U)/np.sqrt(n);assert dn<=4*abs(e)/(2*np.sin(np.pi/n))+2e-12 and qn<=4*abs(e)/(2*np.sin(np.pi/n))+2e-12;assert ev[1]>(2*np.sin(np.pi/n)-2*abs(e))**2-2e-12;nr+=1;Gd=np.outer(Z[:,0],Z[:,0].conj());realigned=(n*Gd.reshape(n,n,n,n).transpose(0,2,1,3)).reshape(n*n,n*n);assert np.linalg.norm(realigned-np.kron(X,X.conj()))<1e-13
   # Direct powers of the static realignment, not just its analytically factorized eigenvalue.
   R=np.eye(n*n,dtype=complex);xpw=np.eye(n,dtype=complex);energy=0
   for m in range(1,2*n+1):
    R=R@realigned;xpw=xpw@X;tt=np.trace(R);assert abs(tt-abs(np.trace(xpw))**2)<2e-10;qct+=1;energy+=16*max(0,1-4*abs(m/n-1.5))**2*tt.real/n**2
   assert abs(energy-V(X))<2e-11;assert abs(V(Q)-V(U))<=25*n*n*dn+3e-12
   if e>0:geo.append(dict(n=n,second_squared_singular_value=float(ev[1]),phase_corrected_HS=dn,canonical_actual_bare=V(U),canonical_static_polar=V(Q),canonical_static_realigned=energy))
  assert V(I)>V(B[0])+1
 return nr,qct,geo

def run():
 c,r,k,w=check_cubic();g,t,d=ground();return dict(signed_native_Moyal_cubic_label_checks=c,largest_normalized_fifth_order_remainder=float(r),actual_160_digit_literal_generator_tests=k,largest_actual_linear_physical_remainder=mp.nstr(w,12),finite_static_gap_polar_realignment_cases=g,direct_static_four_index_trace_power_checks=t,static_perturbed_bare_controls=d,scope='True odd metaplectics and literal generator checks, plus bounded artificial symbol perturbations for stability. No computation of an infinite Heisenberg limit.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
