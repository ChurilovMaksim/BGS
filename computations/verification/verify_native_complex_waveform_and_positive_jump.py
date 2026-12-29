"""Independent exact RMS localization identity and augmented complex PSD Gram;
noncentral one-sided Lévy cumulants from raw Gaussian scalar moments."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import Counter
from itertools import product
import math,random,json,operator
rg=random.Random(74183);ct=Counter();one=(Q(1),Q(0));zero=(Q(0),Q(0))
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def cj(z):return z[0],-z[1]
def pw(z,j):
 if j<0:return pw(cj(z),-j)
 u=one
 for _ in range(j):u=mul(u,z)
 return u
def dot(vec):return tuple(sum(z[k] for z in vec) for k in (0,1))
def norm(z):return z[0]**2+z[1]**2
def v(x):return 16*max(Q(0),1-4*abs(x-Q(3,2)))**2
unit=[one,(Q(-1),Q(0)),(Q(0),Q(1)),(Q(0),Q(-1)),(Q(3,5),Q(4,5)),(Q(-5,13),Q(12,13)),(Q(7,25),Q(-24,25))]
for n in range(3,13):
 m=range(3*n);w=[v(Q(k,n)) for k in m];T=sum(w)
 def ker(x,y):
  z=mul(cj(x),y);a=dot([(a*pw(z,k)[0],a*pw(z,k)[1]) for k,a in zip(m,w) if a]);return a[0]/T,a[1]/T
 kk={(x,y):ker(x,y) for x in unit for y in unit};sel=[rg.choice(unit) for _ in range(n)];K=[[kk[x,y] for y in sel] for x in sel];F=[dot(r) for r in K]
 for run in range(25):
  h=[Q(rg.randrange(11),10) for _ in sel];E=sum(h[i]*h[j]*K[i][j][0] for i,j in product(range(n),repeat=2));right=sum(h[i]**2*F[i][0] for i in range(n))-sum((h[i]-h[j])**2*K[i][j][0] for i,j in product(range(n),repeat=2))/2
  assert E==right and E>=0;ct['exact_localization_identities']+=1
  for x in unit:
   f=dot([(t*kk[x,y][0],t*kk[x,y][1]) for y,t in zip(sel,h)]);assert norm(f)<=E;ct['augmented_complex_PSD_witnesses']+=1
# Rational cutoffs for the summable localization commutator weight.
for R in range(2,70):
 for L in (R,3*R,8*R):
  val=sum(min(1,Q((r+1)**2,R**2))*Q(1,(r+1)**2) for r in range(L));assert val<=Q(2,R);ct['finite_IMS_commutator_bounds']+=1
# Cumulants from direct Gaussian polynomial expansion, not series of a log.
def gauss(k):return 0 if k%2 else math.factorial(k)//(2**(k//2)*math.factorial(k//2))
for j in range(48):
 a=Q(rg.randrange(-10,11),7);l=Q(rg.randrange(1,12),11);coef=[Q(1)];M=[Q(1)];cum=[Q(0)]
 for k in range(1,10):
  out=[Q(0)]*(len(coef)+2)
  for i,q in enumerate(coef):out[i]-=l*q;out[i+1]+=a*q;out[i+2]+=l*q
  coef=out;M.append(sum(q*gauss(i) for i,q in enumerate(coef)));cum.append(M[k]-sum(math.comb(k-1,d-1)*cum[d]*M[k-d] for d in range(1,k)))
  if k>=2:
   lk=Q(math.factorial(k-1),2)*(2*l)**k+Q(a*a,16*l**3)*math.factorial(k)*(2*l)**(k+1)
   assert cum[k]==lk==2**(k-1)*math.factorial(k-1)*l**k+Q(2)**(k-3)*math.factorial(k)*l**(k-2)*a*a and lk>=0
   ct['exact_Gaussian_positive_Levy_cumulants']+=1
for j in range(1,200):
 x=Q(j,17);assert x-1+1/(1+x)==x*x/(1+x) and x-1+1/(1+x)>=0;ct['one_sided_Laplace_derivative_guards']+=1
print(json.dumps(dict(**ct,status='PASS'),sort_keys=True))
