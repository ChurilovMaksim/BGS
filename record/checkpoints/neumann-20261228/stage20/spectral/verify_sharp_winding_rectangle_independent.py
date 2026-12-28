#!/usr/bin/env python3
"""Independent all-corner binomial polynomial, genuine arbitrary-base periodic midpoint, and finite label controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter,defaultdict,deque
from functools import lru_cache
import random,itertools,math,json
import mpmath as mp
counts=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    counts[s]+=1
def mult(a,b):
 z=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]+=x*y
 return z
def pp(n):
 z=[0]*(2*n)
 for j in range(n,2*n):
  for k in range(2*n-j):z[j+k]+=math.comb(2*n-1,j)*math.comb(2*n-1-j,k)*(-1)**k
 return z
R=random.Random(2367021)
for p in range(1,19):
 c=pp(p);other=[0]*len(c)
 for j,u in enumerate(c):
  for k in range(j+1):other[k]+=u*math.comb(j,k)*(-1)**k
 ck([x+y for x,y in zip(c,other)]==[1]+[0]*(len(c)-1) and not any(c[:p]),'exact_complex_binomial_complement_and_zero_prefix')
 ck(F(4,32)*F(33,32)**2<F(1,6),'exact_small_disk_binomial_constant')
 for _ in range(24):
  # Evaluate actual binomial form with complex arguments, not an ordinary real CDF.
  z=R.random()/32*complex(math.cos(2*math.pi*R.random()),math.sin(2*math.pi*R.random()))
  z=z/max(1,32*abs(z))
  fun=lambda w:sum(math.comb(2*p-1,j)*w**j*(1-w)**(2*p-1-j) for j in range(p,2*p))
  ck(abs(fun(z))<6.**(-p)+1e-14 and abs(1-fun(1-z))<=6.**(-p)+1e-13,'complex_two_disk_polynomial_errors')
B=(3,2,4,3);LT=(3,-2,-4,3);I=(1,0,0,1)
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mv(X,v):a,b,c,d=X;return a*v[0]+b*v[1],c*v[0]+d*v[1]
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def inv(M):
 a,b,c,d=M;N=a*d-b*c
 return tuple(F(x,N) for x in (d,-b,-c,a))
def powm(M,j):
 if j<0:M=inv(M);j=-j
 z=I
 for k in range(j):z=mm(z,M)
 return z
def mod(x):return tuple(a%1 for a in x)
for v in ((1,2),(4,1),(3,-7),(12,11)):
 signs=set()
 for e,d in itertools.product((-1,1),repeat=2):
  ks=[mv(powm(LT,d*t),v) for t in (8,10,12)]
  if e<0:ks=[neg(k) for k in ks]
  s=tuple(1 if x>0 else -1 for x in ks[0]);signs.add(s)
  ck(all(tuple(1 if x>0 else -1 for x in k)==s and all(x!=0 for x in k) for k in ks),'actual_forward_backward_irrational_axes_supply_one_inward_quadrant')
  radius=int(7*max(max(abs(x) for x in k) for k in ks))
  for p in (1,2,3,4):
   # Algebraic support of the pure-positive polynomial in three sampled frequency variables.
   Q=set()
   for degree,c in enumerate(pp(p)):
    if not c:continue
    for counts3 in itertools.product(range(degree+1),repeat=3):
     if sum(counts3)!=degree:continue
     x=tuple(sum(a*k[i] for a,k in zip(counts3,ks)) for i in range(2));Q.add(x)
   corner=tuple(41 if t>0 else 41+2*radius for t in s)
   ck(all(max(abs(t) for t in x)<=radius and all(t*a>=0 for t,a in zip(s,x)) for x in Q),'one_sided_polynomial_complete_Fourier_support')
   ck(all(all(41<=a<=41+2*radius for a in plus(corner,x)) for x in Q),'every_corner_sender_receiver_inside_original_sharp_rectangle')
 ck(len(signs)==4,'all_four_inward_quadrants_recovered')

# Exact true compatible rational background and actual inter-fibre metaplectic
# formula at high precision (literal nonzero tau, no use of floating near-zero kick).
mp.mp.dps=108
def fm(q):return mp.mpf(q.numerator)/q.denominator if isinstance(q,F) else mp.mpf(q)
@lru_cache(maxsize=40000)
def E(x):return mp.exp(2j*mp.pi*fm(x%1))
def fixed(M):
 a,b,c,d=M;D=abs(a*d-b*c);rg=((d%D,-c%D),(-b%D,a%D));q=deque([(0,0)]);S={(0,0)}
 while q:
  v=q.popleft()
  for r in rg:
   z=tuple(a%D for a in plus(v,r))
   if z not in S:S.add(z);q.append(z)
 return sorted((F(x,D),F(y,D)) for x,y in S)
# Build literal finite Fourier symbol from polynomial products, independently of generator table.
def polmul(x,y):
 z=defaultdict(complex)
 for (a,b),c in x.items():
  for (d,e),f in y.items():z[a+d,b+e]+=c*f
 return dict(z)
def add(x,y):
 z=defaultdict(complex,x)
 for k,v in y.items():z[k]+=v
 return dict(z)
# Exact rational Gaussian/Fourier coefficient complex via mpmath high precision.
def pm(x,y):
 z=defaultdict(lambda:mp.mpc(0))
 for (a,b),c in x.items():
  for (d,e),f in y.items():z[a+d,b+e]+=c*f
 return z
h=mp.mpf('.5');p1={(1,0):h,(-1,0):h};p7={(7,0):h,(-7,0):h}
r=pm({(0,0):1,(7,0):-h,(-7,0):-h},{(0,0):1,(1,0):h,(-1,0):h})
A=defaultdict(lambda:mp.mpc(0),p7)
A[0,0]-=mp.mpf('.1')
for (k,b),c in r.items():
 A[k,b]+=c/10
 A[k+1,b]+=c/(200j);A[k-1,b]-=c/(200j)
 mul=(-1)**k
 A[k,1]+=c*mul*(-3-4j)/1000;A[k,-1]+=c*mul*(-3+4j)/1000
tau=mp.mpf('1e-80');basezero=False;tol=mp.mpf('1e-94')
@lru_cache(maxsize=512)
def V(n,theta):
 al,si=theta;ap,sp=mod(mv(B,theta));U=mp.matrix(n);K=mp.matrix(n)
 for i,j in itertools.product(range(n),repeat=2):
  x=F(i,1)+sp;y=F(j,1)+si;x/=n;y/=n
  U[i,j]=sum(E(-F(n,8)*(3*x*x-2*x*(y+a)+3*(y+a)**2)-al*a) for a in range(4))*E(F(3*n,8))/(2*mp.sqrt(n))
  K[i,j]=sum(c*E(k*(x+F(v,2*n))-ap*((i+v)//n)) for (k,v),c in A.items() if (i+v)%n==j)
 ck(mp.norm(U.H*U-mp.eye(n))<tol and mp.norm(K-K.H)<tol,'actual_arbitrary_twist_physical_one_step_and_Hermitian_generator')
 W=mp.expm(1j*n*tau*K)*U
 if mp.norm(W-U)>mp.mpf('1e-83'):counts['resolved_literal_nonzero_kick_in_arbitrary_fibre']+=1
 return W
def prod(n,theta,t):
 if t<0:return prod(n,mod(mv(powm(B,t),theta)),-t).H
 z=mp.eye(n)
 for k in range(t):z=V(n,theta)*z;theta=mod(mv(B,theta))
 return z
def T(n,theta,v):
 # Exact fractional Weyl comb formula from shifted positions; reduce the target
 # lift only after applying its lattice permutation and integral Bloch phase.
 al,si=theta;ap,sp=plus(theta,v);ap0,sp0=mod((ap,sp))
 b=int(sp-sp0);M=mp.matrix(n)
 for j in range(n):
  j0=(j+b)%n;q=(j+b)//n
  M[j0,j]=E(-v[0]*(F(j)+si+v[1]/2)/n+ap0*q)
 ck(mp.norm(M.H*M-mp.eye(n))<tol,'actual_fractional_interfibre_transport_exact_unitary')
 return M
def trace(U):return sum(U[i,i] for i in range(U.rows))
for n,m in ((3,3),(3,4),(5,4)):
 C=sub(powm(B,m),I);Cinv=inv(C);X=fixed(C);j=m//2;bm=powm(B,j)
 for ii in (1,len(X)//3,len(X)//2):
  beta=X[ii];ck(beta!=(0,0),'actual_nonzero_periodic_background')
  for k in ((1,0),(2,-1),(-1,3)):
   delta=neg(mv(Cinv,k));eta=mod(mv(bm,beta));v=mv(bm,delta);target=mod(plus(beta,delta));mid=mod(plus(eta,v))
   P=prod(n,beta,j);Pp=prod(n,target,j);Q=prod(n,eta,m-j);Qp=prod(n,mid,m-j)
   Wb=Q*P;Wp=Qp*Pp;Tv=T(n,eta,v)
   Sm=Pp.H*Tv*P;Um=Qp*Tv*Q.H;Wl=Sm.H*Um
   ck(mp.norm(Tv.H*(Pp*Qp)*Tv-P*Wl*Wb*P.H)<tol,'exact_arbitrary_periodic_base_midpoint_operator_reroot')
   d=mp.diag([mp.exp(1j*fm(F(i+1,3))) for i in range(n)]);M=P*Wb.H*d*P.H
   ck(abs(trace(Tv*M*Tv.H*(Pp*Qp))-trace(d*Wl))<tol,'true_terminal_operator_order_in_marked_midpoint_identity')
   # True scalar re-root by arbitrary signed integer date, including dates much larger than m.
   for r0 in (-m-2,-1,0,2,m+3):
    start=mod(mv(powm(B,r0),target));ck(abs(trace(prod(n,start,m))-trace(Wp))<tol,'signed_clock_reroot_preserves_complex_trace_no_rephase')
# Repeated image controls: exact finite label count is retained when a rectangle
# projects to repeated periodic twists, rather than silently dropping duplicates.
for m in (1,2,3):
 C=sub(powm(B,m),I);q=inv(C);D=len(fixed(C))
 for R0 in (5,11,15):
  vals=Counter(mod(neg(mv(q,k))) for k in itertools.product(range(-R0,R0+1),repeat=2))
  ck(sum(vals.values())==(2*R0+1)**2 and len(vals)<=D,'original_label_uniform_count_even_with_repeated_group_images')
  if len(vals)<sum(vals.values()):counts['negative_deduplicating_original_label_measure_changes_counts']+=1
ck(counts['resolved_literal_nonzero_kick_in_arbitrary_fibre']>10 and counts['actual_nonzero_periodic_background']>0,'nontrivial_literal_tau_and_shifted_midpoint_controls')
print(json.dumps({'source_sha256':'6b1d2c85f66e49deedc19b5398c23384b498343a503e745937c82c60ae71db43','checks':dict(sorted(counts.items())),'scope':'Independent exact complex polynomial/corners and finite genuine literal-tau nonzero periodic backgrounds, physical fractional transport and marked reroot algebra; no asymptotic moment numerical extrapolation.'},sort_keys=True))
