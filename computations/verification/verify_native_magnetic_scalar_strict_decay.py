"""Finite exact arithmetic checks for the magnetic nonperipheral theorem. No native large-N gap is estimated."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from decimal import Decimal as D,getcontext
from itertools import product
from fractions import Fraction as Q
import numpy as np
import sympy as sp
getcontext().prec=60
def ntab(k,c):
 def R(h):return {0:4,1:2,7:-2,6:-1,8:-1}.get(abs(h),0)
 if c==0:return (2000*(abs(k)==7)+100*R(k)-400*(k==0),5*(R(k+1)-R(k-1)))
 s=1 if k%2==0 else -1
 return (-3*s*R(k),-4*c*s*R(k))
score={(k,c):ntab(k,c) for k,c in product(range(-9,10),(-1,0,1)) if ntab(k,c)!=(0,0)}
def vals(x,y):
 return tuple(sum(Q(num*(-1 if (x*k+y*c)%2 else 1),4000) for (k,c),ab in score.items() for num in (ab[j],)) for j in (0,1))
assert [vals(x,y) for x,y in product(range(2),repeat=2)]==[(Q(9,10),0)]*2+[(Q(-11,10),0)]*2
assert sum(Q(a,4000) for (k,c),(a,b) in score.items() if k%2 and not c)==1
for j in (0,1):assert sum(Q(ab[j],4000) for (k,c),ab in score.items() if k%2 and c)!=1 and sum(Q(ab[j],4000) for (k,c),ab in score.items() if k%2 and c)==0
N=41;z=sp.symbols('z');poly=0
for (k,c),(a,b) in score.items():
 if k%2:
  j=(N*c*c+2*k*k-c*c)%(4*N);sg=(-1 if (k*(c+1))%2 else 1)
  poly+=sg*(a*z**j+b*z**((N+j)%(4*N)))
rem=sp.Poly(sp.rem(poly,sp.cyclotomic_poly(4*N,z),z),z)
assert rem.as_expr()==24*z**56+24*z**42+3600*z**16-400*z**2 and rem.degree()==56<80==sp.totient(164)
print('exact fixed scores',vals(0,0),vals(1,0),'exact residue',rem.as_expr())
def expN(q,N):return np.exp((2j*np.pi/N)*(np.asarray(q)%N))
for N in (41,41**2,41**3):
 j=np.arange(N,dtype=np.int64);inv=pow(8,-1,N)
 sw=0j;delta=0.;mb=expN(-inv*(4*(j*j%N)%N)%N,N).sum()/np.sqrt(N)
 for (k,c),(a,b) in score.items():
  # W row j is at col j+c; odd midpoint phase is not replaced by a bare modular half.
  jt=(j+c)%N;mexp=(3*(jt*jt%N)-2*(jt*j%N)+3*(j*j%N))%N
  raw=(np.exp(1j*np.pi*k*(2*j+c)/N)*expN((-inv*mexp)%N,N)).sum()/(np.sqrt(N)*mb)
  closed=(-1 if k*(c+1)%2 else 1)*(1j if c else 1)*np.exp(2j*np.pi*(k*k/2-c*c/4)/N)
  delta=max(delta,abs(raw-closed))
  if k%2:sw+=2*complex(a,b)*raw/4000
 assert delta<1e-10 and abs(abs(mb)-1)<1e-10
 if N>=41**2:assert abs(sw+2)<600/N
 print(f'N={N}: all {len(score)} independent M-coordinate Gauss ratios max error={delta:.2g}, first jet={sw.real:.8f}{sw.imag:+.8f}i')
