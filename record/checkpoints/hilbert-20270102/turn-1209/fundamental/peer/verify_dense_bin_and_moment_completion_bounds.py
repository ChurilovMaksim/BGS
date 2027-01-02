"""Finite discrete CUE NA, signed-energy truncations, and moment constants; exact algebra except finite DFT weights."""
import numpy as np, itertools, math, collections, json
from fractions import Fraction as R
C=collections.Counter()
def ck(key,p):
 if not p:raise RuntimeError(key)
 C[key]+=1
def vdot(n,soft,K):
 L=len(n);v=[min(x,K) if soft else x if x<=K else 0 for x in n]
 return sum(R((-1)**abs(i-j),1+min(abs(i-j),L-abs(i-j))**2)*v[i]*v[j] for i in range(L) for j in range(L))
for L in (3,4):
 H=sum(R(1,1+min(j,L-j)**2) for j in range(L))
 for n in itertools.product(range(5),repeat=L):
  full=vdot(n,True,100)
  for K in (1,2,3):
   tail=sum(x*x for x in n if x>K)
   for soft in (True,False):
    cur=vdot(n,soft,K)
    ck('sharp_signed_tail_control',abs(cur-full)<=2*H*tail)
    j=(sum(n)+K)%L;n2=list(n);n2[j]+=1
    delta=abs(vdot(n2,soft,K)-cur)
    ck('soft_linear_or_hard_quadratic_bounded_difference',delta<=(2*K+1)*H*(1 if soft else K+1))
# CUE discrete DFT projection probabilities over every subset; check increasing density tails on disjoint bins.
for L in (8,10,12,15):
 for n in range(2,min(6,L)):
  z=np.exp(2j*np.pi*np.arange(L)/L)
  p=[];cc=[]
  for I in itertools.combinations(range(L),n):
   x=z[list(I)];p.append(np.prod([abs(x[i]-x[j])**2 for i in range(n)for j in range(i)])/L**n)
   cc.append([sum(k%3==j for k in I)for j in range(3)])
  p=np.array(p);cc=np.array(cc);ck('exact_grid_CUE_total_mass',abs(p.sum()-1)<2e-13)
  for k,t in itertools.product((0,1,2,3),(.015,.07,.17)):
   y=np.exp(t*(cc**2)*(cc>k))
   ck('positive_disjoint_DPP_products',p@y.prod(axis=1)<=np.prod(p@y)+6e-13)
  # Direct determinant versus every occupancy pgf, not an independence ansatz between bins.
  H=z[:,None]**np.arange(n)[None,:]/np.sqrt(L)
  for w in (.7,1.3,1.9):
   ind=np.array([i%3==0 for i in range(L)]);K=H[ind].conj().T@H[ind]
   ck('single_bin_count_Bernoulli_PGF',abs(p@(w**cc[:,0])-np.linalg.det(np.eye(n)+(w-1)*K))<6e-12)
# EGF coefficients for set partitions weighted by ordered lists in each block (sets of nonempty lists).
T=[1]
for n in range(1,55):
 val=sum(math.comb(n-1,j-1)*math.factorial(j)*T[n-j] for j in range(1,n+1));T.append(val)
 ck('uniform_weighted_partition_EGF',val<3*2**n*math.factorial(n))
for p in range(1,25):
 for j in range(2,2*p+1):
  ck('finite_cumulant_majorant_powers',math.factorial(j)<=2*(2*p)**(j-2))
  ck('central_binomial_budget',math.factorial(2*j)<=4**j*math.factorial(j)**2)
# Uniform second differences of the ACTUAL tent-square, with its midpoint cusp retained.
for N in range(3,121):
 fn=lambda m:16*max(R(0),1-4*abs(R(m,N)-R(3,2)))**2
 var=sum(abs(fn(j-1)-2*fn(j)+fn(j+1)) for j in range(-1,2*N+2))
 ck('true_squared_tent_variation_bound',var<=R(512,N))
print(json.dumps({'scope':'finite and exact checks of both reference concentration mechanisms; no independence or native claim','counts':dict(sorted(C.items())),'total':sum(C.values())},sort_keys=True,indent=2))
