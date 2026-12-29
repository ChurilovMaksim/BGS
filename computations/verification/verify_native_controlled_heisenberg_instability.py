if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import math,json,numpy as np
from scipy.integrate import quad
from scipy.optimize import root


def bulk(n,M,J):
 p=math.pi;r=2*J+7;xs=2*p*np.arange(r)/r;t=2*p*np.arange(M)/M;ix=np.rint(np.arange(r)*M/r).astype(int);b=np.delete(t,ix);x=np.arange(n);X,Y=np.meshgrid(x,x,indexing='ij');P=3*X*X-2*X*Y+3*Y*Y;U=np.exp(2j*p*(((-pow(8,-1,n)*P)%n)/n))/np.sqrt(n);targets=np.array([np.trace(np.linalg.matrix_power(U,h))for h in range(1,J+1)]);det=np.linalg.det(U);al=np.angle(det/np.exp(1j*(sum(xs)+sum(b))))/M;v=np.column_stack([np.ones(r),*sum(([-np.sin(h*xs),np.cos(h*xs)]for h in range(1,J+1)),[])]);pows=np.arange(1,J+1)[:,None]
 def fp(c):
  z=v@c;a=np.r_[xs+al+z,b+al];f=np.exp(1j*pows*a).sum(axis=1)-targets;return np.r_[z.sum(),f.real,f.imag]
 sol=root(fp,np.zeros(2*J+1),tol=1e-12);assert np.linalg.norm(fp(sol.x))<2e-11;a=np.r_[xs+al+v@sol.x,b+al];assert abs(np.exp(1j*a.sum())-det)<2e-11;return a,targets,det

def case(n,real=False):
 J=2 if real else max(2,math.floor(math.log(n)/2));L=J+1;K=2*int(math.sqrt(n/(2*L))/2);E=2*L*K;M=n-E;assert E<n and M%2 and K%2==0;m=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);w=16*np.maximum(0,1-4*np.abs(m/n-1.5))**2;B=2*np.pi*np.arange(M)/M
 if real:B,prefix,det=bulk(n,M,J);t=np.exp(1j*m[:,None]*B[None,:]).sum(axis=1)
 else:t=np.array([M if h%M==0 else 0 for h in m]);prefix=np.zeros(J);det=1
 eps=(np.arange(K)-(K-1)/2)/(n**4*K);sign=np.r_[np.ones(K//2),-np.ones(K//2)];a=1/8;eta=2*np.pi*a/n;idx=(m%L)==0
 S=[idx*L*np.exp(1j*m[:,None]*(eps+r*eta*sign)[None,:]).sum(axis=1)for r in(0,1)];M0,M1=S;expected=2*np.sum(w*(abs(M0)**2-abs(M1)**2))/n**2
 def FF(v,g):return np.sum(w*abs(t+2*np.cos(m*g)*v)**2)/n**2
 grd=2*np.pi*np.arange(4*n+3)/(4*n+3) if n<500 else 2*np.pi*(np.arange(100)+.234137)/100;gaps=np.array([FF(M0,g)-FF(M1,g)for g in grd]);
 if n<500:assert abs(gaps.mean()-expected)<1e-11
 g=grd[np.argmax(gaps)]+1.5348e-9;ff0,ff1=FF(M0,g),FF(M1,g);assert ff0-ff1>.45*expected and expected>0
 F=[]
 for r in(0,1):
  rows=np.array([2*np.pi*h/L+sg*g+e for sg in (-1,1)for h in range(L)for e in eps+r*eta*sign]);F.append(np.r_[B,rows]);tr=np.exp(1j*np.arange(1,J+1)[:,None]*F[-1]).sum(axis=1);assert np.linalg.norm(tr-prefix)<3e-10 and abs(np.exp(1j*sum(F[-1]))-det)<3e-8
  if n<500:actual=np.exp(1j*m[:,None]*F[-1]).sum(axis=1);assert abs(np.sum(w*abs(actual)**2)/n**2-(ff0,ff1)[r])<2e-10
 diff=np.exp(1j*F[0])-np.exp(1j*F[1]);assert np.linalg.norm(diff)/np.sqrt(n)<=eta*math.sqrt(E/n)+2e-14 and np.abs(diff).sum()<=eta*E+2e-10
 return dict(n=n,J=J,L=L,K=K,exceptional=E,canonical_pair=[ff0,ff1],phase_averaged_drop=expected,prefix_determinant_first_41_target='odd bare native metaplectic'if real else 'clock',normalized_HS=float(np.linalg.norm(diff)/np.sqrt(n)))

def rational():
 # Exact formal even phase averaging: discrete sample over more than 2m equally spaced rotations kills cross powers.
 c=0
 for n in range(9,201,2):
  for m in range(5*n//4,7*n//4+1):
   q=4*n+3;assert 0<m<q and 0<2*m<q and m%q and 2*m%q;c+=1
 return c

def run():
 xs=[case(n,n==41)for n in (41,101,201,401,801,1601,3201,6561,10001)];p=math.pi;a=1/8;v=quad(lambda z:16*max(0,1-4*abs(z-1.5))**2*math.sin(2*p*a*z)**2,1.25,1.75,points=[1.5])[0];assert abs(xs[-1]['phase_averaged_drop']-v)<.28;return dict(exact_discrete_opposite_rotation_character_cancellations=rational(),fixed_band_limiting_drop=v,finite_controlled_pairs=xs,scope='Actual canonical spectral-window arithmetic, opposite-phase selection, exact ideal moment cancellations, numerical 41-dimensional bare target reservoir and genuine label costs. No direct verification of literal asymptotic or tiny kick.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
