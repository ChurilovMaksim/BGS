if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import math,json,cmath

def make_A(trace,L):
 a=[1]
 for n in range(1,L+1):a.append(-sum(trace[j-1]*a[n-j] for j in range(1,min(n,len(trace))+1))/n)
 return a

def newton(c,M):
 result=[0]
 for m in range(1,M+1):result.append(-(m*c[m] if m<len(c) else 0)-sum(c[k]*result[m-k]for k in range(1,min(m,len(c)))))
 return result

def tests():
 import numpy as np
 case=hi=roots=lo=bad=0;worst=0.
 for N in (41,49,59,71,81,97):
  L=N//9
  for j,gamma,sgn in product((1,2,3),(-1,1),(-1,1)):
   data=[Q(sgn*(-1)**k*(1+k),13+3*k)for k in range(j)];a=make_A(data,L);assert sum(abs(c)*Q(6,5)**k for k,c in enumerate(a)if k)<1
   pol=[(a[k]if k<=L else 0)-(gamma*a[N-k] if k>=N-L else 0)for k in range(N+1)];M=7*N//4;p=newton(pol,M);u=newton(a,M);assert p[1:j+1]==data and pol[-1]==-gamma and pol[0]==1;lo+=j
   # coefficients of z^L conjugate(A(1/bar z))/A(z), here exactly real rationals.
   h=[]
   for m in range(M-(N-L)+1):h.append((a[L-m]if m<=L else 0)-sum(a[k]*h[m-k]for k in range(1,min(m,L)+1)))
   Mhi=0
   for m in range((5*N)//4+1,M+1):
    assert p[m]==u[m]+m*gamma*h[m-(N-L)];Mhi=max(Mhi,abs(p[m]));hi+=1;bad+=p[m]!=u[m]
   rr=np.roots(np.array(pol[::-1],float));assert max(abs(abs(x)-1)for x in rr)<5e-14;angles=np.sort(np.angle(rr));av=N*np.diff(np.r_[angles,angles[0]+2*np.pi])/(2*np.pi);assert min(av)>.7 and max(av)<1.3;roots+=N;case+=1;worst=max(worst,float(Mhi))
 return dict(exact_spectra=case,exact_original_short_readings=lo,complete_single_reflection_clocks=hi,omitted_reflection_counterexamples=bad,unit_circle_roots_checked=roots,max_finite_band_trace=worst)

# Literal undistorted N=41 numerical physical prefix, computed from the 32 native Fourier coefficients.
# Direct sparse Taylor U=M+iNatAM has an operator remainder <1e-151, below the 90-decimal working precision.
def native41():
 import mpmath as mp
 mp.mp.dps=90;N=41;t=mp.mpf('1e-80');j=mp.j;P=mp.pi;c={}
 for u,a in ((-7,-1),(0,2),(7,-1)):
  for v,b in ((-1,1),(0,2),(1,1)):
   for l,k,r,i in ((0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)):
    h=(k+u+v,l);z=c.get(h,0);c[h]=z+a*b*complex(r,i)
 c[7,0]+=2000;c[-7,0]+=2000;c[0,0]-=400
 c={h:mp.mpc(z.real,z.imag)*(-1 if h[0]*h[1]%2 else 1)/4000 for h,z in c.items()if z};assert len(c)==32
 M=mp.matrix(N);A=mp.matrix(N);rt=[mp.exp(2*P*j*k/N)for k in range(N)];d=pow(8,-1,N)
 for x in range(N):
  for y in range(N):M[x,y]=rt[(-d*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
 for (v,w),z in c.items():
  for x in range(N):A[x,(x+w)%N]+=z*mp.exp(P*j*v*(2*x+w)/N)
 assert max(sum(abs(A[x,y])for y in range(N))for x in range(N))<2
 U=M+j*N*t*A*M;trace=lambda B:sum(B[k,k]for k in range(N));cp=[];W=mp.eye(N)
 for k in range(1,4):W=W*U;cp.append(trace(W))
 # U and M have equal determinant because Tr A=0. Use the actual determinant phase.
 gamma=mp.det(M);assert abs(abs(gamma)-1)<mp.mpf('1e-82')
 L=9;a=make_A(cp,L);pol=[(a[k]if k<=L else 0)-(gamma*mp.conj(a[N-k])if k>=N-L else 0)for k in range(N+1)];replay=newton(pol,7*N//4);assert max(abs(replay[k+1]-cp[k])for k in range(3))<mp.mpf('1e-82')
 return dict(literal_N=N,literal_prefix=[mp.nstr(z,11)for z in cp],max_replayed_prefix_error=mp.nstr(max(abs(replay[k+1]-cp[k])for k in range(3)),5),finite_comparison_max_not_native=mp.nstr(max(abs(replay[k])for k in range(5*N//4+1,7*N//4+1)),12))
print(json.dumps(dict(**tests(),native_fixed_prefix=native41(),scope='Finite genuine seed and algebraic/synthetic extremizer kernels; high-band comparator traces are NOT the native high-band values.'),sort_keys=True))
