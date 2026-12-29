if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import math,json,mpmath as mp


def modes():
 c=defaultdict(lambda:[0,0]);
 for u,a in ((-7,-1),(0,2),(7,-1)):
  for v,b in ((-1,1),(0,2),(1,1)):
   for l,k,r,i in ((0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)):
    z=c[k+u+v,l];z[0]+=a*b*r;z[1]+=a*b*i
 c[7,0][0]+=2000;c[-7,0][0]+=2000;c[0,0][0]-=400
 return {(k,l):tuple((-1 if k*l%2 else 1)*z for z in v)for(k,l),v in c.items()if v!=[0,0]}

def coeff():
 c=modes();assert len(c)==32;vals=[];checks=0
 for q,p in product((0,1),repeat=2):
  def jet(i,j):return tuple(sum(Q(x**i*y**j*z[t]*(-1 if (q*x+p*y)%2 else 1),4000)for(x,y),z in c.items())for t in (0,1))
  k=Q(-3 if p==0 else 3,5);expected=(Q(-784,5)+Q(2,25)*k) if q==0 else (Q(984,5)+Q(98,25)*k)
  assert jet(0,0)==(Q(9 if q==0 else -11,10),0) and jet(2,0)==(-expected/4,0);vals.append(expected);checks+=2
  for ij in ((1,0),(0,1),(0,2),(1,1)):assert jet(*ij)==(0,0);checks+=1
 return c,vals,checks

def native(c):
 UY=[];mp.mp.dps=200;j=mp.j;p=mp.pi;t=mp.mpf('1e-80')
 for n in (3,5,7,9,11,13):
  M=mp.matrix(n);A=mp.matrix(n)
  for (a,b),(u,v) in c.items():
   for x in range(n):A[x,(x+b)%n]+=mp.mpc(u,v)*mp.exp(p*j*a*(2*x+b)/n)/4000
  for x,y in product(range(n),repeat=2):M[x,y]=mp.exp((2*p*j/n)*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n))/mp.sqrt(n)
  U=mp.expm(j*n*t*A)*M;tr=lambda B:sum(B[k,k]for k in range(n));y=abs(tr(U))**2;bare=tr(M);pred=2*mp.re(mp.conj(bare)*j*n*t*tr(A*M));assert abs(abs(bare)**2-1)<mp.mpf('1e-180');err=abs((y-1)-pred);assert err<mp.mpf('1e-154');UY.append([n,mp.nstr((y-1)/t,13),mp.nstr(err,6)])
 return UY

def physical_formula(qs):
 mp.mp.dps=365;p=mp.pi;t=mp.mpf('1e-80');d=[-p*t*q.numerator/(2*q.denominator)for q in qs];g=[1/(2*mp.sqrt(1+x))for x in d];A=g[0]-g[1];B=g[2]+g[3];C=A*A+B*B;D=2*A*B;assert A<0<B and abs((d[0]-d[1])/t-6*p/125)<mp.mpf('1e-275');assert abs(A/t+3*p/250)<mp.mpf('1e-77');cn=0
 for n in [2*k+1 for k in range(1,151)]+[41**k for k in range(1,103)]+[2*10**k+i for k in (64,72,80,87,101)for i in (1,3,5,7,9)]:
  ex=mp.exp;T=(g[0]-g[1])*ex(mp.j*n*t*9/10)+(g[2]+g[3])*ex(mp.j*(3*(n%4)*p/2-n*t*11/10));pred=C+D*mp.cos(2*n*t+(n%4)*p/2);assert abs(abs(T)**2-pred) <mp.mpf('1e-212');cn+=1
 u=[2*p*k/45 for k in range(45)];vx=sum((D*mp.cos(v))**2 for v in u);corr=[]
 for l in range(1,9):
  rho=sum(D**2*mp.cos(v)*mp.cos(v+l*(p+4*t))for v in u)/vx;assert abs(rho-mp.cos(l*(p+4*t)))<mp.mpf('1e-352');corr.append(rho)
 recovered=mp.acos(-corr[0])/4;assert abs(recovered/t-1)<mp.mpf('1e-180')
 return cn,mp.nstr(A,20),mp.nstr(D,20),mp.nstr(abs(D)/(2*41**2*43**2),20),mp.nstr(recovered,12)

def lacunary():
 ntest=points=fixed=0;least=float('inf')
 for b in (2,3,4,5,7,11,19,41):
  D=1/(2*b*b*(b+2)**2)
  for q in range(3,241):
   if math.gcd(q,b)!=1:continue
   todo=set(range(q));cs=[math.sin(2*math.pi*k/q)for k in range(q)]
   while todo:
    x=min(todo);z=x;orb=[]
    while True:
     orb.append(z);todo.remove(z);z=b*z%q
     if z==x:break
    if len(orb)>2:
     diam=max(cs[z]for z in orb)-min(cs[z]for z in orb);assert diam>=D-1e-13;ntest+=1;points+=len(orb);least=min(least,diam/D)
    else:fixed+=1
 return ntest,points,fixed,least

def run():
 c,q,k=coeff();bare=native(c);a,A,D,bound,t=physical_formula(q);l,pts,short,ratio=lacunary();return dict(exact_true_native_Fourier_equilibrium_controls=k,literal_tau_matrix_controls_n_and_scaled_Y_minus_one_and_linear_error=bare,high_precision_four_action_interferences=a,calibrated_quotient_lag_controls=8,exact_amplitude_A_decimal=A,exact_cosine_coefficient_D_decimal=D,tower_lower_bound_decimal=bound,recovered_tau_from_model_harmonics=t,integer_orbits_length_over_two_checked=l,exact_periodic_sites_in_these_orbits=pts,short_exceptional_orbits_excluded=short,least_numeric_sine_diameter_over_bound=ratio,scope='Raw 200-decimal finite actual-matrix controls, 365-decimal exact-model harmonic controls, rational expanding-map cycles. Finite controls do not establish the stationary phase remainder or any Heisenberg-time limit.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
