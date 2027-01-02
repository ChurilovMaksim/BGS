"""Independent finite audit of the two-opening inverse theorem. No stochastic limit is inferred."""
from fractions import Fraction as F
from itertools import combinations,product
from math import prod
from collections import Counter
import json,random
import numpy as np
rng=random.Random(258991); g=np.random.default_rng(952711)
C=Counter();E={}
def claim(name,yes):
 if not yes:raise ValueError(name)
 C[name]+=1
def err(name,x,tol):
 x=float(abs(x));E[name]=max(E.get(name,0.),x);claim(name,x<tol)
def det2(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def det3(A):return sum((-1)**i*A[0][i]*det2([r[:i]+r[i+1:] for r in A[1:]]) for i in range(3))
def solve(A,y):
 d=det2(A)
 return [(A[1][1]*y[0]-A[0][1]*y[1])/d,(A[0][0]*y[1]-A[1][0]*y[0])/d]
def filt(A,I):return [[row[i] for i in I] for row in A]
for _ in range(90):
 k=rng.randrange(4,8);x=sorted(rng.sample(range(-26,30),k));gaps=sorted(rng.sample(range(k-1),3))
 t=[F(x[j])+F(rng.randrange(1,10),11)*(x[j+1]-x[j]) for j in gaps]
 rows=[]; levels=[]
 for a in range(2):
  h=F(rng.randrange(1,21),rng.randrange(1,13)); levels.append(h)
  u=[t[gaps.index(j)] if j in gaps else F(x[j])+F(rng.randrange(1,20),23)*(x[j+1]-x[j]) for j in range(k-1)]
  u.append(x[-1]+F(rng.randrange(1,90)+a*202,17))
  G=[-h*prod(z-v for v in u)/prod(z-b for b in x if b!=z) for z in x]
  claim('all_constructed_residues_positive',min(G)>0);rows.append(G)
  for v in t:claim('exact_offsite_false_triple',sum(y/(v-z) for y,z in zip(G,x))==h)
 for p,q in combinations(range(k),2):
  # Difference coordinates, not the author's divided-difference matrix.
  a,b=x[p],x[q]
  dif=[[1/(t[0]-z)-1/(t[d]-z) for z in x] for d in (1,2)]
  A=filt(dif,[p,q])
  num=(t[1]-t[0])*(t[2]-t[0])*(t[2]-t[1])*(a-b)
  den=(t[0]-a)*(t[0]-b)*(t[1]-a)*(t[1]-b)*(t[2]-a)*(t[2]-b)
  claim('signed_exact_cauchy_det',det2(A)==num/den)
  for G in rows:
   y=[-sum(row[j]*G[j] for j in range(k) if j not in (p,q)) for row in dif]
   claim('four_hidden_masses_recovered',solve(A,y)==[G[p],G[q]])
   # perturbing ONE free Gamma while the proposed times remain fixed destroys the return
   claim('one_mass_perturbation_kills_false_witness',min(abs(row[p]) for row in dif)>0)
 # 4 times-difference constraints on three time coordinates. A nonzero normal is real and not asymptotic.
 J=[]
 for G in rows:
  d=[sum(y/(v-z)**2 for y,z in zip(G,x)) for v in t]
  J.extend([[-d[0],d[1],0],[-d[0],0,d[2]]])
 claim('engineered_false_triples_rank_three',any(det3([J[j] for j in I]) for I in combinations(range(4),3)))
# Real matrix path: generate actual Haar-unitary bases; remove one coordinate, get both compression determinants and all coefficients from those raw blocks.
for n in [2,3,4,5,7,9,13]:
 for mode in ('distinct','double','two-sites','scalar'):
  for rep in range(11):
   q={'distinct':n,'double':max(2,n//2),'two-sites':2,'scalar':1}[mode]
   ang=g.uniform(-2.8,2.8,q);labels=np.exp(1j*ang[np.arange(n)%q]);detU=prod(labels);truth=np.poly(labels)
   obs=[]
   for r in range(2):
    Q,_=np.linalg.qr(g.normal(size=(n,n))+1j*g.normal(size=(n,n)))
    U=Q.conj().T@(labels[:,None]*Q)
    A=U[:-1,:-1];ev=np.linalg.eigvals(A);obs.append((np.poly(ev),np.trace(A),np.linalg.det(A)))
   if q==1:
    err('scalar_recovery',np.max(abs(np.roots([1,-obs[0][1]/(n-1)])-labels[0])),1e-12);continue
   pol1,tr1,de1=obs[0];pol2,tr2,de2=obs[1];p=(-1)**n*(de1-de2)/np.conj(tr2-tr1)
   err('compression_determinant_phase',p-(-1)**n*detU,1e-10)
   recon=np.r_[pol1,0]+p*np.r_[0,np.conj(pol1[::-1])]
   err('matrix_to_full_polynomial',max(abs(recon-truth))/max(abs(truth)),2e-10)
   # sign and denominator robust even when coefficient leading difference vanishes
   D=pol1-pol2;err('specified_reversal_degree',max(abs(np.r_[D,0]+(-1)**n*detU*np.r_[0,D[::-1].conj()]))/max(1,max(abs(truth))),1e-11)
# One observed mu, two nonrotationally-equivalent hidden spectra via mixed real segment; same observation, distinct gap.
for mu in np.linspace(.05,.95,21):
 A=[np.exp(1j*np.arccos(mu)),np.exp(-1j*np.arccos(mu))];B=[-1,1]
 err('one_port_same_observation',sum(A)/2-((1-mu)*B[0]+(1+mu)*B[1])/2,1e-14)
 claim('one_port_different_gap',abs(sum(A))>abs(sum(B))+1e-4)
# Exact conditioned joint generating-function inversion via elimination at rational points, for mixed hidden shapes correlated with the first-row side signal.
def lin(A,b):
 n=len(b);Z=[list(row)+[r] for row,r in zip(A,b)]
 for i in range(n):
  j=next(j for j in range(i,n) if Z[j][i]);Z[i],Z[j]=Z[j],Z[i];d=Z[i][i];Z[i]=[v/d for v in Z[i]]
  for j in range(n):
   if j!=i:
    h=Z[j][i];Z[j]=[z-h*v for z,v in zip(Z[j],Z[i])]
 return [r[-1] for r in Z]
m=list(product(range(1,4),range(1,4)))
T=[(F(1,i),F(1,j)) for i,j in product((2,3,5),(3,4,7))];V=[[a**i*b**j for i,j in m]for a,b in T]
for trial in range(22):
 prior=[F(rng.randrange(1,50)) for _ in m];prior=[x/sum(prior) for x in prior]
 for yes in (0,1):
  # first-row random flag Y from both of its Gamma residues: P(Y=1|G1)=exp(-G11-2G12)
  weights=[p*(F(1,2)**i*F(1,3)**j if yes else 1-F(1,2)**i*F(1,3)**j) for (i,j),p in zip(m,prior)];weights=[w/sum(weights) for w in weights]
  vals=[sum(w*prod((1+(1/z-1))**(-d) for z,d in zip(zz,dd)) for w,dd in zip(weights,m)) for zz in T]
  claim('exact_conditional_pgf_deconvolution',lin(V,vals)==weights)
  claim('dropping_side_condition_is_biased',weights!=prior)
for _ in range(60):
 x=np.array(sorted(rng.sample(range(-30,30),rng.randrange(3,10))));m=g.integers(1,6,len(x));G=g.gamma(m);tag=g.normal()
 H0=1j*tag+2j*sum(m*(1/(1j-x)+x/(1+x*x)));H=H0+2j*sum((G-m)/(1j-x))
 err('regularized_tag_sign',H.imag+2*sum((G-m)*x/(1+x*x))-tag,5e-14)
print(json.dumps({'scope':'finite independent adverse replay; no cold convergence or universal native law asserted','counts':dict(sorted(C.items())),'total':sum(C.values()),'max_errors':E},sort_keys=True,indent=2))
